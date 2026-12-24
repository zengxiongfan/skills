#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""发送前预检：年龄、销售区间、保额/保费限额。

只做本地判断，不连接核心；锁定字段返回确认，未锁定的生成字段可直接修正。
年龄按 CValiDate 计算（与核心一致），支持 birthday / age_days 精确日龄边界。
"""
from __future__ import annotations

import datetime as dt

import data_factory
from people import policy_ref_date


def locked(intent: dict, key: str) -> bool:
    return bool((intent.get("locked") or {}).get(key))


def ask(intent: dict, key: str, reason: str) -> dict:
    return {
        "ok": False,
        "need_confirm": True,
        "key": key,
        "message": f"需要确认：{reason}（用户锁定字段：{key}）",
        "attempt_log": intent.get("_attempt_log", []),
    }


def _effective_age(src: dict, ref_date: str | None) -> int | None:
    """从 birth/age_days/age 推导客户周岁；生日优先（核心按生日算）。"""
    src = src or {}
    ref = ref_date or dt.date.today().isoformat()
    birthday = src.get("birthday")
    if birthday:
        try:
            return data_factory.age_on(str(birthday)[:10], ref)
        except ValueError:
            return None
    age_days = src.get("age_days")
    if age_days is not None:
        try:
            days = int(age_days)
            birth = (dt.date.fromisoformat(ref) - dt.timedelta(days=days)).isoformat()
            return data_factory.age_on(birth, ref)
        except (TypeError, ValueError):
            return None
    id_no = src.get("id_no")
    id_type = src.get("id_type") or "I"
    if id_no and id_type == "I":
        parsed = data_factory.parse_id(str(id_no))
        if parsed:
            return data_factory.age_on(parsed[0], ref)
    age = src.get("age")
    if age is None:
        return None
    try:
        return int(age)
    except (TypeError, ValueError):
        return None


def _age_bounds_check(intent: dict, spec: dict, age, lo, hi, key: str,
                      label: str, derived_from: str | None = None) -> dict | None:
    """返回阻塞结果（ask/switch_product）或 None 表示通过（生成字段可能已夹紧）。"""
    if age is None:
        return None
    lo_int = None if lo is None else int(lo)
    hi_int = None if hi is None or int(hi) >= 1000 else int(hi)
    low_bad = lo_int is not None and age < lo_int
    high_bad = hi_int is not None and age > hi_int
    if not (low_bad or high_bad):
        return None
    bound_msg = (f"{label}最低投保年龄 {lo_int}" if low_bad and lo_int is not None
                 else f"{label}最高投保年龄 {hi_int}")
    is_locked = bool(locked(intent, key) or (derived_from and locked(intent, derived_from)))
    if is_locked or derived_from:
        if not locked(intent, "product"):
            return {"ok": False, "switch_product": True, "key": key,
                    "message": f"{bound_msg}，换下一个产品"}
        return ask(intent, key, f"{bound_msg}（当前 {age} 岁）")
    # 生成的年龄字段：直接夹到合法区间
    new_age = lo_int if low_bad and lo_int is not None else hi_int
    if key in ("age", "insured_age", "appnt_age"):
        intent[key] = int(new_age)
    return None


def preflight(intent: dict, spec: dict) -> dict:
    """发送前用本地限额/销售区间做一次校验；生成字段可直接改，锁定字段返回确认。"""
    product = spec["product"]
    lo_age = product.get("min_insured_age")
    hi_age = product.get("max_insured_age")
    ref_date = policy_ref_date(intent, spec)

    # 新多被保人路径：逐个被保人核对年龄
    insureds = intent.get("insureds")
    if isinstance(insureds, list) and insureds:
        for idx, ins in enumerate(insureds, 1):
            derived = None
            if ins.get("birthday"):
                derived = "birthday"
            elif ins.get("age_days") is not None:
                derived = "age_days"
            age = _effective_age(ins, ref_date)
            res = _age_bounds_check(intent, spec, age, lo_age, hi_age,
                                    f"insureds[{idx}].age", f"被保人{idx}", derived)
            if res:
                return res
        appnt = intent.get("appnt")
        if isinstance(appnt, dict):
            alo = product.get("min_appnt_age")
            ahi = product.get("max_appnt_age")
            derived = "birthday" if appnt.get("birthday") else (
                "age_days" if appnt.get("age_days") is not None else None)
            age = _effective_age(appnt, ref_date)
            res = _age_bounds_check(intent, spec, age, alo, ahi,
                                    "appnt.age", "投保人", derived)
            if res:
                return res
        elif (intent.get("appnt_age") is not None or intent.get("appnt_birthday") is not None
              or intent.get("appnt_age_days") is not None):
            appnt_age = intent.get("appnt_age")
            appnt_bday = intent.get("appnt_birthday")
            appnt_days = intent.get("appnt_age_days")
            appnt_derived = None
            if appnt_bday is not None:
                appnt_age = _effective_age({"birthday": appnt_bday}, ref_date)
                appnt_derived = "appnt_birthday"
            elif appnt_days is not None:
                appnt_age = _effective_age({"age_days": appnt_days}, ref_date)
                appnt_derived = "appnt_age_days"
            if appnt_age is not None:
                alo = product.get("min_appnt_age")
                ahi = product.get("max_appnt_age")
                res = _age_bounds_check(intent, spec, int(appnt_age), alo, ahi,
                                        "appnt_age", "投保人", appnt_derived)
                if res:
                    return res
    else:
        # 旧单被保人参数：生日/日龄优先（政策文件里的 --birthday 路径）
        age_key = "insured_age" if intent.get("insured_age") is not None else (
            "appnt_age" if intent.get("appnt_age") is not None else "age")
        bday = intent.get("insured_birthday") or intent.get("birthday")
        age_days = intent.get("insured_age_days")
        if age_days is None and intent.get("age_days") is not None:
            age_days = intent.get("age_days")
        derived = None
        if bday is not None:
            age = _effective_age({"birthday": bday}, ref_date)
            derived = "insured_birthday" if intent.get("insured_birthday") is not None else "birthday"
        elif age_days is not None:
            age = _effective_age({"age_days": age_days}, ref_date)
            derived = "insured_age_days" if intent.get("insured_age_days") is not None else "age_days"
        else:
            age = intent.get(age_key)
        res = _age_bounds_check(intent, spec, age, lo_age, hi_age, age_key, "被保人", derived)
        if res:
            return res

        appnt_age = intent.get("appnt_age")
        appnt_bday = intent.get("appnt_birthday")
        appnt_days = intent.get("appnt_age_days")
        appnt_derived = None
        if appnt_bday is not None:
            appnt_age = _effective_age({"birthday": appnt_bday}, ref_date)
            appnt_derived = "appnt_birthday"
        elif appnt_days is not None:
            appnt_age = _effective_age({"age_days": appnt_days}, ref_date)
            appnt_derived = "appnt_age_days"
        if appnt_age is not None:
            alo = product.get("min_appnt_age")
            ahi = product.get("max_appnt_age")
            res = _age_bounds_check(intent, spec, int(appnt_age), alo, ahi,
                                    "appnt_age", "投保人", appnt_derived)
            if res:
                return res

    date = intent.get("date")
    start = (product.get("start_date") or "1900-01-01")[:10]
    end = (product.get("end_date") or "9999-12-31")[:10]
    if spec.get("plan"):
        start = max(start, (spec["plan"].get("start_date") or start)[:10])
        end = min(end, (spec["plan"].get("end_date") or end)[:10])
    if start > end:
        return {"ok": False, "message": f"产品/计划销售区间无交集：{start} ~ {end}"}
    if end < dt.date.today().isoformat() and not date:
        return {"ok": False, "message": f"产品/计划已停售（销售结束日 {end}，不含当日）；如需历史生效，请显式传 date"}
    if date and not (start <= date <= end):
        if locked(intent, "date"):
            return ask(intent, "date", f"销售区间 {start} ~ {end}")
        intent["date"] = None

    limits = spec.get("limits") or {}
    driver = spec.get("driver")
    if driver == "amount":
        amt = intent.get("amount")
        lo = limits.get("min_amnt") or 0
        hi = limits.get("max_amnt") or 0
        if amt is not None and (amt < lo or (hi and amt > hi)):
            if locked(intent, "amount"):
                return ask(intent, "amount", f"保额范围 {lo} ~ {hi}")
            intent["amount"] = min(max(amt, lo), hi) if hi else max(amt, lo)
    elif driver == "premium":
        prem = intent.get("prem")
        lo = limits.get("min_prem") or 0
        hi = limits.get("max_prem") or 0
        if prem is not None and (prem < lo or (hi and prem > hi)):
            if locked(intent, "prem"):
                return ask(intent, "prem", f"保费范围 {lo} ~ {hi}")
            intent["prem"] = min(max(prem, lo), hi) if hi else max(prem, lo)

    return {"ok": True}
