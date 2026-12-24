#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把当前环境（UAT/SIT）在售主险 + 计划 + 限额导出成前端可直接 <script> 引用的 catalog.js。

为什么导出：studio/index.html 是纯静态单页（双击即用、无服务器、无依赖），
而 file:// 下 fetch 本地 JSON 会被浏览器拦，所以数据以 `window.CATALOG = {...}`
的 JS 形式注入。产品数据仍然实时来自当前环境，只是"取数"挪到了这个构建脚本里。

用法（在技能根目录执行）：

    python prompt-studio/tools/export_catalog.py                 # 全部在售主险
    python prompt-studio/tools/export_catalog.py --limit 20      # 先导 20 个试试
    python prompt-studio/tools/export_catalog.py --category 医疗  # 只导医疗
    python prompt-studio/tools/export_catalog.py --all           # 含已停售（排查用）

导出失败的产品不会被静默丢掉：写进 `failed`，界面会显示“N 个产品配置编译失败”。
"""
from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

STUDIO_ROOT = Path(__file__).resolve().parent.parent
SKILL_ROOT = STUDIO_ROOT.parent
sys.path.insert(0, str(SKILL_ROOT / "scripts"))

import db  # noqa: E402
import diag  # noqa: E402
import domains  # noqa: E402
import live_catalog  # noqa: E402

VERSION_PATH = SKILL_ROOT / "VERSION"


def _d(value):
    """日期 → 'YYYY-MM-DD'；空值 → None。"""
    if value in (None, ""):
        return None
    text = str(value)
    return text[:10] if len(text) >= 10 else text


def _n(value):
    """Decimal/字符串 → int/float；空值 → None。"""
    if value in (None, ""):
        return None
    if isinstance(value, Decimal):
        value = float(value)
    try:
        number = float(value)
    except (TypeError, ValueError):
        return value if isinstance(value, str) else None
    return int(number) if number.is_integer() else number


def _limit(value):
    """限额：0/空/负数/哨兵值（>=1e8，核心用 99999999999 表示不设限）都算“不设限”。"""
    number = _n(value)
    if not isinstance(number, (int, float)):
        return None
    return number if 0 < number < 100_000_000 else None


def _int(value):
    number = _n(value)
    return int(number) if isinstance(number, (int, float)) else None


def _allowed(values) -> list[str]:
    """参数白名单去重 + 数字优先排序（LMRiskParamsDef 同一值会按责任重复多行）。"""
    seen, out = set(), []
    for v in values or []:
        text = str(v).strip()
        if text == "" or text in seen:
            continue
        seen.add(text)
        out.append(text)
    return sorted(out, key=lambda x: (0, float(x)) if x.lstrip("-").isdigit() else (1, x))


def match_domains(risk_type: str, risk_type1: str) -> list[str]:
    """一个产品可能同时属于「寿险」和「定期寿险」：把命中的口径全列出来，前端好筛选。"""
    rt, rt1 = (risk_type or "").strip(), (risk_type1 or "").strip()
    hit: list[str] = []
    for domain in domains.load().get("domains") or []:
        ok = True
        for cond in domain.get("where") or []:
            column = cond["column"]
            actual = rt if column == "RiskType" else rt1 if column == "RiskType1" else None
            allowed = [str(v).strip() for v in (cond.get("values") or [cond.get("value")])]
            if actual is None or actual not in allowed:
                ok = False
                break
        if ok:
            hit.append(domain["name"])
    return hit


def _terms_of(spec: dict) -> dict:
    defaults = spec.get("defaults") or {}
    allowed = spec.get("allowed") or {}
    return {
        "terms": {
            "pay_intv": _int(defaults.get("pay_intv")),
            "insu_year": _int(defaults.get("insu_year")),
            "pay_end_year": _int(defaults.get("pay_end_year")),
        },
        "allowed": {key: _allowed(allowed.get(key)) for key in ("pay_intv", "insu_year", "pay_end_year")},
    }



WHITELIST_TYPES = ("PayIntv", "InsuYear", "PayEndYear", "GetYear", "GetPeriod", "GetIntv",
                   "InsuYearFlag", "PayEndYearFlag", "GetYearFlag", "GetPeriodFlag")


def _sort_codes(values) -> list[str]:
    return sorted(set(values), key=lambda x: (0, float(x)) if x.lstrip("-").isdigit() else (1, x))


def _whitelist(spec: dict) -> dict:
    """参数白名单（含单位 flag）：界面上的每个下拉只给这些值，别的值核心会拒。"""
    out: dict[str, set] = {}
    for row in spec.get("params") or []:
        ptype = str(row.get("params_type") or "").strip()
        code = str(row.get("params_code") or "").strip()
        if ptype in WHITELIST_TYPES and code:
            out.setdefault(ptype, set()).add(code)
    return {k: _sort_codes(v) for k, v in out.items()}


def _experience(code: str) -> dict:
    """产品经验库：这个产品历史上成功过几次、失败过几次、要素配方是什么。"""
    try:
        import product_recipes
        d = product_recipes.get(code) or {}
        return {
            "status": d.get("status"),
            "successCount": d.get("successCount"),
            "failureCount": d.get("failureCount"),
            "elements": (d.get("recipe") or {}).get("elements") or {},
        }
    except Exception as e:  # 经验库坏了不该拖垮导出
        diag.warn("export_catalog.experience", e, f"{code} 读经验库失败，按无经验处理")
        return {}


def product_item(spec: dict) -> dict:
    product = spec.get("product") or {}
    plan = spec.get("plan") or None
    limits = spec.get("limits") or {}
    defaults = spec.get("defaults") or {}
    allowed = spec.get("allowed") or {}
    risk_type = (product.get("risk_type") or "").strip()
    risk_type1 = (product.get("risk_type1") or "").strip()

    plans = [{
        "code": p.get("plan_code"),
        "name": p.get("plan_name"),
        "state": str(p.get("state") or "").strip(),
        "start": _d(p.get("start_date")),
        "end": _d(p.get("end_date")),
    } for p in (spec.get("plans") or [])]

    warnings = []
    if not limits:
        warnings.append("no_limits")
    if not (spec.get("pay") or {}):
        warnings.append("no_pay_plan")
    if plan is not None and str(plan.get("state") or "").strip() != "9":
        warnings.append("plan_not_approved")

    return {
        "code": product.get("risk_code"),
        "name": product.get("risk_name"),
        "category": domains.classify(risk_type, risk_type1),
        "groups": match_domains(risk_type, risk_type1),
        "risk_type": risk_type,
        "risk_type1": risk_type1,
        "risk_period": (product.get("risk_period") or "").strip(),
        "start": _d(product.get("start_date")),
        "end": _d(product.get("end_date")),
        "min_age": _int(product.get("min_insured_age")),
        "max_age": _int(product.get("max_insured_age")),
        "min_appnt_age": _int(product.get("min_appnt_age")),
        "max_appnt_age": _int(product.get("max_appnt_age")),
        "plan_count": len(plans),
        "default_plan": (plan or {}).get("plan_code"),
        "plans": plans,
        "mode": spec.get("mode"),
        "cal_mode": spec.get("cal_mode"),
        "driver": spec.get("driver"),
        "driver_label": spec.get("driver_label"),
        "limits": {
            "min_amnt": _limit(limits.get("min_amnt")),
            "max_amnt": _limit(limits.get("max_amnt")),
            "min_prem": _limit(limits.get("min_prem")),
            "max_prem": _limit(limits.get("max_prem")),
            "min_mult": _limit(limits.get("min_mult")),
            "max_mult": _limit(limits.get("max_mult")),
        },
        "whitelist": _whitelist(spec),
        "experience": _experience(product.get("risk_code")),
        "defaults": {
            "pay_intv": _int(defaults.get("pay_intv")),
            "insu_year": _int(defaults.get("insu_year")),
            "insu_year_flag": defaults.get("insu_year_flag"),
            "pay_end_year": _int(defaults.get("pay_end_year")),
            "pay_end_year_flag": defaults.get("pay_end_year_flag"),
            "get_year": _int(defaults.get("get_year")),
            "get_intv": _int(defaults.get("get_intv")),
        },
        "allowed": {
            key: _allowed(allowed.get(key))
            for key in ("pay_intv", "insu_year", "pay_end_year", "get_year", "get_period", "get_intv")
        },
        "riders": [{"code": r.get("rela_risk_code"), "name": r.get("rela_risk_name")}
                   for r in (spec.get("riders") or [])],
        "duties": len(spec.get("duties") or []),
        "warnings": warnings,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="导出当前环境产品快照给 prompt-studio")
    ap.add_argument("--out", default=str(STUDIO_ROOT / "data" / "catalog.js"))
    ap.add_argument("--limit", type=int, default=1000)
    ap.add_argument("--category")
    ap.add_argument("--all", action="store_true", help="含已停售产品")
    ap.add_argument("--today", default=None, help="基准日，默认今天")
    args = ap.parse_args()

    today = args.today or date.today().isoformat()
    active_on = None if args.all else today
    rows = live_catalog.search_products(args.category, None, active_on, args.limit)
    print(f"[1/3] 在售主险 {len(rows)} 个（基准日 {today}）")

    env = db.load_env()
    # VERSION 历史上存过 UTF-8 BOM，utf-8-sig 能把 BOM 吃掉，避免版本号带 \ufeff
    version = VERSION_PATH.read_text(encoding="utf-8-sig").strip() if VERSION_PATH.exists() else ""

    products: list[dict] = []
    failed: list[dict] = []
    conn = db.connect(60)
    try:
        for i, row in enumerate(rows, 1):
            code = row["risk_code"]
            try:
                spec = live_catalog.build_spec(code, None, today, conn=conn)
                item = product_item(spec)
                # 计划不同，计划要素不同：把每个计划真实的期限一起导出来，界面才不会张冠李戴
                for plan in item["plans"][:8]:
                    if plan["code"] == item["default_plan"]:
                        plan.update(_terms_of(spec))
                        continue
                    try:
                        plan.update(_terms_of(live_catalog.build_spec(code, plan["code"], today, conn=conn)))
                    except Exception as e:
                        plan["terms"] = {}
                        plan["allowed"] = {}
                        plan["warning"] = str(e)[:120]
                products.append(item)
            except Exception as e:  # 单个产品配置坏了不能拖垮整批，但要留痕
                failed.append({"code": code, "reason": str(e)[:200]})
                diag.warn("export_catalog", e, f"{code} 编译失败，已记入 failed")
            if i % 10 == 0 or i == len(rows):
                print(f"      {i}/{len(rows)}  ok={len(products)} failed={len(failed)}")
    finally:
        conn.close()

    payload = {
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "env": env.get("env"),
        "soap_url": env.get("soap_url"),
        "skill_version": version,
        "today": today,
        "categories": [{"name": d["name"], "code_name": d.get("code_name")}
                       for d in (domains.load().get("domains") or [])],
        "counts": {"products": len(products), "failed": len(failed)},
        "products": products,
        "failed": failed,
    }

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    body = json.dumps(payload, ensure_ascii=False, indent=1)
    out.write_text(
        "// 由 prompt-studio/tools/export_catalog.py 生成，不要手改。\n"
        f"// 生成时间：{payload['generated_at']}  环境：{payload['env']}  产品数：{len(products)}\n"
        f"window.CATALOG = {body};\n",
        encoding="utf-8",
    )
    size_kb = out.stat().st_size / 1024
    print(f"[2/3] 写出 {out}（{size_kb:.0f} KB）")
    print(f"[3/3] 产品 {len(products)} 个，失败 {len(failed)} 个"
          + (f"：{', '.join(f['code'] for f in failed[:10])}" if failed else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
