#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""成功案例 + 失败诊断的本地资产存储。"""
from __future__ import annotations

import json
import sqlite3
from datetime import datetime
from pathlib import Path

import diag

SKILL_ROOT = Path(__file__).resolve().parent.parent
DATA = SKILL_ROOT / "data"
INDEX = DATA / "index.db"
SUCCESS = DATA / "successes"
DIAG = DATA / "diagnostics"

SCHEMA = """
CREATE TABLE IF NOT EXISTS success_cases (
  id TEXT PRIMARY KEY, env TEXT, product TEXT, plan TEXT, mode TEXT, file TEXT,
  created_at TEXT, last_used_at TEXT, success_count INTEGER DEFAULT 1
);
CREATE TABLE IF NOT EXISTS repair_index (
  env TEXT, product TEXT, plan TEXT, error_code TEXT, lever TEXT, case_id TEXT,
  success_count INTEGER DEFAULT 1
);
CREATE INDEX IF NOT EXISTS idx_repair ON repair_index(product, plan, error_code);
"""


def _env_name(env_name: str | None = None) -> str:
    if env_name:
        return str(env_name)
    import db
    return db.load_env()["env"]


def _conn():
    DATA.mkdir(parents=True, exist_ok=True)
    SUCCESS.mkdir(parents=True, exist_ok=True)
    DIAG.mkdir(parents=True, exist_ok=True)
    c = sqlite3.connect(INDEX)
    c.executescript(SCHEMA)
    # 旧版 index.db 没有 env 列：历史资产全部来自 UAT3，统一迁移标记为 UAT
    for table in ("success_cases", "repair_index"):
        cols = {row[1] for row in c.execute(f"PRAGMA table_info({table})")}
        if "env" not in cols:
            c.execute(f"ALTER TABLE {table} ADD COLUMN env TEXT")
            c.execute(f"UPDATE {table} SET env='UAT' WHERE env IS NULL")
    c.commit()
    return c


def save_success(product: str, plan: str | None, mode: str, intent: dict,
                 spec: dict, person: dict, attempt_log: list, xml: str, result: dict,
                 env_name: str | None = None) -> Path:
    env_name = _env_name(env_name)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    case_id = f"{product}_{plan or 'RISK'}_{ts}"
    path = SUCCESS / f"{case_id}.json"
    payload = {
        "case_id": case_id,
        "env": env_name,
        "product": product,
        "plan": plan,
        "mode": mode,
        "intent": intent,
        "person": person,
        "spec_summary": {
            "driver": spec.get("driver"),
            "cal_mode": spec.get("cal_mode"),
            "defaults": spec.get("defaults"),
            "limits": spec.get("limits"),
            "plan_params": spec.get("plan_params"),
        },
        "attempt_log": attempt_log,
        "winning_levers": [a.get("lever") for a in attempt_log if a.get("lever")],
        "xml": xml,
        "result": {k: v for k, v in result.items() if k != "inner_xml"},
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    c = _conn()
    try:
        c.execute("INSERT OR REPLACE INTO success_cases(id,env,product,plan,mode,file,created_at,last_used_at,success_count) VALUES (?,?,?,?,?,?,?,?,1)",
                  [case_id, env_name, product, plan, mode, str(path), payload["created_at"], payload["created_at"]])
        for a in attempt_log:
            if a.get("error_code") and a.get("lever"):
                c.execute("INSERT INTO repair_index(env,product,plan,error_code,lever,case_id,success_count) VALUES (?,?,?,?,?,?,1)",
                          [env_name, product, plan, a["error_code"], a["lever"], case_id])
        c.commit()
    finally:
        c.close()
    return path


def save_diagnostic(product: str, plan: str | None, intent: dict, attempt_log: list, last: dict,
                    env_name: str | None = None) -> Path:
    env_name = _env_name(env_name)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    path = DIAG / f"{ts}-{product}-failed.json"
    payload = {
        "run_id": f"{ts}-{product}",
        "env": env_name,
        "product": product,
        "plan": plan,
        "intent": intent,
        "attempt_log": attempt_log,
        "last": {k: v for k, v in (last or {}).items() if k != "inner_xml"},
        "created_at": datetime.now().isoformat(timespec="seconds"),
    }
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
    return path


def latest_success(product: str, plan: str | None, env_name: str | None = None) -> dict | None:
    env_name = _env_name(env_name)
    c = _conn()
    try:
        if plan is None:
            # 不限定计划：找该产品最近的成功案例（之前只匹配 plan IS NULL，漏掉 PNSR049/PPLQ023）
            row = c.execute("SELECT file FROM success_cases WHERE product=? AND env=? ORDER BY created_at DESC LIMIT 1",
                            [product, env_name]).fetchone()
        else:
            row = c.execute("SELECT file FROM success_cases WHERE product=? AND plan=? AND env=? ORDER BY created_at DESC LIMIT 1",
                            [product, plan, env_name]).fetchone()
    finally:
        c.close()
    if not row:
        return None
    try:
        payload = json.loads(Path(row[0]).read_text(encoding="utf-8"))
        # 旧文件可能没有 env 字段；按索引 env 过滤后再兜底
        if payload.get("env") and payload["env"] != env_name:
            return None
        return payload
    except Exception as e:
        # 资产损坏是缺陷：告警 + 隔离，不能静默当成“没有资产”
        path = Path(row[0])
        quarantine = path.with_suffix(path.suffix + ".corrupt")
        try:
            path.replace(quarantine)
            moved = f"已隔离为 {quarantine.name}"
        except OSError:
            moved = "隔离失败，文件原样保留"
        diag.warn("asset_store.latest_success", e, f"成功资产不可读: {path.name}；{moved}")
        return None


def find_repairs(product: str, plan: str | None, error_code: str, env_name: str | None = None) -> list[dict]:
    env_name = _env_name(env_name)
    c = _conn()
    try:
        rows = c.execute("SELECT lever, case_id, success_count FROM repair_index WHERE product=? AND env=? AND (plan=? OR (plan IS NULL AND ? IS NULL)) AND error_code=? ORDER BY success_count DESC",
                         [product, env_name, plan, plan, error_code]).fetchall()
        return [{"lever": r[0], "case_id": r[1], "success_count": r[2]} for r in rows]
    finally:
        c.close()
