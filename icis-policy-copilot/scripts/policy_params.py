#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""计划/被保人计费要素解析与校验。

职责：
- CLI / JSON 输入规范化（免赔额、自负比例、社保身份、责任选择与限额、多被保人）；
- 依据实时 ProductSpec 的 plan_duty_params 校验计划固定值/可选值（不写死产品）；
- 为 xml_builder 生成每个被保人的 <Dutys> 与 <Plan><ContArea> 覆盖；
- 所有不支持/冲突的输入显式报错，不静默忽略。

业务字段来自 CIIS 010001 报文（见 WebContInputBL.dealFGDPlanDetail）：
  Duty 子节点：Deductible / Spcopay / AnnuPayLimitMoney / Copay / ...
  被保人节点：LCInsured.SocialInsuFlag
"""
from __future__ import annotations

import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

import diag

# --------------------------------------------------------------------------- 常量

# ICIS_PRD.LDCode(codetype='socialinsuflag')
SOCIAL_INSU_FLAGS = {
    "0": "无社保-不以社保身份投保",
    "1": "有社保-不以社保身份投保",
    "2": "有社保-以社保身份投保",
}

# XML <Duty> 子节点 / LDCode codetype='ipmifactor' 中的责任要素
DUTY_PARAM_TAGS = (
    "AnnuPayLimitMoney",
    "Copay",
    "CopayMoney",
    "Deductible",
    "PrivateCopay",
    "Spcopay",
    "SpcopayMoney",
)
NUMERIC_FACTORS = set(DUTY_PARAM_TAGS)
PLAN_FACTOR_TAGS = ("ContArea", "ContPlanType")
SOCIAL_FACTOR = "SocialInsuFlag"

# 名字别名（大小写不敏感），兼容源码字段 Spcopay 及常见拼写 Scopay/Spopay
FACTOR_ALIASES = {
    "deductible": "Deductible",
    "spcopay": "Spcopay",
    "scopay": "Spcopay",
    "spopay": "Spcopay",
    "spcopaymoney": "SpcopayMoney",
    "annupaylimitmoney": "AnnuPayLimitMoney",
    "annu_pay_limit_money": "AnnuPayLimitMoney",
    "annual_limit": "AnnuPayLimitMoney",
    "limit": "AnnuPayLimitMoney",
    "copay": "Copay",
    "copaymoney": "CopayMoney",
    "privatecopay": "PrivateCopay",
    "socialinsuflag": "SocialInsuFlag",
    "social_insu_flag": "SocialInsuFlag",
    "contarea": "ContArea",
    "contplantype": "ContPlanType",
}

INSURED_KEYS = {
    "name", "sex", "age", "age_days", "birthday", "id_type", "id_no", "relation",
    "social_insu_flag", "social_insu",
    "deductible", "spcopay", "scopay", "spopay",
    "plan_params", "duties", "duty_params", "cont_area",
    "stature", "avoirdupois", "phone", "email", "bank_card", "bank_code",
    "address", "occupation", "company", "area",
}
APPNT_KEYS = {
    "name", "sex", "age", "age_days", "birthday", "id_type", "id_no",
    "stature", "avoirdupois", "phone", "email", "bank_card", "bank_code",
    "address", "occupation", "company", "area",
}
DUTY_KEYS = {"code", "limit", "params"}
DUTY_PARAM_MAP_KEYS = {"duty_params"}  # 占位说明：duty_params 为 {DutyCode: {Factor: Value}}


# --------------------------------------------------------------------------- 数值/码值

def _fmt_decimal(value: Decimal) -> str:
    """Decimal 转稳定文本：整数不带 .0，小数不带指数。"""
    if value == value.to_integral_value():
        return str(value.quantize(Decimal("1")))
    text = format(value.normalize(), "f")
    if "." in text:
        text = text.rstrip("0").rstrip(".")
    return text or "0"


def normalize_number(value, field: str = "value") -> str:
    """数字要素规范化为十进制文本（不接受 bool/空值）。"""
    if isinstance(value, bool) or value is None:
        raise ValueError(f"{field} 必须是数字，实际 {value!r}")
    if isinstance(value, (int, float)):
        text = str(value)
    elif isinstance(value, str):
        text = value.strip()
    else:
        text = str(value).strip()
    if text == "":
        raise ValueError(f"{field} 不能为空")
    try:
        number = Decimal(text)
    except InvalidOperation as exc:
        raise ValueError(f"{field} 不是合法数字: {value!r}") from exc
    if not number.is_finite():
        raise ValueError(f"{field} 不是有限数字: {value!r}")
    return _fmt_decimal(number)


def normalize_spcopay(value) -> str:
    """特定医院自负比例：报文值为小数（0/1）；支持 100% 写法转为 1。"""
    if isinstance(value, bool) or value is None:
        raise ValueError(f"Spcopay 必须是数字或百分比，实际 {value!r}")
    text = str(value).strip()
    if text == "":
        raise ValueError("Spcopay 不能为空")
    if text.endswith("%"):
        base = text[:-1].strip()
        if base == "":
            raise ValueError(f"Spcopay 百分比非法: {value!r}")
        try:
            number = Decimal(base) / Decimal(100)
        except InvalidOperation as exc:
            raise ValueError(f"Spcopay 百分比非法: {value!r}") from exc
        return _fmt_decimal(number)
    return normalize_number(value, "Spcopay")


def normalize_social_flag(value) -> str:
    if isinstance(value, bool) or value is None:
        raise ValueError(f"SocialInsuFlag 必须是 {', '.join(SOCIAL_INSU_FLAGS)}")
    text = str(value).strip()
    if text not in SOCIAL_INSU_FLAGS:
        raise ValueError(
            f"SocialInsuFlag 取值非法: {value!r}；允许: "
            + ", ".join(f"{k}={v}" for k, v in SOCIAL_INSU_FLAGS.items())
        )
    return text


def normalize_factor_name(name, spec: dict | None = None) -> str:
    """把用户输入/计划配置里的要素名统一成报文中的规范拼写。"""
    raw = str(name or "").strip()
    if not raw:
        raise ValueError("要素名不能为空")
    # 1) 实时计划配置里的真实 cal_factor 拼写优先
    for row in (spec or {}).get("plan_duty_params") or []:
        factor = str(row.get("cal_factor") or "").strip()
        if factor and factor.lower() == raw.lower():
            return factor
    # 2) 常见别名/大小写
    alias = FACTOR_ALIASES.get(raw.lower())
    if alias:
        return alias
    # 3) 其他已知计划要素
    for known in ("ContArea", "ContPlanType", "SocialInsuFlag"):
        if raw.lower() == known.lower():
            return known
    return raw


def normalize_factor_value(factor: str, value, spec: dict | None = None) -> str:
    factor = normalize_factor_name(factor, spec)
    if factor == "Spcopay":
        return normalize_spcopay(value)
    if factor in NUMERIC_FACTORS:
        return normalize_number(value, factor)
    if factor == SOCIAL_FACTOR:
        return normalize_social_flag(value)
    if isinstance(value, bool) or value is None:
        raise ValueError(f"{factor} 取值非法: {value!r}")
    text = str(value).strip()
    if text == "":
        raise ValueError(f"{factor} 不能为空")
    return text


def _same_factor_value(factor: str, left: str, right: str) -> bool:
    try:
        a = normalize_factor_value(factor, left)
        b = normalize_factor_value(factor, right)
    except ValueError:
        return str(left).strip().lower() == str(right).strip().lower()
    if factor in NUMERIC_FACTORS:
        try:
            return Decimal(a) == Decimal(b)
        except InvalidOperation:
            return False
    return a.strip().lower() == b.strip().lower()


# --------------------------------------------------------------------------- 责任规格解析

def _normalize_duty_dict(obj: dict, label: str) -> dict:
    unknown = sorted(set(obj) - DUTY_KEYS)
    if unknown:
        raise ValueError(f"{label} 含未知字段 {unknown}；允许: {sorted(DUTY_KEYS)}")
    code = str(obj.get("code") or "").strip().upper()
    if not code:
        raise ValueError(f"{label} 缺少 code（责任编码）")
    params = obj.get("params")
    if params is None:
        params = {}
    if not isinstance(params, dict):
        raise ValueError(f"{label}.params 必须是对象")
    out_params = {}
    for k, v in params.items():
        name = str(k or "").strip()
        if not name:
            raise ValueError(f"{label}.params 存在空要素名")
        if v is None:
            raise ValueError(f"{label}.params.{name} 不能为空")
        out_params[name] = v
    limit = obj.get("limit")
    if limit is not None and str(limit).strip() == "":
        raise ValueError(f"{label}.limit 不能为空")
    return {"code": code, "params": out_params, "limit": limit}


def parse_duty_spec(text, label: str = "duty") -> dict:
    """解析 --duty / duties 项。

    支持：
      CODE                       只选责任
      CODE:LIMIT                 限额简写（按计划配置解析为 AnnuPayLimitMoney 等单一限额因子）
      CODE:FACTOR=VALUE[,F=V...] 显式责任要素
    也可传 dict: {"code": ..., "limit": ..., "params": {...}}。
    """
    if isinstance(text, dict):
        return _normalize_duty_dict(text, label)
    raw = str(text or "").strip()
    if not raw:
        raise ValueError(f"{label} 不能为空")
    code, sep, rest = raw.partition(":")
    code = code.strip().upper()
    if not code:
        raise ValueError(f"{label} 缺少责任编码: {text!r}")
    params: dict = {}
    limit = None
    if sep:
        rest = rest.strip()
        if not rest:
            raise ValueError(f"{label} 冒号后缺少限额或要素: {text!r}")
        if "=" in rest:
            for part in rest.replace(";", ",").split(","):
                part = part.strip()
                if not part:
                    continue
                if "=" not in part:
                    raise ValueError(f"{label} 要素应为 FACTOR=VALUE: {part!r}")
                name, value = part.split("=", 1)
                name = name.strip()
                value = value.strip()
                if not name or value == "":
                    raise ValueError(f"{label} 要素名/值不能为空: {part!r}")
                params[name] = value
        else:
            limit = rest
    return {"code": code, "params": params, "limit": limit}


def normalize_duty_list(items, label: str = "duties") -> list[dict]:
    if not isinstance(items, list):
        raise ValueError(f"{label} 必须是数组")
    if not items:
        raise ValueError(f"{label} 不能为空数组；不选请省略该字段")
    return [parse_duty_spec(item, f"{label}[{idx}]") for idx, item in enumerate(items)]


def parse_kv_pairs(text: str, label: str = "plan-param") -> dict:
    """解析 NAME=VALUE（支持逗号/分号分隔多条）。"""
    raw = str(text or "").strip()
    if not raw:
        raise ValueError(f"{label} 不能为空")
    out: dict = {}
    for part in raw.replace(";", ",").split(","):
        part = part.strip()
        if not part:
            continue
        if "=" not in part:
            raise ValueError(f"{label} 应为 NAME=VALUE: {part!r}")
        name, value = part.split("=", 1)
        name = name.strip()
        value = value.strip()
        if not name:
            raise ValueError(f"{label} 要素名不能为空: {part!r}")
        if value == "":
            raise ValueError(f"{label} 要素 {name} 的值不能为空")
        if name in out and not _same_factor_value(normalize_factor_name(name), str(out[name]), value):
            raise ValueError(f"{label} 重复定义 {name}: {out[name]!r} vs {value!r}")
        if name not in out:
            out[name] = value
    if not out:
        raise ValueError(f"{label} 未解析到 NAME=VALUE")
    return out


def parse_kv_args(values: list[str] | None, label: str = "plan-param") -> dict:
    out: dict = {}
    for item in values or []:
        parsed = parse_kv_pairs(item, label)
        for k, v in parsed.items():
            if k in out and not _same_factor_value(normalize_factor_name(k), str(out[k]), str(v)):
                raise ValueError(f"{label} 重复定义 {k}: {out[k]!r} vs {v!r}")
            if k not in out:
                out[k] = v
    return out


# --------------------------------------------------------------------------- JSON 多被保人

def _load_json(text: str, label: str):
    try:
        return json.loads(text)
    except json.JSONDecodeError as exc:
        raise ValueError(f"{label} 不是合法 JSON: {exc}") from exc


def _validate_keys(obj, allowed: set[str], label: str) -> None:
    if not isinstance(obj, dict):
        raise ValueError(f"{label} 必须是 JSON 对象")
    unknown = sorted(set(obj) - allowed)
    if unknown:
        raise ValueError(f"{label} 含未知字段 {unknown}；允许: {sorted(allowed)}")


def _normalize_sex(value, label: str) -> int:
    if isinstance(value, bool) or value is None:
        raise ValueError(f"{label} 必须是 0 或 1")
    try:
        sex = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{label} 必须是 0 或 1，实际 {value!r}") from exc
    if sex not in (0, 1):
        raise ValueError(f"{label} 必须是 0（男）或 1（女），实际 {value!r}")
    return sex


def _normalize_int(value, field: str, min_value: int = 0) -> int:
    if isinstance(value, bool) or value is None:
        raise ValueError(f"{field} 必须是整数")
    try:
        num = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field} 必须是整数，实际 {value!r}") from exc
    if str(value).strip() not in (str(num), f"{num}.0"):
        raise ValueError(f"{field} 必须是整数，实际 {value!r}")
    if num < min_value:
        raise ValueError(f"{field} 不能小于 {min_value}")
    return num


def _normalize_common_person(obj: dict, label: str) -> dict:
    out = dict(obj)
    if "sex" in out and out["sex"] is not None:
        out["sex"] = _normalize_sex(out["sex"], f"{label}.sex")
    if "age" in out and out["age"] is not None:
        out["age"] = _normalize_int(out["age"], f"{label}.age")
    if "age_days" in out and out["age_days"] is not None:
        out["age_days"] = _normalize_int(out["age_days"], f"{label}.age_days")
    if out.get("age") is not None and out.get("age_days") is not None:
        raise ValueError(f"{label}: age 与 age_days 不能同时指定")
    if out.get("age_days") is not None and out.get("birthday") is not None:
        raise ValueError(f"{label}: age_days 与 birthday 不能同时指定")
    if "birthday" in out and out["birthday"] is not None:
        out["birthday"] = str(out["birthday"]).strip()
        if not out["birthday"]:
            raise ValueError(f"{label}.birthday 不能为空")
    if "id_type" in out and out["id_type"] is not None:
        out["id_type"] = str(out["id_type"]).strip() or "I"
    for k in ("name", "id_no", "phone", "email", "bank_card", "bank_code",
              "address", "occupation", "company", "area"):
        if k in out and out[k] is not None:
            out[k] = str(out[k]).strip()
    return out


def parse_insured_object(obj, label: str = "insured") -> dict:
    _validate_keys(obj, INSURED_KEYS, label)
    out = _normalize_common_person(obj, label)
    # 别名归一到规范键，避免后续字段优先级不清
    if "social_insu" in out:
        if "social_insu_flag" in out and out["social_insu_flag"] != out["social_insu"]:
            raise ValueError(f"{label}: social_insu 与 social_insu_flag 冲突")
        out["social_insu_flag"] = out.pop("social_insu")
    if "social_insu_flag" in out and out["social_insu_flag"] is not None:
        out["social_insu_flag"] = normalize_social_flag(out["social_insu_flag"])
    sp_vals = []
    for key in ("spcopay", "scopay", "spopay"):
        if key in out and out[key] is not None:
            sp_vals.append((key, out.pop(key)))
    if len(sp_vals) > 1:
        raise ValueError(f"{label}: spcopay/scopay/spopay 只能给一个")
    if sp_vals:
        out["spcopay"] = normalize_spcopay(sp_vals[0][1])
    if "deductible" in out and out["deductible"] is not None:
        out["deductible"] = normalize_number(out["deductible"], f"{label}.deductible")
    if "relation" in out and out["relation"] is not None:
        out["relation"] = str(out["relation"]).strip()
        if not out["relation"]:
            raise ValueError(f"{label}.relation 不能为空")
    if "plan_params" in out and out["plan_params"] is not None:
        if not isinstance(out["plan_params"], dict):
            raise ValueError(f"{label}.plan_params 必须是对象")
        out["plan_params"] = {str(k).strip(): v for k, v in out["plan_params"].items()}
    if "duties" in out and out["duties"] is not None:
        out["duties"] = normalize_duty_list(out["duties"], f"{label}.duties")
    if "duty_params" in out and out["duty_params"] is not None:
        out["duty_params"] = _normalize_duty_params_map(out["duty_params"], f"{label}.duty_params")
    return out


def parse_appnt_object(obj, label: str = "appnt") -> dict:
    _validate_keys(obj, APPNT_KEYS, label)
    return _normalize_common_person(obj, label)


def _normalize_duty_params_map(obj, label: str) -> dict:
    if not isinstance(obj, dict):
        raise ValueError(f"{label} 必须是对象（DutyCode -> {Factor: Value}）")
    out = {}
    for code, mapping in obj.items():
        duty_code = str(code or "").strip().upper()
        if not duty_code:
            raise ValueError(f"{label} 含空责任编码")
        if not isinstance(mapping, dict):
            raise ValueError(f"{label}.{code} 必须是对象")
        params = {}
        for k, v in mapping.items():
            name = str(k or "").strip()
            if not name:
                raise ValueError(f"{label}.{code} 含空要素名")
            if v is None:
                raise ValueError(f"{label}.{code}.{name} 不能为空")
            params[name] = v
        out[duty_code] = params
    return out


def parse_insured_arg(text: str, label: str = "--insured") -> dict:
    obj = _load_json(text, label)
    return parse_insured_object(obj, label)


def parse_appnt_arg(text: str, label: str = "--appnt") -> dict:
    obj = _load_json(text, label)
    return parse_appnt_object(obj, label)


def parse_json_file(path: str, label: str):
    p = Path(str(path)).expanduser()
    if not p.is_file():
        raise ValueError(f"{label} 文件不存在: {path}")
    try:
        text = p.read_text(encoding="utf-8-sig")
    except OSError as exc:
        raise ValueError(f"{label} 读取失败: {path}: {exc}") from exc
    return _load_json(text, f"{label} {path}")


def parse_insureds_file(path: str) -> tuple[list[dict], dict | None]:
    """读取多被保人文件：JSON 数组，或 {"appnt": {...}, "insureds": [...]}。"""
    data = parse_json_file(path, "--insureds-file")
    appnt = None
    if isinstance(data, list):
        insureds_raw = data
    elif isinstance(data, dict):
        unknown = sorted(set(data) - {"insureds", "appnt"})
        if unknown:
            raise ValueError(
                f"--insureds-file {path} 含未知顶层字段 {unknown}；"
                "允许: ['appnt', 'insureds'] 或直接传被保人数组"
            )
        if "insureds" not in data:
            raise ValueError(f"--insureds-file {path} 缺少 insureds 数组")
        insureds_raw = data["insureds"]
        if data.get("appnt") is not None:
            appnt = parse_appnt_object(data["appnt"], f"{path}:appnt")
    else:
        raise ValueError(f"--insureds-file {path} 顶层必须是数组或对象")
    if not isinstance(insureds_raw, list):
        raise ValueError(f"--insureds-file {path}: insureds 必须是数组")
    insureds = [parse_insured_object(item, f"{path}:insureds[{idx}]")
                for idx, item in enumerate(insureds_raw)]
    return insureds, appnt


def parse_appnt_file(path: str) -> dict:
    data = parse_json_file(path, "--appnt-file")
    return parse_appnt_object(data, f"{path}")


# --------------------------------------------------------------------------- 计划配置查询

def _plan_code(spec: dict) -> str | None:
    plan = (spec or {}).get("plan") or {}
    code = plan.get("plan_code")
    return str(code).strip() if code else None


def _plan_rows(spec: dict, duty_code: str | None = None,
               factor: str | None = None, risk_code: str | None = None) -> list[dict]:
    spec = spec or {}
    plan_code = _plan_code(spec)
    rows = spec.get("plan_duty_params") or []
    out = []
    for row in rows:
        if plan_code and str(row.get("plan_code") or "").strip() != plan_code:
            continue
        row_risk = str(row.get("risk_code") or "").strip()
        if risk_code and row_risk and row_risk != risk_code:
            continue
        if duty_code is not None:
            if str(row.get("duty_code") or "").strip().upper() != duty_code.upper():
                continue
        if factor is not None:
            if str(row.get("cal_factor") or "").strip().lower() != factor.lower():
                continue
        out.append(row)
    return out


def _has_plan_config(spec: dict) -> bool:
    """当前 spec 是否有计划要素配置（实时 LDPlanDutyParam 已装入）。"""
    return bool(_plan_code(spec)) and bool(spec.get("plan_duty_params"))


def _split_fixed_allowed(rows: list[dict]) -> tuple[list[str], list[str]]:
    fixed, allowed = [], []
    for row in rows:
        value = row.get("cal_factor_value")
        text = "" if value is None else str(value).strip()
        sure = str(row.get("sure_flag") or "").strip().upper()
        if sure == "Y":
            fixed.append(text)
        else:
            allowed.append(text)
    return fixed, allowed


def _validate_value_for_rows(spec: dict, duty_code: str, factor: str, value: str,
                             risk_code: str | None = None) -> None:
    rows = _plan_rows(spec, duty_code, factor, risk_code)
    plan_code = _plan_code(spec)
    if not rows:
        if _has_plan_config(spec):
            raise ValueError(f"计划 {plan_code} 的责任 {duty_code} 未配置参数 {factor}")
        if factor in DUTY_PARAM_TAGS or factor in PLAN_FACTOR_TAGS:
            return
        raise ValueError(f"责任 {duty_code} 不支持参数 {factor}（无计划配置，已知: {', '.join(DUTY_PARAM_TAGS)}）")
    fixed, allowed = _split_fixed_allowed(rows)
    fixed_nonempty = [v for v in fixed if v != ""]
    allowed_nonempty = [v for v in allowed if v != ""]
    if fixed_nonempty:
        if not any(_same_factor_value(factor, value, v) for v in fixed_nonempty):
            raise ValueError(
                f"计划 {plan_code} 将责任 {duty_code} 的 {factor} 固定为 "
                f"{fixed_nonempty[0]}，不能设为 {value}"
            )
    elif allowed_nonempty:
        if not any(_same_factor_value(factor, value, v) for v in allowed_nonempty):
            raise ValueError(
                f"责任 {duty_code} 的 {factor}={value} 不在计划 {plan_code} 允许值内: "
                + ", ".join(allowed_nonempty)
            )
    else:
        raise ValueError(f"计划 {plan_code} 的责任 {duty_code} 未配置 {factor} 的可用值")


def resolve_limit_factor(spec: dict, duty_code: str, risk_code: str | None = None) -> str:
    """为 ``CODE:LIMIT`` 简写选择限额因子。

    优先 AnnuPayLimitMoney；否则在计划配置中找该责任唯一一个非固定、属于
    DUTY_PARAM_TAGS 的可选因子。找不到/不唯一时显式报错，要求写 FACTOR=VALUE。
    """
    rows = _plan_rows(spec, duty_code, None, risk_code)
    if rows:
        for row in rows:
            factor = str(row.get("cal_factor") or "").strip()
            if factor.lower() == "annupaylimitmoney":
                return normalize_factor_name(factor, spec)
        candidates = []
        for row in rows:
            factor = str(row.get("cal_factor") or "").strip()
            if not factor or factor in candidates:
                continue
            if str(row.get("sure_flag") or "").strip().upper() == "Y":
                continue
            if factor in DUTY_PARAM_TAGS:
                candidates.append(factor)
        if len(candidates) == 1:
            return normalize_factor_name(candidates[0], spec)
        raise ValueError(
            f"责任 {duty_code} 的限额简写无法唯一对应计划要素"
            + (f"（候选: {', '.join(candidates)}）" if candidates else "")
            + "；请使用 --duty CODE:FACTOR=VALUE"
        )
    if _has_plan_config(spec):
        raise ValueError(f"计划 {_plan_code(spec)} 的责任 {duty_code} 没有可配置的限额要素")
    return "AnnuPayLimitMoney"


# --------------------------------------------------------------------------- 要素解析

def _merge_factor_map(dest: dict, src: dict | None, spec: dict, label: str,
                      overwrite: bool = False) -> None:
    for raw_name, raw_value in (src or {}).items():
        factor = normalize_factor_name(raw_name, spec)
        if (factor in dest and not overwrite
                and not _same_factor_value(factor, str(dest[factor]), str(raw_value))):
            raise ValueError(f"{label} 重复定义 {factor}: {dest[factor]!r} vs {raw_value!r}")
        if factor not in dest or overwrite:
            dest[factor] = raw_value


def _first_present(*values):
    for value in values:
        if value is not None:
            return value
    return None


def _duty_rule_list(spec: dict, recipe: dict | None) -> list[dict]:
    rules = spec.get("duty_rules")
    if rules is None:
        rules = (recipe or {}).get("dutyRules")
    if rules is None:
        return []
    if not isinstance(rules, list):
        raise ValueError("dutyRules/duty_rules 必须是数组")
    return rules


def _check_duty_rules(selected: list[str], rules: list[dict]) -> None:
    for idx, rule in enumerate(rules):
        if not isinstance(rule, dict):
            raise ValueError(f"dutyRules[{idx}] 必须是对象")
        codes = [str(c or "").strip().upper() for c in (rule.get("codes") or [])]
        if not codes:
            raise ValueError(f"dutyRules[{idx}] 缺少 codes")
        name = str(rule.get("name") or "责任组合").strip() or "责任组合"
        count = sum(1 for code in selected if code in codes)
        minimum = rule.get("min")
        maximum = rule.get("max")
        if minimum is not None and count < int(minimum):
            raise ValueError(
                f"{name} 至少选择 {minimum} 项（候选: {', '.join(codes)}；当前已选: "
                f"{', '.join(c for c in selected if c in codes) or '无'}）"
            )
        if maximum is not None and count > int(maximum):
            raise ValueError(
                f"{name} 最多选择 {maximum} 项（已选: "
                f"{', '.join(c for c in selected if c in codes)}）"
            )


def resolve_insured_elements(spec: dict, intent: dict, insured: dict | None,
                             recipe: dict | None = None) -> dict:
    """解析一个被保人的计划/责任要素，并对照实时计划配置校验。

    返回:
      {"social_insu_flag": str|None, "cont_area": str|None,
       "duties": [{"code": str, "params": {factor: canonical_value}}, ...]}
    """
    spec = spec or {}
    intent = intent or {}
    insured = insured or {}
    recipe = recipe or {}
    main_risk = str(spec.get("main_risk") or "").strip() or None

    # 1) 合并全局/单被保人要素：顶层默认 -> 被保人覆盖
    raw_factors: dict = {}
    _merge_factor_map(raw_factors, intent.get("plan_params"), spec, "intent.plan_params")
    for key, factor in (("deductible", "Deductible"), ("spcopay", "Spcopay")):
        value = intent.get(key)
        if value is not None:
            norm = normalize_factor_value(factor, value, spec)
            if (factor in raw_factors
                    and not _same_factor_value(factor, str(raw_factors[factor]), norm)):
                raise ValueError(f"{factor} 与 plan_params 同时给出且不一致: {raw_factors[factor]!r} vs {norm!r}")
            raw_factors[factor] = norm
    _merge_factor_map(raw_factors, insured.get("plan_params"), spec,
                      "insured.plan_params", overwrite=True)
    for key, factor in (("deductible", "Deductible"), ("spcopay", "Spcopay")):
        value = insured.get(key)
        if value is not None:
            raw_factors[factor] = normalize_factor_value(factor, value, spec)

    # 2) 社保身份（被保人级）
    social_flag = _first_present(insured.get("social_insu_flag"), intent.get("social_insu_flag"))
    if social_flag is not None:
        social_flag = normalize_social_flag(social_flag)
    if "SocialInsuFlag" in raw_factors:
        plan_social = normalize_social_flag(raw_factors.pop("SocialInsuFlag"))
        if social_flag is not None and social_flag != plan_social:
            raise ValueError(f"SocialInsuFlag 与 plan_params.SocialInsuFlag 不一致: {social_flag} vs {plan_social}")
        social_flag = plan_social if social_flag is None else social_flag

    # 3) 保障区域（Plan 级）
    cont_area = _first_present(insured.get("cont_area"), intent.get("cont_area"))
    if "ContArea" in raw_factors:
        plan_area = normalize_factor_value("ContArea", raw_factors.pop("ContArea"), spec)
        if cont_area is not None and str(cont_area).strip() != plan_area:
            raise ValueError(f"cont_area 与 plan_params.ContArea 不一致: {cont_area!r} vs {plan_area!r}")
        cont_area = plan_area if cont_area is None else str(cont_area).strip()
    for factor in PLAN_FACTOR_TAGS:
        if factor in raw_factors:
            raise ValueError(f"参数 {factor} 由计划配置决定，不支持通过 plan_params/--plan-param 修改")
    if cont_area is not None:
        cont_area = str(cont_area).strip()
        if cont_area == "":
            raise ValueError("cont_area 不能为空")
        if _has_plan_config(spec):
            rows = _plan_rows(spec, None, "ContArea", main_risk)
            if rows:
                fixed, allowed = _split_fixed_allowed(rows)
                fixed_nonempty = [v for v in fixed if v != ""]
                allowed_nonempty = [v for v in allowed if v != ""]
                if fixed_nonempty and not any(str(cont_area) == v for v in fixed_nonempty):
                    raise ValueError(f"计划 {_plan_code(spec)} 的 ContArea 固定为 {fixed_nonempty[0]}，不能设为 {cont_area}")
                if not fixed_nonempty and allowed_nonempty and cont_area not in allowed_nonempty:
                    raise ValueError(f"计划 {_plan_code(spec)} 的 ContArea 不在允许值内: {', '.join(allowed_nonempty)}")

    # 4) 责任列表
    duty_configs = [d for d in (spec.get("duties") or []) if d.get("duty_code")]
    valid_duties = {str(d.get("duty_code")).strip().upper(): d for d in duty_configs}
    raw_duties = None
    if "duties" in insured and insured.get("duties") is not None:
        raw_duties = normalize_duty_list(insured["duties"], "insured.duties")
    elif "duties" in intent and intent.get("duties") is not None:
        raw_duties = normalize_duty_list(intent["duties"], "intent.duties")

    explicit = raw_duties is not None
    if raw_duties is None:
        if valid_duties and bool(recipe.get("needDuty")):
            first_code = str(duty_configs[0].get("duty_code")).strip().upper()
            raw_duties = [{"code": first_code, "params": {}, "limit": None}]
        else:
            raw_duties = []

    # duty_params 映射（支持全局/被保人）
    duty_params_map: dict = {}
    for source, label in ((intent.get("duty_params"), "intent.duty_params"),
                          (insured.get("duty_params"), "insured.duty_params")):
        if source is None:
            continue
        normalized = _normalize_duty_params_map(source, label)
        for code, mapping in normalized.items():
            bucket = duty_params_map.setdefault(code, {})
            for k, v in mapping.items():
                factor = normalize_factor_name(k, spec)
                if factor in bucket and not _same_factor_value(factor, str(bucket[factor]), str(v)):
                    raise ValueError(f"{label}.{code}.{factor} 重复且不一致: {bucket[factor]!r} vs {v!r}")
                bucket[factor] = v

    selected_codes = [d["code"] for d in raw_duties]
    dup = sorted({c for c in selected_codes if selected_codes.count(c) > 1})
    if dup:
        raise ValueError(f"责任重复选择: {', '.join(dup)}")
    if valid_duties:
        unknown = [c for c in selected_codes if c not in valid_duties]
        if unknown:
            raise ValueError(
                f"责任 {', '.join(unknown)} 不在产品 {main_risk or spec.get('product', {}).get('risk_code', '')} 配置内；"
                f"可选: {', '.join(valid_duties)}"
            )
    elif explicit:
        raise ValueError(f"产品 {main_risk or ''} 没有可比对的责任配置，不能显式选择责任")

    _check_duty_rules(selected_codes, _duty_rule_list(spec, recipe))

    extra_duty_params = sorted(set(duty_params_map) - set(selected_codes))
    if extra_duty_params:
        raise ValueError(
            f"duty_params 中的责任 {', '.join(extra_duty_params)} 未出现在 duties 中"
        )

    # 5) 逐责任生成报文要素
    duties_out: list[dict] = []
    applied_global: set[str] = set()
    for duty in raw_duties:
        code = duty["code"]
        per_duty: dict = {}
        # duty_params 映射先合并，再与 duty.params / limit 合并
        for raw_name, raw_value in (duty_params_map.get(code) or {}).items():
            factor = normalize_factor_name(raw_name, spec)
            per_duty[factor] = raw_value
        for raw_name, raw_value in (duty.get("params") or {}).items():
            factor = normalize_factor_name(raw_name, spec)
            if factor in per_duty and not _same_factor_value(factor, str(per_duty[factor]), str(raw_value)):
                raise ValueError(
                    f"责任 {code} 的参数 {factor} 同时由 params 与 duty_params 给出且不一致: "
                    f"{per_duty[factor]!r} vs {raw_value!r}"
                )
            per_duty[factor] = raw_value
        if duty.get("limit") is not None:
            limit_factor = resolve_limit_factor(spec, code, main_risk)
            limit_value = duty["limit"]
            if limit_factor in per_duty and not _same_factor_value(limit_factor, str(per_duty[limit_factor]), str(limit_value)):
                raise ValueError(
                    f"责任 {code} 的 limit 与显式 {limit_factor} 不一致: "
                    f"{per_duty[limit_factor]!r} vs {limit_value!r}"
                )
            per_duty.setdefault(limit_factor, limit_value)

        resolved_params: dict = {}
        # 全局/被保人默认要素：仅作用于计划中为该责任配置了该要素的责任
        for factor, raw_value in raw_factors.items():
            value = normalize_factor_value(factor, raw_value, spec)
            rows = _plan_rows(spec, code, factor, main_risk)
            if rows:
                _validate_value_for_rows(spec, code, factor, value, main_risk)
                resolved_params[factor] = value
                applied_global.add(factor)
            elif _has_plan_config(spec):
                continue
            elif factor in DUTY_PARAM_TAGS:
                resolved_params[factor] = value
                applied_global.add(factor)
            else:
                raise ValueError(f"责任 {code} 不支持参数 {factor}")

        # 责任级显式要素
        for factor, raw_value in per_duty.items():
            if factor == SOCIAL_FACTOR:
                value = normalize_social_flag(raw_value)
                if social_flag is not None and social_flag != value:
                    raise ValueError(
                        f"责任 {code} 的 SocialInsuFlag 与被保人社保身份不一致: {social_flag} vs {value}"
                    )
                social_flag = value
                continue
            if factor in ("ContArea", "ContPlanType"):
                raise ValueError(f"参数 {factor} 是计划级要素，不能写在责任级参数中: 责任 {code}")
            value = normalize_factor_value(factor, raw_value, spec)
            _validate_value_for_rows(spec, code, factor, value, main_risk)
            resolved_params[factor] = value

        duties_out.append({"code": code, "params": resolved_params})

    # 6) 全局要素必须至少落在一个已选责任上
    for factor in raw_factors:
        if factor not in applied_global:
            raise ValueError(
                f"所选责任都未配置参数 {factor}；请检查 --plan-param/责任人要素或计划配置"
            )

    # 7) 社保身份与计划固定值核对（允许 LDCode 全量 0/1/2，不用计划 N 列表限制）
    if social_flag is not None:
        for duty in duties_out:
            rows = _plan_rows(spec, duty["code"], SOCIAL_FACTOR, main_risk)
            if not rows:
                continue
            fixed, _allowed = _split_fixed_allowed(rows)
            fixed_nonempty = [v for v in fixed if v != ""]
            if fixed_nonempty and not any(normalize_social_flag(v) == social_flag for v in fixed_nonempty):
                raise ValueError(
                    f"计划 {_plan_code(spec)} 将责任 {duty['code']} 的 SocialInsuFlag 固定为 "
                    f"{fixed_nonempty[0]}，不能设为 {social_flag}"
                )

    return {
        "social_insu_flag": social_flag,
        "cont_area": cont_area,
        "duties": duties_out,
        "explicit_duties": explicit,
    }


def load_recipe(spec: dict) -> dict:
    """读取产品档案（配方）；失败告警后按无配方处理，不静默。"""
    code = (spec or {}).get("main_risk") or (spec or {}).get("product", {}).get("risk_code")
    if not code:
        return {}
    try:
        import product_recipes
        return product_recipes.get(code) or {}
    except Exception as exc:                                   # noqa: BLE001
        diag.warn("policy_params.recipe", exc, f"产品档案读取失败: {code}")
        return {}


def validate_intent_for_spec(intent: dict, spec: dict,
                             recipe: dict | None = None) -> list[dict]:
    """在发送前按当前 spec 校验所有被保人的计划要素；返回解析结果列表。"""
    recipe = load_recipe(spec) if recipe is None else recipe
    insureds = intent.get("insureds")
    if isinstance(insureds, list) and insureds:
        results = []
        for idx, ins in enumerate(insureds, 1):
            try:
                results.append(resolve_insured_elements(spec, intent, ins, recipe))
            except ValueError as exc:
                raise ValueError(f"被保人 {idx}: {exc}") from exc
        return results
    # 旧单被保人参数：顶层字段由 people 挂到被保人，这里用 intent 作为来源
    pseudo = {
        "social_insu_flag": intent.get("social_insu_flag"),
        "deductible": intent.get("deductible"),
        "spcopay": intent.get("spcopay"),
        "plan_params": intent.get("plan_params"),
        "duties": intent.get("duties"),
        "duty_params": intent.get("duty_params"),
        "cont_area": intent.get("cont_area"),
    }
    try:
        return [resolve_insured_elements(spec, intent, pseudo, recipe)]
    except ValueError as exc:
        raise ValueError(f"被保人 1: {exc}") from exc
