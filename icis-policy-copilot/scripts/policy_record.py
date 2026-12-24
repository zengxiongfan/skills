#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""一张保单的落库字段视图：LCCont + LCPol，含红利/期限/状态，码值自动翻译。

存在的理由：造完单要回答“这单的险种/红利领取方式/期限到底是什么”时，
不应该现场手写 SQL。2026-11-10 一次临时查询把 LCPol 的列名写进 LCCont，
连报 3 次 ORA-00904（PAYYEARS / BONUSMAN / RISKCODE），造单 7.8 秒、
核验花了三分多钟。本模块把它固化成一条命令：

    python scripts/policy.py show --cont-no P00025099048
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import db
import sql_store

SKILL_ROOT = Path(__file__).resolve().parent.parent

# 码值翻译只用当前环境 config/codes_<env>.json（sync 从 LDCode 同步），缺失时原样输出，不猜
_CODE_TYPES = ("bonusgetmode", "payintv", "sex", "pd_risktype1")


def _codes() -> dict[str, dict[str, str]]:
    path = db.codes_path()
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding="utf-8")).get("codes", {})


def _decode(codes: dict, code_type: str, value: Any) -> str:
    if value is None or str(value).strip() == "":
        return "(空)"
    codes_for_type = codes.get(code_type) or {}
    name = codes_for_type.get(str(value).strip())
    return f"{name}（{value}）" if name else f"{value}(码值未收录 {code_type})"


_PERIOD_UNITS = {"Y": "年", "M": "月", "D": "天", "A": "岁", "C": "周岁"}


def _period(years: Any, flag: Any) -> str:
    if years is None or str(years).strip() == "":
        return "-"
    return f"{years}{_PERIOD_UNITS.get(str(flag or '').upper().strip(), str(flag or ''))}"


def _money(value: Any) -> str:
    if value is None or str(value).strip() == "":
        return "-"
    try:
        return f"{float(value):,.0f}"
    except (TypeError, ValueError):
        return str(value)


def _day(value: Any) -> str:
    return str(value or "")[:10] or "-"


def _raw(value: Any) -> str:
    return "(空)" if value is None or str(value).strip() == "" else str(value)


def _sex_name(codes: dict, value: Any) -> str:
    name = (codes.get("sex") or {}).get(str(value).strip())
    return name or f"{value}(码值未收录 sex)"


def load(cont_no: str | None = None, prt_no: str | None = None) -> dict:
    if not cont_no and not prt_no:
        raise ValueError("需要 --cont-no 或 --prt-no")
    sql = sql_store.load()["record"]
    conn = db.connect()
    try:
        cont = db.one(conn, sql["cont"] if cont_no else sql["cont_by_prt"],
                      [cont_no or prt_no])
        if not cont:
            return {"cont": None, "policies": []}
        pols = db.query(conn, sql["pol"] if cont_no else sql["pol_by_prt"],
                        [cont.get("contno")])
    finally:
        conn.close()
    return {"cont": cont, "policies": pols}


def format_record(rec: dict) -> str:
    cont = rec.get("cont")
    src = rec.get("source")
    src_line = []
    if isinstance(src, dict):
        src_line = [f"环境：{src.get('env', '-')} / 系统：{src.get('system', 'ICIS')} / "
                    f"schema：{src.get('schema', '-')} / 查询时间：{src.get('at', '-')}"]
    if not cont:
        return ("\n".join(src_line + ["未查到该保单（检查保单号/投保单号，或是否发到别的环境）"]))
    codes = _codes()
    lines = src_line + [
        f"保单 {cont['contno']} / 投保单 {cont['prtno']}",
        f"状态 AppFlag={cont['appflag']} / UWFlag={cont['uwflag']}   生效 {_day(cont['cvalidate'])}",
        f"投保人 {cont['appnt_name']}（{_sex_name(codes, cont['appnt_sex'])}，{_day(cont['appnt_birthday'])}）"
        f"   被保人 {cont['insured_name']}（{_sex_name(codes, cont['insured_sex'])}，{_day(cont['insured_birthday'])}）",
        f"保费 {_money(cont['prem'])} / 保额 {_money(cont['amnt'])} / 累计保费 {_money(cont['sumprem'])}"
        f"   缴费方式 {_decode(codes, 'payintv', cont['payintv'])}",
    ]
    for p in rec.get("policies") or []:
        period = _period(p.get("insu_year"), p.get("insu_year_flag"))
        pay_period = _period(p.get("pay_end_year"), p.get("pay_end_year_flag"))
        lines.append(
            f"险种 {p['risk_code']}   保额 {_money(p['amnt'])} / 保费 {_money(p['prem'])}"
            f"   保险期间 {period}，缴费期 {pay_period}，缴费方式 {_decode(codes, 'payintv', p['payintv'])}"
        )
        if p.get("get_start_date") or p.get("get_period"):
            lines.append(
                f"领取 起领日 {_day(p.get('get_start_date'))}"
                f"   领取期间 {_period(p.get('get_period'), p.get('get_period_flag'))}"
            )
        if p.get("bonus_get_mode") is not None or p.get("bonus_man") is not None:
            lines.append(
                f"红利 领取方式 {_decode(codes, 'bonusgetmode', p.get('bonus_get_mode'))}"
                f"   领取人 {_raw(p.get('bonus_man'))}"
            )
        lines.append(f"期末 {_day(p.get('end_date'))}   AppFlag={p.get('appflag')}")
    return "\n".join(lines)
