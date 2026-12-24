#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""产品造单模板：把经验库 + 要素配方 + 本地配置合成「照着就能造」的模板手册。

产物：references/product-templates.md

用法：
  python scripts/product_templates.py            # 生成全部
  python scripts/product_templates.py PPLQ025   # 只打印某个产品
"""
from __future__ import annotations

import sqlite3
import sys
from pathlib import Path

import product_notes
import product_recipes

SKILL_ROOT = Path(__file__).resolve().parent.parent
DB = SKILL_ROOT / "data" / "catalog.db"
OUT = SKILL_ROOT / "references" / "product-templates.md"

STATUS_CN = {"usable": "可造", "blocked": "不可造", "risky": "待调", "unknown": "未验证"}


def load_limits(conn) -> dict:
    out = {}
    for row in conn.execute(
            "SELECT risk_code, min_amnt, max_amnt, min_prem, max_prem FROM limits"):
        out[row[0]] = row[1:]
    return out


def load_products(conn) -> dict:
    out = {}
    for row in conn.execute("SELECT risk_code, risk_name, risk_type, risk_type1, "
                            "min_insured_age, max_insured_age FROM products"):
        out[row[0]] = row[1:]
    return out


def plan_of(conn, code: str) -> list:
    rows = list(conn.execute(
        "SELECT plan_code FROM plans WHERE risk_code=? ORDER BY plan_code", (code,)))
    return [r[0] for r in rows]


def render_one(code: str, prof: dict, rec: dict, prod: tuple | None, limits: tuple | None,
               plans: list) -> list[str]:
    name = fire = ""
    risk_type = ""
    age_range = "-"
    if prod:
        name, risk_type = prod[0] or "", (prod[1] or "") + "/" + (prod[2] or "")
        if prod[3] is not None or prod[4] is not None:
            age_range = "%s~%s" % (prod[3], prod[4])
    elements = (rec or {}).get("elements") or {}
    driver = (rec or {}).get("elements", {}).get("driver") or ""
    status = prof.get("status") or "unknown"
    slot = next(iter((prof.get("plans") or {}).values()), {}) or {}
    if not driver:
        driver = (slot.get("params") or {}).get("driver") or "-"
    plan = next(iter((prof.get("plans") or {}).keys()), "-")

    lines = ["### %s %s" % (code, name),
             "",
             "| 项 | 值 |", "|---|---|",
             "| 状态 | **%s** |" % STATUS_CN.get(status, status),
             "| 类型 | %s |" % (risk_type or "-"),
             "| 模式 | %s |" % ("计划 %s" % plan if plan not in ("-", "", None) else "险种（Risk）"),
             "| 算费方向 | %s |" % (driver or "-"),
             "| 投保年龄 | %s |" % age_range,
             "| 本地计划 | %s |" % (", ".join(plans[:6]) if plans else "无")]
    if limits:
        lines.append("| 保额区间 | %s ~ %s |" % (limits[0], limits[1]))
        if limits[2] or limits[3]:
            lines.append("| 保费区间 | %s ~ %s |" % (limits[2], limits[3]))
    if rec:
        lines.append("| 配方样本 | %s 张成功单 |" % rec.get("samples", 0))
        if rec.get("needDuty"):
            lines.append("| 责任明细 | **必须带 Duty**（否则核心返回 null） |")
        if rec.get("forceRisk"):
            lines.append("| 强制模式 | **只按险种投保** |")
        if rec.get("sourceContno"):
            lines.append("| 配方来源 | %s |" % rec["sourceContno"])
    lines += ["", "**要素配方**：", "", "```json",
              elements.__repr__().replace("'", '"'), "```"]
    notes = prof.get("notes") or []
    if notes:
        lines += ["", "**产品经验**："]
        lines += ["- %s" % n for n in notes]
    pitfalls = prof.get("pitfalls") or []
    if pitfalls:
        lines += ["", "**已知坑**："]
        for p in pitfalls[:4]:
            lines.append("- `%s`　%s" % (p.get("error"), p.get("note") or ""))
    ev = (prof.get("evidence") or [])[-3:]
    if ev:
        lines += ["", "**证据保单**：%s" % "、".join(ev)]
    lines.append("")
    return lines


def build(only: str | None = None) -> str:
    profiles = (product_notes.load().get("products") or {})
    recipes = (product_recipes.load().get("products") or {})
    conn = sqlite3.connect(DB)
    try:
        prods = load_products(conn)
        limits = load_limits(conn)
        conn.row_factory = sqlite3.Row
    finally:
        conn.close()

    codes = sorted(profiles) if not only else [only]
    lines = ["# 产品造单模板", "",
             "> 由 `scripts/product_templates.py` 从「产品经验库 + 要素配方 + 本地产品库」合成。",
             "> 要素取值顺序：intent > 配方 > plan_params > defaults；跨产品规则见 `business-rules.md`。", ""]
    grouped: dict[str, list] = {}
    for code in codes:
        prof = profiles.get(code) or {}
        status = prof.get("status") or "unknown"
        grouped.setdefault(status, []).append(code)
    for status in ("usable", "risky", "unknown", "blocked"):
        group = grouped.get(status) or []
        if not group:
            continue
        lines += ["## %s（%d）" % (STATUS_CN.get(status, status), len(group)), ""]
        for code in group:
            conn = sqlite3.connect(DB)
            try:
                conn.row_factory = None
                prods = load_products(conn)
                limits = load_limits(conn)
                plans = plan_of(conn, code)
            finally:
                conn.close()
            lines += render_one(code, profiles.get(code) or {}, recipes.get(code) or {},
                                prods.get(code), limits.get(code), plans)
    return "\n".join(lines) + "\n"


def main() -> None:
    only = sys.argv[1] if len(sys.argv) > 1 else None
    text = build(only)
    if only:
        print(text)
    else:
        OUT.write_text(text, encoding="utf-8")
        print("已写入", OUT, "（%d 字节）" % len(text.encode("utf-8")))


if __name__ == "__main__":
    main()
