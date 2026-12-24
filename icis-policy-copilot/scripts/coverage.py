#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""产品覆盖 runner（L1：只编译 spec，不承保）。

L1 做什么：
1. 枚举当前环境（UAT/SIT）在售主险（排除附加险，按基准日销售区间过滤）；
2. 从产品配置推导“最小合法参数”（年龄/性别/保额或保费/计划），可复现、不随机；
3. 只跑 spec（ProductSpec 编译 + 本地预检），**不发 create、不产生保单**；
4. 写 data/verified/<env>/index.jsonl（严格按 config/verified_schema.json）+ summary.json。

L2/L3（create）后续接入：复用同一份 generated input，不重新随机。
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import time
from datetime import datetime
from pathlib import Path

import asset_store
import auto_retry
import diag
import db
import domains
import live_catalog
import preflight

SKILL_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_OUT_DIR = SKILL_ROOT / "data" / "verified" / db.load_env()["env"]
SCHEMA_PATH = SKILL_ROOT / "config" / "verified_schema.json"
VERSION_PATH = SKILL_ROOT / "VERSION"

DEFAULT_AMOUNT = 100000     # driver=amount 时的默认保额
DEFAULT_PREM = 10000        # driver=premium 时的默认保费
PREFERRED_AGE = 40          # 产品年龄区间内的首选年龄
NO_UPPER_AGE = 1000         # MaxInsuredAge/MaxAppntAge >= 1000 视为不设上限
PLAN_APPROVED = "9"         # LDCode.planstate：9=审批通过

REASONS = ("off_sale", "age_limit", "rule_block", "config_missing",
           "zero_premium", "manual_docs", "unknown")

# L2 的“大类”口径：业务上按 意外/重疾/医疗/护理/寿险/两全/年金 七类各造一张；
# 技能内部的 domains.json 把年金拆成持续/非持续，这里合并回业务口径。
L2_GROUPS = {
    "意外": "意外",
    "重疾": "重疾",
    "医疗": "医疗",
    "护理": "护理",
    "终身寿险": "寿险",
    "定期寿险": "寿险",
    "两全": "两全",
    "持续年金": "年金",
    "非持续年金": "年金",
}


# --------------------------------------------------------------------------- 基础

def now_iso() -> str:
    return datetime.now().astimezone().isoformat(timespec="seconds")


def skill_version() -> str:
    # VERSION 历史上存过 UTF-8 BOM，utf-8-sig 能把 BOM 吃掉，避免把 \ufeff 写进覆盖矩阵
    return VERSION_PATH.read_text(encoding="utf-8-sig").strip()


def _number(value):
    """DB 的 Decimal/字符串统一成 int/float；空值返回 None，非法值告警后返回 None。"""
    if value is None or value == "":
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        diag.warn("coverage._number", ValueError(f"不是数字: {value!r}"), "按空值处理")
        return None
    return int(number) if number.is_integer() else number


def _limit(value):
    """限额：0/空/负数视为“不设限”，返回 None。"""
    number = _number(value)
    if number is None or number <= 0:
        return None
    return number


def _clamp(value, lo, hi):
    if lo is not None and value < lo:
        value = lo
    if hi is not None and value > hi:
        value = hi
    return value


# --------------------------------------------------------------------------- 参数生成

def _int_field(product: dict, field: str):
    value = product.get(field)
    if value is None or value == "":
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        diag.warn("coverage.age_range", ValueError(f"{field}={value!r}"), "不是整数，按未配置处理")
        return None


def age_range(product: dict) -> tuple[int, int | None]:
    """被保人年龄区间；上限 >=1000 或 <=0 视为不设上限。"""
    lo = _int_field(product, "min_insured_age")
    hi = _int_field(product, "max_insured_age")
    lo = 0 if lo is None or lo < 0 else lo
    if hi is not None and (hi <= 0 or hi >= NO_UPPER_AGE):
        hi = None
    return lo, hi


def appnt_age_range(product: dict) -> tuple[int, int | None]:
    lo = _int_field(product, "min_appnt_age")
    hi = _int_field(product, "max_appnt_age")
    lo = 0 if lo is None or lo < 0 else lo
    if hi is not None and (hi <= 0 or hi >= NO_UPPER_AGE):
        hi = None
    return lo, hi


def pick_age(product: dict) -> int:
    """优先 40；不在区间时取区间内靠中间的安全值，绝不越界。"""
    lo, hi = age_range(product)
    if hi is None:
        return max(lo, PREFERRED_AGE)
    if lo <= PREFERRED_AGE <= hi:
        return PREFERRED_AGE
    middle = (lo + hi) // 2
    return max(lo, min(middle, hi))


def needs_separate_people(product: dict, insured_age: int) -> bool:
    """被保人年龄超出投保人年龄区间时，必须投保人≠被保人（如少儿险）。"""
    lo, hi = appnt_age_range(product)
    if insured_age < lo:
        return True
    if hi is not None and insured_age > hi:
        return True
    return False


def pick_appnt_age(product: dict, insured_age: int) -> int:
    lo, hi = appnt_age_range(product)
    age = max(insured_age, PREFERRED_AGE)
    if age < lo:
        age = lo
    if hi is not None and age > hi:
        age = hi
    return age


def pick_sex(key: str) -> int:
    """按产品代码稳定选 0/1，保证同一产品每次生成同一性别。"""
    return hashlib.md5(key.encode("utf-8")).digest()[0] & 1


def pick_money(spec: dict) -> tuple[str, float | None, float | None]:
    """按 driver 选保额或保费，并 clamp 到 LMRiskComCtrl 限额。"""
    limits = spec.get("limits") or {}
    driver = (spec.get("driver") or "amount").lower()
    if driver == "premium":
        prem = _clamp(DEFAULT_PREM, _limit(limits.get("min_prem")), _limit(limits.get("max_prem")))
        return driver, None, prem
    amount = _clamp(DEFAULT_AMOUNT, _limit(limits.get("min_amnt")), _limit(limits.get("max_amnt")))
    return driver, amount, None


def choose_plan(spec: dict) -> tuple[dict | None, str]:
    """有计划时取第一个“审批通过”的在售计划；没有审批通过的才退回第一个在售计划。"""
    plans = list(spec.get("plans") or [])
    if not plans:
        return None, "none"
    approved = [p for p in plans if str(p.get("state") or "").strip() == PLAN_APPROVED]
    if approved:
        return approved[0], "approved"
    return plans[0], "unapproved"


# --------------------------------------------------------------------------- 原因映射

def reason_from_preflight(pre: dict) -> str:
    message = pre.get("message") or ""
    if "停售" in message or "销售区间" in message:
        return "off_sale"
    if "年龄" in message:
        return "age_limit"
    return "unknown"


def reason_from_spec_error(exc: Exception) -> str:
    message = str(exc)
    if "不存在或不在销售期" in message:
        return "off_sale"
    if "产品不存在" in message or "没有责任配置" in message:
        return "config_missing"
    return "unknown"


# --------------------------------------------------------------------------- 单个产品

def make_case(row: dict, date: str, conn=None) -> dict:
    """枚举期调用：编译 spec、选计划、生成最小合法参数、跑本地预检。不发 create。"""
    code = row["risk_code"]
    started = time.time()
    base = live_catalog.build_spec(code, None, date, conn=conn)
    plan, plan_source = choose_plan(base)
    if plan is None:
        spec = base
    elif base.get("plan") and base["plan"]["plan_code"] == plan["plan_code"]:
        # 自动模式已经选中同一个计划，不重复查一次实时配置
        spec = base
    else:
        spec = live_catalog.build_spec(code, plan["plan_code"], date, conn=conn)
    spec_ms = int((time.time() - started) * 1000)

    product = spec["product"]
    insured_age = pick_age(product)
    insured_sex = pick_sex(code)
    separate = needs_separate_people(product, insured_age)
    appnt_age = pick_appnt_age(product, insured_age) if separate else insured_age
    driver, amount, prem = pick_money(spec)
    plan_code = (spec.get("plan") or {}).get("plan_code")

    intent = {
        "mode": "spec",             # 只编译，不发送
        "product": code,
        "plan": plan_code,
        "sex": insured_sex,
        "age": insured_age,
        "amount": amount,
        "prem": prem,
        "pay_intv": (spec.get("defaults") or {}).get("pay_intv"),
        "date": date,
        "relation": "03" if separate else "00",
        "locked": {},               # 生成参数，不锁
    }
    if separate:
        intent.update({
            "insured_age": insured_age,
            "insured_sex": insured_sex,
            "appnt_age": appnt_age,
            "appnt_sex": pick_sex(code + "#appnt"),
        })

    notes = [f"driver={spec.get('driver')}", f"spec_ms={spec_ms}"]
    if plan is not None:
        notes.append(f"plan_state={plan.get('state')}")
        notes.append(f"plan_source={plan_source}")
    if separate:
        notes.append(f"appnt_age={appnt_age}")

    pre = preflight.preflight(intent, spec)
    case = {
        "product": code,
        "plan": plan_code,
        "mode": spec.get("mode"),
        "driver": driver,
        "plan_state": (plan or {}).get("state"),
        "plan_source": plan_source,
        "status": "unverified",
        "reason": None,
        "error": None,
        "input": _input_from(intent, separate, driver),
        "expected": _expected(plan_code),
        "notes": notes,
        "spec_ms": spec_ms,
        "appnt_age": appnt_age if separate else None,
        "warnings": _warnings(spec, plan, date),
    }
    if not pre.get("ok"):
        case["status"] = "blocked"
        case["reason"] = reason_from_preflight(pre)
        case["error"] = pre.get("message") or "预检未通过"
        case["notes"].append("preflight_blocked")
    return case


def blocked_case(row: dict, exc: Exception) -> dict:
    """spec 编译失败（配置缺失/停售/未知）：记 blocked，不伪造参数。"""
    code = row["risk_code"]
    return {
        "product": code,
        "plan": None,
        "mode": None,
        "driver": "unknown",
        "plan_state": None,
        "plan_source": "none",
        "status": "blocked",
        "reason": reason_from_spec_error(exc),
        "error": str(exc),
        "input": {"sex": pick_sex(code), "age": PREFERRED_AGE, "amount": None,
                  "prem": None, "pay_intv": None, "relation": "00"},
        "expected": {"appflag": None, "prem": None, "amnt": None, "plan": None},
        "notes": ["spec_failed_before_input"],
        "spec_ms": 0,
        "appnt_age": None,
        "warnings": [],
    }


def _input_from(intent: dict, separate: bool, driver: str) -> dict:
    age = intent.get("insured_age") if separate else intent.get("age")
    sex = intent.get("insured_sex") if separate else intent.get("sex")
    amount = _number(intent.get("amount"))
    prem = _number(intent.get("prem"))
    if driver == "premium":
        amount = None
    else:
        prem = None
    pay_intv = intent.get("pay_intv")
    return {
        "sex": int(sex),
        "age": int(age),
        "amount": amount,
        "prem": prem,
        "pay_intv": int(pay_intv) if pay_intv is not None else None,
        "relation": intent.get("relation"),
    }


def _expected(plan_code: str | None) -> dict:
    # L1 不发 create，期望值留空；L2 承保后回填 appflag/prem/amnt
    return {"appflag": None, "prem": None, "amnt": None, "plan": plan_code}


def _warnings(spec: dict, plan: dict | None, date: str) -> list[str]:
    out = []
    if not (spec.get("limits") or {}):
        out.append("no_limits")
    if not (spec.get("pay") or {}):
        out.append("no_pay_plan")
    if plan is not None and str(plan.get("state") or "").strip() != PLAN_APPROVED:
        out.append("plan_not_approved")
    if (spec["product"].get("end_date") or "")[:10] == date:
        out.append("end_date_today")
    return out


# --------------------------------------------------------------------------- schema

def load_schema() -> dict:
    return json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def validate_entry(entry: dict, schema: dict | None = None) -> dict:
    """按 config/verified_schema.json 校验一条记录；不合格直接抛，不写脏数据。"""
    _validate(entry, schema or load_schema(), "$")
    return entry


def _check_type(value, spec_type, path: str):
    types = spec_type if isinstance(spec_type, list) else [spec_type]
    for name in types:
        if name == "integer":
            ok = isinstance(value, int) and not isinstance(value, bool)
        elif name == "number":
            ok = isinstance(value, (int, float)) and not isinstance(value, bool)
        elif name == "boolean":
            ok = isinstance(value, bool)
        elif name == "null":
            ok = value is None
        elif name == "object":
            ok = isinstance(value, dict)
        elif name == "array":
            ok = isinstance(value, list)
        elif name == "string":
            ok = isinstance(value, str)
        else:
            raise ValueError(f"{path}: 不支持的 schema 类型 {name!r}")
        if ok:
            return
    raise ValueError(f"{path}: 类型应为 {types}，实际 {type(value).__name__}（{value!r}）")


def _validate(value, schema: dict, path: str):
    if "type" in schema:
        _check_type(value, schema["type"], path)
    if "const" in schema and value != schema["const"]:
        raise ValueError(f"{path}: 必须等于 {schema['const']!r}，实际 {value!r}")
    if "enum" in schema and value not in schema["enum"]:
        raise ValueError(f"{path}: 不在枚举 {schema['enum']} 内（{value!r}）")
    if isinstance(value, dict):
        for key in schema.get("required") or []:
            if key not in value:
                raise ValueError(f"{path}: 缺少必填字段 {key!r}")
        props = schema.get("properties") or {}
        if schema.get("additionalProperties") is False:
            extra = sorted(set(value) - set(props))
            if extra:
                raise ValueError(f"{path}: 不允许的字段 {extra}")
        for key, sub in props.items():
            if key in value:
                _validate(value[key], sub, f"{path}.{key}")
    if isinstance(value, list) and "items" in schema:
        for index, item in enumerate(value):
            _validate(item, schema["items"], f"{path}[{index}]")


def make_entry(case: dict, verified_at: str) -> dict:
    env = db.load_env()
    entry = {
        "schema_version": 1,
        "env": case.get("env") or env["env"],
        "system": env.get("system", "ICIS"),
        "schema": env["database"],
        "product": case["product"],
        "plan": case["plan"],
        "status": case["status"],
        "input": case["input"],
        "expected": case["expected"],
        "notes": case["notes"],
        "verified_at": verified_at,
        "skill_version": skill_version(),
    }
    if case.get("mode"):
        entry["mode"] = case["mode"]
    if case.get("reason"):
        entry["reason"] = case["reason"]
    return entry


# --------------------------------------------------------------------------- index/summary IO

def load_index(path: Path) -> dict:
    """读 index.jsonl → {(product, plan): entry}；重复键/坏行直接报错，不静默跳过。"""
    entries: dict = {}
    if not path.exists():
        return entries
    for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        try:
            entry = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"{path}:{lineno} 不是合法 JSON: {exc}") from exc
        key = (entry.get("product"), entry.get("plan"))
        if key in entries:
            raise ValueError(f"{path}:{lineno} 重复记录 product={key[0]} plan={key[1]}")
        entries[key] = entry
    return entries


def save_index(entries: dict, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    ordered = sorted(entries.values(), key=lambda e: (e["product"], e.get("plan") or ""))
    lines = [json.dumps(entry, ensure_ascii=False) for entry in ordered]
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8", newline="\n")
    os.replace(tmp, path)


def save_json(payload: dict, path: Path):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
                   encoding="utf-8", newline="\n")
    os.replace(tmp, path)


def _should_skip(prior: dict | None, version: str, force: bool) -> bool:
    """已 verified 的永不重跑；同版本已记录的 unverified/blocked 视为“已跑过”，可续跑。"""
    if force or not prior:
        return False
    status = prior.get("status")
    if status == "verified":
        return True
    if status in ("unverified", "blocked") and prior.get("skill_version") == version:
        return True
    return False


def _find_prior(entries: dict, product: str) -> dict | None:
    for (code, _plan), entry in entries.items():
        if code == product:
            return entry
    return None


def _upsert(entries: dict, entry: dict):
    """写入新记录；同产品换计划时，旧计划记录标 stale，不直接删。"""
    product = entry["product"]
    for key, prior in list(entries.items()):
        if prior.get("product") == product and key != (entry["product"], entry["plan"]):
            if prior.get("status") != "stale":
                prior["status"] = "stale"
                prior.pop("reason", None)
                notes = list(prior.get("notes") or [])
                notes.append(f"superseded_by_plan={entry['plan']}")
                prior["notes"] = notes
    entries[(entry["product"], entry["plan"])] = entry


def _mark_stale(entries: dict, in_force: set[str], date: str):
    for entry in entries.values():
        if entry["product"] in in_force or entry.get("status") == "stale":
            continue
        entry["status"] = "stale"
        entry.pop("reason", None)
        notes = list(entry.get("notes") or [])
        notes.append(f"stale: {date} 不在售或不再是主险")
        entry["notes"] = notes


# --------------------------------------------------------------------------- 汇总

def _display_path(path: Path) -> str:
    """汇总里写相对技能根目录的路径，避免把本机绝对路径带进版本库。"""
    try:
        return str(path.resolve().relative_to(SKILL_ROOT))
    except ValueError:
        return str(path)


def build_summary(cases: list[dict], entries: dict, args, date: str, generated_at: str,
                  processed: int, skipped: int, duration_ms: int) -> dict:
    env = db.load_env()
    by_category: dict = {}
    reasons = {name: 0 for name in REASONS}
    warnings: dict = {}
    blocked = []
    for case in cases:
        category = case.get("category") or "未分类"
        bucket = by_category.setdefault(
            category, {"products": 0, "unverified": 0, "blocked": 0, "verified": 0})
        bucket["products"] += 1
        bucket[case["status"]] = bucket.get(case["status"], 0) + 1
        if case["status"] == "blocked":
            reasons[case["reason"]] = reasons.get(case["reason"], 0) + 1
            blocked.append({"product": case["product"], "plan": case["plan"],
                            "reason": case["reason"], "error": case["error"]})
        for warning in case.get("warnings") or []:
            warnings[warning] = warnings.get(warning, 0) + 1

    totals = {
        "products": len(cases),
        "unverified": sum(1 for c in cases if c["status"] == "unverified"),
        "blocked": sum(1 for c in cases if c["status"] == "blocked"),
        "verified": sum(1 for c in cases if c["status"] == "verified"),
    }
    status_counts: dict = {}
    for entry in entries.values():
        status_counts[entry["status"]] = status_counts.get(entry["status"], 0) + 1

    return {
        "schema_version": 1,
        "env": env["env"],
        "system": env.get("system", "ICIS"),
        "schema": env["database"],
        "skill_version": skill_version(),
        "generated_at": generated_at,
        "run": {
            "mode": "spec-only" if not args.dry_run else "spec-only-dry-run",
            "date": date,
            "dry_run": bool(args.dry_run),
            "processed": processed,
            "skipped": skipped,
            "duration_ms": duration_ms,
            "create_sent": 0,       # L1 只跑 spec；create 只在 L2/L3 显式开启
            "source": "live " + env["env"],
        },
        "totals": totals,
        "by_category": dict(sorted(by_category.items(), key=lambda kv: (-kv[1]["products"], kv[0]))),
        "reasons": reasons,
        "top_reasons": sorted([(k, v) for k, v in reasons.items() if v],
                              key=lambda kv: (-kv[1], kv[0])),
        "warnings": dict(sorted(warnings.items(), key=lambda kv: (-kv[1], kv[0]))),
        "blocked": blocked,
        "products": [{k: case[k] for k in (
            "product", "category", "risk_type", "risk_type1", "plan", "plan_state",
            "plan_source", "mode", "driver", "status", "reason", "error", "input",
            "appnt_age", "spec_ms", "warnings", "notes")} for case in cases],
        "index": {
            "path": _display_path((Path(args.out_dir) if args.out_dir else DEFAULT_OUT_DIR) / "index.jsonl"),
            "entries": len(entries),
            "by_status": dict(sorted(status_counts.items())),
        },
    }


def print_case(index: int, total: int, case: dict):
    plan = case.get("plan") or "-"
    if case["driver"] == "premium":
        money = f"prem={case['input']['prem']}"
    elif case["driver"] == "amount":
        money = f"amount={case['input']['amount']}"
    else:
        money = "-"
    tail = case["status"] if case["status"] != "blocked" else f"blocked:{case['reason']}"
    print(f"[{index:>3}/{total}] {case['product']:<8} plan={plan:<12} "
          f"mode={case.get('mode') or '-':<4} driver={case['driver']:<7} {money:<18} "
          f"age={case['input']['age']:<3} sex={case['input']['sex']} -> {tail}")


def print_summary(summary: dict):
    totals = summary["totals"]
    print("\n--- L1 覆盖汇总（只跑 spec，未发送 create）---")
    print(f"在售主险: {totals['products']} | spec 成功(unverified): {totals['unverified']} | "
          f"blocked: {totals['blocked']} | verified: {totals['verified']}")
    print("按大类:")
    for name, bucket in summary["by_category"].items():
        print(f"  {name:<8} 产品 {bucket['products']:>3}  "
              f"spec成功 {bucket['unverified']:>3}  blocked {bucket['blocked']:>3}")
    top = ", ".join(f"{k}={v}" for k, v in summary["top_reasons"]) or "无"
    print(f"失败原因: {top}")
    if summary.get("warnings"):
        print("配置告警: " + ", ".join(f"{k}={v}" for k, v in summary["warnings"].items()))
    if summary["run"]["dry_run"]:
        print("dry-run：未写 index.jsonl / summary.json")
    else:
        print(f"index: {summary['index']['path']}（{summary['index']['entries']} 条）"
              f" | 耗时 {summary['run']['duration_ms']} ms")


# --------------------------------------------------------------------------- 编排

def _filter_rows(rows: list[dict], args, date: str) -> list[dict]:
    out = rows
    if args.product:
        wanted = args.product.strip().upper()
        out = [r for r in out if r["risk_code"].upper() == wanted]
        if not out:
            raise SystemExit(f"{args.product} 不在 {date} 在售主险清单内（停售/附加险/编码错误）")
    if args.category:
        try:
            name = domains.resolve(args.category)["name"]
        except ValueError as exc:
            raise SystemExit(str(exc))
        out = [r for r in out if domains.classify(r.get("risk_type"), r.get("risk_type1")) == name]
        if not out:
            raise SystemExit(f"大类 {name} 在 {date} 没有在售主险")
    return out


class _Live:
    """批量跑时复用一条实时连接；连接被重置时重连一次，避免 75 次连接握手把链路打崩。"""

    def __init__(self):
        self.conn = db.connect(60)

    def reconnect(self):
        self.close()
        self.conn = db.connect(60)

    def close(self):
        conn, self.conn = self.conn, None
        if conn is not None:
            conn.close()


def _case_with_retry(row: dict, date: str, live: _Live) -> dict:
    code = row["risk_code"]
    try:
        return make_case(row, date, live.conn)
    except ValueError:
        raise
    except Exception as exc:
        diag.warn("coverage.run", exc, f"{code} 实时查询失败，重连后重试一次")
    live.reconnect()
    try:
        return make_case(row, date, live.conn)
    except ValueError:
        raise
    except Exception as exc:
        # 连接/实时查询类失败属于系统异常：中止，不把故障写成产品经验
        raise RuntimeError(f"coverage.make_case({code}): {exc}") from exc


def run(args) -> dict:
    if getattr(args, "create", False):
        return run_create_round(args)
    date = args.date or live_catalog.today()
    out_dir = Path(args.out_dir) if args.out_dir else DEFAULT_OUT_DIR
    index_path = out_dir / "index.jsonl"
    summary_path = out_dir / "summary.json"
    started = time.time()
    generated_at = now_iso()
    version = skill_version()

    rows = live_catalog.search_products(None, None, date, 500)
    if not rows:
        raise RuntimeError(f"coverage: {date} 没有在售主险；检查 {db.load_env()['env']} 配置与基准日期")
    in_force = {row["risk_code"] for row in rows}
    targets = _filter_rows(rows, args, date)
    if args.limit:
        targets = targets[: args.limit]
    if not targets:
        raise SystemExit("没有匹配的产品；检查 --product/--category/--limit")

    existing = load_index(index_path)
    cases: list[dict] = []
    skipped = 0
    live = _Live()
    try:
        for index, row in enumerate(targets, 1):
            code = row["risk_code"]
            prior = _find_prior(existing, code)
            # dry-run 必须能列出全部在售主险，不受“已记录”影响
            if not args.dry_run and _should_skip(prior, version, args.force):
                skipped += 1
                print(f"[{index:>3}/{len(targets)}] {code:<8} 跳过（已有 {prior['status']} 记录，--force 可重跑）")
                continue
            try:
                case = _case_with_retry(row, date, live)
            except ValueError as exc:
                case = blocked_case(row, exc)
            case["category"] = domains.classify(row.get("risk_type"), row.get("risk_type1"))
            case["risk_type"] = (row.get("risk_type") or "").strip()
            case["risk_type1"] = (row.get("risk_type1") or "").strip()
            cases.append(case)
            print_case(index, len(targets), case)

            if not args.dry_run:
                entry = make_entry(case, now_iso())
                validate_entry(entry)
                _upsert(existing, entry)
                save_index(existing, index_path)
    finally:
        live.close()

    duration_ms = int((time.time() - started) * 1000)
    if not args.dry_run:
        _mark_stale(existing, in_force, date)
        for entry in existing.values():
            validate_entry(entry)
        save_index(existing, index_path)

    summary = build_summary(cases, existing, args, date, generated_at,
                            processed=len(cases), skipped=skipped, duration_ms=duration_ms)
    if not args.dry_run:
        save_json(summary, summary_path)
    print_summary(summary)
    return summary


# --------------------------------------------------------------------------- L2：按大类承保

def _detail_map(summary: dict) -> dict:
    return {p["product"]: p for p in (summary.get("products") or [])}


def _note_int(entry: dict, key: str):
    prefix = f"{key}="
    for note in entry.get("notes") or []:
        if note.startswith(prefix):
            try:
                return int(note[len(prefix):])
            except ValueError:
                return None
    return None


def intent_from_entry(entry: dict, date: str) -> dict:
    """把 L1 记录的 generated input 还原成 create intent；所有生成字段锁定，不重新随机。"""
    data = entry["input"]
    product = entry["product"]
    plan = entry.get("plan")
    relation = data.get("relation") or "00"
    separate = relation != "00"
    intent = {
        "mode": "create",
        "product": product,
        "plan": plan,
        "sex": data["sex"],
        "age": data["age"],
        "amount": data.get("amount"),
        "prem": data.get("prem"),
        "date": date,
        "relation": relation,
        "locked": {"product": True, "sex": True, "age": True},
    }
    if plan:
        intent["locked"]["plan"] = True
    if data.get("amount") is not None:
        intent["locked"]["amount"] = True
    if data.get("prem") is not None:
        intent["locked"]["prem"] = True
    if separate:
        appnt_age = _note_int(entry, "appnt_age")
        if appnt_age is None:
            raise RuntimeError(f"{product}: relation={relation} 但记录里没有 appnt_age，不能猜投保人年龄")
        intent["locked"].update({"insured_age": True, "appnt_age": True})
        intent["insured_age"] = data["age"]
        intent["insured_sex"] = data["sex"]
        intent["appnt_age"] = appnt_age
        intent["appnt_sex"] = pick_sex(product + "#appnt")
    return intent


def reason_from_create(result: dict) -> str:
    """create 失败 → 原因枚举；只做归因，不改年龄/姓名/产品去绕过。"""
    cont = (result.get("result") or {}).get("cont") or {}
    attempts = result.get("attempt_log") or []
    text = " ".join(str(x) for x in (
        result.get("message"),
        (result.get("result") or {}).get("result_msg"),
        cont.get("succflg"),
        " ".join(f"{a.get('error_code') or ''} {a.get('result_msg') or ''}" for a in attempts),
    ) if x)
    if any(k in text for k in ("停售", "销售日期", "申请日期")):
        return "off_sale"
    if any(k in text for k in ("年龄", "周岁")):
        return "age_limit"
    if any(k in text for k in ("影像", "提示书", "声明", "证件留存", "资料")):
        return "manual_docs"
    if any(re.fullmatch(r"[A-Z]{2,4}\d{6,}", str(a.get("error_code") or "")) for a in attempts):
        return "rule_block"
    if any(k in text for k in ("规则", "核保不通过", "校验不通过")):
        return "rule_block"
    if any(k in text for k in ("保费计算失败", "费率", "计划", "配置")):
        return "config_missing"
    return "unknown"


def apply_create_result(entry: dict, result: dict):
    """把 create 结果写回 index 记录：只有 AppFlag=1 才是 verified。"""
    cont = (result.get("result") or {}).get("cont") or {}
    timings = result.get("timings") or {}
    notes = list(entry.get("notes") or [])
    ok = bool(result.get("ok")) and str(cont.get("appflag")) == "1"
    if ok:
        prem = _number(cont.get("prem"))
        amnt = _number(cont.get("amnt"))
        entry["status"] = "verified"
        entry.pop("reason", None)
        entry["expected"] = {"appflag": "1", "prem": prem, "amnt": amnt, "plan": entry.get("plan")}
        entry["result"] = {"contno": cont.get("contno"), "attempts": result.get("attempts"),
                           "total_ms": timings.get("total_ms")}
        if result.get("asset"):
            entry["evidence"] = _display_path(Path(result["asset"]))
        notes.append(f"create: appflag=1 contno={cont.get('contno')} attempts={result.get('attempts')}")
        if prem == 0:
            # 产品本身零费（如 PNSA046）：承保成功仍记 verified，但必须标注
            notes.append("zero_premium")
    else:
        message = result.get("message") or (result.get("result") or {}).get("result_msg") or "create 失败"
        entry["status"] = "blocked"
        entry["reason"] = reason_from_create(result)
        entry["expected"] = {"appflag": str(cont.get("appflag")) if cont.get("appflag") else None,
                             "prem": None, "amnt": None, "plan": entry.get("plan")}
        entry["result"] = {"contno": cont.get("contno") or None, "attempts": result.get("attempts"),
                           "total_ms": timings.get("total_ms")}
        notes.append(f"create failed: {message}")
        if result.get("diagnostic"):
            notes.append(f"diagnostic={_display_path(Path(result['diagnostic']))}")
    entry["notes"] = notes
    entry["verified_at"] = now_iso()
    return entry


def l2_record(group: str, domain: str, entry: dict, result: dict) -> dict:
    cont = (result.get("result") or {}).get("cont") or {}
    timings = result.get("timings") or {}
    return {
        "category": group,
        "domain": domain,
        "product": entry["product"],
        "plan": entry.get("plan"),
        "mode": entry.get("mode"),
        "status": entry["status"],
        "reason": entry.get("reason"),
        "contno": cont.get("contno"),
        "appflag": cont.get("appflag"),
        "prem": _number(cont.get("prem")),
        "amnt": _number(cont.get("amnt")),
        "attempts": result.get("attempts"),
        "total_ms": timings.get("total_ms"),
        "message": result.get("message") or (result.get("result") or {}).get("result_msg"),
        "evidence": entry.get("evidence"),
        "diagnostic": result.get("diagnostic"),
        "attempt_log": [{k: a.get(k) for k in ("attempt", "prt_no", "error_code", "lever", "action")}
                        for a in (result.get("attempt_log") or [])],
        "input": entry["input"],
    }


def select_create_targets(entries: dict, detail: dict, rows: list[dict], args) -> list[tuple]:
    """每个业务大类选 1 个：优先无成功资产、再优先子类产品数少（覆盖最差），最后按产品代码。"""
    in_force = {row["risk_code"]: row for row in rows}
    items = []
    for entry in entries.values():
        row = in_force.get(entry["product"])
        if row is None:
            continue
        info = detail.get(entry["product"]) or {}
        category = info.get("category") or domains.classify(
            row.get("risk_type"), row.get("risk_type1")) or "未分类"
        items.append((category, entry))
    if not items:
        raise SystemExit("没有在售的产品记录；先跑 L1 coverage")

    category_counts: dict = {}
    for category, _entry in items:
        category_counts[category] = category_counts.get(category, 0) + 1

    groups: dict = {}
    for category, entry in items:
        groups.setdefault(L2_GROUPS.get(category, category), []).append((category, entry))

    wanted = None
    if args.category:
        try:
            wanted = domains.resolve(args.category)["name"]
        except ValueError as exc:
            raise SystemExit(str(exc))

    targets = []
    for group in sorted(groups):
        candidates = groups[group]
        if wanted and wanted != group and all(c != wanted for c, _e in candidates):
            continue
        approved = [c for c in candidates
                    if (detail.get(c[1]["product"]) or {}).get("plan_source") in ("approved", "none")]
        pool = approved or candidates
        pool.sort(key=lambda item: (
            1 if asset_store.latest_success(item[1]["product"], None) else 0,
            category_counts.get(item[0], 999),
            item[1]["product"],
        ))
        targets.append((group, pool[0][1]))

    if not targets:
        raise SystemExit("没有可 create 的大类目标；检查 --category")
    if args.product:
        code = args.product.strip().upper()
        matched = [t for t in targets if t[1]["product"].upper() == code]
        if not matched:
            raise SystemExit(f"{args.product} 不是各大类的首选产品；可选："
                             + ", ".join(t[1]["product"] for t in targets))
        targets = matched
    return targets


def _update_detail(summary: dict, entry: dict, record: dict):
    for product in summary.get("products") or []:
        if product.get("product") != entry["product"]:
            continue
        product["status"] = entry["status"]
        product["reason"] = entry.get("reason")
        product["create"] = {k: record.get(k) for k in (
            "contno", "appflag", "prem", "amnt", "attempts", "total_ms", "message", "evidence")}
        return


def refresh_summary(summary: dict, entries: dict):
    """L2 之后按 index 重算汇总，避免 summary 与 index 状态不一致。"""
    categories = {p["product"]: p.get("category") or "未分类"
                  for p in (summary.get("products") or [])}
    by_category: dict = {}
    reasons = {name: 0 for name in REASONS}
    status_counts: dict = {}
    for entry in entries.values():
        status = entry["status"]
        status_counts[status] = status_counts.get(status, 0) + 1
        category = categories.get(entry["product"], "未分类")
        bucket = by_category.setdefault(
            category, {"products": 0, "unverified": 0, "blocked": 0, "verified": 0, "stale": 0})
        bucket["products"] += 1
        bucket[status] = bucket.get(status, 0) + 1
        if status == "blocked":
            reason = entry.get("reason") or "unknown"
            reasons[reason] = reasons.get(reason, 0) + 1
    summary["generated_at"] = now_iso()
    summary["totals"] = {
        "products": len(entries),
        "unverified": status_counts.get("unverified", 0),
        "blocked": status_counts.get("blocked", 0),
        "verified": status_counts.get("verified", 0),
    }
    summary["by_category"] = dict(sorted(by_category.items(), key=lambda kv: (-kv[1]["products"], kv[0])))
    summary["reasons"] = reasons
    summary["top_reasons"] = sorted([(k, v) for k, v in reasons.items() if v],
                                    key=lambda kv: (-kv[1], kv[0]))
    summary["index"] = {
        "path": (summary.get("index") or {}).get("path") or _display_path(DEFAULT_OUT_DIR / "index.jsonl"),
        "entries": len(entries),
        "by_status": dict(sorted(status_counts.items())),
    }
    return summary


def print_l2_summary(l2: dict, label: str = "L2"):
    totals = l2["totals"]
    print(f"\n--- {label} 承保汇总（AppFlag=1 才算 verified）---")
    print(f"大类: {totals['categories']} | verified: {totals['verified']} | "
          f"blocked: {totals['blocked']} | skipped: {totals['skipped']} | "
          f"create 请求: {l2['run']['create_sent']}")
    for record in l2["results"]:
        if record.get("skipped"):
            print(f"  {record['category']:<4} {record['product']:<8} 跳过（{record.get('status')}）")
            continue
        if record.get("preview"):
            print(f"  {record['category']:<4} {record['product']:<8} 预览：{record.get('input')}")
            continue
        tail = (f"{record.get('contno')} prem={record.get('prem')} amnt={record.get('amnt')}"
                if record["status"] == "verified"
                else f"{record.get('reason')} {record.get('message')}")
        print(f"  {record['category']:<4} {record['product']:<8} {record['status']:<9} {tail}")
    print(f"耗时 {l2['run']['duration_ms']} ms")


def run_create_round(args) -> dict:
    date = args.date or live_catalog.today()
    out_dir = Path(args.out_dir) if args.out_dir else DEFAULT_OUT_DIR
    index_path = out_dir / "index.jsonl"
    summary_path = out_dir / "summary.json"
    all_create = bool(getattr(args, "all_create", False))
    label = "L3" if all_create else "L2"
    round_name = "l3" if all_create else "l2"
    round_path = out_dir / f"{round_name}_summary.json"
    started = time.time()
    generated_at = now_iso()
    if not args.dry_run and not args.commit:
        raise SystemExit("create 会真实写入核心库；确认请加 --commit（预览用 --dry-run）")

    entries = load_index(index_path)
    if not entries:
        raise SystemExit(f"{index_path} 没有记录；先跑 L1：python scripts/policy.py coverage")
    summary = json.loads(summary_path.read_text(encoding="utf-8")) if summary_path.exists() else {}
    detail = _detail_map(summary)

    rows = live_catalog.search_products(None, None, date, 500)
    if not rows:
        raise RuntimeError(f"coverage: {date} 没有在售主险；检查 {db.load_env()['env']} 配置与基准日期")
    if all_create:
        in_force = {row["risk_code"]: row for row in rows}
        targets = []
        wanted_cat = None
        if args.category:
            wanted_cat = domains.resolve(args.category)["name"]
        for entry in entries.values():
            if entry.get("status") != "unverified":
                continue
            if entry["product"] not in in_force:
                continue
            if args.product and entry["product"].upper() != args.product.strip().upper():
                continue
            info = detail.get(entry["product"]) or {}
            category = info.get("category") or domains.classify(
                in_force[entry["product"]].get("risk_type"),
                in_force[entry["product"]].get("risk_type1")) or "未分类"
            if wanted_cat and category != wanted_cat:
                continue
            targets.append((category, entry))
        targets.sort(key=lambda item: item[1]["product"])
    else:
        targets = select_create_targets(entries, detail, rows, args)
    max_attempts = args.max_attempts or 3

    results: list[dict] = []
    sent = 0
    for index, (group, entry) in enumerate(targets, 1):
        product = entry["product"]
        domain = (detail.get(product) or {}).get("category") or group
        tag = f"[{index}/{len(targets)}] {group} {product}"
        if entry.get("status") != "unverified" and not args.force:
            print(f"{tag} 跳过（{entry.get('status')}，--force 可重跑）")
            results.append({"category": group, "domain": domain, "product": product,
                            "plan": entry.get("plan"), "status": entry.get("status"),
                            "skipped": True})
            continue
        intent = intent_from_entry(entry, date)
        if args.dry_run:
            print(f"{tag} plan={entry.get('plan') or '-'} "
                  f"input={json.dumps(entry['input'], ensure_ascii=False)} -> 预览，未发送")
            results.append({"category": group, "domain": domain, "product": product,
                            "plan": entry.get("plan"), "status": "unverified",
                            "preview": True, "input": entry["input"]})
            continue
        result = auto_retry.run(intent, max_attempts)
        sent += 1
        apply_create_result(entry, result)
        validate_entry(entry)
        entries[(entry["product"], entry["plan"])] = entry
        save_index(entries, index_path)
        record = l2_record(group, domain, entry, result)
        results.append(record)
        if summary:
            _update_detail(summary, entry, record)
        if record["status"] == "verified":
            print(f"{tag} -> verified {record.get('contno')} "
                  f"prem={record.get('prem')} amnt={record.get('amnt')} attempts={record.get('attempts')}")
        else:
            print(f"{tag} -> blocked:{record.get('reason')} {record.get('message')}")

    duration_ms = int((time.time() - started) * 1000)
    totals = {
        "categories": len(targets),
        "verified": sum(1 for r in results if r.get("status") == "verified" and not r.get("skipped")),
        "blocked": sum(1 for r in results if r.get("status") == "blocked" and not r.get("skipped")),
        "skipped": sum(1 for r in results if r.get("skipped")),
        "preview": sum(1 for r in results if r.get("preview")),
    }
    l2 = {
        "schema_version": 1,
        "skill_version": skill_version(),
        "generated_at": generated_at,
        "round": label,
        "env": db.load_env()["env"],
        "system": db.load_env().get("system", "ICIS"),
        "schema": db.load_env()["database"],
        "run": {"date": date, "max_attempts": max_attempts, "create_sent": sent,
                "dry_run": bool(args.dry_run), "duration_ms": duration_ms,
                "source": "live " + db.load_env()["env"]},
        "totals": totals,
        "results": results,
    }
    if not args.dry_run:
        save_json(l2, round_path)
        if summary:
            refresh_summary(summary, entries)
            summary[round_name] = {"generated_at": generated_at, "totals": totals,
                                   "path": _display_path(round_path)}
            save_json(summary, summary_path)
    print_l2_summary(l2, label)
    return l2


def add_arguments(parser: argparse.ArgumentParser):
    parser.add_argument("--dry-run", action="store_true",
                        help="只列出在售主险与生成参数，不写 index/summary")
    parser.add_argument("--limit", type=int, default=None, help="只跑前 N 个产品")
    parser.add_argument("--product", default=None, help="只跑指定产品（须在当前在售主险内）")
    parser.add_argument("--category", default=None, help="只跑指定大类（重疾/医疗/意外/寿险/两全/年金…）")
    parser.add_argument("--date", default=None, help="枚举与 spec 的基准日期，默认今天")
    parser.add_argument("--force", action="store_true", help="忽略已有记录，全部重跑")
    parser.add_argument("--out-dir", default=None, help="输出目录，默认 data/verified/<当前环境>")
    parser.add_argument("--create", action="store_true",
                        help="L2：每个大类选 1 个 spec 通过的产品真实 create 一张（需 --commit）")
    parser.add_argument("--all-create", action="store_true",
                        help="L3：对 index 中所有 unverified 产品逐个 create（需 --commit）")
    parser.add_argument("--commit", action="store_true", help="配合 --create/--all-create：确认真实写入核心库")
    parser.add_argument("--max-attempts", type=int, default=None, help="create 最大尝试次数，默认 3")


def main(argv=None) -> dict:
    parser = argparse.ArgumentParser(
        prog="policy coverage",
        description="产品覆盖 runner（L1 只跑 spec；--create 为 L2，每个大类造一张）")
    add_arguments(parser)
    args = parser.parse_args(argv)
    if args.all_create:
        args.create = True
    return run(args)


if __name__ == "__main__":
    main()
