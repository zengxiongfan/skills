# -*- coding: utf-8 -*-
"""把 data/templates/<CODE>.json 合并成 prompt-studio/data/templates.js，
并同步刷新 data/templates/STATUS.md（逐个产品打钩）。

用法：
  python data/templates/build_studio.py
"""
from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent.parent
TPL_DIR = SKILL / "data" / "templates"
STUDIO = SKILL / "prompt-studio" / "data" / "templates.js"
STATUS = TPL_DIR / "STATUS.md"

CODE_RE = re.compile(r"^[A-Z]{2,}[A-Z0-9]*\d{3}$")


def load_products() -> list[dict]:
    data = json.loads((TPL_DIR / "products.json").read_text(encoding="utf-8"))
    return data.get("products") or []


def load_templates() -> dict[str, dict]:
    out = {}
    for path in sorted(TPL_DIR.glob("*.json")):
        if not CODE_RE.match(path.stem):
            continue
        try:
            item = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:  # noqa: BLE001
            print(f"[WARN] 跳过损坏的模板文件 {path.name}: {exc}")
            continue
        code = item.get("product") or path.stem
        if not item.get("status"):
            print(f"[WARN] 跳过缺少 status 的模板 {path.name}")
            continue
        out[code] = item
    return out


def build_studio(products: list[dict], templates: dict[str, dict]) -> dict:
    ordered = {}
    # 先按产品清单排序；清单外的也带上（不静默丢）
    for p in products:
        code = p["code"]
        if code in templates:
            ordered[code] = templates[code]
    for code, item in templates.items():
        ordered.setdefault(code, item)

    payload = {
        "generated_at": datetime.now().isoformat(timespec="seconds"),
        "source": "data/templates/*.json（每个产品一次实测即 AppFlag=1 的参数组合）",
        "count": len(ordered),
        "verified": sum(1 for t in ordered.values() if t.get("status") == "verified"),
        "blocked": sum(1 for t in ordered.values() if t.get("status") == "blocked"),
        "templates": ordered,
    }
    STUDIO.parent.mkdir(parents=True, exist_ok=True)
    STUDIO.write_text(
        "// 由 data/templates/*.json 合并生成，不要手改；重跑 python data/templates/build_studio.py\n"
        "window.TEMPLATES = " + json.dumps(payload, ensure_ascii=False, indent=1) + ";\n",
        encoding="utf-8",
    )
    return payload


def build_status(products: list[dict], templates: dict[str, dict]) -> None:
    cats: dict[str, list[dict]] = {}
    for p in products:
        cats.setdefault(p.get("category") or "未分组", []).append(p)

    verified = sum(1 for t in templates.values() if t.get("status") == "verified")
    blocked = sum(1 for t in templates.values() if t.get("status") == "blocked")
    pending = len(products) - verified - blocked

    lines = [
        "# 默认模板收集进度",
        "",
        f"更新时间：{datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "",
        "产品来源：`prompt-studio/data/catalog.js`（下拉可选的 77 个在售主险）",
        "",
        "**通过标准**：全新随机身份、第一次 `create` 请求即 `AppFlag=1`；",
        "模板锁定 性别/年龄/计划/金额/期限，姓名/证件/手机/银行卡等每次随机；每产品最多 6 次 `create` 请求。",
        "",
        "图例：⬜ 待办　🔄 进行中　✅ 已通过（有模板）　⛔ 不可造（含原因）",
        "",
        "## 汇总",
        "",
        "| 指标 | 值 |",
        "|---|---|",
        f"| 产品总数 | {len(products)} |",
        f"| 已通过 | {verified} |",
        f"| 不可造 | {blocked} |",
        f"| 待办/进行中 | {pending} |",
        "",
    ]
    for cat in cats:
        items = cats[cat]
        done = sum(1 for p in items if p["code"] in templates)
        lines.append(f"## {cat}（{len(items)}，已完成 {done}）")
        lines.append("")
        for p in items:
            code = p["code"]
            t = templates.get(code)
            if not t:
                lines.append(f"- [ ] ⬜ `{code}` {p['name']}")
                continue
            if t.get("status") == "verified":
                ins = ((t.get("persons") or {}).get("insured") or {})
                terms = t.get("terms") or {}
                bits = [
                    f"计划 {t['plan']}" if t.get("plan") else "按险种",
                    f"{'男' if ins.get('sex') == 0 else '女' if ins.get('sex') == 1 else '—'} {ins.get('age')} 岁",
                    f"保费 {t.get('prem')}" if t.get("driver") == "premium" else f"保额 {t.get('amount')}",
                    f"缴费 {terms.get('pay_intv')} / 期间 {terms.get('insu_year')} / 交 {terms.get('pay_end_year')}",
                ]
                ev = (t.get("evidence") or {}).get("contno") or ""
                lines.append(f"- [x] ✅ `{code}` {p['name']} —— {'；'.join(bits)}；证据 {ev}")
            else:
                reason = t.get("reason") or "unknown"
                detail = (t.get("detail") or "").replace("\n", " ")
                lines.append(f"- [x] ⛔ `{code}` {p['name']} —— {reason}：{detail[:160]}")
        lines.append("")

    batches = json.loads((TPL_DIR / "batches.json").read_text(encoding="utf-8")) \
        if (TPL_DIR / "batches.json").is_file() else []
    if batches:
        lines += ["## 批次安排（最多 4 个子代理并行，完成一个补一个）", ""]
        for b in batches:
            codes = "、".join(it["code"] for it in b["items"])
            lines.append(f"- 批次 {b['batch']}（{b['category']}，{len(b['items'])} 个）：{codes}")
        lines.append("")
    STATUS.write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    products = load_products()
    templates = load_templates()
    payload = build_studio(products, templates)
    build_status(products, templates)
    print(f"templates.js: {payload['count']} 个（verified {payload['verified']} / blocked {payload['blocked']}）")
    print(f"STATUS.md 已刷新；待办 {len(products) - payload['count']} 个")


if __name__ == "__main__":
    main()
