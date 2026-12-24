#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ProductSpec 编译：把“某个产品的实时配置”编译成造单配方。

本模块不读本地产品库；入参 conn 是 live_catalog.load_product() 装好的内存 SQLite。
"""
from __future__ import annotations

from datetime import date

CAL_MODE = {
    "G": ("amount", "保额算保费"),
    "P": ("premium", "保费算保额"),
    "O": ("amount", "份数算保费"),
    "I": ("both", "录入保费保额"),
    "A": ("both", "自动"),
}

def today() -> str:
    return date.today().isoformat()
def _rows(conn, sql, args=()):
    return [dict(r) for r in conn.execute(sql, args).fetchall()]


def get_product(conn, risk_code: str):
    rows = _rows(conn, "SELECT * FROM products WHERE risk_code=?", (risk_code,))
    return rows[0] if rows else None


def get_duties(conn, risk_code: str):
    return _rows(conn, "SELECT * FROM duties WHERE risk_code=? ORDER BY cho_flag DESC, duty_code", (risk_code,))


def get_pay(conn, risk_code: str):
    return _rows(conn, "SELECT * FROM pay_plans WHERE risk_code=? ORDER BY pay_plan_code", (risk_code,))


def get_get(conn, risk_code: str):
    return _rows(conn, "SELECT * FROM get_plans WHERE risk_code=? ORDER BY get_duty_code", (risk_code,))


def get_limits(conn, risk_code: str):
    rows = _rows(conn, "SELECT * FROM limits WHERE risk_code=? AND manage_com_grp='000000' ORDER BY start_date DESC", (risk_code,))
    return rows[0] if rows else None


def get_params(conn, risk_code: str):
    return _rows(conn, "SELECT * FROM params WHERE risk_code=? ORDER BY params_type, params_code", (risk_code,))


def get_riders(conn, risk_code: str):
    return _rows(conn, "SELECT * FROM riders WHERE risk_code=?", (risk_code,))


def get_plans(conn, risk_code: str):
    return _rows(conn, """
        SELECT p.* FROM plans p
        WHERE p.main_risk_code=? AND p.risk_code=?
        ORDER BY p.plan_code
    """, (risk_code, risk_code))


def get_plan(conn, plan_code: str, risk_code: str):
    rows = _rows(conn, "SELECT * FROM plans WHERE plan_code=? AND main_risk_code=? ORDER BY risk_code", (plan_code, risk_code))
    return rows


def get_plan_params(conn, plan_code: str):
    return _rows(conn, "SELECT * FROM plan_params WHERE plan_code=? ORDER BY risk_code, cal_factor", (plan_code,))


def _active(plan: dict, date: str) -> bool:
    if plan.get("start_date") and plan["start_date"][:10] > date:
        return False
    if plan.get("end_date") and plan["end_date"][:10] < date:
        return False
    return True


def build_spec(conn, risk_code: str, plan_code: str | None = None, date: str | None = None) -> dict:
    date = date or today()
    product = get_product(conn, risk_code)
    if not product:
        raise ValueError(f"产品不存在: {risk_code}")
    duties = get_duties(conn, risk_code)
    if not duties:
        raise ValueError(f"产品没有责任配置: {risk_code}")
    main_duty = next((d for d in duties if d["cho_flag"] == "M"), duties[0])
    cal_mode = (main_duty.get("cal_mode") or "G").upper()
    driver, driver_label = CAL_MODE.get(cal_mode, ("amount", f"未知({cal_mode})"))

    pay = get_pay(conn, risk_code)
    main_pay = pay[0] if pay else {}
    gets = get_get(conn, risk_code)
    # 年金优先取 TYPE=0 且名称含“年金”的领取责任，避免拿到“身故/满期”导致领取时间为空
    type0 = [g for g in gets if str(g.get("get_type")).strip() == "0"]
    annuity = [g for g in type0 if "年金" in (g.get("get_duty_name") or "")]
    main_get = (annuity or type0 or gets or [{}])[0]
    limits = get_limits(conn, risk_code) or {}
    params = get_params(conn, risk_code)
    riders = get_riders(conn, risk_code)

    def param_values(ptype: str):
        return [str(p["params_code"]).strip() for p in params if str(p["params_type"]).strip() == ptype]

    plans = [p for p in get_plans(conn, risk_code) if _active(p, date)]

    def plan_param_map(pcode: str):
        m = {}
        for p in get_plan_params(conn, pcode):
            m[(p["risk_code"], p["cal_factor"])] = p["cal_factor_value"]
        return m

    def plan_valid(p: dict) -> bool:
        m = plan_param_map(p["plan_code"])
        if (risk_code, "ContPlanType") in m:
            return True
        for factor, ptype in (("InsuYear", "InsuYear"), ("PayEndYear", "PayEndYear"), ("PayIntv", "PayIntv")):
            allowed = param_values(ptype)
            val = m.get((risk_code, factor))
            if allowed and val is not None and str(val) not in allowed:
                return False
        return True

    chosen_plan = None
    # 产品档案可强制「只按险种投保」——这类产品就算配了计划，核心也会拒绝计划模式
    force_risk = False
    try:
        import product_recipes
        force_risk = bool((product_recipes.get(risk_code) or {}).get("forceRisk"))
    except Exception:                                       # noqa: BLE001
        force_risk = False
    if force_risk:
        plan_code = None
    if plan_code:
        exact = [p for p in plans if p["plan_code"] == plan_code]
        if not exact:
            raise ValueError(f"计划 {plan_code} 不存在或不在销售期")
        chosen_plan = exact[0]
    elif not force_risk:
        base_insu = main_duty.get("insu_year") or 1
        base_end = main_duty.get("pay_end_year") or main_pay.get("pay_end_year") or base_insu
        base_pay = main_pay.get("pay_intv") or 12
        if int(base_pay) in (0, -1):
            base_pay = 12
        needs_plan = driver == "premium"
        if any((risk_code, "ContPlanType") in plan_param_map(p["plan_code"]) for p in plans):
            needs_plan = True
        if param_values("InsuYear") and str(base_insu) not in param_values("InsuYear"):
            needs_plan = True
        if param_values("PayEndYear") and str(base_end) not in param_values("PayEndYear"):
            needs_plan = True
        if param_values("PayIntv") and str(base_pay) not in param_values("PayIntv"):
            needs_plan = True
        if needs_plan and plans:
            valid = [p for p in plans if plan_valid(p)]
            chosen_plan = (valid or plans)[0]

    mode = "plan" if chosen_plan else "risk"
    plan_risks = []
    plan_params = {}
    plan_duty_params = []
    if chosen_plan:
        plan_risks = get_plan(conn, chosen_plan["plan_code"], risk_code)
        plan_params = plan_param_map(chosen_plan["plan_code"])
        plan_duty_params = get_plan_params(conn, chosen_plan["plan_code"])

    def plan_value(risk: str, factor: str):
        return plan_params.get((risk, factor))

    # 期限默认值：计划要素 > 责任 > 缴费
    insu_year = plan_value(risk_code, "InsuYear") or main_duty.get("insu_year") or 1
    insu_flag = plan_value(risk_code, "InsuYearFlag") or main_duty.get("insu_year_flag") or "Y"
    pay_end = plan_value(risk_code, "PayEndYear") or main_duty.get("pay_end_year") or main_pay.get("pay_end_year") or insu_year
    pay_end_flag = plan_value(risk_code, "PayEndYearFlag") or main_duty.get("pay_end_year_flag") or main_pay.get("pay_end_year_flag") or insu_flag
    allowed_pay = param_values("PayIntv")
    if allowed_pay:
        pay_intv = 12 if "12" in allowed_pay else ("1" if "1" in allowed_pay else allowed_pay[0])
    else:
        pay_intv = main_pay.get("pay_intv") or 12
        if int(pay_intv) in (0, -1):
            pay_intv = 12
    if int(pay_end or 0) == 0 and "0" in param_values("PayIntv"):
        pay_intv = 0

    # 产品参数白名单校验：PPLQ025 的 InsuYear 只允许 10/15/20，不能发责任默认 150
    allowed_insu = param_values("InsuYear")
    if allowed_insu and str(insu_year).strip() not in allowed_insu:
        insu_year = allowed_insu[0]
        insu_flag = (param_values("InsuYearFlag") or [insu_flag])[0]
    allowed_end = param_values("PayEndYear")
    if allowed_end and str(pay_end).strip() not in allowed_end:
        non_zero = [x for x in allowed_end if x not in ("0", "")]
        pay_end = (non_zero[0] if non_zero and str(pay_intv) != "0" else "0")
        pay_end_flag = (param_values("PayEndYearFlag") or [pay_end_flag])[0]
    allowed_pay = param_values("PayIntv")
    if allowed_pay and str(pay_intv).strip() not in allowed_pay:
        pay_intv = 0 if "0" in allowed_pay and str(pay_end) == "0" else (12 if "12" in allowed_pay else allowed_pay[0])

    def plan_or(factor: str, fallback):
        v = plan_value(risk_code, factor)
        return fallback if v in (None, "") else v

    get_year = plan_or("GetYear", main_get.get("get_year") or main_duty.get("get_year") or 0)
    get_year_flag = plan_or("GetYearFlag", main_get.get("get_year_flag") or main_duty.get("get_year_flag") or "Y")
    # 产品参数白名单优先：PPLQ025 的 GetYear 只允许 5，不能发 0
    allowed_get_year = param_values("GetYear")
    if allowed_get_year and str(get_year).strip() not in allowed_get_year:
        get_year = allowed_get_year[0]
    get_period = plan_value(risk_code, "GetPeriod")
    if get_period in (None, ""):
        get_period = main_get.get("get_end_period")
    get_period_flag = plan_or("GetPeriodFlag", main_get.get("get_end_unit") or "")
    # 止领时间缺失时，按“保险期间 - 起领时间”推导，避免核心报“必须录入止领时间单位”
    if get_period in (None, "", 0, "0") and str(get_year).isdigit() and str(insu_year).isdigit() and int(insu_year) > int(get_year):
        get_period = int(insu_year) - int(get_year)
        get_period_flag = get_period_flag or insu_flag or "Y"
    if get_period not in (None, "", 0, "0") and not get_period_flag:
        get_period_flag = "Y"
    get_intv = plan_or("GetIntv", main_get.get("get_intv") or 0)
    allowed_get_intv = param_values("GetIntv")
    if allowed_get_intv and str(get_intv).strip() not in allowed_get_intv:
        get_intv = 12 if "12" in allowed_get_intv else allowed_get_intv[0]
    cont_plan_type = plan_value(risk_code, "ContPlanType") or ""
    cont_area = plan_value(risk_code, "ContArea") or ""

    return {
        "product": product,
        "mode": mode,
        "plan": chosen_plan,
        "plan_risks": plan_risks,
        "plan_params": {f"{k[0]}|{k[1]}": v for k, v in plan_params.items()},
        "plan_duty_params": plan_duty_params,
        "main_risk": risk_code,
        "main_duty": main_duty,
        "duties": duties,
        "cal_mode": cal_mode,
        "driver": driver,
        "driver_label": driver_label,
        "pay": main_pay,
        "pay_plans": pay,
        "get": main_get,
        "get_plans": gets,
        "limits": limits,
        "params": params,
        "plans": plans,
        "allowed": {
            "pay_intv": param_values("PayIntv"),
            "insu_year": param_values("InsuYear"),
            "pay_end_year": param_values("PayEndYear"),
            "get_year": param_values("GetYear"),
            "get_period": param_values("GetPeriod"),
            "get_intv": param_values("GetIntv"),
        },
        "riders": riders,
        "defaults": {
            "pay_intv": int(pay_intv),
            "insu_year": int(insu_year),
            "insu_year_flag": insu_flag,
            "pay_end_year": int(pay_end),
            "pay_end_year_flag": pay_end_flag,
            "get_year": int(get_year) if str(get_year).isdigit() else 0,
            "get_year_flag": get_year_flag,
            "get_period": int(get_period) if str(get_period).isdigit() else 0,
            "get_period_flag": get_period_flag,
            "get_intv": int(get_intv) if str(get_intv).isdigit() else 0,
            "cont_plan_type": cont_plan_type,
            "cont_area": cont_area,
        },
    }
