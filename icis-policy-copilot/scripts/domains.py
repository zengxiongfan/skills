#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""业务口径（重疾/医疗/年金…）→ 表/列/码值 的解析器。

知识只固化在 config/domains.json：分类名、别名、对应列、码值。
产品数据不落本地，运行时拼 SQL 按当前环境查 DBX。

用法：
    import domains
    d = domains.resolve("重疾")
    where, params = domains.where_sql(d)
"""
from __future__ import annotations

import json
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = SKILL_ROOT / "config" / "domains.json"


def load() -> dict:
    with open(CONFIG_PATH, encoding="utf-8") as f:
        return json.load(f)


def list_names() -> list[str]:
    return [d["name"] for d in load()["domains"]]


def resolve(name: str | None) -> dict | None:
    """分类名/别名 → domain 定义；找不到抛 ValueError（附可选列表），不静默全表。"""
    if not name:
        return None
    cfg = load()
    key = name.strip()
    for d in cfg["domains"]:
        if key == d["name"]:
            return d
    for d in cfg["domains"]:
        if key in (d.get("aliases") or []):
            return d
    for d in cfg["domains"]:
        if key in d["name"] or d["name"] in key:
            return d
    raise ValueError(f"未知分类: {name}；可选: {', '.join(list_names())}")


def classify(risk_type: str | None, risk_type1: str | None) -> str | None:
    """把 (RiskType, RiskType1) 反查成业务口径名，供覆盖矩阵按大类统计。

    命中多个时取“最具体”的：条件数多优先；RiskType1 条件优先于 RiskType；
    单值条件优先于多值条件；仍相同按配置顺序取先定义的。
    """
    rt = (risk_type or "").strip()
    rt1 = (risk_type1 or "").strip()
    best: str | None = None
    best_score = None
    for order, domain in enumerate(load()["domains"]):
        conditions = domain.get("where") or []
        if not conditions:
            continue
        values = 0
        only_risk_type1 = True
        matched = True
        for cond in conditions:
            column = cond["column"]
            if column == "RiskType":
                actual = rt
                only_risk_type1 = False
            elif column == "RiskType1":
                actual = rt1
            else:
                matched = False
                break
            allowed = [str(v).strip() for v in (cond.get("values") or [cond.get("value")])]
            values += len(allowed)
            if actual not in allowed:
                matched = False
                break
        if not matched:
            continue
        score = (len(conditions), 1 if only_risk_type1 else 0, -values, -order)
        if best_score is None or score > best_score:
            best, best_score = domain["name"], score
    return best


def where_sql(domain: dict | None, alias: str = "a", main_risk_only: bool = True) -> tuple[list[str], dict]:
    """返回 (SQL 片段列表, 命名参数)。列名来自配置，不接受外部拼字符串。"""
    cfg = load()
    clauses: list[str] = []
    params: dict = {}
    if main_risk_only:
        rule = cfg.get("main_risk_only") or {}
        col = rule.get("column", "SubRiskFlag")
        clauses.append(f"({alias}.{col} IS NULL OR TRIM({alias}.{col}) <> :sub_flag)")
        params["sub_flag"] = rule.get("exclude", "S")
    if not domain:
        return clauses, params
    for i, cond in enumerate(domain["where"]):
        col = f"{alias}.{cond['column']}"
        if "values" in cond:
            keys = []
            for j, v in enumerate(cond["values"]):
                k = f"d{i}_{j}"
                keys.append(f":{k}")
                params[k] = v
            clauses.append(f"TRIM({col}) IN ({', '.join(keys)})")
        else:
            k = f"d{i}"
            clauses.append(f"TRIM({col}) = :{k}")
            params[k] = cond["value"]
    return clauses, params


def describe(name: str | None) -> str:
    d = resolve(name)
    if not d:
        return "全部主险"
    parts = []
    for c in d["where"]:
        vals = c.get("values") or [c["value"]]
        parts.append(f"{c['column']}={'/'.join(vals)}")
    return f"{d['name']}({d.get('code_name') or ''}) = {', '.join(parts)}"
