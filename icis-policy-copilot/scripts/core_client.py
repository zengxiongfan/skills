#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""010001 SOAP 客户端。"""
from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape

import diag

SOAP_NS = "http://schemas.xmlsoap.org/soap/envelope/"
SVC_NS = "http://service.webservice.sinosoft.com/WebServiceServer"


def build_soap(xml_text: str) -> bytes:
    env = (
        '<?xml version="1.0" encoding="UTF-8"?>'
        f'<soapenv:Envelope xmlns:soapenv="{SOAP_NS}" xmlns:ns="{SVC_NS}">'
        "<soapenv:Header/><soapenv:Body><ns:submitData>"
        f"<inputString>{escape(xml_text)}</inputString>"
        "</ns:submitData></soapenv:Body></soapenv:Envelope>"
    )
    return env.encode("utf-8")


def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse_soap(raw: bytes) -> str:
    root = ET.fromstring(raw)
    for el in root.iter():
        if _local(el.tag) == "submitDataReturn":
            return el.text or ""
    raise RuntimeError("响应中没有 submitDataReturn")


def parse_inner(text: str) -> ET.Element:
    import re
    text = re.sub(r"^\s*<\?xml[^>]*\?>", "", text, count=1)
    return ET.fromstring(text.encode("utf-8"))


def extract(root: ET.Element) -> dict:
    base = root.find("BaseInfo")
    cont = root.find("InputData/ContInfo/Cont")
    out = {
        "result_code": base.findtext("ResultCode") if base is not None else None,
        "result_msg": base.findtext("ResultMsg") if base is not None else None,
        "cont": {},
        "risks": [],
    }
    if cont is not None:
        for k in ("ContNo", "PrtNo", "Prem", "Amnt", "SumPrem", "UWFlag", "AppFlag", "SuccFlg"):
            out["cont"][k.lower()] = cont.findtext(k)
        appnt = cont.find("Appnt")
        insured = cont.find("Insureds/Insured")
        out["cont"]["appnt_name"] = appnt.findtext("AppntName") if appnt is not None else None
        out["cont"]["insured_name"] = insured.findtext("InsuredName") if insured is not None else None
        for r in cont.findall("Risks/Risk"):
            out["risks"].append({
                "risk_code": r.findtext("RiskCode"),
                "amnt": r.findtext("Amnt"),
                "prem": r.findtext("Prem"),
            })
    out["app_flag"] = out["cont"].get("appflag")
    return out


def check_endpoint(endpoint: str, allowed_hosts: list[str] | None) -> None:
    """只允许 config/env.json 声明的 UAT/SIT host，防止误发到生产/其他环境。"""
    hosts = [str(h).strip() for h in (allowed_hosts or []) if str(h).strip()]
    if not hosts:
        diag.fail("core_client.check_endpoint", "allowed_hosts 为空", endpoint)
    host = (urllib.parse.urlparse(endpoint).hostname or "").strip().lower()
    if host not in {h.lower() for h in hosts}:
        diag.fail("core_client.check_endpoint",
                  f"目标 host {host!r} 不在 allowed_hosts={hosts} 内，拒绝发送", endpoint)


def call(xml_text: str, endpoint: str, timeout: int = 120,
         allowed_hosts: list[str] | None = None) -> dict:
    if allowed_hosts is not None:
        check_endpoint(endpoint, allowed_hosts)
    req = urllib.request.Request(
        endpoint,
        data=build_soap(xml_text),
        method="POST",
        headers={"Content-Type": "text/xml; charset=utf-8", "SOAPAction": '""'},
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read()
    except urllib.error.HTTPError as e:
        raw = e.read()
        diag.fail("core_client.call", f"HTTP {e.code}", f"{endpoint} | {raw[:300]!r}")
    except urllib.error.URLError as e:
        diag.fail("core_client.call", f"无法连接核心服务: {e.reason}", endpoint)
    except TimeoutError as e:
        diag.fail("core_client.call", f"请求超时 {timeout}s", endpoint)
    inner = parse_soap(raw)
    result = extract(parse_inner(inner))
    result["inner_xml"] = inner
    return result


if __name__ == "__main__":
    import sys
    print(json.dumps(call(open(sys.argv[1], encoding="utf-8").read(), sys.argv[2]), ensure_ascii=False, indent=2))
