#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""SQL 配置仓库：业务 SQL 一律放 config/queries.json，Python 只负责取用/绑定/编排。

结构：
  product  产品建模的 9 条固定 SQL
  search   产品检索的基础 SQL（{where}/{limit} 由调用方安全填充）
  rules    规则/核保排查的固定 SQL
"""
from __future__ import annotations

import json
from pathlib import Path

import diag

SKILL_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = SKILL_ROOT / "config" / "queries.json"
_CACHE: dict | None = None


def load() -> dict:
    global _CACHE
    if _CACHE is None:
        try:
            data = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
        except Exception as e:
            diag.fail("sql_store.load", e, f"读取 {CONFIG_PATH} 失败")
        for key in ("product", "search", "rules"):
            if key not in data:
                raise RuntimeError(f"sql_store.load: {CONFIG_PATH} 缺少 '{key}'")
        _CACHE = data
    return _CACHE


def product() -> dict:
    return load()["product"]


def search() -> dict:
    return load()["search"]


def rule(name: str) -> str:
    rules = load()["rules"]
    if name not in rules:
        raise RuntimeError(f"sql_store.rule: 未配置规则 SQL '{name}'；已有：{', '.join(sorted(rules))}")
    return rules[name]
