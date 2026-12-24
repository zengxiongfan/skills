#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""产品要素配方：从核心库的历史成功单学习「这个产品该填什么要素」。

背景：catalog 推导的 defaults 对年金/领取类产品经常是错的
（PPLQ025 推导 InsuYear=150/A，历史成功单是 10/Y），导致算费失败。
历史上造成功过的保单就是最权威的配方。

产物：data/product_recipes.json
  {
    "PPLQ025": {
      "samples": 20,
      "updatedAt": "...",
      "elements": {"InsuYear": "10", "InsuYearFlag": "Y", ...},
      "observed": {"prem": 10000, "age": 40}
    }
  }

用法：
  python scripts/product_recipes.py learn              # 学全部在售产品
  python scripts/product_recipes.py show PPLQ025
"""
from __future__ import annotations

import argparse
import json
import os
import statistics
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

import db

SKILL_ROOT = Path(__file__).resolve().parent.parent
OUT = SKILL_ROOT / "data" / "product_recipes.json"

# 报文字段 ← LCPOL 列
COLUMN_MAP = {
    "PayIntv": "payintv",
    "InsuYear": "insuyear",
    "InsuYearFlag": "insuyearflag",
    "PayEndYear": "payendyear",
    "PayEndYearFlag": "payendyearflag",
    "GetYear": "getyear",
    "GetYearFlag": "getyearflag",
    "GetPeriod": "getperiod",
    "GetPeriodFlag": "getperiodflag",
    "GetStartType": "getstarttype",
}
NUMERIC = ("PayIntv", "InsuYear", "PayEndYear", "GetYear", "GetPeriod")


def _now() -> str:
    return datetime.now().isoformat(timespec="seconds")


def load() -> dict:
    """兼容旧接口：整库配方视图（{products: {code: recipe}}）。仅全量场景用。"""
    import product_notes
    products = {}
    for prof in product_notes.iter_products():
        code = prof.get("product")
        if not code:
            continue
        recipe = dict(prof.get("recipe") or {})
        for key in ("needDuty", "needDutyReason", "forceRisk", "forceRiskReason",
                    "insuAccounts", "dutyRules", "blockedReason"):
            if prof.get(key) is not None:
                recipe[key] = prof[key]
        products[code] = recipe
    return {"version": 2, "updatedAt": _now(), "products": products}


def save(data: dict) -> None:
    """写回各产品的 recipe 部分（保持单文件结构）。"""
    import product_notes
    for code, recipe in (data.get("products") or {}).items():
        prof = product_notes.get(code)
        if prof is None:
            continue
        prof["recipe"] = {k: v for k, v in recipe.items()
                          if k in ("samples", "elements", "modeElements",
                                   "observed", "observedMedian", "sourceContno")}
        for key in ("needDuty", "needDutyReason", "forceRisk", "forceRiskReason",
                    "insuAccounts", "dutyRules", "blockedReason"):
            if key in recipe:
                prof[key] = recipe[key]
        product_notes.put(code, prof)


def get(product: str) -> dict:
    """取单产品的完整档案（含 recipe 与人工标记），只读它自己那个小文件。"""
    import product_notes
    return product_notes.get(product) or {}


def elements(product: str) -> dict:
    """取某产品的要素配方（空字典表示没有配方）。"""
    return ((get(product).get("recipe") or {}).get("elements")) or {}


def _mode(values):
    vals = [v for v in values if v not in (None, "")]
    if not vals:
        return None
    return Counter(vals).most_common(1)[0][0]


def _num(value):
    try:
        f = float(value)
    except (TypeError, ValueError):
        return None
    return str(int(f)) if f == int(f) else str(f)


def learn_one(conn, risk_code: str, limit: int = 20) -> dict | None:
    rows = db.query(conn, f"""
        SELECT PAYINTV, INSUYEAR, INSUYEARFLAG, PAYENDYEAR, PAYENDYEARFLAG,
               GETYEAR, GETYEARFLAG, GETPERIOD, GETPERIODFLAG, GETSTARTTYPE,
               PREM, AMNT, INSUREDAPPAGE, INSUREDSEX, CONTNO, MAKEDATE
        FROM ICIS_PRD.LCPOL
        WHERE RISKCODE = :risk_code AND APPFLAG = '1'
        ORDER BY MAKEDATE DESC, MAKETIME DESC
        FETCH FIRST {int(limit)} ROWS ONLY
    """, {"risk_code": risk_code})
    if not rows:
        return None

    def row_elements(row) -> dict:
        out = {}
        for tag, col in COLUMN_MAP.items():
            value = row.get(col)
            if value in (None, ""):
                continue
            out[tag] = _num(value) if tag in NUMERIC else str(value).strip()
        return out

    # 每列独立取众数会拼出不存在的组合（如 趸交+3年交），因此主配方用最近成功单
    latest = row_elements(rows[0])
    # 另存各列众数作为备选（老配置更常见时有用）
    mode_elements = {}
    for tag, col in COLUMN_MAP.items():
        value = _mode([r.get(col) for r in rows])
        if value is None:
            continue
        mode_elements[tag] = _num(value) if tag in NUMERIC else str(value).strip()

    # 金额/年龄取「最近一张成功单」——中位数会落在不可用的组合上
    # （PPLP011 中位 prem=50000/age=27.5 算不出，最近单 prem=10000/age=40 可以）
    observed = {}
    observed_median = {}
    for tag, col in (("prem", "prem"), ("amnt", "amnt"), ("age", "insuredappage"),
                     ("sex", "insuredsex")):
        first = rows[0].get(col)
        try:
            if first is not None:
                observed[tag] = round(float(first), 2)
        except (TypeError, ValueError):
            pass
        vals = []
        for r in rows:
            v = r.get(col)
            try:
                vals.append(float(v))
            except (TypeError, ValueError):
                continue
        if vals:
            observed_median[tag] = round(statistics.median(vals), 2)
    return {"samples": len(rows), "updatedAt": _now(), "elements": latest,
            "modeElements": mode_elements, "observed": observed,
            "observedMedian": observed_median,
            "sourceContno": rows[0].get("contno")}


def learn_all(verbose: bool = True) -> dict:
    import catalog

    data = load()
    products = data.setdefault("products", {})
    conn = db.connect(180)
    catalog_conn = catalog.connect()
    try:
        rows = catalog.search_products(catalog_conn, None, None, "2026-11-13", 2000)
        codes = [r["risk_code"] for r in rows]
    finally:
        catalog_conn.close()
    learned = 0
    try:
        for code in codes:
            try:
                rec = learn_one(conn, code)
            except Exception as exc:
                if verbose:
                    print("  %-10s 学习失败: %s" % (code, str(exc)[:60]))
                continue
            if rec:
                old = products.get(code) or {}
                # 人工/实测标记不能丢
                for key in ("needDuty", "needDutyReason", "forceRisk", "forceRiskReason", "notes"):
                    if key in old:
                        rec[key] = old[key]
                products[code] = rec
                learned += 1
                if verbose and rec["elements"].get("GetPeriod"):
                    print("  %-10s samples=%-3d %s" % (
                        code, rec["samples"],
                        {k: rec["elements"][k] for k in ("InsuYear", "PayEndYear", "GetYear", "GetPeriod")
                         if k in rec["elements"]}))
    finally:
        conn.close()
    save(data)
    if verbose:
        print("配方学习完成：%d / %d 个产品有历史成功单" % (learned, len(codes)))
    return data


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", nargs="?", default="learn", choices=["learn", "show", "list"])
    ap.add_argument("product", nargs="?")
    args = ap.parse_args()
    if args.cmd == "show" and args.product:
        print(json.dumps((load().get("products") or {}).get(args.product), ensure_ascii=False,
                         indent=2, default=str))
    elif args.cmd == "list":
        p = load().get("products") or {}
        print("| 产品 | 样本 | 要素 |")
        print("|---|---|---|")
        for code in sorted(p):
            print("| %s | %d | %s |" % (code, p[code]["samples"], p[code]["elements"]))
    else:
        learn_all()


if __name__ == "__main__":
    main()
