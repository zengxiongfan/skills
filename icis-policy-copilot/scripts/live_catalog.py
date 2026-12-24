#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""产品配置一律按当前环境（UAT/SIT，经 DBX）实时查；本地不再保存产品快照。

- 分类口径（重疾/医疗/年金…）固化在 config/domains.json；
- 单产品查询结果装进内存 SQLite，复用 catalog.build_spec 的编译逻辑；
- 实时查询失败直接报错，不静默退回本地旧数据（本地只有表结构和码值）。
"""
from __future__ import annotations

import sqlite3
from datetime import date

import catalog
import db
import diag
import domains
import sql_store
from runtime_schema import RUNTIME_SCHEMA, scalar, validate_rows

PRODUCT_QUERIES = sql_store.product()
SEARCH_QUERIES = sql_store.search()
LIVE_HINT = "实时查询失败；本地不再保存产品快照，请检查网络/VPN、DBX 连接和 config/env.json"


def today() -> str:
    return date.today().isoformat()


def _insert(conn: sqlite3.Connection, table: str, rows: list[dict]):
    if not rows:
        return
    validate_rows(table, rows)
    cols = list(rows[0].keys())
    ph = ",".join("?" for _ in cols)
    sql = f"INSERT OR REPLACE INTO {table} ({','.join(cols)}) VALUES ({ph})"
    conn.executemany(sql, [[scalar(r[c]) for c in cols] for r in rows])


def load_product(risk_code: str, timeout: int = 60, conn=None) -> sqlite3.Connection:
    """把一个产品的相关配置实时装进内存 SQLite；失败即抛，不回退。

    conn 由调用方传入时复用该连接（批量场景减少连接数），此时不负责关闭。
    """
    mem = sqlite3.connect(":memory:")
    mem.row_factory = sqlite3.Row
    try:
        mem.executescript(RUNTIME_SCHEMA)
        owns_conn = conn is None
        o = conn if conn is not None else db.connect(timeout)
        try:
            for table, sql in PRODUCT_QUERIES.items():
                _insert(mem, table, db.query(o, sql, {"risk_code": risk_code}))
            if not db.query(o, SEARCH_QUERIES["product_exists"], {"risk_code": risk_code}):
                raise ValueError(f"产品不存在: {risk_code}")
        finally:
            if owns_conn:
                o.close()
        mem.commit()
        return mem
    except Exception:
        mem.close()
        raise


def build_spec(risk_code: str, plan_code: str | None = None, date_str: str | None = None,
               conn=None) -> dict:
    try:
        mem = load_product(risk_code, conn=conn)
    except ValueError:
        raise
    except Exception as e:  # 连接/查询失败：带上下文抛出，不降级
        diag.fail("live_catalog.load_product", e, LIVE_HINT)
    try:
        spec = catalog.build_spec(mem, risk_code, plan_code, date_str or today())
        spec["_source"] = "live"
        return spec
    finally:
        mem.close()


def search_products(category: str | None = None, keyword: str | None = None,
                    active_on: str | None = today(), limit: int = 200) -> list[dict]:
    """按业务口径实时检索主险；category 为空 = 全部。active_on=None 表示不限销售期。"""
    domain = domains.resolve(category)
    where, params = domains.where_sql(domain)
    if keyword:
        where.append("(r.RiskCode LIKE :kw OR r.RiskName LIKE :kw)")
        params["kw"] = f"%{keyword}%"
    if active_on:
        where.append("(a.StartDate IS NULL OR a.StartDate <= TO_DATE(:active_on,'YYYY-MM-DD'))")
        where.append("(a.EndDate IS NULL OR a.EndDate >= TO_DATE(:active_on,'YYYY-MM-DD'))")
        params["active_on"] = active_on
    sql = SEARCH_QUERIES["products"].format(where=" AND ".join(where), limit=int(limit))
    o = None
    try:
        o = db.connect(60)
        return db.query(o, sql, params)
    except Exception as e:
        diag.fail("live_catalog.search_products", e, LIVE_HINT)
    finally:
        if o is not None:
            o.close()


def get_plans(risk_code: str) -> list[dict]:
    o = None
    try:
        o = db.connect(60)
        if not db.query(o, SEARCH_QUERIES["product_exists"], {"risk_code": risk_code}):
            raise ValueError(f"产品不存在: {risk_code}")
        return db.query(o, PRODUCT_QUERIES["plans"], {"risk_code": risk_code})
    except ValueError:
        raise
    except Exception as e:
        diag.fail("live_catalog.get_plans", e, LIVE_HINT)
    finally:
        if o is not None:
            o.close()
