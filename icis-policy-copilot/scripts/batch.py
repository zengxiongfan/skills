#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""批量造单：plan → tasks → 预检 → 探路 → 放量 → 判定 → 报告。

设计约束（重要）
----------------
批量层是**纯增量实现**，不改变单次造单的任何行为：

  - 不改 auto_retry / xml_builder / asset_store / catalog / core_client / data_factory；
  - 每个 task 只是对 auto_retry.run() 的一次调用，attempt 级重试仍由它负责；
  - 单号在单次链路内部生成，外部没有可靠去重依据，因此中断 task 标记
    interrupted 而不自动重发，由报告提示人工确认。

用法
----
  python batch.py plan  --target PNSR049/AMR1/5 --matrix '{"sex":[0,1]}' --out runs/p1
  python batch.py run   --plan runs/p1/plan.json --dry-run
  python batch.py run   --plan runs/p1/plan.json --limit 5
  python batch.py report --out runs/p1
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
import threading
import time
import traceback
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from itertools import product as iproduct
from pathlib import Path

import auto_retry
import db
import live_catalog
import db

try:  # 产品经验库（可选模块，缺失时批量流程照常跑）
    import product_notes
except Exception:  # pragma: no cover
    product_notes = None

SKILL_ROOT = Path(__file__).resolve().parent.parent
RUNS = SKILL_ROOT / "runs"

TERMINAL = {
    "ok", "need_confirm", "fail_fixable", "fail_document",
    "precheck_blocked", "skipped_probe_failed", "interrupted",
}
# 注意：fail_system 刻意不算终态——平台故障是暂时的，续跑/退避后应重试
SUCCESS_STATUS = {"ok"}

# 系统级故障文案（规则引擎 5xx / 网关 / 连接类）
SYSTEM_HINT = (
    "状态码", "code返回", "返回500", "返回503", "服务不可用", "Service Unavailable",
    "Bad Gateway", "Gateway Timeout", "调用规则引擎错误",
    "timed out", "超时", "Timeout", "URLError", "Connection refused",
    "ConnectionReset", "RemoteDisconnected", "HTTP 5",
)

STATUS_LABEL = {
    "pending": "待执行",
    "running": "执行中",
    "ok": "已承保",
    "need_confirm": "需确认",
    "fail_fixable": "数据可修复",
    "fail_document": "流程人工",
    "fail_system": "系统异常",
    "precheck_blocked": "预检拦截",
    "skipped_probe_failed": "探路未通过跳过",
    "interrupted": "中断未知",
}

_LOCK = threading.Lock()


# ---------------------------------------------------------------- 基础工具

def _now() -> str:
    return datetime.now().isoformat(timespec="seconds")


def _log(msg: str) -> None:
    with _LOCK:
        print(f"[{datetime.now():%H:%M:%S}] {msg}", file=sys.stderr, flush=True)


def _read_json(path: Path, default=None):
    try:
        return json.loads(Path(path).read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        return default


def _write_json(path: Path, data) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=2, default=str), encoding="utf-8")
    os.replace(tmp, path)


def _plan_id() -> str:
    return "pl-" + datetime.now().strftime("%Y%m%d-%H%M%S")


# ---------------------------------------------------------------- plan 生成

def build_plan(targets: list[dict], *, mode: str = "create", date: str | None = None,
               max_attempts: int = 8, concurrency: int = 1, note: str = "") -> dict:
    return {
        "planId": _plan_id(),
        "createdAt": _now(),
        "env": db.load_env().get("env"),
        "mode": mode,
        "date": date,
        "defaults": {"maxAttempts": max_attempts, "concurrency": concurrency},
        "note": note,
        "targets": targets,
    }


def parse_target(spec: str) -> dict:
    """PNSR049/AMR1/5 或 PNSR049::5（不带计划）。"""
    parts = spec.split("/")
    product = parts[0].strip()
    plan = parts[1].strip() if len(parts) > 1 and parts[1].strip() else None
    count = int(parts[2]) if len(parts) > 2 and parts[2].strip() else 1
    return {"product": product, "plan": plan, "count": count}


# ---------------------------------------------------------------- 矩阵展开

MATRIX_KEYS = ("sex", "age", "amount", "prem", "pay_intv", "insu_year")


def expand_tasks(plan: dict) -> list[dict]:
    """把 targets 的矩阵展开成 task 列表。每个 task = 一张要造的单。"""
    tasks: list[dict] = []
    no = 0
    base_date = plan.get("date")
    for target in plan.get("targets") or []:
        matrix = target.get("matrix") or {}
        keys = [k for k in MATRIX_KEYS if matrix.get(k)]
        combos: list[dict] = []
        if keys:
            combos = [dict(zip(keys, vals)) for vals in iproduct(*[matrix[k] for k in keys])]
        count = int(target.get("count") or len(combos) or 1)
        for i in range(count):
            combo = combos[i % len(combos)] if combos else {}
            no += 1
            intent: dict = {
                "mode": plan.get("mode", "create"),
                "product": target["product"],
                "plan": target.get("plan"),
                "date": target.get("date") or base_date,
            }
            if target.get("category"):
                intent["category"] = target["category"]
            for key in MATRIX_KEYS:
                value = combo.get(key, target.get(key))
                if value is not None:
                    intent[key] = value
            for key in ("name", "appnt_name", "insured_name", "appnt_age", "insured_age",
                        "appnt_sex", "insured_sex", "relation"):
                if target.get(key) is not None:
                    intent[key] = target[key]
            intent["locked"] = {k: True for k in (target.get("locked") or [])}
            tasks.append({
                "taskNo": no,
                "product": intent["product"],
                "plan": intent.get("plan"),
                "intent": intent,
                "status": "pending",
                "attempts": 0,
                "contNo": None,
                "prtNo": None,
                "prem": None,
                "amnt": None,
                "asset": None,
                "errorCode": None,
                "lever": None,
                "elapsedSec": None,
                "message": None,
                "startedAt": None,
                "finishedAt": None,
            })
    return tasks


# ---------------------------------------------------------------- 预检

def _spec_summary(spec: dict) -> dict:
    plan = spec.get("plan") or {}
    product = spec.get("product") or {}
    return {
        "product": product.get("risk_code"),
        "product_name": (product.get("risk_name") or "").strip(),
        "plan": plan.get("plan_code"),
        "plan_name": (plan.get("plan_name") or "").strip(),
        "main_risk": spec.get("main_risk"),
        "driver": spec.get("driver"),
        "limits": spec.get("limits"),
        "allowed": spec.get("allowed"),
    }


def precheck(tasks: list[dict], date: str | None = None) -> list[dict]:
    """本地预检（不出网）：产品/计划有效性 + 限额/年龄/日期归一。

    复用 auto_retry._preflight 的判定，保证与单次造单完全一致。
    """
    conn = db.connect(180)
    try:
        for task in tasks:
            # 续跑：已进入终态或执行中的任务不再重算，避免重复造单
            if task.get("status") not in (None, "pending"):
                continue
            # 经验库拦截：已知造不出来的产品直接跳过，不消耗请求
            if product_notes:
                why = product_notes.blocked_reason(task["product"], task.get("plan"))
                if why:
                    task["status"] = "precheck_blocked"
                    task["message"] = "经验库标记不可造：%s" % why
                    task["precheck"] = {"ok": False, "blockers": ["经验库: " + str(why)]}
                    continue
            intent = dict(task["intent"])
            blockers: list[str] = []
            confirm = None
            try:
                spec = live_catalog.build_spec(intent["product"], intent.get("plan"),
                                          intent.get("date") or date or "2026-11-06")
            except Exception as exc:
                task["precheck"] = {"ok": False, "blockers": [f"产品/计划不可用: {exc}"]}
                task["status"] = "precheck_blocked"
                task["message"] = task["precheck"]["blockers"][0]
                continue
            if not spec.get("product"):
                blockers.append("产品不存在")
            if intent.get("plan") and not spec.get("plan"):
                blockers.append("计划不存在或不在售")
            pre = auto_retry._preflight(intent, spec)
            if not pre.get("ok"):
                if pre.get("need_confirm"):
                    confirm = pre.get("message")
                else:
                    blockers.append(pre.get("message") or "预检未通过")
            adjusted = {k: intent.get(k) for k in ("age", "insured_age", "amount", "prem", "date")
                        if intent.get(k) != task["intent"].get(k)}
            task["precheck"] = {"ok": not blockers, "blockers": blockers,
                                "adjusted": adjusted, "spec": _spec_summary(spec)}
            if blockers:
                task["status"] = "precheck_blocked"
                task["message"] = "；".join(blockers)
            elif confirm:
                task["status"] = "need_confirm"
                task["message"] = confirm
            else:
                task["intent"].update(adjusted)
                task["status"] = "pending"
                if adjusted:
                    task["message"] = "预检调整: " + json.dumps(adjusted, ensure_ascii=False)
    finally:
        conn.close()
    return tasks


# ---------------------------------------------------------------- 执行

def _is_system_text(text: str) -> bool:
    return any(k in (text or "") for k in SYSTEM_HINT)


def probe_system_fault(cont_no: str | None, prt_no: str | None) -> str | None:
    """只读核查 WEBJSONTRANSLOG：规则引擎 5xx/网关异常时返回描述，否则 None。

    用于把「规则校验异常」这类含糊文案与被真实规则拦截区分开。
    """
    if not (cont_no or prt_no):
        return None
    try:
        import rule_triage
        t = rule_triage.trace(cont_no, prt_no)
    except Exception:
        return None
    if not t.get("ok"):
        return None
    for call in t.get("calls") or []:
        code = (call.get("resultcode") or "").strip()
        msg = (call.get("resultmsg") or "").strip()
        if code != "Y" and _is_system_text(msg):
            return f"{call.get('transcode')}: {msg[:100]}"
    return None


def judge(res: dict) -> tuple[str, str | None, str | None]:
    """把 auto_retry.run 的返回映射到四分类。"""
    if res.get("ok"):
        cont = (res.get("result") or {}).get("cont") or {}
        if not cont.get("contno"):
            return "fail_system", None, None
        return "ok", None, None
    if res.get("need_confirm"):
        return "need_confirm", res.get("key"), None
    logs = res.get("attempt_log") or []
    last = logs[-1] if logs else {}
    lever = last.get("lever")
    code = last.get("error_code")
    msg = " ".join(str(x) for x in (
        res.get("message"), last.get("result_msg"), (res.get("result") or {}).get("result_msg")
    ) if x)
    if lever == "document":
        return "fail_document", code, lever
    if _is_system_text(msg):
        return "fail_system", code, lever
    return "fail_fixable", code, lever


def run_one(task: dict, max_attempts: int) -> dict:
    """执行单个 task：一次 auto_retry.run 调用，不改动其内部行为。"""
    intent = json.loads(json.dumps(task["intent"]))  # 深拷贝，隔离 task 状态
    t0 = time.time()
    task["status"] = "running"
    task["startedAt"] = _now()
    try:
        res = auto_retry.run(intent, max_attempts)
    except Exception as exc:  # 网络/解析等异常，属系统类
        task.update({
            "status": "fail_system",
            "elapsedSec": round(time.time() - t0, 1),
            "finishedAt": _now(),
            "message": f"{type(exc).__name__}: {exc}"[:500],
            "traceback": traceback.format_exc(limit=6),
        })
        return task
    status, code, lever = judge(res)
    cont = (res.get("result") or {}).get("cont") or {}
    risks = (res.get("result") or {}).get("risks") or []
    main_risk = ((task.get("precheck") or {}).get("spec") or {}).get("main_risk")
    # 医疗险等产品的保额落在责任层，合同层 Amnt 常为 0
    amnt = str(cont.get("amnt") or "").strip()
    if amnt in ("", "0", "0.0"):
        for row in risks:
            if row.get("risk_code") == main_risk:
                amnt = str(row.get("amnt") or "").strip() or amnt
                break
        if amnt in ("", "0", "0.0"):
            numeric = []
            for row in risks:
                try:
                    numeric.append((float(row.get("amnt")), str(row.get("amnt"))))
                except (TypeError, ValueError):
                    continue
            if numeric:
                amnt = max(numeric)[1]
    if amnt in ("", "0", "0.0"):
        # 医疗险等产品合同层不回填保额：先退回申请值，再退回 spec 限额下限
        intent = task.get("intent") or {}
        amnt = str(intent.get("amount") or intent.get("prem") or "").strip()
        if amnt in ("", "0", "0.0"):
            limits = ((task.get("precheck") or {}).get("spec") or {}).get("limits") or {}
            amnt = str(limits.get("min_amnt") or limits.get("min_prem") or "").strip() or amnt
    task.update({
        "status": status,
        "attempts": res.get("attempts") or 0,
        "contNo": cont.get("contno"),
        "prtNo": cont.get("prtno"),
        "prem": cont.get("prem"),
        "amnt": amnt or None,
        "asset": res.get("asset"),
        "errorCode": code,
        "lever": lever,
        "elapsedSec": round(time.time() - t0, 1),
        "finishedAt": _now(),
        "message": (res.get("message") or "")[:300] or None,
        "attempt_log": res.get("attempt_log") or [],
    })
    if status == "ok" and not task.get("message"):
        task["message"] = "承保成功"
    # 台账复核：规则引擎 5xx 的文案常被包装成「规则校验异常」，需查 WEBJSONTRANSLOG 才能定性
    if status == "fail_fixable" and (task.get("attempts") or 0) >= 2:
        fault = probe_system_fault(task.get("contNo"), task.get("prtNo"))
        if fault:
            task["status"] = "fail_system"
            task["systemFault"] = fault
            task["message"] = f"系统故障（规则引擎）：{fault}"
    return task


def _group_key(task: dict) -> tuple:
    return (task["product"], task.get("plan"))


def run_batch(plan: dict, tasks: list[dict], outdir: Path, *, concurrency: int = 1,
              max_attempts: int | None = None, probe: bool = True, limit: int | None = None,
              dry_run: bool = False, abort_after: int = 3, system_retries: int = 1,
              system_backoff: int = 60, abort_system: int = 3) -> dict:
    max_attempts = max_attempts or int((plan.get("defaults") or {}).get("maxAttempts") or 8)
    state_path = outdir / "state.json"
    taskdir = outdir / "tasks"
    taskdir.mkdir(parents=True, exist_ok=True)

    def persist() -> None:
        _write_json(state_path, {
            "planId": plan.get("planId"),
            "updatedAt": _now(),
            "plan": {k: plan.get(k) for k in ("mode", "date", "defaults", "note")},
            "tasks": tasks,
        })
        for t in tasks:
            if t.get("status") != "pending":
                _write_json(taskdir / f"{t['taskNo']:04d}.json", t)

    pending = [t for t in tasks if t.get("status") not in TERMINAL]
    if limit:
        pending = pending[:limit]
    _log(f"plan={plan.get('planId')} tasks={len(tasks)} pending={len(pending)} "
         f"concurrency={concurrency} probe={probe} dry_run={dry_run}")

    if dry_run:
        persist()
        return {"dryRun": True, "pending": len(pending), "tasks": tasks}

    # 探路：每个 product+plan 的第一单先单独跑，成功后再放量
    groups: dict[tuple, list[dict]] = {}
    for t in pending:
        groups.setdefault(_group_key(t), []).append(t)
    group_state: dict[tuple, str] = {}

    order: list[dict] = []
    for key, items in groups.items():
        if probe:
            order.append(items[0])
        else:
            order.extend(items)

    consecutive: dict[str, int] = {}
    system_streak = [0]
    aborted = None
    started_total = 0

    def handle(task: dict) -> None:
        nonlocal aborted
        status = task["status"]
        key = _group_key(task)
        if probe and task is groups[key][0]:
            if status in SUCCESS_STATUS:
                group_state[key] = "ok"
            elif status == "fail_system":
                group_state[key] = "system"   # 平台故障：整组留待退避重试，不判死
            else:
                group_state[key] = "failed"
        if status == "fail_system":
            system_streak[0] += 1
            if abort_system and system_streak[0] >= abort_system and not aborted:
                aborted = ("连续 %d 单系统故障（%s）"
                           % (system_streak[0],
                              (task.get("systemFault") or task.get("message") or "规则引擎/网关异常")[:80]))
            return
        code = str(task.get("errorCode") or "")
        if status in SUCCESS_STATUS:
            consecutive.clear()
            system_streak[0] = 0
        else:
            consecutive[code] = consecutive.get(code, 0) + 1
            if abort_after and consecutive[code] >= abort_after and not aborted:
                aborted = f"连续 {consecutive[code]} 单同因失败 errorCode={code or '(空)'}"

    # ---- 第一波：探路单（串行，保证顺序清晰）
    for task in order:
        if aborted:
            break
        run_one(task, max_attempts)
        handle(task)
        persist()
        _log(f"[探路] #{task['taskNo']} {task['product']}/{task.get('plan') or '-'} "
             f"→ {STATUS_LABEL.get(task['status'], task['status'])} "
             f"({task.get('attempts')}次, {task.get('elapsedSec')}s) {task.get('message') or ''}")

    # ---- 第二波：放量（同组探路成功的其余单）
    bulk: list[dict] = []
    for key, items in groups.items():
        rest = items[1:] if probe else []
        gs = group_state.get(key)
        if probe and gs == "failed":
            for t in rest:
                t["status"] = "skipped_probe_failed"
                t["message"] = "同组探路单未成功，整组跳过"
                t["finishedAt"] = _now()
            if rest:
                _log(f"[跳过] {key[0]}/{key[1] or '-'} 其余 {len(rest)} 单")
            continue
        if probe and gs == "system":
            for t in rest:
                t["status"] = "fail_system"
                t["message"] = "同组探路单系统故障，随批次退避重试"
            if rest:
                _log(f"[待重试] {key[0]}/{key[1] or '-'} 其余 {len(rest)} 单随系统故障重试")
            continue
        bulk.extend(rest)

    if bulk and not aborted:
        if concurrency <= 1:
            for task in bulk:
                if aborted:
                    break
                run_one(task, max_attempts)
                handle(task)
                persist()
                _log(f"[放量] #{task['taskNo']} {task['product']}/{task.get('plan') or '-'} "
                     f"→ {STATUS_LABEL.get(task['status'], task['status'])} "
                     f"({task.get('attempts')}次, {task.get('elapsedSec')}s)")
        else:
            with ThreadPoolExecutor(max_workers=concurrency) as pool:
                futures = {pool.submit(run_one, t, max_attempts): t for t in bulk}
                for fut in as_completed(futures):
                    task = futures[fut]
                    try:
                        fut.result()
                    except Exception as exc:
                        task["status"] = "fail_system"
                        task["message"] = f"{type(exc).__name__}: {exc}"[:300]
                    handle(task)
                    persist()
                    _log(f"[放量] #{task['taskNo']} "
                         f"→ {STATUS_LABEL.get(task['status'], task['status'])}")

    # ---- 第三波：系统故障（规则引擎 5xx / 网关）退避重试
    rounds = 0
    while system_retries and rounds < system_retries and not aborted:
        sys_tasks = [t for t in tasks if t.get("status") == "fail_system"]
        if not sys_tasks:
            break
        rounds += 1
        _log("[系统故障] %d 单待重试，退避 %ds（第 %d/%d 轮）"
             % (len(sys_tasks), system_backoff, rounds, system_retries))
        time.sleep(max(0, system_backoff))
        system_streak[0] = 0
        for t in sys_tasks:
            t["status"] = "pending"
            t["attempts"] = 0
            t["systemFault"] = None
            t["message"] = None
            run_one(t, max_attempts)
            persist()
            _log("[重试] #%d %s/%s → %s (%s 次)"
                 % (t["taskNo"], t["product"], t.get("plan") or "-",
                    STATUS_LABEL.get(t["status"], t["status"]), t.get("attempts")))
            if t.get("status") == "fail_system":
                system_streak[0] += 1
        if abort_system and system_streak[0] >= abort_system:
            aborted = "重试后仍连续 %d 单系统故障" % system_streak[0]
            break

    persist()
    if aborted:
        _log(f"熔断：{aborted}")
    observe_notes(tasks)
    summary = summarize(plan, tasks, aborted=aborted)
    write_report(outdir, plan, summary)
    return summary


def observe_notes(tasks: list[dict]) -> None:
    """把本次结果沉淀进产品经验库（系统故障不算产品经验）。"""
    if not product_notes:
        return
    for task in tasks:
        status = task.get("status")
        spec = (task.get("precheck") or {}).get("spec") or {}
        try:
            if status == "ok":
                product_notes.observe_success(
                    task["product"], task.get("plan"), task.get("intent") or {}, spec,
                    {"contno": task.get("contNo")})
            elif status in ("fail_fixable", "fail_document", "need_confirm"):
                if product_notes._is_system_fault(task.get("message") or "", task.get("errorCode") or ""):
                    continue
                product_notes.observe_failure(
                    task["product"], task.get("plan"),
                    task.get("errorCode") or task.get("message") or status,
                    note=task.get("message") or "", lever=task.get("lever"),
                    attempts=task.get("attempts"), evidence=task.get("contNo"))
        except Exception as exc:  # 经验沉淀失败不影响批量结果
            _log(f"[经验库] 写入失败 #{task.get('taskNo')}: {type(exc).__name__}: {exc}")


# ---------------------------------------------------------------- 汇总与报告

def summarize(plan: dict, tasks: list[dict], aborted: str | None = None) -> dict:
    total = len(tasks)
    counts: dict[str, int] = {}
    for t in tasks:
        counts[t["status"]] = counts.get(t["status"], 0) + 1
    ok = counts.get("ok", 0)
    attempts = [t["attempts"] for t in tasks if t["status"] == "ok" and t.get("attempts")]
    elapsed = [t["elapsedSec"] for t in tasks if t.get("elapsedSec")]
    by_product: dict[str, dict] = {}
    for t in tasks:
        key = f"{t['product']}/{t.get('plan') or '-'}"
        slot = by_product.setdefault(key, {"total": 0, "ok": 0, "failed": 0, "attempts": []})
        slot["total"] += 1
        if t["status"] == "ok":
            slot["ok"] += 1
            slot["attempts"].append(t.get("attempts") or 0)
        elif t["status"] in TERMINAL:
            slot["failed"] += 1
    return {
        "planId": plan.get("planId"),
        "total": total,
        "ok": ok,
        "successRate": round(ok / total, 3) if total else 0,
        "counts": {k: v for k, v in sorted(counts.items(), key=lambda kv: -kv[1])},
        "aborted": aborted,
        "attemptsAvg": round(sum(attempts) / len(attempts), 2) if attempts else None,
        "attemptsMax": max(attempts) if attempts else None,
        "elapsedAvgSec": round(sum(elapsed) / len(elapsed), 1) if elapsed else None,
        "failedReasons": _failed_reasons(tasks),
        "byProduct": by_product,
    }


def _failed_reasons(tasks: list[dict]) -> list[dict]:
    bucket: dict[tuple, int] = {}
    sample: dict[tuple, str] = {}
    for t in tasks:
        if t["status"] in SUCCESS_STATUS or t["status"] in ("pending", "running"):
            continue
        key = (t["status"], t.get("lever") or "-", (t.get("errorCode") or "-")[:60])
        bucket[key] = bucket.get(key, 0) + 1
        sample.setdefault(key, t.get("message") or "")
    rows = [{"status": k[0], "lever": k[1], "errorCode": k[2], "count": v,
             "sample": sample[k]} for k, v in bucket.items()]
    return sorted(rows, key=lambda r: -r["count"])


def write_report(outdir: Path, plan: dict, summary: dict) -> None:
    tasks = _read_json(outdir / "state.json", {}).get("tasks") or []
    csv_path = outdir / "report.csv"
    with csv_path.open("w", newline="", encoding="utf-8-sig") as fh:
        writer = csv.writer(fh)
        writer.writerow(["taskNo", "product", "plan", "status", "contNo", "prtNo",
                         "prem", "amnt", "attempts", "lever", "errorCode",
                         "elapsedSec", "message"])
        for t in tasks:
            writer.writerow([t.get("taskNo"), t.get("product"), t.get("plan") or "",
                             t.get("status"), t.get("contNo") or "", t.get("prtNo") or "",
                             t.get("prem") or "", t.get("amnt") or "", t.get("attempts") or 0,
                             t.get("lever") or "", (t.get("errorCode") or "")[:120],
                             t.get("elapsedSec") or "", (t.get("message") or "")[:200]])

    lines = [f"# 批量造单报告 {plan.get('planId')}", "",
             f"生成时间：{_now()}　环境：{plan.get('env') or '-'}　模式：{plan.get('mode')}", ""]
    if summary.get("aborted"):
        lines += [f"> ⚠ 熔断：{summary['aborted']}", ""]
    lines += ["## 总览", "", "| 指标 | 值 |", "|---|---|",
              f"| 任务总数 | {summary['total']} |",
              f"| 已承保 | {summary['ok']} |",
              f"| 成功率 | {summary['successRate'] * 100:.1f}% |",
              f"| 平均尝试次数 | {summary.get('attemptsAvg') if summary.get('attemptsAvg') is not None else '-'} |",
              f"| 单均耗时 | {summary.get('elapsedAvgSec') or '-'} s |", ""]
    lines += ["## 状态分布", "", "| 状态 | 含义 | 数量 |", "|---|---|---|"]
    for status, count in summary["counts"].items():
        lines.append(f"| `{status}` | {STATUS_LABEL.get(status, status)} | {count} |")
    lines += ["", "## 按产品", "", "| 产品/计划 | 任务 | 成功 | 失败 | 平均尝试 |", "|---|---|---|---|---|"]
    for key, slot in summary["byProduct"].items():
        avg = round(sum(slot["attempts"]) / len(slot["attempts"]), 2) if slot["attempts"] else "-"
        lines.append(f"| {key} | {slot['total']} | {slot['ok']} | {slot['failed']} | {avg} |")
    reasons = summary["failedReasons"]
    if reasons:
        lines += ["", "## 失败分拣", "", "| 状态 | 杠杆 | 错误码 | 数量 | 样例 |", "|---|---|---|---|---|"]
        for r in reasons:
            lines.append(f"| {STATUS_LABEL.get(r['status'], r['status'])} | `{r['lever']}` | "
                         f"`{r['errorCode']}` | {r['count']} | {(r['sample'] or '')[:60]} |")
    ok_rows = [t for t in tasks if t["status"] == "ok"]
    if ok_rows:
        lines += ["", "## 成功明细", "",
                  "| # | 产品/计划 | 保单号 | 投保单号 | 保费 | 保额 | 尝试 | 耗时(s) |",
                  "|---|---|---|---|---|---|---|---|"]
        for t in ok_rows:
            lines.append(f"| {t['taskNo']} | {t['product']}/{t.get('plan') or '-'} | {t.get('contNo')} | "
                         f"{t.get('prtNo') or '-'} | {t.get('prem') or '-'} | {t.get('amnt') or '-'} | "
                         f"{t.get('attempts')} | {t.get('elapsedSec') or '-'} |")
        lines += ["", "> 保额列：核心未回填合同层保额时显示申请值（医疗险常见）。"]
    if product_notes:
        brief = product_notes.brief(sorted({t["product"] for t in tasks}))
        if brief:
            lines += ["", "## 产品经验（来自经验库）", ""] + brief
    (outdir / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")


# ---------------------------------------------------------------- CLI

def _cmd_plan(args) -> dict:
    targets = []
    matrix = None
    if getattr(args, "matrix_file", None):
        matrix = json.loads(Path(args.matrix_file).read_text(encoding="utf-8-sig"))
    elif args.matrix:
        matrix = json.loads(args.matrix)
    for spec in args.target or []:
        target = parse_target(spec)
        if matrix:
            target["matrix"] = matrix
        if args.locked:
            target["locked"] = [x.strip() for x in args.locked.split(",") if x.strip()]
        if args.category:
            target["category"] = args.category
        targets.append(target)
    if not targets:
        raise SystemExit("需要至少一个 --target，例如 --target PNSR049/AMR1/5")
    plan = build_plan(targets, mode=args.mode, date=args.date,
                      max_attempts=args.max_attempts, concurrency=args.concurrency,
                      note=args.note)
    tasks = expand_tasks(plan)
    outdir = Path(args.out) if args.out else RUNS / plan["planId"]
    outdir.mkdir(parents=True, exist_ok=True)
    _write_json(outdir / "plan.json", plan)
    _write_json(outdir / "state.json", {"planId": plan["planId"], "updatedAt": _now(),
                                        "plan": plan, "tasks": tasks})
    print(json.dumps({"planId": plan["planId"], "out": str(outdir), "tasks": len(tasks),
                      "targets": targets}, ensure_ascii=False, indent=2))
    return plan


def _cmd_run(args) -> dict:
    plan_path = Path(args.plan)
    plan = _read_json(plan_path)
    if not plan:
        raise SystemExit(f"找不到计划：{plan_path}")
    outdir = Path(args.out) if args.out else plan_path.parent
    # 续跑：若已有 state.json，沿用其中任务状态
    state = _read_json(outdir / "state.json", {}) or {}
    tasks = state.get("tasks")
    if not tasks or args.refresh:
        tasks = expand_tasks(plan)
    # 上次运行中断的任务：单号由单次链路内部生成，外部没有可靠判重依据 → 停住等人工确认
    revived = 0
    for t in tasks:
        if t.get("status") == "running":
            t["status"] = "interrupted"
            t["message"] = "上次运行中断，结果未知；确认无重复后可 --refresh 重造"
            revived += 1
    if revived:
        _log(f"[中断] {revived} 个任务停在未知状态，本次不重发（--refresh 可整批重排）")
    precheck(tasks, plan.get("date"))
    blocking = [t for t in tasks if t["status"] == "precheck_blocked"]
    for t in blocking:
        _log(f"[预检拦截] #{t['taskNo']} {t['product']}/{t.get('plan') or '-'} {t.get('message')}")
    summary = run_batch(plan, tasks, outdir,
                        concurrency=args.concurrency or (plan.get("defaults") or {}).get("concurrency", 1),
                        max_attempts=args.max_attempts or (plan.get("defaults") or {}).get("maxAttempts"),
                        probe=not args.no_probe, limit=args.limit, dry_run=args.dry_run,
                        abort_after=args.abort_after,
                        system_retries=args.system_retries, system_backoff=args.system_backoff,
                        abort_system=args.abort_system)
    summary["out"] = str(outdir)
    print(json.dumps(summary, ensure_ascii=False, indent=2, default=str))
    return summary


def _cmd_report(args) -> dict:
    outdir = Path(args.out)
    state = _read_json(outdir / "state.json", {})
    plan = state.get("plan") or _read_json(outdir / "plan.json", {}) or {}
    tasks = state.get("tasks") or []
    summary = summarize(plan, tasks)
    write_report(outdir, plan, summary)
    summary["out"] = str(outdir)
    print(json.dumps(summary, ensure_ascii=False, indent=2, default=str))
    return summary


def main(argv: list[str] | None = None) -> None:
    ap = argparse.ArgumentParser(prog="batch", description="批量造单（增量层，不改单次链路）")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("plan", help="生成计划文件")
    p.add_argument("--target", action="append", help="产品/计划/数量，如 PNSR049/AMR1/5")
    p.add_argument("--matrix", help="维度矩阵 JSON，如 '{\"sex\":[0,1],\"age\":[30,39]}'")
    p.add_argument("--matrix-file", help="维度矩阵 JSON 文件（PowerShell 下更稳）")
    p.add_argument("--locked", help="逗号分隔的锁定字段：product,plan,amount")
    p.add_argument("--category")
    p.add_argument("--mode", default="create", choices=["create", "quote"])
    p.add_argument("--date")
    p.add_argument("--max-attempts", type=int, default=8)
    p.add_argument("--concurrency", type=int, default=1)
    p.add_argument("--note", default="")
    p.add_argument("--out")
    p.set_defaults(func=_cmd_plan)

    p = sub.add_parser("run", help="执行计划")
    p.add_argument("--plan", required=True)
    p.add_argument("--out")
    p.add_argument("--limit", type=int, help="本次最多执行 N 单")
    p.add_argument("--concurrency", type=int, default=0)
    p.add_argument("--max-attempts", type=int, default=0)
    p.add_argument("--no-probe", action="store_true", help="关闭探路单")
    p.add_argument("--dry-run", action="store_true", help="只预检，不出网")
    p.add_argument("--refresh", action="store_true", help="忽略已有任务状态，全部重排")
    p.add_argument("--abort-after", type=int, default=3, help="连续 N 单同因失败则熔断，0 关闭")
    p.add_argument("--system-retries", type=int, default=1, help="系统故障（规则引擎 5xx）退避重试轮数，0 关闭")
    p.add_argument("--system-backoff", type=int, default=60, help="系统故障退避秒数")
    p.add_argument("--abort-system", type=int, default=3, help="连续 N 单系统故障则熔断，0 关闭")
    p.set_defaults(func=_cmd_run)

    p = sub.add_parser("report", help="按现有状态重出报告")
    p.add_argument("--out", required=True)
    p.set_defaults(func=_cmd_report)

    args = ap.parse_args(argv)
    args.func(args)


if __name__ == "__main__":
    main()
