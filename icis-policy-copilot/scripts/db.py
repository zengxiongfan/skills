#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""数据库访问：按项目 DBX MCP 连接执行只读查询。

技能不保存数据库密码；连接 ID、database（schema）和只读 scope 全部来自
项目 `.mcp.json` 与 `config/env.json`。SQL 发往 DBX 前会做两件事：
1. 单表 SQL 列名校验（`data/schema_<env>.db`）；
2. 把 `:name` 参数安全渲染成 Oracle 字面量（DBX 查询工具不接受绑定参数）。
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import sqlite3
import time
from pathlib import Path
from typing import Any

import dbx_client

SKILL_ROOT = Path(__file__).resolve().parent.parent


def load_env() -> dict[str, Any]:
    """读 config/env.json；环境名对齐项目 UAT/SIT，兼容旧别名 UAT3。"""
    with open(SKILL_ROOT / "config" / "env.json", encoding="utf-8") as f:
        raw = json.load(f)
    envs = raw.get("environments")
    if not envs:
        raise RuntimeError("config/env.json 缺少 environments 段")
    name = os.environ.get("ICIS_ENV") or raw.get("env")
    if not name:
        raise RuntimeError(
            "config/env.json 未指名当前环境（缺 \"env\" 键）；可选环境: "
            + ", ".join(sorted(envs))
        )
    aliases = raw.get("env_aliases") or {}
    name = aliases.get(name, name)
    allowed = raw.get("allowed_envs")
    if allowed and name not in allowed:
        raise RuntimeError(f"环境 {name!r} 不在 allowed_envs={allowed} 中（本技能只允许 UAT/SIT）")
    if name not in envs:
        raise RuntimeError(f"环境 {name!r} 不在 config/env.json 的 environments 里；可选: {', '.join(sorted(envs))}")
    merged = {k: v for k, v in raw.items() if k not in ("environments", "env_aliases", "allowed_envs")}
    merged.update(envs[name])
    merged["env"] = name
    missing = [k for k in ("connection_id", "database", "soap_url") if not merged.get(k)]
    if missing:
        raise RuntimeError(
            f"环境 {name!r} 未配置 {', '.join(missing)}；先在 config/env.json 补全"
        )
    merged.setdefault("system", "ICIS")
    return merged


def source_info(env: dict[str, Any] | None = None) -> dict[str, Any]:
    """数据类结论的出处：环境 + 系统 + schema + 连接 + 时间。"""
    env = env or load_env()
    return {
        "env": env["env"],
        "system": env.get("system", "ICIS"),
        "schema": env["database"],
        "connection_id": env.get("connection_id"),
        "connection_name": env.get("connection_name"),
        "at": dt.datetime.now().isoformat(timespec="seconds"),
    }


def schema_db_path(env_name: str | None = None) -> Path:
    env_name = env_name or load_env()["env"]
    return SKILL_ROOT / "data" / f"schema_{env_name.lower()}.db"


def codes_path(env_name: str | None = None) -> Path:
    env_name = env_name or load_env()["env"]
    return SKILL_ROOT / "config" / f"codes_{env_name.lower()}.json"


_CLIENTS: dict[tuple[str, str, str], dbx_client.DBXClient] = {}


def _client(env: dict[str, Any]) -> dbx_client.DBXClient:
    cfg = env.get("dbx") or {}
    mcp_config = os.environ.get("ZSXN_MCP_CONFIG") or cfg.get("mcp_config")
    if not mcp_config:
        raise RuntimeError("config/env.json 缺少 dbx.mcp_config（项目 .mcp.json 路径）")
    key = (mcp_config, cfg.get("server", "dbx"), cfg.get("query_tool", "dbx_query"))
    if key not in _CLIENTS:
        _CLIENTS[key] = dbx_client.DBXClient(*key)
    return _CLIENTS[key]


class DBXConnection:
    """轻量连接对象：只承载当前环境的目标连接，`.close()` 为无操作（客户端进程复用）。"""

    def __init__(self, env: dict[str, Any], timeout_s: int = 180):
        self.env_name = env["env"]
        self.system = env.get("system", "ICIS")
        self.connection_id = env["connection_id"]
        self.connection_name = env.get("connection_name")
        self.database = env["database"]
        self.timeout_s = timeout_s
        self.closed = False

    def close(self) -> None:
        self.closed = True

    def __repr__(self) -> str:
        return (f"DBXConnection(env={self.env_name!r}, connection={self.connection_name!r}, "
                f"database={self.database!r})")


def connect(timeout_s: int = 180) -> DBXConnection:
    env = load_env()
    return DBXConnection(env, timeout_s)


AUDIT: list[dict[str, Any]] = []


def audit_trail() -> list[dict[str, Any]]:
    """本次进程内通过 DBX 执行的查询清单（供回答附 dbx 执行清单）。"""
    return [dict(x) for x in AUDIT]


def query(conn, sql: str, params: list | dict | None = None) -> list[dict]:
    check_sql(sql)
    if not isinstance(conn, DBXConnection):
        raise TypeError(f"db.query 只支持 DBXConnection（当前: {type(conn).__name__}）")
    env = load_env()
    if env["env"] != conn.env_name or env["connection_id"] != conn.connection_id:
        raise RuntimeError("连接与当前 config/env.json 环境不一致；请重新 connect 后再查")
    rendered = render_sql(sql, params).strip()
    started = time.monotonic()
    entry = {
        "env": conn.env_name,
        "system": conn.system,
        "connection_name": conn.connection_name,
        "connection_id": conn.connection_id,
        "database": conn.database,
        "sql": rendered,
    }
    try:
        rows = _client(env).query(conn.connection_id, conn.database, rendered, conn.timeout_s)
    except Exception as exc:
        entry.update({"rows": 0, "ms": round((time.monotonic() - started) * 1000),
                      "error": str(exc).splitlines()[0][:300]})
        AUDIT.append(entry)
        raise
    out = [{str(k).lower(): _norm(v) for k, v in row.items()} for row in rows]
    entry.update({"rows": len(out), "ms": round((time.monotonic() - started) * 1000)})
    AUDIT.append(entry)
    return out


def one(conn, sql: str, params: list | dict | None = None) -> dict | None:
    rows = query(conn, sql, params)
    return rows[0] if rows else None


_SCHEMA_COLUMNS: dict[str, dict[str, set[str]]] = {}


class SqlColumnError(RuntimeError):
    """SQL 引用了本地结构知识里不存在的列。

    在发往 Oracle 之前拦下，并指出该列真正属于哪张表，避免再靠 ORA-00904 试错。
    """

    def __init__(self, column: str, table: str, exists_in: list[str],
                 similar: list[str], sql: str):
        self.column = column
        self.table = table
        self.exists_in = exists_in
        self.similar = similar
        self.sql = sql
        msg = f"列名错误: {column} 不在 {table}"
        if exists_in:
            msg += f"；该列存在于: {', '.join(exists_in)}"
        if similar:
            msg += f"；{table} 里相近的列: {', '.join(similar)}"
        msg += f"\nSQL: {' '.join(sql.split())[:200]}"
        super().__init__(msg)


def schema_columns(env_name: str | None = None) -> dict[str, set[str]]:
    """本地结构知识（data/schema_<env>.db，由 `policy.py sync` 按环境生成）。"""
    env_name = (env_name or load_env()["env"]).upper()
    if env_name in _SCHEMA_COLUMNS:
        return _SCHEMA_COLUMNS[env_name]
    path = schema_db_path(env_name)
    cols: dict[str, set[str]] = {}
    if path.exists():
        con = sqlite3.connect(path)
        try:
            for table, name in con.execute("SELECT table_name, column_name FROM schema_columns"):
                cols.setdefault(str(table).upper(), set()).add(str(name).upper())
        finally:
            con.close()
    _SCHEMA_COLUMNS[env_name] = cols
    return cols


def _tables_with_column(column: str) -> list[str]:
    up = column.upper()
    return sorted(t for t, cols in schema_columns().items() if up in cols)


def _similar_columns(table: str, column: str, limit: int = 5) -> list[str]:
    up = column.upper()
    hits = [c for c in schema_columns().get(table, set()) if up in c or c in up]
    return sorted(hits)[:limit]


def _norm(v):
    if hasattr(v, "isoformat"):
        try:
            return v.isoformat(sep=" ")
        except TypeError:
            # 仅 date 对象不支持 sep 参数；属于输出格式兼容，不是吞业务异常
            return v.isoformat()
    if isinstance(v, bytes):
        return v.decode("utf-8", "replace")
    return v


def _split_select_list(body: str) -> list[str]:
    parts, depth, cur = [], 0, []
    for ch in body:
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth -= 1
        if ch == "," and depth == 0:
            parts.append("".join(cur))
            cur = []
        else:
            cur.append(ch)
    parts.append("".join(cur))
    return parts


def _bare_column(expr: str) -> str | None:
    """只认“裸列名/列名 别名”，函数、表达式、字面量一律放过。"""
    e = re.sub(r"^distinct\s+", "", expr.strip(), flags=re.I)
    e = re.sub(r"\s+as\s+\w+$", "", e, flags=re.I)
    tokens = e.split()
    if len(tokens) == 2 and _IDENT.match(tokens[0]) and _IDENT.match(tokens[1]):
        e = tokens[0]
    elif len(tokens) != 1:
        return None
    return e if _IDENT.match(e) else None


_IDENT = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")


def check_sql(sql: str) -> None:
    """单表 SQL 发库前校验列名；多表 JOIN、子查询、未知表跳过，交给 Oracle 兜底。"""
    tables = re.findall(r"\bfrom\s+([A-Za-z0-9_.]+)", sql, re.I)
    if len(tables) != 1 or re.search(r"\bjoin\b", sql, re.I):
        return
    table = tables[0].split(".")[-1].upper()
    known = schema_columns().get(table)
    if not known:
        return
    m = re.search(r"\bselect\b(.*?)\bfrom\b", sql, re.I | re.S)
    if not m or "*" in m.group(1):
        return
    for expr in _split_select_list(m.group(1)):
        col = _bare_column(expr)
        if col and col.upper() not in known:
            raise SqlColumnError(col, table, _tables_with_column(col),
                                 _similar_columns(table, col), sql)


def _scan_placeholders(sql: str) -> list[tuple[int, int, str]]:
    """扫描字符串/引号/注释之外的 `:name` 占位符，返回 (start, end, name)。"""
    out: list[tuple[int, int, str]] = []
    i, n = 0, len(sql)
    while i < n:
        ch = sql[i]
        if ch == "'":
            i += 1
            while i < n:
                if sql[i] == "'":
                    if i + 1 < n and sql[i + 1] == "'":
                        i += 2
                        continue
                    i += 1
                    break
                i += 1
            continue
        if ch == '"':
            i += 1
            while i < n:
                if sql[i] == '"':
                    i += 1
                    break
                i += 1
            continue
        if ch == "-" and i + 1 < n and sql[i + 1] == "-":
            j = sql.find("\n", i + 2)
            i = n if j < 0 else j + 1
            continue
        if ch == "/" and i + 1 < n and sql[i + 1] == "*":
            j = sql.find("*/", i + 2)
            i = n if j < 0 else j + 2
            continue
        if ch == ":" and (i == 0 or sql[i - 1] != ":"):
            m = re.match(r":([A-Za-z_][A-Za-z0-9_]*)", sql[i:])
            if m:
                out.append((i, i + m.end(), m.group(1)))
                i += m.end()
                continue
        i += 1
    return out


def _literal(value: Any) -> str:
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, bytes):
        value = value.decode("utf-8", "replace")
    if isinstance(value, dt.datetime):
        return "TIMESTAMP '" + value.isoformat(sep=" ") + "'"
    if isinstance(value, dt.date):
        return "DATE '" + value.isoformat() + "'"
    text = str(value)
    if "\x00" in text:
        raise ValueError("SQL 参数包含 NUL 字符")
    return "'" + text.replace("'", "''") + "'"


def bind_params(sql: str, params: list | dict | None) -> dict[str, Any]:
    spans = _scan_placeholders(sql)
    names = list(dict.fromkeys(name for _, _, name in spans))
    if isinstance(params, dict):
        out = {}
        for name in names:
            if name in params:
                out[name] = params[name]
            elif name.lower() in params:
                out[name] = params[name.lower()]
            else:
                raise ValueError(f"SQL 参数缺少 :{name}")
        return out
    if isinstance(params, (list, tuple)):
        if len(params) != len(names):
            raise ValueError(
                f"SQL 位置参数数量不匹配：占位符 {len(names)} 个（{', '.join(names)}），"
                f"传入 {len(params)} 个"
            )
        return dict(zip(names, params))
    if params in (None, []):
        if names:
            raise ValueError(f"SQL 有未绑定参数: {', '.join(names)}")
        return {}
    raise TypeError(f"不支持的 SQL 参数类型: {type(params).__name__}")


def render_sql(sql: str, params: list | dict | None = None) -> str:
    """把 `:name` 占位符渲染为 Oracle 字面量（DBX 查询工具无 params 参数）。"""
    spans = _scan_placeholders(sql)
    values = bind_params(sql, params)
    if not spans:
        return sql
    parts, last = [], 0
    for start, end, name in spans:
        parts.append(sql[last:start])
        parts.append(_literal(values[name]))
        last = end
    parts.append(sql[last:])
    return "".join(parts)
