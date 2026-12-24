#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""同步“结构知识”到本地：表结构 + 码值。

只落两类东西，不落产品数据（均按当前环境隔离）：
  data/schema_<env>.db   ICIS_PRD 相关表的字段结构（表名/列名/类型/可空/顺序）
  config/codes_<env>.json 关键字段码值（LDCode），带 code_type，可直接被人读

产品/计划/责任数据一律按当前环境实时查 DBX（见 live_catalog.py）。
运行：python scripts/policy.py sync
"""
from __future__ import annotations

import json
import os
import sqlite3
import sys
import time
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import db  # noqa: E402
import sql_store  # noqa: E402
from runtime_schema import scalar  # noqa: E402

SKILL_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = db.schema_db_path()
CODES_PATH = db.codes_path()

# 表清单、码值类型、基础 SQL 全部来自 config/queries.json 的 metadata
META = sql_store.load()["metadata"]
TABLES = META["tables"]
CODE_TYPES = META["code_types"]

SCHEMA = """
DROP TABLE IF EXISTS schema_columns;
DROP TABLE IF EXISTS meta;
CREATE TABLE schema_columns (
  owner TEXT, table_name TEXT, column_name TEXT, data_type TEXT,
  data_length INTEGER, data_precision INTEGER, data_scale INTEGER,
  nullable TEXT, column_id INTEGER,
  PRIMARY KEY (owner, table_name, column_name)
);
CREATE INDEX idx_schema_table ON schema_columns(table_name);
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT);
"""

COLUMNS_SQL = META["columns"].format(tables=",".join("'" + t + "'" for t in TABLES))
CODES_SQL = META["codes"].format(code_types=",".join("'" + t + "'" for t in CODE_TYPES))


def _write_atomic(path: Path, writer) -> None:
    tmp = path.with_name(path.name + ".tmp")
    tmp.unlink(missing_ok=True)
    try:
        writer(tmp)
        os.replace(tmp, path)
    except Exception:
        tmp.unlink(missing_ok=True)
        raise


def sync_codes(conn, path: Path) -> int:
    rows = db.query(conn, CODES_SQL)
    codes: dict[str, dict[str, str]] = {}
    for r in rows:
        codes.setdefault(r["code_type"], {})[r["code"].strip()] = (r["code_name"] or "").strip()
    payload = {
        "updated_at": datetime.now().isoformat(timespec="seconds"),
        "env": db.load_env()["env"],
        "source": "ICIS_PRD.LDCode",
        "codes": codes,
    }

    def _w(tmp: Path):
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    _write_atomic(path, _w)
    return sum(len(v) for v in codes.values())


def sync_schema(conn, path: Path) -> int:
    rows = db.query(conn, COLUMNS_SQL)
    env = db.load_env()

    def _w(tmp: Path):
        lite = sqlite3.connect(tmp)
        try:
            lite.executescript(SCHEMA)
            cols = list(rows[0].keys()) if rows else []
            if cols:
                ph = ",".join("?" for _ in cols)
                lite.executemany(
                    f"INSERT OR REPLACE INTO schema_columns ({','.join(cols)}) VALUES ({ph})",
                    [[scalar(r[c]) for c in cols] for r in rows],
                )
            meta = {
                "env": env["env"],
                "synced_at": datetime.now().isoformat(timespec="seconds"),
                "source": env["soap_url"],
                "tables": ",".join(TABLES),
            }
            lite.executemany("INSERT OR REPLACE INTO meta(key,value) VALUES (?,?)", list(meta.items()))
            lite.commit()
        finally:
            lite.close()

    _write_atomic(path, _w)
    return len(rows)


def main():
    started = time.time()
    conn = db.connect(240)
    try:
        n_cols = sync_schema(conn, DB_PATH)
        n_codes = sync_codes(conn, CODES_PATH)
    finally:
        conn.close()
    print(f"[OK] schema: {n_cols} columns / {len(TABLES)} tables -> {DB_PATH}")
    print(f"[OK] codes: {n_codes} values ({len(CODE_TYPES)} code types) -> {CODES_PATH}")
    print(f"[DONE] {time.time() - started:.2f}s")


if __name__ == "__main__":
    main()
