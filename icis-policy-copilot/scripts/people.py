#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""投保人/被保人构造与成功资产匹配。

person 结构兼容三种形态：
  1. 同一人（旧）：{name, sex, age, birthday, ...}
  2. 投保人≠被保人单人（旧）：{"appnt": {...}, "insured": {...}}
  3. 多被保人：{"appnt": {...}, "insureds": [{...}, ...]}
     （若投保人本身也是被保人，appnt 与对应 insured 共享同一 dict）
每个被保人可携带计费要素：social_insu_flag / deductible / spcopay /
plan_params / duties / duty_params / cont_area。
"""
from __future__ import annotations

import datetime as dt

import data_factory
import diag

# 用于判断"这个角色到底有没有被指定"（客户五要素 + 姓名 + 日龄）
PERSON_FIELDS = ("name", "age", "age_days", "sex", "birthday", "id_type", "id_no")
PROFILE_FIELDS = ("stature", "avoirdupois", "phone", "email", "bank_card",
                  "bank_code", "address", "occupation", "company", "area")
PLAN_PERSON_FIELDS = ("social_insu_flag", "deductible", "spcopay",
                      "plan_params", "duties", "duty_params", "cont_area")


# --------------------------------------------------------------------------- 形态读取

def insured_people(person: dict) -> list[dict]:
    if isinstance(person, dict) and isinstance(person.get("insureds"), list):
        return list(person["insureds"])
    if isinstance(person, dict) and "insured" in person:
        return [person["insured"]]
    return [person]


def appnt_person(person: dict) -> dict:
    if isinstance(person, dict) and "appnt" in person:
        return person["appnt"]
    return person


def people(person: dict) -> list[dict]:
    """返回去重后的所有角色（共享同一对象只算一次，避免重复改手机号等）。"""
    out, seen = [], set()
    for p in [appnt_person(person)] + insured_people(person):
        if not isinstance(p, dict) or id(p) in seen:
            continue
        seen.add(id(p))
        out.append(p)
    return out


# --------------------------------------------------------------------------- 计龄参考日

def policy_ref_date(intent: dict, spec: dict | None = None) -> str | None:
    """取 CValiDate（计龄口径，核心按 CValiDate 算周岁）；推导失败告警后返回 None。"""
    intent = intent or {}
    if spec and spec.get("product"):
        try:
            import xml_builder
            return xml_builder.cvali_date(spec, intent)[1]
        except Exception as exc:                             # noqa: BLE001
            diag.warn("people.policy_ref_date", exc, "无法推导 CValiDate，计龄按今天")
            return None
    raw = intent.get("cvali_date")
    if not raw and intent.get("date"):
        try:
            raw = (dt.date.fromisoformat(str(intent["date"])[:10])
                   + dt.timedelta(days=1)).isoformat()
        except ValueError as exc:
            diag.warn("people.policy_ref_date", exc,
                      f"投保日期不是合法日期: {intent.get('date')!r}；计龄按今天")
            raw = None
    return str(raw)[:10] if raw else None


# --------------------------------------------------------------------------- 单人字段构造

def _build_legacy(intent: dict, prefix: str, default_sex: int,
                  default_age: int | None, ref_date: str | None) -> dict:
    def pick(key, default):
        value = intent.get(prefix + key)
        return default if value is None else value

    locked = intent.get("locked") or {}
    age_locked = bool(locked.get(prefix + "age")
                      or (prefix == "insured_" and locked.get("age")))
    birthday = intent.get(prefix + "birthday")
    age_days = intent.get(prefix + "age_days")
    age_val = intent.get(prefix + "age")
    if age_days is not None:
        if age_locked:
            raise ValueError("age 与 age_days 不能同时指定")
        if birthday is not None:
            raise ValueError("birthday 与 age_days 不能同时指定")
        age_arg = None
    elif birthday is not None:
        # 用户显式指定生日时，未锁定的默认 age（policy.py 的 39）不能覆盖生日推导
        age_arg = age_val if age_locked else None
    else:
        age_arg = pick("age", default_age)
    sex = pick("sex", default_sex)
    return data_factory.make_person(
        sex if sex in (0, 1) else default_sex,
        age_arg,
        intent.get(prefix + "name"),
        area=intent.get("area") or "440305",
        birthday=birthday,
        id_type=intent.get(prefix + "id_type") or "I",
        id_no=intent.get(prefix + "id_no"),
        ref_date=ref_date,
        age_days=age_days,
    )


def _build_explicit(spec: dict, ref_date: str | None) -> dict:
    """按 --insured/--appnt JSON 的单人对象构造；字段不做静默猜测。"""
    if not isinstance(spec, dict):
        raise ValueError(f"被保人条目必须是对象: {spec!r}")
    sex = spec.get("sex", 0)
    if sex not in (0, 1):
        raise ValueError(f"sex 必须是 0 或 1: {sex!r}")
    birthday = spec.get("birthday")
    age_days = spec.get("age_days")
    age_val = spec.get("age")
    if age_days is not None and age_val is not None:
        raise ValueError("age 与 age_days 不能同时指定")
    if age_days is not None and birthday is not None:
        raise ValueError("birthday 与 age_days 不能同时指定")
    if birthday is not None:
        age_arg = age_val
    elif age_days is not None:
        age_arg = None
    else:
        age_arg = 39 if age_val is None else age_val
    person = data_factory.make_person(
        sex,
        age_arg,
        spec.get("name"),
        area=spec.get("area") or "440305",
        birthday=birthday,
        id_type=spec.get("id_type") or "I",
        id_no=spec.get("id_no"),
        ref_date=ref_date,
        age_days=age_days,
    )
    for key in PROFILE_FIELDS:
        if spec.get(key) is not None:
            person[key] = spec[key]
    for key in PLAN_PERSON_FIELDS:
        if key in spec and spec[key] is not None:
            person[key] = spec[key]
    if spec.get("relation") not in (None, ""):
        person["relation"] = str(spec["relation"]).strip()
    return person


def _copy_plan_fields(src: dict, dst: dict) -> None:
    for key in PLAN_PERSON_FIELDS:
        if key in src and src[key] is not None:
            dst[key] = src[key]


def _appnt_age_allowed(age, spec: dict | None) -> bool:
    if spec is None or not isinstance(spec.get("product"), dict):
        return True
    if age is None:
        return True
    product = spec["product"]
    try:
        value = int(age)
        low = product.get("min_appnt_age")
        high = product.get("max_appnt_age")
        if low is not None and value < int(low):
            return False
        if high is not None and 0 < int(high) < 1000 and value > int(high):
            return False
        return True
    except (TypeError, ValueError):
        return False


def _default_appnt(intent: dict, spec: dict | None, ref_date: str | None) -> dict:
    age = 40
    if spec and isinstance(spec.get("product"), dict):
        product = spec["product"]
        low = product.get("min_appnt_age")
        high = product.get("max_appnt_age")
        try:
            if low is not None and age < int(low):
                age = int(low)
            if high is not None and 0 < int(high) < 1000 and age > int(high):
                age = int(high)
        except (TypeError, ValueError) as exc:
            diag.warn("people.default_appnt", exc, "投保人年龄上下限不是整数，按默认 40 岁生成")
    return data_factory.make_person(0, age, None, area=intent.get("area") or "440305",
                                    ref_date=ref_date)


# --------------------------------------------------------------------------- 对外入口

def _has(intent: dict, prefix: str) -> bool:
    return any(intent.get(prefix + k) is not None for k in PERSON_FIELDS)


def _merge_same_person(intent: dict) -> dict:
    """同人那套（name/age/age_days/sex/birthday/id_type/id_no）搬到 insured_ 上，
    这样"只给一套"和"明确同一人"走同一条构造路径。"""
    merged = dict(intent)
    for k in PERSON_FIELDS:
        if merged.get("insured_" + k) is None and merged.get(k) is not None:
            merged["insured_" + k] = merged[k]
    return merged


def make_people(intent: dict, spec: dict | None = None):
    """返回 (person, separate)。

    兼容旧行为：只给一套身份字段按同一人处理；给了两套（appnt_/insured_）按不同人处理。
    新用法：intent["insureds"] 列表（2 人及以上返回 {"appnt", "insureds"}）。
    """
    ref_date = policy_ref_date(intent, spec)

    if isinstance(intent.get("insureds"), list) and intent.get("insureds") is not None:
        raw_list = intent["insureds"]
        if not raw_list:
            raise ValueError("insureds 不能为空数组")
        built = [_build_explicit(item, ref_date) for item in raw_list]

        appnt_spec = intent.get("appnt") if isinstance(intent.get("appnt"), dict) else None
        legacy_appnt = _has(intent, "appnt_")
        if appnt_spec is not None and legacy_appnt:
            raise ValueError("appnt JSON 与 --appnt-* 不能同时指定")
        if appnt_spec is not None:
            appnt = _build_explicit(appnt_spec, ref_date)
            separate = True
        elif legacy_appnt:
            appnt = _build_legacy(intent, "appnt_", 0, 40, ref_date)
            separate = True
        else:
            rel00 = [i for i, spec_i in enumerate(raw_list)
                     if str(spec_i.get("relation") or "").strip() == "00"]
            if len(rel00) > 1:
                raise ValueError("只能有一名被保人与投保人关系为 00")
            if len(built) == 1:
                raw0 = raw_list[0]
                rel = str(raw0.get("relation") or "").strip()
                if rel in ("", "00") and _appnt_age_allowed(built[0].get("age"), spec):
                    appnt = built[0]
                    built[0]["relation"] = "00"
                    return built[0], False
                appnt = _default_appnt(intent, spec, ref_date)
                if not rel:
                    built[0]["relation"] = intent.get("relation") or "01"
                separate = True
            elif rel00:
                appnt = built[rel00[0]]
                separate = True
            else:
                idx = next((i for i, spec_i in enumerate(raw_list)
                            if not str(spec_i.get("relation") or "").strip()
                            and _appnt_age_allowed(built[i].get("age"), spec)), None)
                if idx is not None:
                    appnt = built[idx]
                    separate = True
                else:
                    appnt = _default_appnt(intent, spec, ref_date)
                    separate = True

        if len(built) == 1:
            if appnt is built[0]:
                built[0].setdefault("relation", "00")
                return built[0], False
            if not built[0].get("relation"):
                built[0]["relation"] = intent.get("relation") or "01"
            return {"appnt": appnt, "insured": built[0]}, separate
        for i, (raw_i, p) in enumerate(zip(raw_list, built)):
            if p is appnt:
                # 显式 relation 00 或推断为投保人的第一名被保人
                if str(raw_i.get("relation") or "").strip() not in ("", "00"):
                    raise ValueError("作为投保人的被保人关系必须为空或 00")
                p["relation"] = "00"
            elif not p.get("relation"):
                p["relation"] = intent.get("relation") or "01"
        return {"appnt": appnt, "insureds": built}, separate

    # ---- 旧路径（保持完全兼容）
    intent = _merge_same_person(intent)

    def build(prefix: str, default_sex: int, default_age: int | None):
        return _build_legacy(intent, prefix, default_sex, default_age, ref_date)

    if intent.get("same_person"):
        person = build("insured_", 0, None)
        person["relation"] = "00"
        _copy_plan_fields(intent, person)
        return person, False

    appnt_given = _has(intent, "appnt_")
    insured_given = _has(intent, "insured_")
    if appnt_given and not insured_given:
        person = build("appnt_", 0, 40)
        _copy_plan_fields(intent, person)
        return person, False
    if insured_given and not appnt_given:
        person = build("insured_", 0, None)
        _copy_plan_fields(intent, person)
        return person, False
    if appnt_given or insured_given:
        appnt = build("appnt_", 0, 40)
        insured = build("insured_", 1, 38)
        insured["relation"] = intent.get("relation") or "01"
        _copy_plan_fields(intent, insured)
        return {"appnt": appnt, "insured": insured}, True

    # 什么都没给：随机单人（年龄/生日按参考日）
    sex = intent.get("sex") if intent.get("sex") is not None else 0
    age = intent.get("age") if intent.get("age") is not None else 39
    day = intent.get("age_days")
    birthday = intent.get("birthday")
    person = data_factory.make_person(
        sex,
        None if (day is not None or birthday is not None) else age,
        intent.get("name"),
        area=intent.get("area") or "440305",
        birthday=birthday,
        id_type=intent.get("id_type") or "I",
        id_no=intent.get("id_no"),
        ref_date=ref_date,
        age_days=day,
    )
    _copy_plan_fields(intent, person)
    return person, False


# --------------------------------------------------------------------------- 资产匹配

def _people_signature(intent: dict) -> list[tuple[int | None, int | None]]:
    if not isinstance(intent, dict):
        return []
    insureds = intent.get("insureds")
    if isinstance(insureds, list) and insureds:
        out = []
        for p in insureds:
            if not isinstance(p, dict):
                out.append((None, None))
                continue
            age = p.get("age")
            if age is None:
                birthday = p.get("birthday")
                if birthday:
                    try:
                        age = data_factory.age_on(str(birthday)[:10])
                    except ValueError:
                        age = None
                elif p.get("age_days") is not None:
                    try:
                        birthday = (dt.date.today()
                                    - dt.timedelta(days=int(p["age_days"]))).isoformat()
                        age = data_factory.age_on(birthday)
                    except (TypeError, ValueError):
                        age = None
            out.append((age, p.get("sex")))
        return out
    age = intent.get("insured_age") if intent.get("insured_age") is not None else intent.get("age")
    sex = intent.get("insured_sex") if intent.get("insured_sex") is not None else intent.get("sex")
    return [(age, sex)]


def asset_matches(asset: dict, intent: dict) -> bool:
    """成功资产必须和当前人数/年龄/性别匹配，避免把单人或别的年龄资产复用。"""
    ai = (asset or {}).get("intent") or {}
    cur = _people_signature(intent)
    old = _people_signature(ai)
    if len(cur) != len(old):
        return False
    try:
        for (age, sex), (ai_age, ai_sex) in zip(cur, old):
            if age is not None and ai_age is not None and int(age) != int(ai_age):
                return False
            if sex is not None and ai_sex is not None and int(sex) != int(ai_sex):
                return False
    except (TypeError, ValueError):
        return False
    return True
