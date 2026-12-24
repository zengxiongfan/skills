#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""产品实跑测绘：对每个在售产品用「最可能成功」的参数跑一次试算，记录真实结果。

这是「逐个吃透」的执行器：
  - 参数自适应：年龄取产品区间中位、保额取限额下限、保费驱动给 10000、日期取今天
  - 只跑 quote（不落库），单次尝试（max_attempts=1），失败不重试
  - 结果写 runs/sweep/*.json，供汇总进产品经验库

用法：
  python scripts/product_sweep.py --start 0 --count 25 --tag batch1
  python scripts/product_sweep.py --product PPLP011 --product PNSR049
"""
from __future__ import annotations

import argparse
import json
import time
from datetime import date
from pathlib import Path

import auto_retry
import catalog          # 纯函数：_active
import db
import live_catalog   # 实时产品加载（本体架构：不落地快照）
SKILL_ROOT = Path(__file__).resolve().parent.parent
OUT = SKILL_ROOT / "runs" / "sweep"
TODAY = "2026-11-13"


def pick_params(conn, row: dict) -> dict:
    """给产品挑一组最可能成功的参数：优先历史成功单的年龄/金额，再退到产品区间。"""
    code = row["risk_code"]
    age = prem = amnt = sex = None
    try:
        import product_recipes
        prof = product_recipes.get(code) or {}
        # 档案结构：外层是产品档案，配方在 recipe 里
        observed = ((prof.get("recipe") or {}).get("observed")) or {}
        if observed.get("age"):
            age = int(observed["age"])
        if observed.get("prem"):
            prem = float(observed["prem"])
        if observed.get("amnt"):
            amnt = float(observed["amnt"])
        if observed.get("sex") is not None:
            sex = int(observed["sex"])
    except Exception:
        pass
    if age is None:
        lo = row.get("min_insured_age")
        hi = row.get("max_insured_age")
        age = 39
        try:
            if lo is not None and hi is not None and int(hi) < 1000:
                age = int((int(lo) + int(hi)) / 2)
            elif lo is not None:
                age = max(int(lo), 39)
        except (TypeError, ValueError):
            pass
    plan = None
    try:
        plans = live_catalog.get_plans(code) or []
        # 只挑在售计划：按代码排序会选到已停售的（PNGA001 的 AT 排在 Q5 前面）
        active = []
        for p in plans:
            try:
                if catalog._active(p, TODAY):
                    active.append(p)
            except Exception:
                continue
        if active:
            plan = active[0]["plan_code"]
        elif plans:
            plan = plans[0]["plan_code"]
    except Exception:
        pass
    out = {"product": code, "plan": plan, "age": age}
    if sex is not None:
        out["sex"] = sex
    if prem:
        out["prem"] = prem
    if amnt:
        out["amount"] = amnt
    return out


def sweep_one(conn, row: dict) -> dict:
    params = pick_params(conn, row)
    code = params["product"]
    intent = {"mode": "quote", "product": code, "date": TODAY,
              "sex": params.get("sex", 0), "age": params["age"]}
    if params["plan"]:
        intent["plan"] = params["plan"]
    rec = {
        "product": code,
        "name": (row.get("risk_name") or "").strip(),
        "riskType": (row.get("risk_type") or "").strip(),
        "plan": params["plan"],
        "age": params["age"],
        "ok": False,
        "result_code": None,
        "result_msg": "",
        "attempts": 0,
        "driver": None,
        "elapsed": None,
        "at": date.today().isoformat(),
    }
    try:
        spec = live_catalog.build_spec(code, params["plan"], TODAY, conn=conn)
        rec["driver"] = spec.get("driver")
        limits = spec.get("limits") or {}
        # 金额优先取历史成功单口径，再退到限额
        if params.get("prem"):
            intent["prem"] = float(params["prem"])
        elif spec.get("driver") == "premium":
            prem = limits.get("min_prem") or limits.get("max_prem") or 10000
            intent["prem"] = float(prem) if float(prem) > 0 else 10000.0
        if params.get("amount"):
            intent["amount"] = float(params["amount"])
        elif spec.get("driver") != "premium":
            amnt = limits.get("min_amnt")
            if amnt:
                intent["amount"] = float(amnt)
        if spec.get("plan") and not intent.get("plan"):
            rec["plan"] = spec["plan"].get("plan_code")
            intent["plan"] = rec["plan"]
    except Exception as exc:
        rec["result_msg"] = "spec失败: %s" % str(exc)[:80]
        return rec

    t0 = time.time()
    try:
        res = auto_retry.run(intent, 1)
    except Exception as exc:
        rec.update({"result_msg": "%s: %s" % (type(exc).__name__, str(exc)[:100]),
                    "elapsed": round(time.time() - t0, 1)})
        return rec
    result = res.get("result") or {}
    rec.update({
        "ok": bool(res.get("ok")),
        "result_code": result.get("result_code"),
        "result_msg": (result.get("result_msg") or res.get("message") or "")[:120],
        "attempts": res.get("attempts"),
        "elapsed": round(time.time() - t0, 1),
    })
    return rec


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--start", type=int, default=0)
    ap.add_argument("--count", type=int, default=0,
                    help="扫描数量；0=全部（默认）。别写死数字——在售产品会增减，"
                         "写死会静默漏测（曾因此漏掉 PVLE013 却报出虚高的通过率）")
    ap.add_argument("--tag", default="batch")
    ap.add_argument("--product", action="append")
    args = ap.parse_args()

    OUT.mkdir(parents=True, exist_ok=True)
    conn = db.connect(180)
    try:
        rows = live_catalog.search_products(None, None, TODAY, 2000)
        if args.product:
            rows = [r for r in rows if r["risk_code"] in set(args.product)]
        else:
            rows = rows[args.start:]
            if args.count:
                rows = rows[:args.count]
        results = []
        for i, row in enumerate(rows, 1):
            rec = sweep_one(conn, row)
            results.append(rec)
            flag = "OK  " if rec["ok"] else "FAIL"
            print("[%s %d/%d] %-10s %-6s %s %s" % (
                args.tag, i, len(rows), rec["product"], rec["riskType"] or "-",
                flag, rec["result_msg"][:70]), flush=True)
    finally:
        conn.close()

    out = OUT / ("%s.json" % args.tag)
    out.write_text(json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8")
    ok = sum(1 for r in results if r["ok"])
    print(json.dumps({"tag": args.tag, "total": len(results), "ok": ok,
                      "file": str(out)}, ensure_ascii=False))


if __name__ == "__main__":
    main()
