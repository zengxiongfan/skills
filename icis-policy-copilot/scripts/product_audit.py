#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""产品静态体检：逐个产品算 spec，判断「当前报文能否造出来」。

不靠试错，靠配置推断：
  - 计划是否有效、driver、限额、年龄区间
  - plan_params 里的年金/给付类要素（GetYear/GetPeriod/GetIntv）会不会被报文带出去
  - 模板 base_shell.xml 是否含对应标签

输出：runs/product-audit.csv / product-audit.md
"""
from __future__ import annotations

import csv
import json
import re
from pathlib import Path

import catalog

SKILL_ROOT = Path(__file__).resolve().parent.parent
SHELL = SKILL_ROOT / "data" / "base_shell.xml"
OUT = SKILL_ROOT / "runs"

ANNUITY_FACTORS = ("GetYear", "GetYearFlag", "GetPeriod", "GetPeriodFlag", "GetIntv", "GetRate")
TEMPLATE_TAGS = set()


def load_template_tags() -> set:
    try:
        text = SHELL.read_text(encoding="utf-8")
        return set(re.findall(r"<([A-Za-z][A-Za-z0-9_]*)", text))
    except FileNotFoundError:
        return set()


def audit_one(conn, row: dict, today: str) -> dict:
    code = row["risk_code"]
    out = {
        "product": code,
        "name": (row.get("risk_name") or "").strip(),
        "riskType": (row.get("risk_type") or "").strip(),
        "riskType1": (row.get("risk_type1") or "").strip(),
        "planCount": row.get("plan_count"),
        "minAge": row.get("min_insured_age"),
        "maxAge": row.get("max_insured_age"),
        "startDate": (row.get("start_date") or "")[:10],
        "endDate": (row.get("end_date") or "")[:10],
        "plan": None,
        "driver": None,
        "calMode": None,
        "minAmnt": None,
        "maxAmnt": None,
        "minPrem": None,
        "maxPrem": None,
        "annuityFactors": "",
        "missingTags": "",
        "getPlans": None,
        "info": "",
        "verdict": "",
        "reason": "",
    }
    plans = catalog.get_plans(conn, code) or []
    spec = None
    chosen = None
    for p in plans:
        try:
            spec = catalog.build_spec(conn, code, p["plan_code"], today)
            chosen = p["plan_code"]
            break
        except Exception:
            continue
    if spec is None:
        try:
            spec = catalog.build_spec(conn, code, None, today)
            chosen = (spec.get("plan") or {}).get("plan_code")
        except Exception as exc:
            out["verdict"] = "blocked"
            out["reason"] = "无有效计划：%s" % str(exc)[:60]
            return out
    if not spec or not spec.get("product"):
        out["verdict"] = "blocked"
        out["reason"] = "产品配置缺失"
        return out

    limits = spec.get("limits") or {}
    out.update({
        "plan": chosen,
        "driver": spec.get("driver"),
        "calMode": spec.get("cal_mode"),
        "minAmnt": limits.get("min_amnt"),
        "maxAmnt": limits.get("max_amnt"),
        "minPrem": limits.get("min_prem"),
        "maxPrem": limits.get("max_prem"),
    })

    params = spec.get("plan_params") or {}
    defaults = spec.get("defaults") or {}
    annuity_keys = sorted({k.split("|")[-1] for k in params if k.split("|")[-1] in ANNUITY_FACTORS})
    out["annuityFactors"] = ",".join(annuity_keys)
    missing = [f for f in annuity_keys if f not in TEMPLATE_TAGS]
    out["missingTags"] = ",".join(missing)

    # 关键坑：make_risk 对 GetYear/GetIntv 取 defaults，未走 plan_params
    plan_year = params.get("PPLP011|GetYear")  # 占位，下面按真实 key 取
    year_key = next((k for k in params if k.split("|")[-1] == "GetYear"), None)
    plan_year = params.get(year_key) if year_key else None
    default_year = defaults.get("get_year")
    dropped = plan_year not in (None, "", 0) and default_year in (None, "", 0)

    get_plans = spec.get("get_plans") or []
    out["getPlans"] = len(get_plans)
    out["info"] = ""
    if spec.get("driver") == "premium" and not (limits.get("min_prem") or limits.get("max_prem")):
        out["info"] = "按保费驱动且无限额（默认保费兜底，实测可造性不因此判死）"

    # 判定：只做特征标记，不判死（静态推断会被反例推翻，例如 PPLQ023 GetYear 也被丢弃但实测可造）
    if missing:
        out["verdict"] = "tag-missing"
        out["reason"] = "模板缺标签 %s" % ",".join(missing)
    elif dropped:
        out["verdict"] = "tag-dropped"
        out["reason"] = ("plan_params 有 GetYear=%s，但报文取 defaults.get_year=%r（是否致命需实测）"
                         % (plan_year, default_year))
    elif get_plans and "GetPeriod" not in TEMPLATE_TAGS:
        out["verdict"] = "getperiod-missing"
        out["reason"] = "有领取计划(%d)但模板无 GetPeriod" % len(get_plans)
    elif not plan_risks_ok(spec):
        out["verdict"] = "no-duty"
        out["reason"] = "计划险种/责任为空"
    else:
        out["verdict"] = "plain"
        out["reason"] = ""
    return out


def plan_risks_ok(spec: dict) -> bool:
    return bool(spec.get("plan_risks")) or bool(spec.get("duties"))


def main() -> None:
    global TEMPLATE_TAGS
    TEMPLATE_TAGS = load_template_tags()
    conn = catalog.connect()
    try:
        rows = catalog.search_products(conn, None, None, "2026-11-13", 2000)
        results = [audit_one(conn, r, "2026-11-13") for r in rows]
    finally:
        conn.close()

    OUT.mkdir(parents=True, exist_ok=True)
    csv_path = OUT / "product-audit.csv"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(results[0].keys()))
        writer.writeheader()
        writer.writerows(results)

    order = {"likely": 0, "risky": 1, "blocked": 2}
    results.sort(key=lambda r: (order.get(r["verdict"], 3), r["product"]))
    counts: dict[str, int] = {}
    for r in results:
        counts[r["verdict"]] = counts.get(r["verdict"], 0) + 1

    lines = ["# 产品静态体检（%d 个在售产品）" % len(results), "",
             "模板标签数：%d" % len(TEMPLATE_TAGS), "",
             "| 结论 | 数量 |", "|---|---|"]
    for k in ("likely", "risky", "blocked"):
        lines.append("| %s | %d |" % (k, counts.get(k, 0)))
    lines += ["", "| 产品 | 名称 | 类型 | 计划 | driver | 保额区间 | 年金要素 | 模板缺标签 | 结论 | 原因 |",
              "|---|---|---|---|---|---|---|---|---|---|"]
    for r in results:
        amnt = "%s~%s" % (r["minAmnt"], r["maxAmnt"]) if r["minAmnt"] is not None else "-"
        lines.append("| %s | %s | %s | %s | %s | %s | %s | %s | **%s** | %s |" % (
            r["product"], (r["name"] or "")[:18], r["riskType1"] or r["riskType"] or "-",
            r["plan"] or "-", r["driver"] or "-", amnt,
            r["annuityFactors"] or "-", r["missingTags"] or "-", r["verdict"], r["reason"] or ""))
    (OUT / "product-audit.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    print(json.dumps({"total": len(results), "counts": counts,
                      "csv": str(csv_path)}, ensure_ascii=False, indent=2))
    for r in results:
        if r["verdict"] != "likely":
            print("%-10s %-8s %-6s %s" % (r["product"], r["verdict"], r["riskType"] or "-",
                                          (r["reason"] or "")[:70]))


if __name__ == "__main__":
    main()
