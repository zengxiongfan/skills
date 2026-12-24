#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""产品经验库 v2：每产品一个文件 + 轻量索引 + 渐进式加载。

结构：
  data/products/<env>/index.json      轻量索引（名称/状态/计数/文件名），约 17KB
  data/products/<env>/<code>.json     单产品完整档案（结论 + 坑 + 要素配方 + 人工标记），约 1~3KB

设计要点：
  - 取单个产品只读它自己那个 1~3KB 文件，不再读整库（旧版每次读 83KB）；
  - 进程内缓存（按需加载，写回时同步刷新）；
  - load() 保留为全量视图，仅给 rebuild / render 这类需要全部产品的场景用。

数据来源（rebuild）：data/successes/*.json、runs/*/state.json、runs/sweep/*.json。
人工 notes 与人工标记不会被 rebuild 覆盖。

用法：
  python scripts/product_notes.py list
  python scripts/product_notes.py show PPLP011 47W
  python scripts/product_notes.py rebuild        # 从 successes/runs/sweep 重建（自动维护索引）
  python scripts/product_notes.py verify         # 校验 index.json 与产品文件是否一致
  python scripts/product_notes.py verify --fix   # 不一致时从文件重建索引
  python scripts/product_notes.py reindex        # 以磁盘文件为准重建索引
  python scripts/product_notes.py note PPLP011 "报文需 GetPeriod=150"
  python scripts/product_notes.py mark PPLP011 47W usable --reason "已补要素"
"""
from __future__ import annotations

import json
import os
import sys
import threading
import time
from datetime import datetime
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
DATA = SKILL_ROOT / "data"
import db as _db  # noqa: E402

ENV = _db.load_env()["env"]
DIR = DATA / "products" / ENV
INDEX = DIR / "index.json"
RUNS = SKILL_ROOT / "runs"
SUCCESS = DATA / "successes"

STATUS_CN = {"usable": "可造", "blocked": "不可造", "risky": "待调", "unknown": "未验证"}

# 系统故障不算产品经验（换天/换环境就没了）
# 注：「投保/核保规则校验异常」这类文案在 UAT 多为规则引擎 5xx 包装，不是产品规则拦截
SYSTEM_HINTS = ("规则引擎", "状态码", "code返回", "返回500", "返回503", "超时",
                "timed out", "SOAP", "URLError", "Connection", "系统故障",
                "规则校验异常")

_LOCK = threading.Lock()
_CACHE: dict[str, dict] = {}
_INDEX_CACHE: dict = {"data": None, "mtime": 0.0}


def _now() -> str:
    return datetime.now().isoformat(timespec="seconds")


def _is_system_fault(*texts: str) -> bool:
    blob = " ".join(t for t in texts if t)
    return any(k in blob for k in SYSTEM_HINTS)


# ---------------------------------------------------------------- 索引

def load_index() -> dict:
    """读索引（按 mtime 缓存）。索引很小，频繁读不心疼。"""
    try:
        mtime = INDEX.stat().st_mtime
    except FileNotFoundError:
        return {"version": 2, "updatedAt": _now(), "count": 0, "products": {}}
    if _INDEX_CACHE["data"] is not None and _INDEX_CACHE["mtime"] == mtime:
        return _INDEX_CACHE["data"]
    data = json.loads(INDEX.read_text(encoding="utf-8"))
    _INDEX_CACHE["data"] = data
    _INDEX_CACHE["mtime"] = mtime
    return data


def _save_index(index: dict) -> None:
    index["env"] = ENV
    index["updatedAt"] = _now()
    index["count"] = len(index.get("products") or {})
    DIR.mkdir(parents=True, exist_ok=True)
    text = json.dumps(index, ensure_ascii=False, indent=2, default=str)
    # Windows 上 os.replace 会因目标被占用（杀软/编辑器/并发读）抛 PermissionError，
    # 批量场景下这是致命中断，所以带重试；实在不行退化为直接写。
    tmp = INDEX.with_suffix(".json.tmp")
    tmp.write_text(text, encoding="utf-8")
    last = None
    for attempt in range(5):
        try:
            os.replace(tmp, INDEX)
            break
        except PermissionError as exc:                       # noqa: PERF203
            last = exc
            time.sleep(0.05 * (attempt + 1))
    else:
        with open(INDEX, "w", encoding="utf-8") as fh:
            fh.write(text)
        try:
            tmp.unlink()
        except OSError:
            pass
        if last is not None:
            sys.stderr.write("warn: index.json replace 重试后仍失败，已直接写回：%s\n" % last)
    _INDEX_CACHE["data"] = index
    try:
        _INDEX_CACHE["mtime"] = INDEX.stat().st_mtime
    except FileNotFoundError:
        _INDEX_CACHE["mtime"] = 0.0


def _index_upsert(code: str, data: dict) -> None:
    index = load_index()
    index.setdefault("products", {})
    index["products"][code] = {
        "name": data.get("name") or "",
        "riskType": data.get("riskType") or "",
        "status": data.get("status") or "unknown",
        "successCount": data.get("successCount", 0),
        "failureCount": data.get("failureCount", 0),
        "file": "%s.json" % code,
    }
    _save_index(index)


# ---------------------------------------------------------------- 单产品读写（渐进式）

def codes() -> list[str]:
    return sorted((load_index().get("products") or {}).keys())


def get(product: str, plan: str | None = None) -> dict | None:
    """读单产品档案（只读它自己那个小文件）。"""
    code = (product or "").strip()
    if not code:
        return None
    with _LOCK:
        data = _CACHE.get(code)
    if data is None:
        path = DIR / ("%s.json" % code)
        if not path.is_file():
            return None
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return None
        with _LOCK:
            _CACHE[code] = data
    if not plan:
        return data
    slot = (data.get("plans") or {}).get(plan)
    if not slot:
        return None
    merged = dict(data)
    merged.update(slot)
    merged["product"] = code
    merged["plan"] = plan
    return merged


def put(product: str, data: dict) -> None:
    """写回单产品档案并更新索引。"""
    data["product"] = product
    data["env"] = ENV
    data["updatedAt"] = _now()
    DIR.mkdir(parents=True, exist_ok=True)
    path = DIR / ("%s.json" % product)
    tmp = path.with_suffix(".json.tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    os.replace(tmp, path)
    with _LOCK:
        _CACHE[product] = data
    _index_upsert(product, data)


def invalidate(code: str | None = None) -> None:
    with _LOCK:
        if code:
            _CACHE.pop(code, None)
        else:
            _CACHE.clear()


def iter_products() -> list[dict]:
    """全量读取（rebuild / render 用）。"""
    out = []
    for code in codes():
        data = get(code)
        if data:
            out.append(data)
    return out


def load() -> dict:
    """兼容旧接口：整库视图。仅供需要全部产品的场景，别放热路径。"""
    items = iter_products()
    return {"version": 2, "updatedAt": _now(), "count": len(items),
            "products": {d.get("product"): d for d in items}}


def _blank(product: str) -> dict:
    return {
        "product": product, "env": ENV, "name": "", "riskType": "", "status": "unknown",
        "successCount": 0, "failureCount": 0, "plans": {}, "pitfalls": [],
        "notes": [], "evidence": [],
        "recipe": {"samples": 0, "elements": {}, "modeElements": {},
                   "observed": {}, "observedMedian": {}, "sourceContno": None},
        "updatedAt": _now(),
    }


def _blank_plan() -> dict:
    return {"status": "unknown", "successCount": 0, "failureCount": 0,
            "lastSuccessAt": None, "params": {}, "pitfalls": [], "evidence": []}


def _add_unique(seq: list, item, key=None, limit: int = 6) -> None:
    if item in seq:
        return
    if key:
        for existing in seq:
            if isinstance(existing, dict) and existing.get(key) == item.get(key):
                return
    seq.append(item)
    if len(seq) > limit:
        del seq[0:len(seq) - limit]


# ---------------------------------------------------------------- 查询

def blocked_reason(product: str, plan: str | None = None) -> str | None:
    prof = get(product, plan)
    if not prof:
        return None
    if (prof.get("status") or "") != "blocked":
        return None
    reason = prof.get("blockedBy") or prof.get("reason") or "经验库标记为不可造"
    return str(reason)


# ---------------------------------------------------------------- 观察/沉淀

def observe_success(product: str, plan: str | None, intent: dict, spec_summary: dict,
                    cont: dict, source: str = "batch") -> None:
    prof = get(product) or _blank(product)
    if spec_summary.get("product_name"):
        prof["name"] = spec_summary["product_name"]
    slot_key = plan or "-"
    slot = prof.setdefault("plans", {}).setdefault(slot_key, _blank_plan())
    slot["successCount"] = int(slot.get("successCount") or 0) + 1
    slot["lastSuccessAt"] = _now()
    slot["status"] = "usable"
    params = slot.setdefault("params", {})
    driver = spec_summary.get("driver")
    if driver:
        params["driver"] = driver
    for key in ("amount", "prem", "age", "sex", "pay_intv", "insu_year", "pay_end_year"):
        value = intent.get(key)
        if value is None:
            continue
        bucket = params.setdefault(key, [])
        if not isinstance(bucket, list):
            bucket = params[key] = [bucket]
        if value not in bucket:
            bucket.append(value)
            params[key] = sorted(bucket, key=lambda x: (str(type(x)), x))[:8]
    if cont.get("contno"):
        _add_unique(slot.setdefault("evidence", []), cont["contno"])
        _add_unique(prof.setdefault("evidence", []), cont["contno"])
    prof["successCount"] = int(prof.get("successCount") or 0) + 1
    prof["status"] = "usable"
    put(product, prof)


def observe_failure(product: str, plan: str | None, error: str, note: str = "",
                    lever: str | None = None, attempts: int | None = None,
                    evidence: str | None = None) -> None:
    prof = get(product) or _blank(product)
    slot_key = plan or "-"
    slot = prof.setdefault("plans", {}).setdefault(slot_key, _blank_plan())
    slot["failureCount"] = int(slot.get("failureCount") or 0) + 1
    prof["failureCount"] = int(prof.get("failureCount") or 0) + 1
    pitfall = {"plan": slot_key, "error": (error or "").strip()[:120], "lever": lever,
               "attempts": attempts, "note": (note or "").strip()[:200],
               "seenAt": _now(), "evidence": evidence}
    _add_unique(slot.setdefault("pitfalls", []), pitfall, key="error")
    _add_unique(prof.setdefault("pitfalls", []), pitfall, key="error")
    if int(slot.get("successCount") or 0) == 0:
        strong = int(slot.get("failureCount") or 0) >= 2 or (attempts or 0) >= 3
        if strong:
            slot["status"] = "blocked"
            slot["blockedBy"] = pitfall["error"] or "多次同因失败"
            if int(prof.get("successCount") or 0) == 0:
                prof["status"] = "blocked"
                prof["blockedBy"] = slot["blockedBy"]
    put(product, prof)


def note(product: str, text: str) -> None:
    prof = get(product) or _blank(product)
    _add_unique(prof.setdefault("notes", []), text, limit=20)
    put(product, prof)


def mark(product: str, plan: str | None, status: str, reason: str = "") -> dict:
    prof = get(product) or _blank(product)
    slot = prof.setdefault("plans", {}).setdefault(plan or "-", _blank_plan())
    slot["status"] = status
    if reason:
        slot["blockedBy"] = reason
    prof["status"] = status
    if reason:
        prof["blockedBy"] = reason
    put(product, prof)
    return prof


# ---------------------------------------------------------------- 全量扫描导入

SWEEP_CATEGORY = [
    ("必须录起领时间", "blocked", "报文字段缺失：年金领取类必录起领时间，当前模板无该节点"),
    ("给付金额计算失败", "blocked", "报文字段缺失：给付要素（GetPeriod/GetRate/ReturnPremRatio）未送全"),
    ("必须传入账户信息", "blocked", "报文字段缺失：投连险需账户节点，模板无"),
    ("总保费", "blocked", "投连险账户金额校验依赖 LCPrem（承保落库后才生成）"),
    ("此产品不可按计划方式投保", "risky", "投保方式错：该产品须按险种（InputMode=1）投保"),
    ("产品须以计划投保", "risky", "投保方式错：该产品须按计划（InputMode=0）投保"),
    ("保费计算失败", "risky", "费率组合无行：需换年龄/期限/缴费方式组合"),
    ("销售日期区间", "blocked", "产品已停售：销售区间不含当前申请日期"),
    ("spec失败", "risky", "计划在售性判断偏差：需人工指定可用计划"),
]


def import_sweep(path: Path | None = None, verbose: bool = False) -> dict:
    path = path or (RUNS / "sweep" / "full.json")
    if not path.is_file():
        return {}
    try:
        records = json.loads(path.read_text(encoding="utf-8"))
    except Exception:
        return {}
    summary: dict[str, list] = {}
    for rec in records:
        code = rec.get("product")
        if not code:
            continue
        prof = get(code) or _blank(code)
        if rec.get("name"):
            prof["name"] = rec["name"]
        if rec.get("riskType"):
            prof["riskType"] = rec["riskType"]
        plan = rec.get("plan") or "-"
        slot = prof.setdefault("plans", {}).setdefault(plan, _blank_plan())
        params = slot.setdefault("params", {})
        if rec.get("driver"):
            params["driver"] = rec["driver"]
        if rec.get("age") is not None:
            ages = set(params.get("age") or [])
            ages.add(rec["age"])
            params["age"] = sorted(ages)
        if rec.get("ok"):
            prof["status"] = slot["status"] = "usable"
            prof["successCount"] = int(prof.get("successCount") or 0) + 1
            slot["successCount"] = int(slot.get("successCount") or 0) + 1
            slot["lastSuccessAt"] = "2026-11-16（试算）"
            summary.setdefault("可用", []).append(code)
            put(code, prof)
            continue
        msg = rec.get("result_msg") or ""
        status, why = "unknown", "未归类失败：%s" % msg[:60]
        for key, st, desc in SWEEP_CATEGORY:
            if key in msg:
                status, why = st, desc
                break
        slot["failureCount"] = int(slot.get("failureCount") or 0) + 1
        prof["failureCount"] = int(prof.get("failureCount") or 0) + 1
        slot["status"] = status
        if status == "blocked" and not prof.get("successCount"):
            prof["status"] = "blocked"
            prof["blockedBy"] = why
        elif status == "risky":
            slot["blockedBy"] = why
        pitfall = {"plan": plan, "error": msg[:120], "lever": None, "attempts": 1,
                   "note": why, "seenAt": "2026-11-16", "evidence": None}
        _add_unique(slot.setdefault("pitfalls", []), pitfall, key="error")
        _add_unique(prof.setdefault("pitfalls", []), pitfall, key="error")
        summary.setdefault(why, []).append("%s/%s" % (code, plan))
        put(code, prof)
    if verbose:
        for cat, items in sorted(summary.items(), key=lambda kv: -len(kv[1])):
            print("  %-2d %s" % (len(items), cat))
    return summary


# ---------------------------------------------------------------- 回填

def rebuild(verbose: bool = True) -> dict:
    """从 successes/ + runs/ + sweep 重建单产品文件（保留人工 notes 与人工标记）。"""
    keep = {}
    for prof in iter_products():
        code = prof.get("product")
        if not code:
            continue
        keep[code] = {
            "notes": [n for n in (prof.get("notes") or [])
                      if not str(n).startswith("2026-11-16 全量扫描")],
            # 要素配方来自 LCPOL 学习（product_recipes.learn），rebuild 不重学，必须保留
            "recipe": prof.get("recipe"),
            "needDuty": prof.get("needDuty"),
            "needDutyReason": prof.get("needDutyReason"),
            "forceRisk": prof.get("forceRisk"),
            "forceRiskReason": prof.get("forceRiskReason"),
            "insuAccounts": prof.get("insuAccounts"),
            "dutyRules": prof.get("dutyRules"),
            "blockedReason": prof.get("blockedReason"),
        }
    for path in DIR.glob("*.json"):
        if path.name != "index.json":
            path.unlink()
    invalidate()
    _save_index({"version": 2, "updatedAt": _now(), "count": 0, "products": {}})

    n_ok = n_fail = 0
    for path in sorted(SUCCESS.glob("*.json")):
        try:
            case = json.loads(path.read_text(encoding="utf-8"))
        except Exception:
            continue
        case_env = case.get("env") or "UAT"
        if case_env != ENV:
            continue
        observe_success(case.get("product"), case.get("plan"), case.get("intent") or {},
                        case.get("spec_summary") or {}, (case.get("result") or {}).get("cont") or {})
        n_ok += 1

    for state_path in sorted(RUNS.glob("*/state.json")):
        try:
            state = json.loads(state_path.read_text(encoding="utf-8"))
        except Exception:
            continue
        if (state.get("env") or "UAT") != ENV:
            continue
        for task in state.get("tasks") or []:
            status = task.get("status")
            if status == "ok":
                spec = ((task.get("precheck") or {}).get("spec") or {})
                observe_success(task.get("product"), task.get("plan"), task.get("intent") or {},
                                spec, {"contno": task.get("contNo")})
                n_ok += 1
            elif status in ("fail_fixable", "fail_document", "need_confirm"):
                if _is_system_fault(task.get("message") or "", task.get("errorCode") or ""):
                    continue
                observe_failure(task.get("product"), task.get("plan"),
                                task.get("errorCode") or task.get("message") or status,
                                note=task.get("message") or "", lever=task.get("lever"),
                                attempts=task.get("attempts"), evidence=task.get("contNo"))
                n_fail += 1

    if ENV == "UAT":
        import_sweep()

    for code, extra in keep.items():
        prof = get(code)
        if not prof:
            continue
        prof["notes"] = list(dict.fromkeys((prof.get("notes") or []) + (extra.get("notes") or [])))
        if extra.get("recipe"):
            prof["recipe"] = extra["recipe"]
        for key in ("needDuty", "needDutyReason", "forceRisk", "forceRiskReason",
                    "insuAccounts", "dutyRules", "blockedReason"):
            if extra.get(key) is not None:
                prof[key] = extra[key]
        put(code, prof)

    _enrich_from_catalog()
    if verbose:
        print("rebuild 完成：成功样本 %d，失败样本 %d，产品 %d 个"
              % (n_ok, n_fail, load_index().get("count", 0)))
        # 索引一致性自检：rebuild 是全量重写，这里必须干净
        problems = verify(verbose=False)
        dirty = sum(len(v) for v in problems.values())
        print("  索引一致性：" + ("✅ 一致" if dirty == 0 else "❌ %d 处不一致（跑 verify --fix）" % dirty))
    return load()


def _enrich_from_catalog() -> None:
    try:
            conn = catalog.connect()
    except Exception:
        return
    try:
        for code in codes():
            product = catalog.get_product(conn, code)
            if not product:
                continue
            prof = get(code)
            if not prof:
                continue
            changed = False
            name = (product.get("risk_name") or "").strip()
            if name and prof.get("name") != name:
                prof["name"] = name
                changed = True
            rtype = (product.get("risk_type") or "").strip()
            if rtype and prof.get("riskType") != rtype:
                prof["riskType"] = rtype
                changed = True
            if changed:
                put(code, prof)
    except Exception:
        pass
    finally:
        conn.close()


# ---------------------------------------------------------------- 索引一致性

def verify(fix: bool = False, verbose: bool = True) -> dict:
    """校验 data/products/<env>/ 目录与 index.json 是否一致。

    检查四类问题：
      1. 索引里有、文件不存在
      2. 文件存在、索引里没有
      3. 文件的 product 字段与文件名不符
      4. 文件里的 status / name / successCount 与索引记录不一致
    fix=True 时从文件重建索引（等效 reindex），不做反向删除。
    """
    index = load_index()
    listed = dict(index.get("products") or {})
    on_disk = {p.stem: p for p in DIR.glob("*.json") if p.name != "index.json"}

    problems = {"missing_file": [], "unlisted_file": [], "code_mismatch": [], "stale_entry": []}
    for code in sorted(listed):
        if code not in on_disk:
            problems["missing_file"].append(code)

    for code, path in sorted(on_disk.items()):
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError) as exc:
            problems.setdefault("invalid_json", []).append("%s(%s)" % (code, exc))
            continue
        if (data.get("product") or "") != code:
            problems["code_mismatch"].append("%s -> product=%s" % (code, data.get("product")))
        entry = listed.get(code)
        if entry is None:
            problems["unlisted_file"].append(code)
            continue
        for key in ("status", "name"):
            if (data.get(key) or "") != (entry.get(key) or ""):
                problems["stale_entry"].append("%s.%s: 索引=%r 文件=%r"
                                               % (code, key, entry.get(key), data.get(key)))
        if int(data.get("successCount") or 0) != int(entry.get("successCount") or 0):
            problems["stale_entry"].append("%s.successCount: 索引=%s 文件=%s"
                                           % (code, entry.get("successCount"), data.get("successCount")))

    total = sum(len(v) for v in problems.values())
    if verbose:
        print("索引一致性：文件 %d 个 / 索引 %d 条" % (len(on_disk), len(listed)))
        if total == 0:
            print("  [OK] 一致")
        else:
            labels = {"missing_file": "索引有记录但文件不存在",
                      "unlisted_file": "文件存在但索引未登记",
                      "code_mismatch": "文件内 product 与文件名不符",
                      "stale_entry": "索引条目与文件内容不一致",
                      "invalid_json": "文件不是合法 JSON"}
            for key, items in problems.items():
                if items:
                    print("  [FAIL] %s（%d）：%s" % (labels.get(key, key), len(items), "；".join(items[:6])))
        if fix and total:
            reindex(verbose=False)
            print("  已从文件重建索引（reindex），问题应已消除")
    return problems


def reindex(verbose: bool = True) -> dict:
    """以磁盘上的单产品文件为准，重建 index.json。"""
    index = {"version": 2, "updatedAt": _now(), "count": 0, "products": {}}
    count = 0
    for path in sorted(DIR.glob("*.json")):
        if path.name == "index.json":
            continue
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            continue
        code = data.get("product") or path.stem
        index["products"][code] = {
            "name": data.get("name") or "",
            "riskType": data.get("riskType") or "",
            "status": data.get("status") or "unknown",
            "successCount": data.get("successCount", 0),
            "failureCount": data.get("failureCount", 0),
            "file": path.name,
        }
        count += 1
    _save_index(index)
    invalidate()
    if verbose:
        print("reindex 完成：%d 个产品" % count)
    return index


# ---------------------------------------------------------------- 渲染

def brief(products: list[str]) -> list[str]:
    rows = ["| 产品 | 状态 | 成功 | 失败 | 已知坑 |", "|---|---|---|---|---|"]
    for code in products:
        prof = get(code)
        if not prof:
            continue
        pit = "; ".join((p.get("error") or "") for p in (prof.get("pitfalls") or [])[:1]) or "-"
        rows.append("| %s %s | %s | %d | %d | %s |" % (
            code, prof.get("name") or "", STATUS_CN.get(prof.get("status"), "?"),
            int(prof.get("successCount") or 0), int(prof.get("failureCount") or 0), pit[:60]))
    return rows if len(rows) > 2 else []


def render_markdown(notes: dict | None = None) -> str:
    products = (notes or {}).get("products") if notes else None
    if not products:
        products = {d["product"]: d for d in iter_products() if d.get("product")}
    lines = ["# 产品经验库", "",
             "> 每产品一个文件：`data/products/<产品代码>.json`；索引 `data/products/<env>/index.json`。",
             "> 由 `scripts/product_notes.py rebuild` 自动汇总；人工 `notes` 不会被覆盖。", "",
             "更新时间：%s　产品数：%d" % (_now(), len(products)), ""]

    gaps, risky, stat = {}, {}, {}
    for code, prof in products.items():
        stat[prof.get("status")] = stat.get(prof.get("status"), 0) + 1
        if prof.get("status") == "blocked" and prof.get("blockedBy"):
            gaps.setdefault(str(prof["blockedBy"]), []).append(code)
        for plan, slot in (prof.get("plans") or {}).items():
            if (slot.get("status") or "") == "risky" and slot.get("blockedBy"):
                risky.setdefault(str(slot["blockedBy"]), []).append("%s/%s" % (code, plan))

    lines += ["## 结论分布", "", "| 状态 | 数量 |", "|---|---|"]
    for key in ("usable", "blocked", "risky", "unknown"):
        if stat.get(key):
            lines.append("| %s | %d |" % (STATUS_CN.get(key, key), stat[key]))
    if gaps:
        lines += ["", "## 品类缺口（系统性）", "", "| 缺口 | 影响产品 | 数量 |", "|---|---|---|"]
        for why, cs in sorted(gaps.items(), key=lambda kv: -len(kv[1])):
            lines.append("| %s | %s | %d |" % (why, "、".join(sorted(cs)[:8]), len(cs)))
    if risky:
        lines += ["", "## 参数/方式待调", "", "| 问题 | 涉及 | 数量 |", "|---|---|---|"]
        for why, cs in sorted(risky.items(), key=lambda kv: -len(kv[1])):
            lines.append("| %s | %s | %d |" % (why, "、".join(sorted(cs)[:8]), len(cs)))
    lines += ["", "## 总览", "",
              "| 产品 | 名称 | 类型 | 状态 | 成功 | 失败 | 计划 | 关键坑 |",
              "|---|---|---|---|---|---|---|---|"]
    for code in sorted(products):
        prof = products[code]
        plans = "、".join("%s(%s)" % (k, STATUS_CN.get((v or {}).get("status"), "?"))
                         for k, v in (prof.get("plans") or {}).items()) or "-"
        pit = "; ".join(p.get("error", "") for p in (prof.get("pitfalls") or [])[:2]) or "-"
        lines.append("| %s | %s | %s | **%s** | %d | %d | %s | %s |" % (
            code, prof.get("name") or "-", prof.get("riskType") or "-",
            STATUS_CN.get(prof.get("status"), "?"),
            int(prof.get("successCount") or 0), int(prof.get("failureCount") or 0), plans, pit))

    for code in sorted(products):
        prof = products[code]
        lines += ["", "## %s %s" % (code, prof.get("name") or ""), "",
                  "状态：**%s**%s" % (STATUS_CN.get(prof.get("status"), "?"),
                                    ("　原因：" + str(prof.get("blockedBy"))) if prof.get("blockedBy") else ""),
                  "", "| 计划 | 状态 | 成功 | 失败 | 最近成功 | 参数 |", "|---|---|---|---|---|---|"]
        for plan, slot in (prof.get("plans") or {}).items():
            params = slot.get("params") or {}
            desc = ", ".join("%s=%s" % (k, v) for k, v in params.items() if k != "driver")
            lines.append("| %s | %s | %d | %d | %s | %s |" % (
                plan, STATUS_CN.get(slot.get("status"), "?"),
                int(slot.get("successCount") or 0), int(slot.get("failureCount") or 0),
                (slot.get("lastSuccessAt") or "-")[:19], desc or "-"))
        pitfalls = prof.get("pitfalls") or []
        if pitfalls:
            lines += ["", "**已知坑**："]
            for p in pitfalls:
                lines.append("- `%s`　计划 %s　杠杆 %s　尝试 %s 次　%s" % (
                    p.get("error"), p.get("plan"), p.get("lever") or "-",
                    p.get("attempts") or "-", p.get("note") or ""))
        if prof.get("notes"):
            lines += ["", "**人工备注**："]
            for n in prof["notes"]:
                lines.append("- %s" % n)
        if prof.get("evidence"):
            lines += ["", "证据保单：%s" % "、".join(prof["evidence"][-6:])]
    return "\n".join(lines) + "\n"


# ---------------------------------------------------------------- CLI

def main(argv: list[str] | None = None) -> None:
    argv = argv if argv is not None else sys.argv[1:]
    cmd = argv[0] if argv else "list"
    if cmd == "rebuild":
        rebuild()
        out = SKILL_ROOT / "references" / "product-profiles.md"
        out.write_text(render_markdown(), encoding="utf-8")
        print("已写入", out)
        return
    if cmd == "list":
        index = load_index()
        print("| 产品 | 名称 | 状态 | 成功 | 失败 |")
        print("|---|---|---|---|---|")
        for code in sorted(index.get("products") or {}):
            p = index["products"][code]
            print("| %s | %s | %s | %s | %s |" % (
                code, p.get("name") or "-", STATUS_CN.get(p.get("status"), "?"),
                p.get("successCount", 0), p.get("failureCount", 0)))
        return
    if cmd == "show" and len(argv) > 1:
        prof = get(argv[1], argv[2] if len(argv) > 2 else None)
        print(json.dumps(prof, ensure_ascii=False, indent=2, default=str) if prof else "无记录")
        return
    if cmd == "note" and len(argv) > 2:
        product, text = argv[1], " ".join(argv[2:])
        note(product, text)
        print("已追加经验到", product, "：", text[:60])
        return
    if cmd == "verify":
        problems = verify(fix="--fix" in argv)
        raise SystemExit(0 if not sum(len(v) for v in problems.values()) else 1)
    if cmd == "reindex":
        reindex()
        return
    if cmd == "mark" and len(argv) > 3:
        product, plan, status = argv[1], argv[2], argv[3]
        reason = argv[argv.index("--reason") + 1] if "--reason" in argv else ""
        mark(product, plan, status, reason)
        print("已更新", product, plan, "->", status, reason)
        return
    print(__doc__)


if __name__ == "__main__":
    main()
