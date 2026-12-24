#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 ProductSpec + Intent 生成 010001 XML（通用壳 + ProductDetails）。"""
from __future__ import annotations

import copy
import datetime as dt
import random
import re
import xml.etree.ElementTree as ET
from pathlib import Path

import diag
import people
import policy_params

SKILL_ROOT = Path(__file__).resolve().parent.parent
SHELL = SKILL_ROOT / "data" / "base_shell.xml"


def set_text(root: ET.Element, path: str, value) -> bool:
    node = root.find(path)
    if node is None:
        return False
    node.text = "" if value is None else str(value)
    return True


def set_contact(container: ET.Element, phone: str | None, email: str | None):
    contacts = container.find("LDContact")
    if contacts is None:
        return
    for c in contacts.findall("Contact"):
        kind = (c.findtext("ContactKind") or "").strip()
        if kind == "1" and phone:
            set_text(c, "ContactNo", phone)
        elif kind == "3" and email:
            set_text(c, "ContactNo", email)


def split_name(name: str):
    name = (name or "").strip()
    if len(name) <= 1:
        return name, name
    return name[0], name[1:]


def set_person_node(node: ET.Element, prefix: str, person: dict):
    if node is None or not isinstance(person, dict):
        return
    last, first = split_name(person.get("name", ""))
    set_text(node, f"{prefix}Name", person.get("name", ""))
    set_text(node, f"{prefix}FirstName", first)
    set_text(node, f"{prefix}LastName", last)
    set_text(node, f"{prefix}Sex", person.get("sex", 0))
    set_text(node, f"{prefix}Birthday", person.get("birthday", ""))
    set_text(node, f"{prefix}IDType", person.get("id_type", "I"))
    set_text(node, f"{prefix}IDNo", person.get("id_no", ""))
    # 核心报文里是裸节点 Stature / Avoirdupois，不带 Appnt/Insured 前缀
    set_text(node, "Stature", person.get("stature", 170))
    set_text(node, "Avoirdupois", person.get("avoirdupois", 65))
    set_text(node, "OccupationCode", person.get("occupation", "0001001"))
    set_text(node, "CompanyOrSchool", person.get("company", "深圳测试科技有限公司"))
    if prefix == "Insured":
        set_text(node, "RelationtoAppnt", person.get("relation", "00"))
        if person.get("social_insu_flag") not in (None, ""):
            set_text(node, "SocialInsuFlag", person.get("social_insu_flag"))
        if person.get("sequence_no") is not None:
            set_text(node, "SequenceNo", person.get("sequence_no"))
    addr = node.find("LDAddress")
    if addr is not None:
        for a in addr.findall("Address"):
            set_text(a, "DetailedAddress", person.get("address"))
            set_text(a, "CompleteAddress", person.get("address"))
    set_contact(node, person.get("phone"), person.get("email"))


def set_people_nodes(root: ET.Element, appnt: dict, insureds: list[dict]):
    """写入 LCAppnt 与 LCInsureds/LCInsured（1..N，SequenceNo 连续）。"""
    appnt_node = root.find("InputData/ContInfo/LCAppnt")
    set_person_node(appnt_node, "Appnt", appnt)

    container = root.find("InputData/ContInfo/LCInsureds")
    if container is None:
        diag.fail("xml_builder.set_people_nodes", "base_shell 缺少 LCInsureds")
    template = container.find("LCInsured")
    if template is None:
        diag.fail("xml_builder.set_people_nodes", "base_shell 缺少 LCInsured")
    for child in list(container.findall("LCInsured")):
        container.remove(child)
    set_text(container, "LCInsuredCount", str(len(insureds)))
    for idx, ins in enumerate(insureds, 1):
        node = copy.deepcopy(template)
        data = dict(ins)
        data["sequence_no"] = idx
        if not data.get("relation"):
            data["relation"] = "00"
        set_person_node(node, "Insured", data)
        container.append(node)


def set_person(root: ET.Element, person: dict):
    """兼容旧入口：person 可以是同一人、{appnt,insured} 或 {appnt,insureds}。"""
    set_people_nodes(root, people.appnt_person(person), people.insured_people(person))


def choose_date(spec: dict, requested: str | None) -> str:
    start = (spec["product"].get("start_date") or "1900-01-01")[:10]
    end = (spec["product"].get("end_date") or "9999-12-31")[:10]
    if spec.get("plan"):
        # 产品与计划取交集：计划不能把产品的停售日覆盖成 9999
        start = max(start, (spec["plan"].get("start_date") or start)[:10])
        end = min(end, (spec["plan"].get("end_date") or end)[:10])
    if requested:
        return str(requested)[:10]
    today = dt.date.today().isoformat()
    if start > end:
        return end
    if start <= today <= end:
        return today
    if end < today:
        # 核心对销售结束日按“不含当日”处理，取最后一天的前一天
        try:
            return (dt.date.fromisoformat(end) - dt.timedelta(days=1)).isoformat()
        except ValueError as e:
            diag.warn("xml_builder.choose_date", e, f"销售结束日不是合法日期: {end!r}；原样返回")
            return end
    if start > today:
        return start
    return today


def cvali_date(spec: dict, intent: dict) -> tuple[str, str]:
    """返回 (PolApplyDate/生效申请日, CValiDate)；CValiDate 默认申请日次日。"""
    date = choose_date(spec, intent.get("date"))
    cvali = intent.get("cvali_date")
    if not cvali:
        try:
            cvali = (dt.date.fromisoformat(date) + dt.timedelta(days=1)).isoformat()
        except ValueError as e:
            diag.warn("xml_builder.cvali_date", e, f"投保日期不是合法日期: {date!r}；CValiDate 原样使用")
            cvali = date
    return date, str(cvali)[:10]


def _load_recipe(spec: dict) -> dict:
    try:
        import product_recipes
        return product_recipes.get(spec.get("main_risk") or "") or {}
    except Exception as e:                                  # noqa: BLE001
        diag.warn("xml_builder.recipe", e, "产品档案读取失败，按计划要素/默认值生成")
        return {}


def _amount_for(spec: dict, risk_code: str, intent: dict) -> tuple[str, str]:
    """返回 (Amnt, Prem) 文本。"""
    limits = spec.get("limits") or {}
    driver = spec.get("driver", "amount")
    if risk_code == spec["main_risk"]:
        if driver == "premium":
            prem = intent.get("prem")
            if prem is None:
                prem = limits.get("min_prem") if (limits.get("min_prem") or 0) > 0 else 10000
            return "", str(prem)
        amount = intent.get("amount")
        if amount is None:
            amount = limits.get("min_amnt") if (limits.get("min_amnt") or 0) > 0 else 100000
        return str(amount), ""
    # 附加险：默认取限额内一个中间值
    mx = limits.get("max_amnt") or 0
    mn = limits.get("min_amnt") or 0
    if mx and mx > 0:
        amnt = min(mx, 5000) if mx >= 5000 else mx
    else:
        amnt = 5000
    if mn and amnt < mn:
        amnt = mn
    return str(amnt), ""


def _append_duty(dutys: ET.Element, code: str, params: dict, amnt: str,
                 elem_value) -> None:
    """追加一个 <Duty>：基础字段 + 计划/责任要素子节点（Deductible/Spcopay/...）。"""
    duty = ET.SubElement(dutys, "Duty")
    ET.SubElement(duty, "DutyCode").text = str(code)
    ET.SubElement(duty, "Amnt").text = amnt
    ET.SubElement(duty, "Mult").text = "1"
    ET.SubElement(duty, "InsuYear").text = str(elem_value("InsuYear", "insu_year"))
    ET.SubElement(duty, "InsuYearFlag").text = str(elem_value("InsuYearFlag", None))
    ET.SubElement(duty, "PayEndYear").text = str(elem_value("PayEndYear", "pay_end_year"))
    ET.SubElement(duty, "PayEndYearFlag").text = str(elem_value("PayEndYearFlag", None))
    ET.SubElement(duty, "PayIntv").text = str(elem_value("PayIntv", "pay_intv"))
    order = ("Deductible", "Spcopay", "AnnuPayLimitMoney", "Copay", "CopayMoney",
             "SpcopayMoney", "PrivateCopay", "SocialInsuFlag")
    for factor in sorted(params or {}, key=lambda f: (
            order.index(f) if f in order else len(order), f)):
        value = params[factor]
        if value in (None, ""):
            continue
        ET.SubElement(duty, factor).text = str(value)


def make_risk(spec: dict, risk_code: str, intent: dict, include_seq: bool,
              insured_seq: int = 1, insured: dict | None = None,
              plan_elements: dict | None = None, recipe: dict | None = None) -> ET.Element:
    r = ET.Element("Risk")
    if include_seq:
        ET.SubElement(r, "InsuredSeqNo").text = str(insured_seq)
    ET.SubElement(r, "RiskCode").text = risk_code
    ET.SubElement(r, "MainRiskCode").text = spec["main_risk"]

    amnt, prem = _amount_for(spec, risk_code, intent)
    ET.SubElement(r, "Amnt").text = amnt
    ET.SubElement(r, "Prem").text = prem
    ET.SubElement(r, "Mult").text = "1"

    plan_params = spec.get("plan_params") or {}
    def pp(factor: str, default):
        return plan_params.get(f"{risk_code}|{factor}", default)

    d = spec["defaults"]
    profile = _load_recipe(spec) if recipe is None else recipe
    recipe_elements = (profile.get("recipe") or {}).get("elements") or {}

    def pick(tag: str, intent_key: str | None, fallback):
        """要素取值：intent > 配方 > 计划要素/默认值。"""
        if intent_key:
            value = intent.get(intent_key)
            if value not in (None, ""):
                return value
        value = recipe_elements.get(tag)
        if value not in (None, ""):
            return value
        return fallback

    # 按 base_shell 的标签顺序输出，补齐空节点：核心按标签名解析，
    # 但 RnewFlag/AutoPayFlag 等节点缺失时部分产品会报要素类异常，补空更稳。
    ET.SubElement(r, "RnewFlag").text = str(pick("RnewFlag", "rnew_flag", ""))
    ET.SubElement(r, "PayIntv").text = str(pick("PayIntv", "pay_intv", pp("PayIntv", d["pay_intv"])))
    ET.SubElement(r, "InsuYear").text = str(pick("InsuYear", "insu_year", pp("InsuYear", d["insu_year"])))
    ET.SubElement(r, "InsuYearFlag").text = str(pick("InsuYearFlag", None, pp("InsuYearFlag", d["insu_year_flag"])))
    ET.SubElement(r, "PayEndYear").text = str(pick("PayEndYear", "pay_end_year", pp("PayEndYear", d["pay_end_year"])))
    ET.SubElement(r, "PayEndYearFlag").text = str(pick("PayEndYearFlag", None, pp("PayEndYearFlag", d["pay_end_year_flag"])))
    ET.SubElement(r, "AutoPayFlag").text = str(pick("AutoPayFlag", "auto_pay_flag", ""))
    ET.SubElement(r, "UintLinkValiFlag").text = str(pick("UintLinkValiFlag", "uint_link_vali_flag", ""))
    ET.SubElement(r, "BasePrem").text = ""
    ET.SubElement(r, "SubFlag").text = ""
    ET.SubElement(r, "BonusGetMode").text = str(pick("BonusGetMode", "bonus_get_mode", ""))
    ET.SubElement(r, "LiveGetMode").text = str(pick("LiveGetMode", "live_get_mode", ""))
    ET.SubElement(r, "GetYear").text = str(pick("GetYear", "get_year", d.get("get_year") or ""))
    ET.SubElement(r, "GetYearFlag").text = str(pick("GetYearFlag", "get_year_flag", d.get("get_year_flag") or "Y"))
    ET.SubElement(r, "GetPeriod").text = str(pick("GetPeriod", "get_period", d.get("get_period") or ""))
    ET.SubElement(r, "GetPeriodFlag").text = str(pick("GetPeriodFlag", "get_period_flag", d.get("get_period_flag") or ""))
    # 起领时间：年金/领取类必录，缺了报「必须录起领时间」或「给付金额计算失败」
    start_date = pick("GetStartDate", "get_start_date", "")
    ET.SubElement(r, "GetStartDate").text = str(start_date).strip() or choose_date(spec, intent.get("date"))
    ET.SubElement(r, "GetStartType").text = str(pick("GetStartType", "get_start_type", "S"))
    ET.SubElement(r, "GetIntv").text = str(pick("GetIntv", "get_intv", d.get("get_intv") or 0))
    ET.SubElement(r, "GetRate").text = ""
    ET.SubElement(r, "RateFlag").text = ""
    ET.SubElement(r, "ReturnPremRatio").text = ""
    dutys = ET.SubElement(r, "Dutys")

    # 是否需要显式带 Duty 明细，与「责任是否全为可选」无关，只能实测：
    #   PNSA044（全 C）不带 -> null；PNLD028（全 C）不带可过；
    #   PNSR047（有 M）不带 -> 保费计算失败，带 -> 成功。
    # 因此由产品档案的 needDuty 决定，默认不带（保持既有产品行为不变）。
    conf_duties = spec.get("duties") or []
    is_main = risk_code == spec.get("main_risk")
    if is_main:
        if plan_elements is None:
            plan_elements = policy_params.resolve_insured_elements(
                spec, intent, insured or {}, recipe=profile)
        duty_specs = plan_elements.get("duties") or []
        ET.SubElement(dutys, "DutyCount").text = str(len(duty_specs))
        for duty in duty_specs:
            _append_duty(
                dutys, duty["code"], duty.get("params") or {},
                amnt or str(intent.get("amount") or ""),
                lambda tag, key, _d=d, _pp=pp: pick(tag, key, _pp(tag, _d.get({
                    "InsuYear": "insu_year", "InsuYearFlag": "insu_year_flag",
                    "PayEndYear": "pay_end_year", "PayEndYearFlag": "pay_end_year_flag",
                    "PayIntv": "pay_intv",
                }.get(tag, tag), ""))),
            )
    else:
        need_duty = bool(profile.get("needDuty"))
        if conf_duties and need_duty:
            picked = conf_duties[0]
            ET.SubElement(dutys, "DutyCount").text = "1"
            _append_duty(
                dutys, str(picked.get("duty_code") or ""), {},
                amnt or str(intent.get("amount") or ""),
                lambda tag, key, _d=d, _pp=pp: pick(tag, key, _pp(tag, _d.get({
                    "InsuYear": "insu_year", "InsuYearFlag": "insu_year_flag",
                    "PayEndYear": "pay_end_year", "PayEndYearFlag": "pay_end_year_flag",
                    "PayIntv": "pay_intv",
                }.get(tag, tag), ""))),
            )
        else:
            ET.SubElement(dutys, "DutyCount").text = "0"

    # 投连险账户（LMRiskApp.RiskType3='3'）：核心要求 Risk/InsuAccounts，
    # 数量必须等于 LMRiskToAcc 记录数，InputMode 只接受 0(按金额)/1(按比例)。
    insu_accounts = profile.get("insuAccounts") or []
    if insu_accounts:
        accs = ET.SubElement(r, "InsuAccounts")
        ET.SubElement(accs, "InsuAccCounts").text = str(len(insu_accounts))
        ET.SubElement(accs, "InputMode").text = "0"
        try:
            total = float(intent.get("prem") or prem or 0)
        except (TypeError, ValueError):
            total = 0.0
        share = round(total / len(insu_accounts), 2) if total else 0.0
        for idx, acc in enumerate(insu_accounts):
            node = ET.SubElement(accs, "InsuAccount")
            ET.SubElement(node, "InsuAccNo").text = str(acc.get("InsuAccNo") or "")
            ET.SubElement(node, "InsuAccName").text = str(acc.get("InsuAccName") or "")
            money = share if idx < len(insu_accounts) - 1 else round(total - share * idx, 2)
            ET.SubElement(node, "InsuAccBala").text = ("%.2f" % money) if total else ""
            ET.SubElement(node, "Currency").text = "01"
    return r


def build(spec: dict, intent: dict, person: dict, attempt: int = 1,
          shell: Path = SHELL) -> str:
    text = shell.read_text(encoding="utf-8")
    text = re.sub(r'encoding="[^"]+"', 'encoding="UTF-8"', text, count=1)
    root = ET.fromstring(text)

    set_text(root, "BaseInfo/TransSeq", str(random.randint(10**18, 10**19 - 1)))
    now = dt.datetime.now()
    set_text(root, "BaseInfo/TransDate", now.strftime("%Y-%m-%d"))
    set_text(root, "BaseInfo/TransTime", now.strftime("%H:%M:%S"))
    set_text(root, "InputData/TryOrDeal", "0" if intent.get("mode") == "quote" else "1")
    set_text(root, "InputData/DealType", "0" if intent.get("mode") == "quote" else "3")

    date, cvali = cvali_date(spec, intent)
    cont = root.find("InputData/ContInfo/LCCont")
    set_text(cont, "PrtNo", "R" + str(random.randint(10**9, 2 * 10**9 - 1)))
    set_text(cont, "OrderNo", "Y" + str(random.randint(10**8, 10**9 - 1)))
    set_text(cont, "PolApplyDate", date)
    set_text(cont, "ReceiptDate", date)
    set_text(cont, "CValiDate", cvali)
    set_text(cont, "ContSignFlag", "Y")
    set_text(cont, "SpecifyValiDate", "N")

    profile = _load_recipe(spec)
    insureds_raw = people.insured_people(person)
    appnt = people.appnt_person(person)
    resolved = []
    xml_insureds = []
    for idx, ins in enumerate(insureds_raw, 1):
        elements = policy_params.resolve_insured_elements(spec, intent, ins, recipe=profile)
        resolved.append(elements)
        data = dict(ins)
        data["sequence_no"] = idx
        if elements.get("social_insu_flag") is not None:
            data["social_insu_flag"] = elements["social_insu_flag"]
        if not data.get("relation"):
            data["relation"] = "00"
        xml_insureds.append(data)
    set_people_nodes(root, appnt, xml_insureds)

    # 支付账户与投保人保持一致，避免"付款人与投保人不一致"
    payer = appnt
    for base in ("InputData/TempFee", "InputData/ContInfo/LCCont/PayInfo"):
        set_text(root, f"{base}/BankAccName", payer.get("name"))
        set_text(root, f"{base}/BankAccNo", payer.get("bank_card"))
        set_text(root, f"{base}/AccIDNo", payer.get("id_no"))
    # TempFee/PayMoney 与首期保费一致：
    #  - 按保费驱动（intent 有 prem）→ 用它，投连险账户金额校验依赖这个值；
    #  - 按保额驱动（无 prem，保费由核心算）→ **保留模板值**，不能清空：
    #    承保（TryOrDeal=1）会报「收款金额不能为空！」，而试算（quote）不校验，很容易漏测。
    pay_money = intent.get("prem")
    if pay_money not in (None, ""):
        set_text(root, "InputData/TempFee/PayMoney", str(pay_money))
    set_text(root, "InputData/TempFee/PayDate", date)

    pd = root.find("InputData/ContInfo/ProductDetails")
    for tag in ("Risks", "Plans"):
        old = pd.find(tag)
        if old is not None:
            pd.remove(old)

    if spec["mode"] == "plan":
        set_text(pd, "InputMode", "0")
        plans = ET.SubElement(pd, "Plans")
        ET.SubElement(plans, "PlanCount").text = str(len(insureds_raw))
        for idx, (ins, elements) in enumerate(zip(insureds_raw, resolved), 1):
            plan_node = ET.SubElement(plans, "Plan")
            ET.SubElement(plan_node, "InsuredSeqNo").text = str(idx)
            ET.SubElement(plan_node, "ContPlanCode").text = spec["plan"]["plan_code"]
            cont_area = elements.get("cont_area")
            if cont_area is None:
                cont_area = str(spec["defaults"].get("cont_area") or "")
            ET.SubElement(plan_node, "ContArea").text = cont_area
            risks = ET.SubElement(plan_node, "Risks")
            codes = [r["risk_code"] for r in spec.get("plan_risks") or []]
            if spec["main_risk"] not in codes:
                codes.insert(0, spec["main_risk"])
            ET.SubElement(risks, "RiskCount").text = str(len(codes))
            for code in codes:
                use_elements = elements if code == spec["main_risk"] else None
                risks.append(make_risk(
                    spec, code, intent, include_seq=False, insured_seq=idx,
                    insured=ins, plan_elements=use_elements, recipe=profile))
    else:
        set_text(pd, "InputMode", "1")
        risks = ET.SubElement(pd, "Risks")
        ET.SubElement(risks, "RiskCount").text = str(len(insureds_raw))
        for idx, (ins, elements) in enumerate(zip(insureds_raw, resolved), 1):
            risks.append(make_risk(
                spec, spec["main_risk"], intent, include_seq=True, insured_seq=idx,
                insured=ins, plan_elements=elements, recipe=profile))

    return '<?xml version="1.0" encoding="UTF-8"?>' + ET.tostring(root, encoding="unicode")
