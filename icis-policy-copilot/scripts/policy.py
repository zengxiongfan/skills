#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""ICIS 承保造单与规则排查技能 CLI。"""
from __future__ import annotations

import argparse
import json
import sqlite3
import sys
from pathlib import Path

import auto_retry
import coverage
import db
import live_catalog
import policy_params
import rule_triage

SKILL_ROOT = Path(__file__).resolve().parent.parent


def _print(obj):
    print(json.dumps(obj, ensure_ascii=False, indent=2, default=str))


def _number_arg(value: str) -> str:
    try:
        return policy_params.normalize_number(value, "参数")
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


def _spcopay_arg(value: str) -> str:
    try:
        return policy_params.normalize_spcopay(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


def _social_arg(value: str) -> str:
    try:
        return policy_params.normalize_social_flag(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(str(exc)) from exc


def _parse_quote_intent(args) -> dict:
    """把 quote/create 的 CLI 参数编译成 intent（兼容旧单人、支持多被保人/计划要素）。"""
    TERM_KEYS = ("pay_intv", "insu_year", "pay_end_year", "get_year", "get_period", "get_intv", "mult")
    PERSON_KEYS = ("birthday", "id_type", "id_no",
                   "appnt_birthday", "insured_birthday",
                   "appnt_id_type", "insured_id_type",
                   "appnt_id_no", "insured_id_no")
    multi_used = bool(args.insured or args.insureds_file)

    if multi_used:
        if args.insured and args.insureds_file:
            raise ValueError("--insured 与 --insureds-file 不能同时使用")
        conflict = [key for key in (
            "sex", "age", "age_days", "name", "birthday", "id_type", "id_no",
            "insured_name", "insured_sex", "insured_age", "insured_birthday",
            "insured_id_type", "insured_id_no",
        ) if getattr(args, key, None) is not None]
        if args.same_person:
            conflict.append("same_person")
        if conflict:
            raise ValueError(
                "使用 --insured/--insureds-file 定义多人时不能同时传单人/单人被保人旧参数: "
                + ", ".join(f"--{k.replace('_', '-')}" for k in conflict)
                + "；投保人可用 --appnt/--appnt-file 或 --appnt-* 旧参数"
            )
        if args.insured:
            insureds = [policy_params.parse_insured_arg(text, f"--insured[{i}]")
                        for i, text in enumerate(args.insured, 1)]
            file_appnt = None
        else:
            insureds, file_appnt = policy_params.parse_insureds_file(args.insureds_file)
        if args.appnt and args.appnt_file:
            raise ValueError("--appnt 与 --appnt-file 不能同时使用")
        appnt = None
        if args.appnt:
            appnt = policy_params.parse_appnt_arg(args.appnt, "--appnt")
        elif args.appnt_file:
            appnt = policy_params.parse_appnt_file(args.appnt_file)
        if file_appnt is not None and appnt is not None:
            raise ValueError("--insureds-file 内已有 appnt，不能再传 --appnt/--appnt-file")
        appnt = appnt if appnt is not None else file_appnt
        legacy_appnt = [key for key in (
            "appnt_name", "appnt_age", "appnt_sex", "appnt_birthday",
            "appnt_id_type", "appnt_id_no",
        ) if getattr(args, key, None) is not None]
        if appnt is not None and legacy_appnt:
            raise ValueError(
                "appnt JSON 与 --appnt-* 旧参数不能同时指定: "
                + ", ".join(f"--{k.replace('_', '-')}" for k in legacy_appnt)
            )
        if not insureds:
            raise ValueError("--insured/--insureds-file 未提供任何被保人")
    elif args.appnt or args.appnt_file:
        raise ValueError("--appnt/--appnt-file 需要与 --insured 或 --insureds-file 一起使用")
    else:
        insureds = None
        appnt = None

    locked = {}
    if multi_used:
        locked["insureds"] = True
        if any(i.get("name") is not None for i in insureds):
            locked["name"] = True
        if any(i.get("birthday") is not None for i in insureds):
            locked["birthday"] = True
        if any(i.get("id_type") is not None for i in insureds):
            locked["id_type"] = True
        if any(i.get("id_no") is not None for i in insureds):
            locked["id_no"] = True
        if appnt is not None:
            if appnt.get("name") is not None:
                locked["appnt_name"] = True
            if appnt.get("birthday") is not None:
                locked["appnt_birthday"] = True
            if appnt.get("id_type") is not None:
                locked["appnt_id_type"] = True
            if appnt.get("id_no") is not None:
                locked["appnt_id_no"] = True
        for key in ("appnt_name", "appnt_age", "appnt_sex", "appnt_birthday",
                    "appnt_id_type", "appnt_id_no"):
            if getattr(args, key, None) is not None:
                locked[key] = True
    else:
        for k in ("product", "plan", "sex", "age", "amount", "prem", "date", "name",
                  "appnt_name", "insured_name", "appnt_age", "insured_age", "appnt_sex", "insured_sex",
                  *TERM_KEYS, *PERSON_KEYS):
            if getattr(args, k, None) is not None:
                locked[k] = True
        if args.age_days is not None:
            locked["age_days"] = True
        if args.same_person:
            locked["same_person"] = True

    # 多被保人 JSON 内出现的计费要素：用户明确给的一律锁定
    for ins in (insureds or []):
        for key in ("deductible", "spcopay", "social_insu_flag", "duties", "plan_params", "duty_params", "cont_area"):
            if ins.get(key) is not None:
                locked[key] = True
    if appnt is not None:
        for key in ("age", "age_days"):
            if appnt.get(key) is not None:
                locked["appnt_" + key] = True

    # 顶层新计费要素（可作多被保人默认值）
    for key, dest in (("deductible", "deductible"), ("spcopay", "spcopay"),
                      ("social_insu_flag", "social_insu_flag")):
        value = getattr(args, key, None)
        if value is not None:
            locked[key] = True
    if args.duty:
        locked["duties"] = True
    if args.plan_params:
        locked["plan_params"] = True

    intent = {
        "mode": "quote" if args.cmd == "quote" else "create",
        "product": args.product,
        "category": args.category,
        "plan": args.plan,
        "sex": args.sex if args.sex is not None else 0,
        "age": args.age if args.age is not None else 39,
        "amount": args.amount,
        "prem": args.prem,
        "date": args.date,
        "name": args.name,
        "appnt_name": args.appnt_name,
        "insured_name": args.insured_name,
        "appnt_sex": args.appnt_sex,
        "insured_sex": args.insured_sex,
        "appnt_age": args.appnt_age,
        "insured_age": args.insured_age,
        "relation": args.relation,
        "locked": locked,
    }
    # 五要素：出生日期/证件类型/证件号，显式给了才放进去（同人用不带前缀的那组）
    for k in PERSON_KEYS:
        v = getattr(args, k, None)
        if v is not None:
            intent[k] = v
    if args.age_days is not None:
        intent["age_days"] = args.age_days
    if args.same_person:
        intent["same_person"] = True
    # 期限/领取/份数：显式给了才放进 intent（xml_builder 的要素优先级是 intent > 配方 > 计划 > 默认）
    for k in TERM_KEYS:
        v = getattr(args, k, None)
        if v is not None:
            intent[k] = v
    # 新计费要素
    for key in ("deductible", "spcopay", "social_insu_flag"):
        value = getattr(args, key, None)
        if value is not None:
            intent[key] = value
    if args.duty:
        try:
            intent["duties"] = [policy_params.parse_duty_spec(item, f"--duty[{i}]")
                                for i, item in enumerate(args.duty, 1)]
        except ValueError as exc:
            raise ValueError(str(exc)) from exc
    if args.plan_params:
        intent["plan_params"] = policy_params.parse_kv_args(args.plan_params, "--plan-param")
    if multi_used:
        intent["insureds"] = insureds
        if appnt is not None:
            intent["appnt"] = appnt
    return intent


def main():
    ap = argparse.ArgumentParser(prog="policy")
    sub = ap.add_subparsers(dest="cmd", required=True)

    sub.add_parser("sync")

    p = sub.add_parser("products")
    p.add_argument("--category")
    p.add_argument("--keyword")
    p.add_argument("--active-on", default=None, help="默认今天；--all 表示不限销售期")
    p.add_argument("--all", action="store_true", dest="all_products")
    p.add_argument("--limit", type=int, default=200)

    p = sub.add_parser("plans")
    p.add_argument("product", nargs="?")
    p.add_argument("--product", dest="product_flag")

    p = sub.add_parser("spec")
    p.add_argument("product")
    p.add_argument("--plan")
    p.add_argument("--date", default=None)

    p = sub.add_parser("domains")
    p.add_argument("name", nargs="?")

    p = sub.add_parser("schema")
    p.add_argument("table", nargs="?")

    p = sub.add_parser("codes")
    p.add_argument("code_type", nargs="?")

    for name in ("quote", "create"):
        p = sub.add_parser(name)
        p.add_argument("--product")
        p.add_argument("--category")
        p.add_argument("--plan")
        p.add_argument("--sex", type=int, choices=[0, 1])
        p.add_argument("--age", type=int)
        p.add_argument("--amount", type=float)
        p.add_argument("--prem", type=float)
        p.add_argument("--date")
        p.add_argument("--name")
        p.add_argument("--appnt-name")
        p.add_argument("--insured-name")
        p.add_argument("--appnt-sex", type=int, choices=[0, 1])
        p.add_argument("--insured-sex", type=int, choices=[0, 1])
        p.add_argument("--appnt-age", type=int)
        p.add_argument("--insured-age", type=int)
        p.add_argument("--birthday", help="客户五要素：出生日期 YYYY-MM-DD（投保人=被保人时用这个）")
        p.add_argument("--id-type", help="客户五要素：证件类型，LDCODE(idtype)，常见 I 身份证 / P 护照")
        p.add_argument("--id-no", help="客户五要素：证件号码")
        p.add_argument("--appnt-birthday")
        p.add_argument("--insured-birthday")
        p.add_argument("--appnt-id-type")
        p.add_argument("--insured-id-type")
        p.add_argument("--appnt-id-no")
        p.add_argument("--insured-id-no")
        p.add_argument("--same-person", action="store_true", dest="same_person",
                       help="明确投保人=被保人（不给就是由程序决定）")
        p.add_argument("--relation", default="01")
        p.add_argument("--pay-intv", type=int, help="缴费方式 PayIntv：0 趸交 / 1 月交 / 3 季交 / 6 半年交 / 12 年交")
        p.add_argument("--insu-year", type=int, help="保险期间 InsuYear（按产品白名单）")
        p.add_argument("--pay-end-year", type=int, help="缴费年期 PayEndYear（按产品白名单）")
        p.add_argument("--get-year", type=int, help="起领时间 GetYear")
        p.add_argument("--get-period", type=int, help="领取期间 GetPeriod")
        p.add_argument("--get-intv", type=int, help="领取间隔 GetIntv")
        p.add_argument("--mult", type=int, help="份数 Mult")
        p.add_argument("--age-days", type=int, help="出生天数（相对 CValiDate；用于 29/30 天等日龄边界）")
        p.add_argument("--deductible", type=_number_arg, help="免赔额 Deductible（写入计划内所选责任）")
        p.add_argument("--spcopay", "--scopay", "--spopay", dest="spcopay", type=_spcopay_arg,
                       help="特定医院自负比例 Spcopay（小数或 100%% 写法；报文为 0/1）")
        p.add_argument("--social-insu-flag", "--social-insu", dest="social_insu_flag", type=_social_arg,
                       help="参保身份 SocialInsuFlag：0 无社保 / 1 有社保按非社保投保 / 2 有社保按社保投保")
        p.add_argument("--duty", action="append", default=None,
                       help="可选责任 CODE[:LIMIT|:FACTOR=VALUE[,...]]，可重复；如 PNSR043046 或 PNSR043047:2000")
        p.add_argument("--plan-param", action="append", default=None, dest="plan_params",
                       help="计划/责任要素 NAME=VALUE（可重复，如 Deductible=10000 或 Spcopay=1）")
        p.add_argument("--insured", action="append", default=None,
                       help="单个被保人 JSON 对象，可重复（同一投保单多人；覆盖人员/关系/社保/免赔/责任）")
        p.add_argument("--insureds-file", dest="insureds_file",
                       help="多人 JSON 文件：被保人数组，或 {\"appnt\": {...}, \"insureds\": [...]}")
        p.add_argument("--appnt", help="投保人 JSON 对象（与 --insured/--insureds-file 连用）")
        p.add_argument("--appnt-file", dest="appnt_file", help="投保人 JSON 文件")
        p.add_argument("--max-attempts", type=int, default=8)
        p.add_argument("--commit", action="store_true")

    p = sub.add_parser("trace")
    p.add_argument("--cont-no")
    p.add_argument("--prt-no")

    p = sub.add_parser("diagnose")
    p.add_argument("--cont-no")
    p.add_argument("--prt-no")

    p = sub.add_parser("rule")
    p.add_argument("calcode")

    p = sub.add_parser("show", help="一张保单的落库字段（含红利/期限/状态）")
    p.add_argument("--cont-no")
    p.add_argument("--prt-no")
    p.add_argument("--json", action="store_true", dest="as_json")

    p = sub.add_parser("coverage", help="产品覆盖 runner（L1：只跑 spec，不承保）")
    coverage.add_arguments(p)

    # 批量造单：参数整体透传给 batch.py，不参与本文件的单次逻辑
    p = sub.add_parser("batch", help="批量造单（plan / run / report）")
    p.add_argument("batch_args", nargs=argparse.REMAINDER,
                   help="批量子命令，如: plan --target PNSR049/AMR1/5")

    args = ap.parse_args()

    if args.cmd == "batch":
        import batch
        batch.main(args.batch_args)
        return

    if args.cmd == "sync":
        import sync_schema
        sync_schema.main()
        return

    if args.cmd == "domains":
        import domains
        if args.name:
            print(domains.describe(args.name))
        else:
            for d in domains.load()["domains"]:
                print(f"{d['name']}\t{d.get('code_name', '')}\t{domains.describe(d['name']).split('= ', 1)[-1]}")
        return

    if args.cmd == "schema":
        schema_path = db.schema_db_path()
        if not schema_path.exists():
            raise SystemExit(f"{schema_path.relative_to(SKILL_ROOT)} 不存在；先运行：python scripts/policy.py sync")
        conn = sqlite3.connect(schema_path)
        conn.row_factory = sqlite3.Row
        try:
            if args.table:
                rows = conn.execute(
                    "SELECT column_name, data_type, data_length, nullable FROM schema_columns "
                    "WHERE UPPER(table_name)=UPPER(?) ORDER BY column_id", (args.table,)).fetchall()
                if not rows:
                    known = [r["table_name"] for r in conn.execute(
                        "SELECT DISTINCT table_name FROM schema_columns ORDER BY table_name")]
                    print(f"[WARN] {args.table.upper()} 不在 {schema_path.relative_to(SKILL_ROOT)}；"
                          f"已收录：{', '.join(known)}", file=sys.stderr)
                    raise SystemExit(1)
                print(f"# {args.table.upper()} ({len(rows)} columns)")
                for r in rows:
                    print(f"{r['column_name']}\t{r['data_type']}({r['data_length']})\t{r['nullable']}")
            else:
                rows = conn.execute(
                    "SELECT table_name, COUNT(*) c FROM schema_columns GROUP BY table_name ORDER BY table_name").fetchall()
                for r in rows:
                    print(f"{r['table_name']}\t{r['c']}")
        finally:
            conn.close()
        return

    if args.cmd == "codes":
        codes_file = db.codes_path()
        if not codes_file.exists():
            raise SystemExit(f"{codes_file.relative_to(SKILL_ROOT)} 不存在；先运行：python scripts/policy.py sync")
        data = json.loads(codes_file.read_text(encoding="utf-8"))["codes"]
        if args.code_type:
            for k, v in (data.get(args.code_type) or {}).items():
                print(f"{args.code_type}\t{k}\t{v}")
        else:
            for ct, vals in data.items():
                print(f"{ct}\t{', '.join(f'{k}={v}' for k, v in vals.items())}")
        return

    if args.cmd == "products":
        active_on = None if args.all_products else (args.active_on or live_catalog.today())
        try:
            rows = live_catalog.search_products(args.category, args.keyword, active_on, args.limit)
        except ValueError as e:
            raise SystemExit(str(e))
        for r in rows:
            print("\t".join([
                r["risk_code"], (r["risk_type"] or "").strip(), (r["risk_type1"] or "").strip(),
                (r["risk_period"] or "").strip(),
                str(r["start_date"] or "")[:10], str(r["end_date"] or "")[:10] or "无截止日",
                str(r["plan_count"]), r["risk_name"],
            ]))
        return

    if args.cmd == "plans":
        product = args.product or args.product_flag
        if not product:
            raise SystemExit("用法: policy plans <产品代码> 或 --product <产品代码>")
        try:
            plans = live_catalog.get_plans(product)
        except ValueError as e:
            raise SystemExit(str(e))
        seen = set()
        for r in plans:
            if r["plan_code"] in seen:
                continue
            seen.add(r["plan_code"])
            print(f"{r['plan_code']}\t{r['plan_name']}\t{str(r['start_date'] or '')[:10]}\t{str(r['end_date'] or '')[:10]}")
        return

    if args.cmd == "spec":
        try:
            spec = live_catalog.build_spec(args.product, args.plan, args.date)
        except ValueError as e:
            raise SystemExit(str(e))
        spec = dict(spec)
        spec["source"] = db.source_info()
        spec["db_audit"] = db.audit_trail()
        _print(spec)
        return

    if args.cmd in ("quote", "create"):
        if args.cmd == "create" and not args.commit:
            raise SystemExit("create 会真实写入核心库；确认请加 --commit")
        try:
            intent = _parse_quote_intent(args)
        except ValueError as exc:
            raise SystemExit(str(exc)) from exc
        result = auto_retry.run(intent, args.max_attempts)
        if isinstance(result, dict):
            result = dict(result)
            result["source"] = db.source_info()
            result["db_audit"] = db.audit_trail()
        _print(result)
        return

    if args.cmd == "show":
        import policy_record
        rec = policy_record.load(args.cont_no, args.prt_no)
        rec = dict(rec)
        rec["source"] = db.source_info()
        if args.as_json:
            rec["db_audit"] = db.audit_trail()
            _print(rec)
        else:
            print(policy_record.format_record(rec))
        return

    if args.cmd in ("trace", "diagnose"):
        t = rule_triage.trace(args.cont_no, args.prt_no) if args.cmd == "trace" \
            else rule_triage.diagnose(args.cont_no, args.prt_no)
        t = dict(t)
        t["source"] = t.get("source") or db.source_info()
        t["db_audit"] = db.audit_trail()
        if args.cmd == "trace":
            print(rule_triage.format_trace(t))
        else:
            _print(t)
        return

    if args.cmd == "rule":
        _print(rule_triage.rule_history(args.calcode))
        return

    if args.cmd == "coverage":
        coverage.run(args)
        return


if __name__ == "__main__":
    main()
