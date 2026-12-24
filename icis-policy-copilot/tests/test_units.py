#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""单元回归：销售日期交集、计划/产品切换、资产年龄匹配、期交年龄分类、异常不静默、覆盖参数生成。"""
import io
import json
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import argparse
import xml.etree.ElementTree as ET

import auto_retry
import coverage
import data_factory
import domains
import people
import policy
import policy_params
import runtime_schema
import xml_builder


def test_date_intersection():
    spec = {
        "product": {"start_date": "2024-08-01", "end_date": "2025-09-01"},
        "plan": {"start_date": "2024-08-01", "end_date": "9999-01-01"},
    }
    got = xml_builder.choose_date(spec, None)
    assert got == "2025-08-31", got


def test_product_switch():
    intent = {"_product_candidates": ["P1", "P2"], "_tried_products": []}
    assert auto_retry._next_product(intent, "P1") == "P2"
    assert auto_retry._next_product(intent, "P2") is None


def test_asset_age_match():
    assert not auto_retry._asset_matches({"intent": {"age": 39, "sex": 0}}, {"age": 60, "sex": 0})
    assert auto_retry._asset_matches({"intent": {"age": 60, "sex": 0}}, {"age": 60, "sex": 0})


def test_period_age_classify():
    assert auto_retry.classify({"result_msg": "期交产品，投保人年龄不得达到或超过60周岁"}) == "product"


def test_partial_appnt_single():
    person, separate = auto_retry._make_people(
        {"appnt_name": "卡夫卡", "appnt_age": 60, "appnt_sex": 0})
    assert separate is False
    assert person["name"] == "卡夫卡"
    assert person["age"] == 60
    assert person["sex"] == 0


def test_exact_age_birthday():
    import datetime as dt
    today = dt.date.today()
    for _ in range(20):
        p = data_factory.make_person(0, 60)
        b = dt.date.fromisoformat(p["birthday"])
        age = today.year - b.year - ((today.month, today.day) < (b.month, b.day))
        assert age == 60, (p["birthday"], age)


def test_identity_keeps_appnt_name():
    person = data_factory.make_person(0, 60, "卡夫卡")
    intent = {"locked": {"appnt_name": True}}
    person, intent, ok, reason = auto_retry._adjust(intent, {}, person, "identity", {})
    assert ok is True, reason
    assert person["name"] == "卡夫卡", person["name"]


def test_premium_failure_switch_only_when_product_unlocked():
    msg = {"result_msg": "保费计算失败"}
    assert auto_retry.classify(msg, {"locked": {}}) == "product"
    assert auto_retry.classify(msg, {"locked": {"product": True}}) == "terms"


def test_model_schema_single_source():
    assert len(runtime_schema.tables()) == 9
    assert "risk_code" in runtime_schema.columns("products")
    assert "get_end_period" in runtime_schema.columns("get_plans")
    assert runtime_schema.RUNTIME_SCHEMA.startswith("DROP TABLE IF EXISTS products;")


def test_plan_switch():
    spec = {
        "plan": {"plan_code": "A"},
        "plans": [{"plan_code": "A"}, {"plan_code": "B"}],
    }
    intent = {"locked": {}}
    person = {"name": "测试"}
    person, intent, ok, reason = auto_retry._adjust(intent, spec, person, "plan", {})
    assert ok is True, reason
    assert intent["plan"] == "B", intent
    assert intent.get("_reload_spec") is True


def test_no_silent_fallback():
    """非法日期必须告警后再降级，不能静默原样使用。"""
    old, sys.stderr = sys.stderr, io.StringIO()
    try:
        got = xml_builder.choose_date({"product": {"start_date": "2020-01-01",
                                                   "end_date": "2025-13-45"}}, None)
        err = sys.stderr.getvalue()
    finally:
        sys.stderr = old
    assert got == "2025-13-45", got
    assert "[WARN] xml_builder.choose_date" in err, err


def test_coverage_age():
    assert coverage.pick_age({"min_insured_age": 0, "max_insured_age": 65}) == 40
    assert coverage.pick_age({"min_insured_age": 0, "max_insured_age": 17}) == 8
    assert coverage.pick_age({"min_insured_age": 0, "max_insured_age": 15}) == 7
    assert coverage.pick_age({"min_insured_age": 30, "max_insured_age": 60}) == 40
    assert coverage.pick_age({"min_insured_age": 45, "max_insured_age": 60}) == 52
    assert coverage.pick_age({"min_insured_age": 0, "max_insured_age": 1000}) == 40
    assert coverage.pick_age({"min_insured_age": 18, "max_insured_age": None}) == 40


def test_coverage_sex_stable():
    assert coverage.pick_sex("PPLQ025") in (0, 1)
    assert coverage.pick_sex("PPLQ025") == coverage.pick_sex("PPLQ025")


def test_coverage_money():
    assert coverage.pick_money(
        {"driver": "amount", "limits": {"min_amnt": 50000, "max_amnt": 200000}}) == ("amount", 100000, None)
    assert coverage.pick_money(
        {"driver": "amount", "limits": {"min_amnt": 300000, "max_amnt": 400000}})[1] == 300000
    assert coverage.pick_money(
        {"driver": "premium", "limits": {"min_prem": 5000, "max_prem": 8000}})[1:] == (None, 8000)
    assert coverage.pick_money({"driver": "amount", "limits": {}})[1] == 100000


def test_coverage_plan_choice():
    plan, source = coverage.choose_plan(
        {"plans": [{"plan_code": "A", "state": None}, {"plan_code": "B", "state": "9"}]})
    assert (plan["plan_code"], source) == ("B", "approved")
    plan, source = coverage.choose_plan({"plans": [{"plan_code": "A", "state": None}]})
    assert (plan["plan_code"], source) == ("A", "unapproved")
    assert coverage.choose_plan({"plans": []}) == (None, "none")


def test_coverage_separate_people():
    child = {"min_insured_age": 0, "max_insured_age": 17,
             "min_appnt_age": 18, "max_appnt_age": 1000}
    assert coverage.needs_separate_people(child, 8) is True
    assert coverage.pick_appnt_age(child, 8) == 40
    adult = {"min_insured_age": 18, "max_insured_age": 60,
             "min_appnt_age": 18, "max_appnt_age": 1000}
    assert coverage.needs_separate_people(adult, 40) is False
    capped = {"min_insured_age": 18, "max_insured_age": 80,
              "min_appnt_age": 18, "max_appnt_age": 64}
    assert coverage.needs_separate_people(capped, 70) is True
    assert coverage.pick_appnt_age(capped, 70) == 64


def test_coverage_reason_mapping():
    assert coverage.reason_from_spec_error(ValueError("产品没有责任配置: X")) == "config_missing"
    assert coverage.reason_from_spec_error(ValueError("产品不存在: X")) == "config_missing"
    assert coverage.reason_from_spec_error(ValueError("计划 ZZ 不存在或不在销售期")) == "off_sale"
    assert coverage.reason_from_spec_error(ValueError("boom")) == "unknown"
    assert coverage.reason_from_preflight(
        {"message": "产品/计划已停售（销售结束日 2025-09-01，不含当日）"}) == "off_sale"
    assert coverage.reason_from_preflight(
        {"message": "产品最高投保年龄 60，换下一个产品"}) == "age_limit"
    assert coverage.reason_from_preflight({"message": "x"}) == "unknown"


def test_domain_classify():
    assert domains.classify("H", "H1") == "重疾"
    assert domains.classify("H", "H2") == "医疗"
    assert domains.classify("H", "H4") == "护理"
    assert domains.classify("A", "") == "意外"
    assert domains.classify("L", "L2") == "终身寿险"
    assert domains.classify("L", "L3") == "两全"
    assert domains.classify("R", "R1") == "持续年金"
    assert domains.classify("R", "R2") == "非持续年金"
    assert domains.classify("Z", "Z9") is None


def test_env_db_binding_and_endpoint_guard():
    import db
    import core_client

    env = db.load_env()
    assert env["env"] in ("UAT", "SIT"), env
    assert env["database"] == "ICIS_PRD"
    assert env["connection_id"] and env["connection_name"]
    assert db.source_info()["system"] == "ICIS"
    assert db.render_sql(
        "SELECT * FROM T WHERE a=:a AND b=':a' AND c=:b -- :a\n",
        {"a": "O'x", "b": None},
    ) == "SELECT * FROM T WHERE a='O''x' AND b=':a' AND c=NULL -- :a\n"
    assert db.render_sql("SELECT :a, :b FROM T", [42, "x"]) == "SELECT 42, 'x' FROM T"
    for bad in ("SELECT 1 FROM T WHERE a=:missing",):
        try:
            db.render_sql(bad, {})
        except ValueError:
            pass
        else:
            raise AssertionError("缺少绑定参数未报错")

    core_client.check_endpoint("http://10.142.124.246:9080/iCIS/services/WebServiceServer",
                               ["10.142.124.246"])
    try:
        core_client.check_endpoint("http://10.142.124.210:9080/iCIS/services/WebServiceServer",
                                   ["10.142.124.246"])
    except RuntimeError:
        pass
    else:
        raise AssertionError("不在 allowed_hosts 的地址未被拦截")


def test_coverage_entry_schema():
    entry = {
        "schema_version": 1,
        "env": "UAT",
        "system": "ICIS",
        "schema": "ICIS_PRD",
        "product": "PPLQ025",
        "plan": None,
        "mode": "risk",
        "status": "unverified",
        "input": {"sex": 0, "age": 40, "amount": 10000, "prem": None,
                  "pay_intv": 12, "relation": "00"},
        "expected": {"appflag": None, "prem": None, "amnt": None, "plan": None},
        "notes": ["driver=amount"],
        "verified_at": "2026-11-06T19:00:00+08:00",
        "skill_version": "0.6.0",
    }
    coverage.validate_entry(entry)

    for bad, needle in (
        (dict(entry, extra_field=1), "不允许的字段"),
        (dict(entry, status="ok"), "枚举"),
        ({k: v for k, v in entry.items() if k != "expected"}, "expected"),
        ({k: v for k, v in entry.items() if k != "env"}, "env"),
        (dict(entry, input={"sex": 2, "age": 40}), "枚举"),
    ):
        try:
            coverage.validate_entry(bad)
        except ValueError as exc:
            assert needle in str(exc), (needle, str(exc))
        else:
            raise AssertionError(f"schema 未拦截: {bad}")


def test_coverage_index_roundtrip():
    entry = {
        "schema_version": 1, "env": "UAT", "system": "ICIS", "schema": "ICIS_PRD",
        "product": "A", "plan": None, "mode": "risk",
        "status": "unverified",
        "input": {"sex": 0, "age": 40, "amount": 1000, "prem": None,
                  "pay_intv": 12, "relation": "00"},
        "expected": {"appflag": None, "prem": None, "amnt": None, "plan": None},
        "notes": [], "verified_at": "2026-11-06T19:00:00+08:00", "skill_version": "0.6.0",
    }
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "index.jsonl"
        coverage.save_index({("A", None): entry}, path)
        loaded = coverage.load_index(path)
        assert list(loaded) == [("A", None)], loaded
        path.write_text(json.dumps(entry) + "\n" + json.dumps(entry) + "\n", encoding="utf-8")
        try:
            coverage.load_index(path)
        except ValueError as exc:
            assert "重复记录" in str(exc), exc
        else:
            raise AssertionError("重复 product/plan 未报错")


def test_coverage_skip_and_stale():
    verified = {"product": "A", "plan": None, "status": "verified", "skill_version": "0.6.0"}
    assert coverage._should_skip(verified, "0.6.0", False) is True
    assert coverage._should_skip(verified, "0.6.0", True) is False
    assert coverage._should_skip(
        {"product": "A", "plan": None, "status": "blocked", "skill_version": "0.5.2"},
        "0.6.0", False) is False
    assert coverage._should_skip(None, "0.6.0", False) is False

    entries = {("A", None): {"product": "A", "plan": None, "status": "unverified",
                             "skill_version": "0.6.0", "notes": []}}
    coverage._upsert(entries, {"product": "A", "plan": "P1", "status": "unverified"})
    assert entries[("A", None)]["status"] == "stale"
    assert any(n.startswith("superseded_by_plan=P1") for n in entries[("A", None)]["notes"])

    coverage._mark_stale(entries, {"B"}, "2026-11-06")
    assert entries[("A", "P1")]["status"] == "stale"


def test_l2_intent_locks_generated_input():
    entry = {"product": "PPLQ025", "plan": None, "notes": [],
             "input": {"sex": 1, "age": 40, "amount": None, "prem": 10000,
                       "pay_intv": 12, "relation": "00"}}
    intent = coverage.intent_from_entry(entry, "2026-11-06")
    assert intent["mode"] == "create"
    assert intent["locked"]["product"] is True
    assert intent["locked"]["prem"] is True and "amount" not in intent["locked"]
    assert intent["prem"] == 10000 and intent["amount"] is None

    child = {"product": "PNLD012", "plan": "05T", "notes": ["appnt_age=40"],
             "input": {"sex": 0, "age": 8, "amount": 100000, "prem": None,
                       "pay_intv": 12, "relation": "03"}}
    child_intent = coverage.intent_from_entry(child, "2026-11-06")
    assert child_intent["insured_age"] == 8 and child_intent["appnt_age"] == 40
    assert child_intent["relation"] == "03"

    try:
        coverage.intent_from_entry(dict(child, notes=[]), "2026-11-06")
    except RuntimeError as exc:
        assert "appnt_age" in str(exc), exc
    else:
        raise AssertionError("缺 appnt_age 时不应猜投保人年龄")


def test_l2_reason_mapping():
    assert coverage.reason_from_create({"message": "产品已停售"}) == "off_sale"
    assert coverage.reason_from_create({"message": "被保人年龄超过产品上限"}) == "age_limit"
    assert coverage.reason_from_create({"message": "资料类规则（影像/提示书），不能伪造"}) == "manual_docs"
    assert coverage.reason_from_create({"attempt_log": [{"error_code": "ZLPD025188"}]}) == "rule_block"
    assert coverage.reason_from_create({"message": "保费计算失败"}) == "config_missing"
    assert coverage.reason_from_create({}) == "unknown"


def test_l2_apply_result():
    base = {"schema_version": 1, "env": "UAT", "system": "ICIS", "schema": "ICIS_PRD",
            "product": "X", "plan": None, "mode": "risk",
            "status": "unverified", "input": {"sex": 0, "age": 40, "amount": 100000,
                                              "prem": None, "pay_intv": 12, "relation": "00"},
            "expected": {"appflag": None, "prem": None, "amnt": None, "plan": None},
            "notes": [], "verified_at": "2026-11-06T20:00:00+08:00", "skill_version": "0.6.1"}
    ok = {"ok": True, "attempts": 1, "asset": "C:/tmp/x.json", "timings": {"total_ms": 123},
          "result": {"cont": {"contno": "P1", "appflag": "1", "prem": "10000.0", "amnt": "27907.0"}}}
    entry = json.loads(json.dumps(base))
    coverage.apply_create_result(entry, ok)
    coverage.validate_entry(entry)
    assert entry["status"] == "verified"
    assert entry["result"]["contno"] == "P1" and entry["result"]["attempts"] == 1
    assert entry["expected"] == {"appflag": "1", "prem": 10000, "amnt": 27907, "plan": None}

    zero = json.loads(json.dumps(base))
    zero["input"]["amount"] = None
    zero["input"]["prem"] = 10000
    coverage.apply_create_result(zero, dict(ok, result={"cont": {
        "contno": "P2", "appflag": "1", "prem": "0.0", "amnt": "100000.0"}}))
    assert zero["status"] == "verified" and "zero_premium" in zero["notes"]

    bad = json.loads(json.dumps(base))
    coverage.apply_create_result(bad, {
        "ok": False, "attempts": 2, "message": "规则拦截",
        "attempt_log": [{"error_code": "ZLPD025188"}],
        "result": {"cont": {"appflag": "0"}}, "timings": {"total_ms": 99}})
    coverage.validate_entry(bad)
    assert bad["status"] == "blocked" and bad["reason"] == "rule_block"


def test_l2_select_targets():
    from types import SimpleNamespace

    def entry(code, plan=None):
        return {"product": code, "plan": plan, "status": "unverified",
                "input": {"sex": 0, "age": 40, "amount": 1000, "prem": None,
                          "pay_intv": 12, "relation": "00"}, "notes": []}

    entries = {
        ("A1", None): entry("A1"), ("A2", None): entry("A2"),
        ("B1", "P1"): entry("B1", "P1"), ("B2", "P2"): entry("B2", "P2"),
        ("C1", None): entry("C1"), ("C2", None): entry("C2"), ("C3", None): entry("C3"),
    }
    detail = {
        "A1": {"category": "意外", "plan_source": "none"},
        "A2": {"category": "意外", "plan_source": "approved"},
        "B1": {"category": "终身寿险", "plan_source": "unapproved"},
        "B2": {"category": "终身寿险", "plan_source": "approved"},
        "C1": {"category": "持续年金", "plan_source": "approved"},
        "C2": {"category": "非持续年金", "plan_source": "approved"},
        "C3": {"category": "持续年金", "plan_source": "approved"},
    }
    rows = [{"risk_code": code, "risk_type": "A", "risk_type1": ""} for code in
            ("A1", "A2", "B1", "B2", "C1", "C2", "C3")]

    old = coverage.asset_store.latest_success
    coverage.asset_store.latest_success = lambda product, plan: None
    try:
        args = SimpleNamespace(category=None, product=None)
        picked = {group: e["product"] for group, e in
                  coverage.select_create_targets(entries, detail, rows, args)}
        assert picked == {"意外": "A1", "寿险": "B2", "年金": "C2"}, picked

        args = SimpleNamespace(category="年金", product=None)
        picked = {group: e["product"] for group, e in
                  coverage.select_create_targets(entries, detail, rows, args)}
        assert picked == {"年金": "C2"}, picked

        args = SimpleNamespace(category=None, product="A1")
        picked = {group: e["product"] for group, e in
                  coverage.select_create_targets(entries, detail, rows, args)}
        assert picked == {"意外": "A1"}, picked
    finally:
        coverage.asset_store.latest_success = old


def test_l2_refresh_summary():
    summary = {"products": [{"product": "A", "category": "意外"},
                            {"product": "B", "category": "重疾"}],
               "index": {"path": "data/verified/index.jsonl"}}
    entries = {
        ("A", None): {"product": "A", "plan": None, "status": "verified"},
        ("B", None): {"product": "B", "plan": None, "status": "blocked", "reason": "age_limit"},
    }
    coverage.refresh_summary(summary, entries)
    assert summary["totals"] == {"products": 2, "unverified": 0, "blocked": 1, "verified": 1}
    assert summary["by_category"]["意外"]["verified"] == 1
    assert summary["reasons"]["age_limit"] == 1
    assert summary["top_reasons"] == [("age_limit", 1)]


def test_sql_column_guard():
    """竖起的墙：列名写错，在发库之前就报错，并指出正确归属表。"""
    import db

    if not db.schema_db_path().exists():
        print("SKIP sql guard: data/schema_<env>.db 不存在，先跑 policy.py sync")
        return

    db.check_sql("SELECT contno, appflag FROM ICIS_PRD.LCCont WHERE contno = :1")
    db.check_sql("SELECT * FROM ICIS_PRD.LCCont")
    db.check_sql("SELECT c.contno, p.bonusgetmode FROM ICIS_PRD.LCCont c "
                 "JOIN ICIS_PRD.LCPol p ON p.contno = c.contno")
    try:
        db.check_sql("SELECT bonusman FROM ICIS_PRD.LCCont")
    except db.SqlColumnError as e:
        assert e.column.upper() == "BONUSMAN", e.column
        assert "LCPOL" in e.exists_in, e.exists_in
    else:
        raise AssertionError("LCCont 没有 BONUSMAN，应该被拦下")


def test_record_format():
    import policy_record

    rec = {
        "cont": {
            "contno": "P1", "prtno": "R1", "appflag": "1", "uwflag": "9",
            "prem": "10000", "amnt": "21910", "sumprem": "20000",
            "cvalidate": "2026-11-11 00:00:00", "payintv": "12", "paymode": "4",
            "appnt_name": "测试", "appnt_sex": "0", "appnt_birthday": "1986-12-24 00:00:00",
            "insured_name": "测试", "insured_sex": "0",
            "insured_birthday": "1986-12-24 00:00:00",
        },
        "policies": [{
            "risk_code": "PPLE014", "amnt": "21910", "prem": "10000",
            "insu_year": "6", "insu_year_flag": "Y", "pay_end_year": "2",
            "pay_end_year_flag": "Y", "pay_years": "2", "payintv": "12",
            "get_period": "6", "get_period_flag": "Y",
            "get_start_date": "2026-11-11 00:00:00",
            "bonus_get_mode": "1", "bonus_man": None,
            "end_date": "2032-11-11 00:00:00", "appflag": "1",
        }],
    }
    out = policy_record.format_record(rec)
    assert "PPLE014" in out and "红利" in out and "领取方式" in out, out
    assert "累积生息" in out or "码值未收录" in out, out
    assert "年交" in out or "码值未收录" in out, out


# --------------------------------------------------------------------------- 计划/责任要素与多被保人

def make_policy_spec(plan="CZ2", risk="PNSR043"):
    """离线 ProductSpec：结构对齐 catalog.build_spec + 实时 LDPlanDutyParam。"""
    prefix = risk
    d45, d46, d47, d48 = (f"{prefix}045", f"{prefix}046", f"{prefix}047", f"{prefix}048")

    def row(duty, factor, value, sure, plan_code=plan):
        return {"plan_code": plan_code, "risk_code": risk, "duty_code": duty,
                "cal_factor": factor, "cal_factor_type": "1",
                "cal_factor_value": value, "sure_flag": sure}

    rows = [
        row(d45, "Deductible", "0", "N"), row(d45, "Deductible", "10000", "N"),
        row(d45, "Deductible", "30000", "N"),
        row(d45, "Spcopay", "0", "N"), row(d45, "Spcopay", "1", "N"),
        row(d45, "AnnuPayLimitMoney", "8000000", "Y"),
        row(d45, "ContArea", "0", "Y"),
        row(d45, "SocialInsuFlag", "0", "N"), row(d45, "SocialInsuFlag", "2", "N"),
        row(d46, "Deductible", "0", "N"), row(d46, "Deductible", "10000", "N"),
        row(d46, "Spcopay", "0", "N"), row(d46, "Spcopay", "1", "N"),
        row(d46, "AnnuPayLimitMoney", "8000000", "Y"),
        row(d46, "ContArea", "0", "Y"),
        row(d46, "SocialInsuFlag", "0", "N"), row(d46, "SocialInsuFlag", "2", "N"),
        row(d47, "AnnuPayLimitMoney", "1000", "N"),
        row(d47, "AnnuPayLimitMoney", "2000", "N"),
        row(d47, "AnnuPayLimitMoney", "5000", "N"),
        row(d47, "AnnuPayLimitMoney", "10000", "N"),
        row(d47, "ContPlanType", plan, "Y"),
        row(d48, "AnnuPayLimitMoney", "5000", "N"),
        row(d48, "AnnuPayLimitMoney", "10000", "N"),
        row(d48, "AnnuPayLimitMoney", "20000", "N"),
        row(d48, "AnnuPayLimitMoney", "30000", "N"),
        row(d48, "ContPlanType", plan, "Y"),
    ]
    return {
        "product": {"risk_code": risk, "risk_name": "测试产品",
                    "start_date": "2025-01-01", "end_date": None,
                    "min_insured_age": 0, "max_insured_age": 65,
                    "min_appnt_age": 18, "max_appnt_age": 1000},
        "plan": {"plan_code": plan, "plan_name": "测试计划",
                 "start_date": "2025-01-01", "end_date": "9999-09-09"},
        "mode": "plan", "main_risk": risk,
        "plan_risks": [{"risk_code": risk, "main_risk_code": risk}],
        "duties": [{"duty_code": c, "cho_flag": "C"} for c in (d45, d46, d47, d48)],
        "plan_duty_params": rows,
        "plan_params": {f"{risk}|InsuYear": "1", f"{risk}|PayEndYear": "1",
                        f"{risk}|PayIntv": "12", f"{risk}|ContArea": "0"},
        "defaults": {"pay_intv": 12, "insu_year": 1, "insu_year_flag": "Y",
                     "pay_end_year": 1, "pay_end_year_flag": "Y",
                     "get_year": 0, "get_year_flag": "Y",
                     "get_period": 0, "get_period_flag": "", "get_intv": 0,
                     "cont_area": "0"},
        "limits": {}, "driver": "amount", "cal_mode": "G",
    }


def _build_with_recipe(spec, intent, recipe=None):
    old = xml_builder._load_recipe
    rules = {"needDuty": True, "dutyRules": [{
        "name": "核心医疗二选一",
        "codes": [f"{spec['main_risk']}045", f"{spec['main_risk']}046"],
        "min": 1, "max": 1}]}
    xml_builder._load_recipe = lambda _spec: recipe if recipe is not None else rules
    try:
        person, separate = people.make_people(intent, spec)
        return xml_builder.build(spec, intent, person), person, separate
    finally:
        xml_builder._load_recipe = old


def test_policy_param_parsing():
    d = policy_params.parse_duty_spec("pnsr044047:2000")
    assert d["code"] == "PNSR044047" and d["limit"] == "2000" and d["params"] == {}
    d = policy_params.parse_duty_spec("PNSR044046:Deductible=0,Spcopay=100%")
    assert d["params"] == {"Deductible": "0", "Spcopay": "100%"}
    assert policy_params.parse_kv_pairs("Deductible=10000,Spcopay=100%") == {
        "Deductible": "10000", "Spcopay": "100%"}
    assert policy_params.normalize_spcopay("100%") == "1"
    assert policy_params.normalize_spcopay("50%") == "0.5"
    ins = policy_params.parse_insured_object({
        "sex": 1, "age_days": 30, "scopay": "100%", "social_insu": 2,
        "duties": ["PNSR044045", {"code": "PNSR044047", "limit": 2000}]}, "test")
    assert ins["spcopay"] == "1" and ins["social_insu_flag"] == "2"
    assert ins["age_days"] == 30 and ins["duties"][1]["limit"] == 2000
    for bad in (
        {"sex": 1, "unknown_key": 1},
        {"sex": 1, "social_insu_flag": "9"},
        {"sex": 1, "age": 9, "age_days": 30},
        {"sex": 1, "duties": []},
    ):
        try:
            policy_params.parse_insured_object(bad, "test")
        except ValueError:
            pass
        else:
            raise AssertionError(f"未拦截非法输入: {bad}")
    with tempfile.TemporaryDirectory() as tmpdir:
        path = Path(tmpdir) / "people.json"
        path.write_text(json.dumps({
            "appnt": {"sex": 0, "age": 40, "name": "投保人"},
            "insureds": [
                {"sex": 0, "age": 15, "relation": "03", "duties": ["PNSR044046"]},
                {"sex": 1, "age_days": 30, "relation": "03", "duties": ["PNSR044045"]},
            ]}, ensure_ascii=False), encoding="utf-8")
        insureds, appnt = policy_params.parse_insureds_file(str(path))
        assert len(insureds) == 2 and appnt["name"] == "投保人"
        assert insureds[1]["age_days"] == 30 and insureds[1]["sex"] == 1


def test_xml_default_single_backward_compat():
    spec = make_policy_spec("CZ2", "PNSR043")
    intent = {"mode": "quote", "product": "PNSR043", "plan": "CZ2",
              "sex": 0, "age": 35, "amount": 100000, "date": "2026-12-16"}
    xml, person, separate = _build_with_recipe(spec, intent)
    assert separate is False
    root = ET.fromstring(xml)
    assert root.findtext("InputData/ContInfo/LCInsureds/LCInsuredCount") == "1"
    assert root.findtext("InputData/ContInfo/ProductDetails/InputMode") == "0"
    assert root.findtext("InputData/ContInfo/ProductDetails/Plans/PlanCount") == "1"
    assert root.findtext(
        "InputData/ContInfo/ProductDetails/Plans/Plan/Risks/Risk/Dutys/DutyCount") == "1"
    assert root.findtext(
        "InputData/ContInfo/ProductDetails/Plans/Plan/Risks/Risk/Dutys/Duty/DutyCode") == "PNSR043045"
    duty = root.find("InputData/ContInfo/ProductDetails/Plans/Plan/Risks/Risk/Dutys/Duty")
    assert duty.find("Deductible") is None and duty.find("Spcopay") is None


def test_xml_duty_options_params():
    spec = make_policy_spec("CZ2", "PNSR043")
    intent = {"mode": "quote", "product": "PNSR043", "plan": "CZ2",
              "sex": 0, "age": 35, "amount": 100000, "date": "2026-12-16",
              "deductible": "10000", "spcopay": "100%", "social_insu_flag": "2",
              "duties": [
                  {"code": "PNSR043046", "limit": None, "params": {}},
                  {"code": "PNSR043047", "limit": 2000, "params": {}},
                  {"code": "PNSR043048", "limit": 5000, "params": {}},
              ]}
    xml, _person, _separate = _build_with_recipe(spec, intent)
    root = ET.fromstring(xml)
    assert root.findtext("InputData/ContInfo/LCInsureds/LCInsured/SocialInsuFlag") == "2"
    dutys = root.find("InputData/ContInfo/ProductDetails/Plans/Plan/Risks/Risk/Dutys")
    assert dutys.findtext("DutyCount") == "3"
    by_code = {d.findtext("DutyCode"): d for d in dutys.findall("Duty")}
    assert set(by_code) == {"PNSR043046", "PNSR043047", "PNSR043048"}
    assert by_code["PNSR043046"].findtext("Deductible") == "10000"
    assert by_code["PNSR043046"].findtext("Spcopay") == "1"
    assert by_code["PNSR043047"].findtext("AnnuPayLimitMoney") == "2000"
    assert by_code["PNSR043048"].findtext("AnnuPayLimitMoney") == "5000"
    assert by_code["PNSR043047"].find("Deductible") is None


def test_policy_duty_validation():
    spec = make_policy_spec("CZ2", "PNSR043")
    recipe = {"needDuty": True, "dutyRules": [{
        "name": "核心医疗二选一",
        "codes": ["PNSR043045", "PNSR043046"], "min": 1, "max": 1}]}

    def validate(insured):
        return policy_params.resolve_insured_elements(
            spec, {"insureds": [insured]}, insured, recipe=recipe)

    for insured, needle in (
        ({"age": 35, "duties": ["PNSR043045", "PNSR043046"]}, "最多选择 1 项"),
        ({"age": 35, "duties": ["PNSR043047"]}, "至少选择 1 项"),
        ({"age": 35, "deductible": 30000, "duties": ["PNSR043046"]}, "允许值内"),
        ({"age": 35, "duties": ["PNSR043046", {"code": "PNSR043047", "limit": 1234}]}, "允许值内"),
        ({"age": 35, "duties": ["PNSR099999"]}, "不在产品"),
        ({"age": 35, "duties": ["PNSR043046"], "duty_params": {"PNSR043047": {"AnnuPayLimitMoney": 1000}}}, "未出现在 duties"),
    ):
        try:
            validate(insured)
        except ValueError as exc:
            assert needle in str(exc), (needle, str(exc))
        else:
            raise AssertionError(f"未拦截: {insured}")

    # 计划固定的 Spcopay：不支持改成其他值
    fixed_spec = make_policy_spec("CZ2", "PNSR043")
    for row in fixed_spec["plan_duty_params"]:
        if row["duty_code"] == "PNSR043046" and row["cal_factor"] == "Spcopay":
            row["sure_flag"] = "Y"
            row["cal_factor_value"] = "0"
    try:
        policy_params.resolve_insured_elements(
            fixed_spec, {}, {"age": 35, "spcopay": "1", "duties": ["PNSR043046"]},
            recipe=recipe)
    except ValueError as exc:
        assert "固定为 0" in str(exc), exc
    else:
        raise AssertionError("计划固定 Spcopay=0 时未拦截改成 1")


def test_xml_multi_insured_plans():
    spec = make_policy_spec("CZ2", "PNSR044")
    intent = {"mode": "quote", "product": "PNSR044", "plan": "CZ2",
              "amount": 100000, "date": "2026-12-16",
              "insureds": [
                  {"sex": 0, "age": 35, "relation": "00", "deductible": 0,
                   "spcopay": 1, "social_insu_flag": "2",
                   "duties": ["PNSR044046"]},
                  {"sex": 0, "age": 9, "relation": "03", "deductible": 10000,
                   "spcopay": 1, "social_insu_flag": "1",
                   "duties": [{"code": "PNSR044046"},
                              {"code": "PNSR044047", "limit": 1000},
                              {"code": "PNSR044048", "limit": 5000}]},
              ]}
    xml, person, separate = _build_with_recipe(spec, intent)
    assert separate is True
    assert isinstance(person.get("insureds"), list) and len(person["insureds"]) == 2
    assert person["appnt"] is person["insureds"][0]
    root = ET.fromstring(xml)
    inputs = root.findall("InputData/ContInfo/LCInsureds/LCInsured")
    assert root.findtext("InputData/ContInfo/LCInsureds/LCInsuredCount") == "2"
    assert [i.findtext("SequenceNo") for i in inputs] == ["1", "2"]
    assert [i.findtext("RelationtoAppnt") for i in inputs] == ["00", "03"]
    assert [i.findtext("SocialInsuFlag") for i in inputs] == ["2", "1"]
    plans = root.findall("InputData/ContInfo/ProductDetails/Plans/Plan")
    assert root.findtext("InputData/ContInfo/ProductDetails/Plans/PlanCount") == "2"
    assert [p.findtext("InsuredSeqNo") for p in plans] == ["1", "2"]
    assert [p.find("Risks/Risk/Dutys/DutyCount").text for p in plans] == ["1", "3"]
    second = plans[1].find("Risks/Risk/Dutys")
    params = {d.findtext("DutyCode"): d for d in second.findall("Duty")}
    assert params["PNSR044046"].findtext("Deductible") == "10000"
    assert params["PNSR044047"].findtext("AnnuPayLimitMoney") == "1000"
    assert params["PNSR044048"].findtext("AnnuPayLimitMoney") == "5000"

    # 投保人不参保（两名未成年人 + 显式成年投保人）
    minor_intent = {"mode": "quote", "product": "PNSR044", "plan": "CZ2",
                    "amount": 100000, "date": "2026-12-16",
                    "appnt": {"sex": 0, "age": 40, "name": "成年投保人"},
                    "insureds": [
                        {"sex": 0, "age": 15, "relation": "03",
                         "duties": ["PNSR044046"]},
                        {"sex": 0, "age": 10, "relation": "03",
                         "duties": ["PNSR044046"]},
                    ]}
    xml2, person2, _sep = _build_with_recipe(spec, minor_intent)
    root2 = ET.fromstring(xml2)
    assert root2.findtext("InputData/ContInfo/LCAppnt/AppntName") == "成年投保人"
    assert root2.findtext("InputData/ContInfo/LCInsureds/LCInsuredCount") == "2"
    assert person2["appnt"] not in person2["insureds"]
    assert [p.findtext("InsuredSeqNo")
            for p in root2.findall("InputData/ContInfo/ProductDetails/Plans/Plan")] == ["1", "2"]


def test_age_boundary_dates():
    ref = "2026-12-17"
    p29 = data_factory.make_person(0, None, ref_date=ref, age_days=29)
    p30 = data_factory.make_person(0, None, ref_date=ref, age_days=30)
    assert p29["birthday"] == "2026-11-18" and p30["birthday"] == "2026-11-17"
    assert p29["age"] == 0 and p30["age"] == 0
    for age in (65, 66):
        p = data_factory.make_person(0, age, ref_date=ref)
        assert data_factory.age_on(p["birthday"], ref) == age, p["birthday"]
    spec = make_policy_spec("CZ2", "PNSR044")
    intent = {"mode": "quote", "product": "PNSR044", "plan": "CZ2",
              "amount": 100000, "date": "2026-12-16",
              "sex": 0, "age_days": 30,
              "duties": ["PNSR044045"]}
    person, _separate = people.make_people(intent, spec)
    # 2026-12-16 申请 -> CValiDate 2026-12-17 -> 30 天前生日
    assert person["birthday"] == "2026-11-17"
    assert person["age"] == 0


def test_quote_intent_parser_and_locks():
    base = dict(
        cmd="quote", product="PNSR044", category=None, plan="CZTX2",
        sex=None, age=None, age_days=None, amount=100000, prem=None,
        date="2026-12-16", name=None, appnt_name=None, insured_name=None,
        appnt_sex=None, insured_sex=None, appnt_age=None, insured_age=None,
        birthday=None, id_type=None, id_no=None, appnt_birthday=None,
        insured_birthday=None, appnt_id_type=None, insured_id_type=None,
        appnt_id_no=None, insured_id_no=None, same_person=False,
        relation="01", pay_intv=None, insu_year=None, pay_end_year=None,
        get_year=None, get_period=None, get_intv=None, mult=None,
        deductible="0", spcopay="1", social_insu_flag="2",
        duty=["PNSR044046", "PNSR044047:2000"],
        plan_params=["ContArea=0"],
        insured=None, insureds_file=None, appnt=None, appnt_file=None,
        max_attempts=1, commit=False,
    )
    intent = policy._parse_quote_intent(argparse.Namespace(**base))
    assert intent["deductible"] == "0" and intent["spcopay"] == "1"
    assert intent["social_insu_flag"] == "2"
    assert intent["duties"][1]["code"] == "PNSR044047" and intent["duties"][1]["limit"] == "2000"
    assert intent["plan_params"] == {"ContArea": "0"}
    for key in ("deductible", "spcopay", "social_insu_flag", "duties", "plan_params"):
        assert intent["locked"].get(key) is True, key

    multi = dict(base, duty=None, plan_params=None, deductible=None, spcopay=None,
                 social_insu_flag=None, age=None,
                 insured=['{"sex":0,"age":35,"deductible":0,"spcopay":1,"social_insu_flag":"2","duties":["PNSR044046"]}',
                          '{"sex":0,"age":9,"relation":"03","deductible":10000,"spcopay":1,"social_insu_flag":"1","duties":["PNSR044046"]}'])
    intent2 = policy._parse_quote_intent(argparse.Namespace(**multi))
    assert len(intent2["insureds"]) == 2
    assert intent2["locked"]["insureds"] is True and intent2["locked"]["deductible"] is True
    assert intent2["insureds"][1]["deductible"] == "10000"

    conflict = dict(base, insured=['{"age":35,"duties":["PNSR044046"]}'], age=35)
    try:
        policy._parse_quote_intent(argparse.Namespace(**conflict))
    except ValueError as exc:
        assert "不能同时" in str(exc), exc
    else:
        raise AssertionError("多被保人与旧单人参数冲突未拦截")


def test_identity_adjust_preserves_multi_fields():
    p1 = data_factory.make_person(0, 35, name="甲")
    p1.update({"relation": "00", "deductible": "0", "spcopay": "1",
               "social_insu_flag": "2", "duties": [{"code": "PNSR044046"}]})
    p2 = data_factory.make_person(0, 9, name="乙")
    p2.update({"relation": "03", "deductible": "10000", "spcopay": "1",
               "social_insu_flag": "1", "duties": [{"code": "PNSR044046"}]})
    person = {"appnt": p1, "insureds": [p1, p2]}
    intent = {"locked": {"insureds": True, "deductible": True, "duties": True}}
    old_ids = (p1["id_no"], p2["id_no"])
    out, _intent, ok, reason = auto_retry._adjust(intent, {}, person, "identity", {})
    assert ok is True and "换证件号" in reason
    assert out["appnt"] is out["insureds"][0]
    assert (out["insureds"][0]["id_no"], out["insureds"][1]["id_no"]) != old_ids
    assert out["insureds"][0]["deductible"] == "0"
    assert out["insureds"][0]["social_insu_flag"] == "2"
    assert out["insureds"][1]["deductible"] == "10000"
    assert out["insureds"][1]["relation"] == "03"
    assert out["insureds"][1]["duties"] == [{"code": "PNSR044046"}]


if __name__ == "__main__":
    test_date_intersection()
    test_plan_switch()
    test_product_switch()
    test_asset_age_match()
    test_period_age_classify()
    test_no_silent_fallback()
    test_partial_appnt_single()
    test_exact_age_birthday()
    test_identity_keeps_appnt_name()
    test_premium_failure_switch_only_when_product_unlocked()
    test_model_schema_single_source()
    test_coverage_age()
    test_coverage_sex_stable()
    test_coverage_money()
    test_coverage_plan_choice()
    test_coverage_separate_people()
    test_coverage_reason_mapping()
    test_domain_classify()
    test_env_db_binding_and_endpoint_guard()
    test_coverage_entry_schema()
    test_coverage_index_roundtrip()
    test_coverage_skip_and_stale()
    test_l2_intent_locks_generated_input()
    test_l2_reason_mapping()
    test_l2_apply_result()
    test_l2_select_targets()
    test_l2_refresh_summary()
    test_sql_column_guard()
    test_record_format()
    test_policy_param_parsing()
    test_xml_default_single_backward_compat()
    test_xml_duty_options_params()
    test_policy_duty_validation()
    test_xml_multi_insured_plans()
    test_age_boundary_dates()
    test_quote_intent_parser_and_locks()
    test_identity_adjust_preserves_multi_fields()
    print("OK: date + switches + asset age + period-age + warn + partial appnt + exact age "
          "+ locked name + model schema + coverage params/schema/index + L2 create mapping "
          "+ sql column guard + record format + policy elements/duties/limits/multi-insured/age")
