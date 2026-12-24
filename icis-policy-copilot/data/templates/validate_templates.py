# -*- coding: utf-8 -*-
"""模板一致性检查：每个 verified 模板的 计划/年龄/金额/期限 是否都能在页面（catalog.js）里复现。

用法：python data/templates/validate_templates.py
输出：逐条问题；无问题输出 OK
"""
from __future__ import annotations

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
TPL = os.path.join(ROOT, "data", "templates")
CATALOG = os.path.join(ROOT, "prompt-studio", "data", "catalog.js")


def load_catalog() -> dict:
    text = open(CATALOG, encoding="utf-8").read()
    return json.loads(text.split("=", 1)[1].strip().rstrip(";"))


def main() -> None:
    cat = load_catalog()
    by_code = {p["code"]: p for p in cat["products"]}
    problems = []
    warnings = []
    checked = 0
    for name in sorted(os.listdir(TPL)):
        if not name.endswith(".json") or name in ("products.json", "batches.json"):
            continue
        code = name[:-5]
        try:
            t = json.load(open(os.path.join(TPL, name), encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            problems.append(f"{code}: JSON 读取失败 {exc}")
            continue
        if t.get("status") != "verified":
            continue
        checked += 1
        p = by_code.get(code)
        if not p:
            problems.append(f"{code}: 产品不在页面快照里")
            continue

        # 计划
        plan = t.get("plan")
        if plan:
            codes = [pl.get("code") for pl in (p.get("plans") or [])]
            if plan not in codes:
                problems.append(f"{code}: 模板计划 {plan} 不在页面快照计划列表 {codes[:6]}{'…' if len(codes) > 6 else ''}")

        # 年龄
        ins = ((t.get("persons") or {}).get("insured") or {})
        age = ins.get("age")
        lo, hi = p.get("min_age"), p.get("max_age")
        if age is not None:
            if lo is not None and age < lo:
                problems.append(f"{code}: 被保人年龄 {age} < 产品下限 {lo}")
            if hi and hi < 1000 and age > hi:
                problems.append(f"{code}: 被保人年龄 {age} > 产品上限 {hi}")

        # 金额
        driver = t.get("driver")
        lim = p.get("limits") or {}
        val = t.get("prem") if driver == "premium" else t.get("amount")
        lo_m = lim.get("min_prem") if driver == "premium" else lim.get("min_amnt")
        hi_m = lim.get("max_prem") if driver == "premium" else lim.get("max_amnt")
        if val is not None:
            if lo_m and val < lo_m:
                problems.append(f"{code}: 金额 {val} < 产品下限 {lo_m}")
            if hi_m and hi_m < 99999999999 and val > hi_m:
                problems.append(f"{code}: 金额 {val} > 产品上限 {hi_m}")
        elif driver and not val:
            problems.append(f"{code}: driver={driver} 但模板没记金额/保费（页面加载后金额为空）")

        # 期限在白名单内（不在白名单但确是实发值 → 只作提示：页面已支持注入"默认模板实测值"选项）
        wl = p.get("whitelist") or {}
        terms = t.get("terms") or {}
        for key, wkey in (("pay_intv", "PayIntv"), ("insu_year", "InsuYear"), ("pay_end_year", "PayEndYear")):
            v = terms.get(key)
            allowed = [str(x) for x in (wl.get(wkey) or [])]
            if v is not None and allowed and str(v) not in allowed:
                warnings.append(f"{code}: {key}={v} 不在快照白名单 {allowed[:8]}"
                                f"{'…' if len(allowed) > 8 else ''}（以实测报文为准，页面已允许注入）")

    print(f"checked verified templates: {checked}")
    if warnings:
        print("WARNINGS:")
        for w in warnings:
            print(" ~", w)
    if problems:
        print("PROBLEMS:")
        for p in problems:
            print(" -", p)
    else:
        print("OK")


if __name__ == "__main__":
    main()
