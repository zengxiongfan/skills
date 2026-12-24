#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""自动闯关：每次独立新投保单，按字段来源自动调整，直到成功。"""
from __future__ import annotations

import datetime as dt
import json
import random
import re
import time

import asset_store
import core_client
import data_factory
import db
import diag
import live_catalog
import people as people_mod
import policy_params
import rule_triage
import xml_builder
from people import (PLAN_PERSON_FIELDS, asset_matches as _asset_matches,
                    insured_people as _insured_people, make_people as _make_people,
                    people as _people)
from preflight import ask as _ask, locked as _locked, preflight as _preflight


def _prt(xml: str) -> str:
    m = re.search(r"<PrtNo>(.*?)</PrtNo>", xml)
    return m.group(1) if m else ""


def classify(result: dict, intent: dict | None = None) -> str:
    msg = (result.get("result_msg") or "") + " " + json.dumps(result.get("cont") or {}, ensure_ascii=False)
    if "手机号" in msg:
        return "phone"
    if any(k in msg for k in ("BMI", "身高", "体重")):
        return "body"
    if "付款人" in msg:
        return "payment"
    if any(k in msg for k in ("起领", "止领", "领取", "GetPeriod", "GetYear")):
        return "get_terms"
    if "保费计算失败" in msg:
        # 未锁定产品时优先换产品（可能是费率表缺该年龄/计划），不要只在原产品改期限
        if intent is not None and not _locked(intent, "product"):
            return "product"
        return "terms"
    # 期交 + 投保人年龄超限：改期限/缴费也救不了，必须换产品
    if "期交产品" in msg and "年龄" in msg:
        return "product"
    # 同一被保人重复投保（"只能有一份有效的本产品"）：换身份或转人工，
    # 和保额/份数上下限不是一回事，别落到 amount 上给出"改保额"的假建议
    if any(k in msg for k in ("在途", "未核保", "相似客户", "黑名单", "累计", "风险保额",
                              "投保过程中", "只能有一份", "每一被保险人")):
        return "identity"
    if any(k in msg for k in ("保额", "保费", "限额", "份数")):
        return "amount"
    if any(k in msg for k in ("年龄", "期限", "缴费", "交费")):
        return "terms"
    if any(k in msg for k in ("销售日期", "停售", "申请日期")):
        return "date"
    if any(k in msg for k in ("停售", "产品")):
        return "product"
    if any(k in msg for k in ("计划", "费率")):
        return "plan"
    return "identity"


def _adjust(intent: dict, spec: dict, person: dict, lever: str, env: dict):
    """返回 (person, intent, ok, reason)。只改生成字段；锁定字段不动。"""
    if lever == "phone":
        for p in _people(person):
            p["phone"] = data_factory.make_phone()
        return person, intent, True, "换手机号"

    if lever == "body":
        for p in _people(person):
            p["stature"] = random.randint(160, 180)
            p["avoirdupois"] = round(22 * (p["stature"] / 100) ** 2, 1)
        return person, intent, True, "调整身高/体重到正常 BMI"

    if lever == "payment":
        for p in _people(person):
            p["bank_card"] = data_factory.make_bank_card()
        return person, intent, True, "换银行卡/账户"

    if lever == "email":
        for p in _people(person):
            p["email"] = data_factory.make_email()
        return person, intent, True, "换邮箱"

    if lever == "address":
        for p in _people(person):
            p["address"] = data_factory.make_person(p.get("sex", 0), p.get("age", 39))["address"]
        return person, intent, True, "换详细地址"

    if lever == "job":
        for p in _people(person):
            p["company"] = "深圳测试科技有限公司" + str(random.randint(1, 99)) + "号"
        return person, intent, True, "补工作单位"

    if lever == "document":
        return person, intent, False, "资料类规则（影像/提示书/声明/证件留存），不能伪造"

    if lever == "identity":
        locked_map = intent.get("locked") or {}
        # 证件号（同人或分角色）一旦是用户给的，就不能靠换身份绕过，必须停下来问
        if any(locked_map.get(k) for k in ("id_no", "insured_id_no", "appnt_id_no")):
            return person, intent, False, "证件号是用户锁定字段，不能自动换身份"

        def kept(prefixes, field):
            return any(locked_map.get(p + field) for p in prefixes)

        appnt = people_mod.appnt_person(person)
        insureds = people_mod.insured_people(person)
        targets = []
        seen = set()
        for p in [appnt] + insureds:
            if not isinstance(p, dict) or id(p) in seen:
                continue
            seen.add(id(p))
            prefixes = []
            if p is appnt:
                prefixes.extend(("appnt_", ""))
            if any(p is x for x in insureds):
                prefixes.extend(("insured_", ""))
            if not prefixes:
                prefixes = [""]
            prefixes = list(dict.fromkeys(prefixes))
            targets.append((p, prefixes))
        ref_date = people_mod.policy_ref_date(intent, spec if isinstance(spec, dict) else None)
        for p, prefixes in targets:
            # 锁定的姓名/生日/证件类型必须保留：换身份只换证件号/手机号
            name = p.get("name") if kept(prefixes, "name") else None
            birthday = p.get("birthday") if kept(prefixes, "birthday") else None
            id_type = p.get("id_type", "I") if kept(prefixes, "id_type") else "I"
            age = p.get("age", 39)
            age_days = p.get("age_days")
            if age_days is not None and birthday is None:
                new = data_factory.make_person(
                    p.get("sex", 0), None, name, birthday=None,
                    id_type=id_type, ref_date=ref_date, age_days=age_days,
                )
            else:
                new = data_factory.make_person(
                    p.get("sex", 0), age, name,
                    birthday=birthday, id_type=id_type, ref_date=ref_date,
                )
            # 计费要素/关系属于用户输入或同一投保单配置，换身份绝不能丢
            for key in ("relation", *PLAN_PERSON_FIELDS):
                if key in p:
                    new[key] = p[key]
            p.clear()
            p.update(new)
        return person, intent, True, "换证件号/手机号"

    if lever == "get_terms":
        if any(_locked(intent, k) for k in ("get_year", "get_period", "get_intv")):
            return person, intent, False, "领取时间是用户锁定字段，不能自动调整"
        allowed = spec.get("allowed") or {}
        changed = False
        for key, ptype in (("get_year", "get_year"), ("get_period", "get_period"), ("get_intv", "get_intv")):
            vals = [int(x) for x in (allowed.get(ptype) or []) if str(x).isdigit()]
            if vals:
                cur = intent.get(key, (spec.get("defaults") or {}).get(key, 0))
                intent[key] = next((v for v in vals if v != cur), vals[0])
                changed = True
        if not changed:
            return person, intent, False, "产品缺少领取时间配置（GetYear/GetPeriod/GetIntv）"
        return person, intent, True, "调整领取时间"

    if lever == "amount":
        driver = spec.get("driver", "amount")
        key = "prem" if driver == "premium" else "amount"
        if _locked(intent, key):
            return person, intent, False, f"{key} 是用户锁定字段，不能自动调整"
        limits = spec.get("limits") or {}
        if driver == "premium":
            lo = limits.get("min_prem") or 0
            hi = limits.get("max_prem") or 0
            cur = intent.get("prem") or lo or 10000
            new = hi if hi and cur != hi else (lo or 10000)
            intent["prem"] = new
        else:
            lo = limits.get("min_amnt") or 0
            hi = limits.get("max_amnt") or 0
            cur = intent.get("amount") or lo or 100000
            mid = int((lo + hi) / 2) if lo and hi else (hi or lo or 100000)
            new = hi if hi and cur != hi else mid
            if lo and new < lo:
                new = lo
            intent["amount"] = new
        return person, intent, True, f"调整 {key} 到 {new}"

    if lever == "terms":
        # 生成字段的期限可以调；用户锁定就不动
        locked_terms = any(_locked(intent, k) for k in ("pay_intv", "insu_year", "pay_end_year"))
        if locked_terms:
            return person, intent, False, "期限/缴费方式是用户锁定字段，不能自动调整"
        allowed = spec.get("allowed") or {}
        pay = [x for x in (allowed.get("pay_intv") or []) if x.isdigit()]
        if pay:
            intent["pay_intv"] = int(random.choice(pay))
        ins = [x for x in (allowed.get("insu_year") or []) if x.isdigit()]
        if ins:
            intent["insu_year"] = int(random.choice(ins))
        pe = [x for x in (allowed.get("pay_end_year") or []) if x.isdigit()]
        if pe:
            intent["pay_end_year"] = int(random.choice(pe))
        return person, intent, True, "调整期限/缴费方式"

    if lever == "date":
        if _locked(intent, "date"):
            return person, intent, False, "生效日期是用户锁定字段，不能自动调整"
        intent["date"] = None
        return person, intent, True, "自动选择销售区间内日期"

    if lever == "plan":
        if _locked(intent, "plan"):
            return person, intent, False, "计划是用户锁定字段，不能自动换计划"
        plans = spec.get("plans") or []
        cur = (spec.get("plan") or {}).get("plan_code")
        tried = list(intent.get("_tried_plans") or [])
        for p in plans:
            code = p["plan_code"]
            if code != cur and code not in tried:
                tried.append(code)
                intent["_tried_plans"] = tried
                intent["plan"] = code
                intent["_reload_spec"] = True
                return person, intent, True, f"切换计划到 {code}"
        return person, intent, False, "没有可切换的计划"

    return person, intent, False, "未知杠杆"


def _next_product(intent: dict, current: str) -> str | None:
    tried = list(intent.get("_tried_products") or [])
    if current not in tried:
        tried.append(current)
    for code in intent.get("_product_candidates") or []:
        if code != current and code not in tried:
            intent["_tried_products"] = tried
            return code
    return None


def run(intent: dict, max_attempts: int | None = None) -> dict:
    started = time.time()
    env = db.load_env()
    core_client.check_endpoint(env["soap_url"], env.get("allowed_hosts"))
    max_attempts = max_attempts or int(env.get("max_attempts", 8))
    product = intent.get("product")
    if not product:
        # 随机选一个活跃主险（安全池优先：有成功资产的优先）
        rows = live_catalog.search_products(intent.get("category"), None,
                                            intent.get("date") or live_catalog.today(), 50)
        if not rows:
            return {"ok": False, "message": "没有可用产品"}
        with_asset = [r for r in rows
                      if (lambda a: bool(a) and _asset_matches(a, intent))(asset_store.latest_success(r["risk_code"], None))]
        product = random.choice(with_asset or rows)["risk_code"]
        intent["product"] = product
        intent["_product_candidates"] = [r["risk_code"] for r in rows]
    else:
        intent["_product_candidates"] = [product]

    seed = asset_store.latest_success(product, intent.get("plan"))
    if seed and not _asset_matches(seed, intent):
        seed = None
    plan = intent.get("plan") or (seed.get("plan") if seed else None)
    spec = live_catalog.build_spec(product, plan, intent.get("date"))
    timings = {"spec_ms": round((time.time() - started) * 1000)}
    if not intent.get("plan") and spec.get("plan"):
        intent["plan"] = spec["plan"]["plan_code"]

    def _elements_failure(attempt_log: list[dict], attempts: int, exc: Exception) -> dict:
        return {
            "ok": False,
            "product": product,
            "plan": intent.get("plan"),
            "attempts": attempts,
            "message": str(exc),
            "attempt_log": attempt_log,
            "timings": {**timings, "total_ms": round((time.time() - started) * 1000)},
        }

    try:
        policy_params.validate_intent_for_spec(intent, spec)
    except ValueError as exc:
        return _elements_failure([], 0, exc)

    # 拿到计划后再 warm start 一次，复用上次成功的金额/保费（用户锁定字段不覆盖）
    seed = asset_store.latest_success(product, intent.get("plan")) or seed
    if seed and not _asset_matches(seed, intent):
        seed = None
    if seed:
        si = seed.get("intent") or {}
        for k in ("amount", "prem"):
            if intent.get(k) is None and not _locked(intent, k) and si.get(k) is not None:
                intent[k] = si[k]

    while True:
        pre = _preflight(intent, spec)
        if pre.get("ok"):
            break
        if pre.get("switch_product") and not _locked(intent, "product"):
            code = _next_product(intent, product)
            if not code:
                pre["message"] = (pre.get("message") or "") + "；没有更多候选产品"
                pre["product"] = product
                pre["plan"] = intent.get("plan")
                return pre
            product = code
            intent["product"] = code
            intent["plan"] = None
            intent["_tried_plans"] = []
            spec = live_catalog.build_spec(code, None, intent.get("date") or live_catalog.today())
            timings["spec_ms"] = round((time.time() - started) * 1000)
            try:
                policy_params.validate_intent_for_spec(intent, spec)
            except ValueError as exc:
                return _elements_failure([], 0, exc)
            continue
        pre["product"] = product
        pre["plan"] = intent.get("plan")
        return pre

    try:
        person, separate = _make_people(intent, spec)
    except ValueError as exc:
        return _elements_failure([], 0, exc)
    if not separate:
        # 单人场景统一为“本人”，诊断/输出不能沿用 CLI 的默认 01
        intent["relation"] = "00"
    attempt_log: list[dict] = []
    error_counts: dict[str, int] = {}
    last = None
    for attempt in range(1, max_attempts + 1):
        while intent.get("_reload_spec"):
            intent["_reload_spec"] = False
            spec = live_catalog.build_spec(intent.get("product") or product, intent.get("plan"),
                                           intent.get("date"))
            timings["spec_ms"] = round((time.time() - started) * 1000)
            try:
                policy_params.validate_intent_for_spec(intent, spec)
            except ValueError as exc:
                return _elements_failure(attempt_log, attempt - 1, exc)
            pre = _preflight(intent, spec)
            if pre.get("ok"):
                break
            if pre.get("switch_product") and not _locked(intent, "product"):
                code = _next_product(intent, intent.get("product") or product)
                if code:
                    product = code
                    intent["product"] = code
                    intent["plan"] = None
                    intent["_tried_plans"] = []
                    intent["_reload_spec"] = True
                    error_counts.clear()
                    continue
                pre["message"] = (pre.get("message") or "") + "；没有更多候选产品"
            pre["product"] = intent.get("product") or product
            pre["plan"] = intent.get("plan")
            return pre
        # 每次独立：新投保单号在 xml_builder 内部生成；这里只换生成字段
        xml = xml_builder.build(spec, intent, person, attempt)
        prt = _prt(xml)
        call_started = time.time()
        try:
            result = core_client.call(xml, env["soap_url"], allowed_hosts=env.get("allowed_hosts"))
        except Exception as exc:
            # 网络/SOAP 异常：核心可能已收到请求，不能自动重发同一单；保存诊断后停止
            err_text = str(exc)
            timings["last_create_ms"] = round((time.time() - call_started) * 1000)
            rec = {
                "attempt": attempt, "prt_no": prt, "product": product,
                "result_code": None, "result_msg": err_text,
                "error_code": ("SOAP:" + err_text)[:80], "lever": "system",
                "source": "core_client",
            }
            attempt_log.append(rec)
            path = asset_store.save_diagnostic(
                product, intent.get("plan"), intent, attempt_log,
                {"result_code": None, "result_msg": err_text, "cont": {}})
            return {
                "ok": False, "system_error": True, "product": product,
                "plan": intent.get("plan"), "attempts": attempt,
                "attempt_log": attempt_log, "diagnostic": str(path),
                "message": f"SOAP 调用异常（未自动重发）：{err_text}",
                "timings": {**timings, "total_ms": round((time.time() - started) * 1000)},
            }
        timings["last_create_ms"] = round((time.time() - call_started) * 1000)
        last = result
        ok = result.get("result_code") == "Y"
        if intent.get("mode") == "create":
            ok = ok and str(result.get("app_flag")) == "1"
        if ok:
            if intent.get("mode") == "create":
                path = asset_store.save_success(product, intent.get("plan"), "create", intent, spec, person, attempt_log, xml, result)
            else:
                path = None
            try:
                apply_date = xml_builder.choose_date(spec, intent.get("date"))
                effective = (dt.date.fromisoformat(apply_date) + dt.timedelta(days=1)).isoformat()
                effective_error = None
            except Exception as e:
                # 不猜日期：置空并在结果里带错误，让人看到
                effective = None
                effective_error = str(e)
                diag.warn("auto_retry.effective_date", e, "生效日推导失败，结果置空")
            return {
                "ok": True,
                "product": product,
                "plan": intent.get("plan"),
                "attempts": attempt,
                "result": result,
                "attempt_log": attempt_log,
                "asset": str(path) if path else None,
                "appnt_name": (result.get("cont") or {}).get("appnt_name"),
                "insured_name": (result.get("cont") or {}).get("insured_name"),
                "relation": (intent.get("relation", "01") if separate else "00"),
                "effective_date": effective,
                "effective_date_error": effective_error,
                "timings": {**timings, "total_ms": round((time.time() - started) * 1000)},
            }
        error_code = (result.get("result_msg") or "")[:80]
        lever = classify(result, intent)
        source = "heuristic"
        if intent.get("mode") == "create":
            mapped = rule_triage.lever_for_rules(rule_triage.rules_for_prt(prt))
            if mapped:
                lever, error_code, _remark = mapped
                source = "rule_index"
        if source != "rule_index":
            repairs = asset_store.find_repairs(product, intent.get("plan"), error_code)
            if repairs:
                lever = repairs[0]["lever"]
                source = "repair_index"
        # 计数必须在 error_code 归一之后：规则命中的 code 是 CALCODE，不再是报文文案，
        # 原先先计数后改名会让 error_counts 缺键，第一次规则命中就 KeyError 崩掉。
        error_counts[error_code] = error_counts.get(error_code, 0) + 1
        rec = {
            "attempt": attempt,
            "prt_no": prt,
            "contno": (result.get("cont") or {}).get("contno"),
            "product": product,
            "result_code": result.get("result_code"),
            "result_msg": result.get("result_msg"),
            "error_code": error_code,
            "lever": lever,
            "source": source,
        }
        attempt_log.append(rec)
        intent["_attempt_log"] = attempt_log
        if error_counts[error_code] >= 2:
            path = asset_store.save_diagnostic(product, intent.get("plan"), intent, attempt_log, last)
            return {
                "ok": False,
                "product": product,
                "plan": intent.get("plan"),
                "attempts": attempt,
                "result": result,
                "attempt_log": attempt_log,
                "diagnostic": str(path),
                "message": f"同一错误连续 2 次无进展，停止：{error_code}",
                "timings": {**timings, "total_ms": round((time.time() - started) * 1000)},
            }
        person, intent, changed, reason = _adjust(intent, spec, person, lever, env)
        # 未锁定产品时，允许换下一个候选产品
        if not changed and lever == "product" and not _locked(intent, "product"):
            code = _next_product(intent, product)
            if code:
                intent["product"] = code
                intent["plan"] = None
                intent["_tried_plans"] = []
                intent["_reload_spec"] = True
                changed = True
                reason = f"切换产品到 {code}"
                product = code
                # 换产品是实际进展，旧产品的同错计数不应继续熔断新产品
                error_counts.clear()
        rec["action"] = reason
        if not changed:
            path = asset_store.save_diagnostic(product, intent.get("plan"), intent, attempt_log, last)
            return {
                "ok": False,
                "need_confirm": "确认" in reason or "锁定" in reason,
                "product": product,
                "plan": intent.get("plan"),
                "attempts": attempt,
                "result": result,
                "attempt_log": attempt_log,
                "diagnostic": str(path),
                "message": reason,
                "timings": {**timings, "total_ms": round((time.time() - started) * 1000)},
            }
    path = asset_store.save_diagnostic(product, intent.get("plan"), intent, attempt_log, last)
    return {
        "ok": False,
        "product": product,
        "plan": intent.get("plan"),
        "attempts": max_attempts,
        "result": last,
        "attempt_log": attempt_log,
        "diagnostic": str(path),
        "message": "达到重试上限，仍未成功",
        "timings": {**timings, "total_ms": round((time.time() - started) * 1000)},
    }
