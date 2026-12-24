#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""运行时 SQLite 结构：唯一来源是 config/model_schema.json。

这里只描述“单产品内存表”的结构，不含任何产品数据；
产品数据由 live_catalog.load_product() 按当前环境实时查 DBX 后装入。
"""
from __future__ import annotations

import json
from datetime import datetime
from decimal import Decimal
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = SKILL_ROOT / "config" / "model_schema.json"
_MODEL = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))


def tables() -> dict:
    return _MODEL["tables"]


def columns(table: str) -> list[str]:
    if table not in tables():
        raise KeyError(f"model_schema.json 未定义表: {table}")
    return [c[0] for c in tables()[table]["columns"]]


def _ddl() -> str:
    parts: list[str] = []
    for table in tables():
        parts.append(f"DROP TABLE IF EXISTS {table};")
    for table, spec in tables().items():
        cols = ", ".join(f"{name} {ctype}" for name, ctype in spec["columns"])
        pk = spec.get("primary_key") or []
        if pk:
            cols += ", PRIMARY KEY (" + ", ".join(pk) + ")"
        parts.append(f"CREATE TABLE {table} ({cols});")
        for idx, cols_idx in enumerate(spec.get("indexes") or []):
            parts.append(f"CREATE INDEX idx_{table}_{idx} ON {table}({', '.join(cols_idx)});")
    return "\n".join(parts)


RUNTIME_SCHEMA = _ddl()


def validate_rows(table: str, rows: list[dict]) -> None:
    """实时查询列必须和 model_schema 完全一致，防止 queries.json 与内存表漂移。"""
    if not rows:
        return
    expected = set(columns(table))
    actual = set(rows[0].keys())
    missing = expected - actual
    extra = actual - expected
    if missing or extra:
        raise RuntimeError(
            f"model_schema 漂移: {table} 缺列={sorted(missing)} 多列={sorted(extra)}"
        )


def scalar(v):
    """Oracle 值 → SQLite 可存值。"""
    if isinstance(v, Decimal):
        return float(v)
    if isinstance(v, datetime):
        return v.isoformat(sep=" ")
    if isinstance(v, (bytes, bytearray)):
        return v.decode("utf-8", "replace")
    return v
