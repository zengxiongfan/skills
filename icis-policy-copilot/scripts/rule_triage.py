#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""规则/核保失败排查：LCRULEVERIFYRESULT + WEBJSONTRANSLOG + LCCUWMASTER。"""
from __future__ import annotations

import json

import db
import sql_store


RULE_LEVER = {
    # 客户/身份
    "ZLPD025188": "identity",   # 在途/未核保保单
    "CLPDGG0016": "identity",   # 投保人性别与证件不一致
    "CLPDGG0019": "identity",   # 被保人性别与证件不一致
    # 联系方式
    "CALCKD0212": "phone",      # 同一手机号超过 3 人
    "UWZYFB1642": "email",      # 被保人邮箱超过 3 人
    "UWZYFB1638": "email",      # 投保人邮箱超过 3 人
    "UWZYFB1423": "address",    # 投保人地址不详细
    "UWZYFB1426": "address",    # 被保人地址不详细
    # 支付
    "YANG001139": "payment",    # 长险不能用信用卡
    # 资料类：不能伪造
    "TBNA180351": "document",
    "ZLPD026294": "document",
    "ZLPD026296": "document",
    "YXH0000250": "document",
    "YXH0000316": "document",
    "CALCKD0130": "document",
    "CALCKD0133": "document",
    # 工作单位/职业
    "CLPDGG0116": "job",
    "CLPDGG0117": "job",
}


def _q(conn, sql, params=None):
    return db.query(conn, sql, params or [])


def rules_for_prt(prt_no: str, limit: int = 20) -> list[dict]:
    conn = db.connect(60)
    try:
        sql = sql_store.rule("rules_by_prt").format(limit=int(limit))
        return _q(conn, sql, {"prt_no": prt_no})
    finally:
        conn.close()


def lever_for_rules(rules: list[dict]) -> tuple[str, str, str] | None:
    for r in rules:
        code = (r.get("calcode") or "").strip()
        if code in RULE_LEVER:
            return RULE_LEVER[code], code, (r.get("remark") or "")
    return None


def trace(cont_no: str | None = None, prt_no: str | None = None) -> dict:
    info = db.source_info()
    conn = db.connect(90)
    try:
        conts = []
        if cont_no:
            conts = _q(conn, sql_store.rule("trace_cont"), {"cont_no": cont_no})
        elif prt_no:
            conts = _q(conn, sql_store.rule("trace_prt"), {"prt_no": prt_no})
        c = conts[0] if conts else {"contno": cont_no, "prtno": prt_no}
        cont_no = c.get("contno") or cont_no
        prt_no = c.get("prtno") or prt_no

        params = {"cont_no": cont_no or "", "prt_no": prt_no or ""}
        calls = _q(conn, sql_store.rule("trace_calls"), params)
        rules = _q(conn, sql_store.rule("trace_rules"), params)
        uw = _q(conn, sql_store.rule("trace_uw"), {"cont_no": cont_no or ""})
        if not conts and not calls and not rules and not uw:
            return {"ok": False, "message": "未找到保单/投保单/规则记录",
                    "cont_no": cont_no, "prt_no": prt_no, "source": info}
        return {
            "ok": True,
            "source": info,
            "cont": c,
            "calls": calls,
            "rules": rules,
            "uw": uw,
        }
    finally:
        conn.close()


def diagnose(cont_no: str | None = None, prt_no: str | None = None) -> dict:
    t = trace(cont_no, prt_no)
    if not t.get("ok"):
        return t
    rules = t.get("rules") or []
    calls = t.get("calls") or []
    if rules:
        conclusion = "规则拦截"
        advice = [
            f"{r.get('calcode')}: {r.get('remark')}"
            for r in rules
        ]
    elif calls and all((c.get("resultcode") or "") == "Y" for c in calls):
        conclusion = "规则通过"
        advice = ["规则引擎已调用且通过；继续查算费、产品配置、支付、客户/影像"]
    elif calls:
        conclusion = "规则引擎调用异常"
        advice = ["先看 WEBJSONTRANSLOG 的 RESULTCODE/RESULTMSG，再决定是否重试"]
    else:
        conclusion = "未走到规则引擎"
        advice = ["查 rule_switch、更早的字段/算费/产品错误"]
    t["conclusion"] = conclusion
    t["advice"] = advice
    return t


def _source_line(src: dict | None) -> str:
    src = src or {}
    return (f"环境：{src.get('env', '-')} / 系统：{src.get('system', 'ICIS')} / "
            f"schema：{src.get('schema', '-')} / 查询时间：{src.get('at', '-')}")


def format_trace(t: dict) -> str:
    if not t.get("ok"):
        return t.get("message", "未找到")
    c = t["cont"]
    lines = [
        _source_line(t.get("source")),
        f"保单：{c.get('contno')} / 投保单：{c.get('prtno')}  AppFlag={c.get('appflag')} UWFlag={c.get('uwflag')}",
        "调用台账：",
    ]
    for x in t["calls"]:
        lines.append(f"  {x.get('create_time')}  {x.get('transcode')}  {x.get('resultcode')}  {x.get('resultmsg')}")
    lines.append("规则失败：")
    for x in t["rules"]:
        lines.append(f"  {x.get('calcode')}  [{x.get('ruletype')}/{x.get('subruletype')}]  {x.get('remark')}")
    lines.append("核保结论：")
    for x in t["uw"]:
        lines.append(f"  UW{x.get('uwno')}  PassFlag={x.get('passflag')} State={x.get('state')} Auto={x.get('autouwflag')}")
    return "\n".join(lines)


def rule_history(calcode: str, limit: int = 20) -> list[dict]:
    conn = db.connect(60)
    try:
        sql = sql_store.rule("rule_history").format(limit=int(limit))
        return _q(conn, sql, {"calcode": calcode})
    finally:
        conn.close()


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--cont-no")
    ap.add_argument("--prt-no")
    ap.add_argument("--rule")
    args = ap.parse_args()
    if args.rule:
        print(json.dumps(rule_history(args.rule), ensure_ascii=False, indent=2, default=str))
    else:
        print(format_trace(trace(args.cont_no, args.prt_no)))
