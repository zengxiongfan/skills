#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 formal-content.md 渲染成「系统设计说明书」docx。"""

from __future__ import annotations

import argparse
import datetime as _dt
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

try:
    from docx import Document
except ImportError:
    print('缺少依赖 python-docx：pip install python-docx', file=sys.stderr)
    raise SystemExit(2)

from formal_docx import (  # noqa: E402
    Writer, fill_cover, fill_revisions, find_heading, remove_between, set_update_fields,
)
from formal_markdown import (  # noqa: E402
    find_section, parse_markdown,
)
from formal_sections import (  # noqa: E402
    SectionError, render_ch3, render_ch61, render_ch62,
)

DEFAULT_TEMPLATE = HERE.parent / 'assets' / 'formal-template.docx'


def build_title(args) -> str:
    if args.title:
        title = args.title.strip()
    elif args.req_no and args.req_name:
        name = args.req_name.strip()
        title = name if name.startswith(args.req_no) else f'{args.req_no} {name}'
    elif args.req_no:
        title = args.req_no.strip()
    else:
        title = '系统设计文档'
    return title.strip().strip('[]').strip()


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description='formal-content.md → 系统设计说明书 docx')
    ap.add_argument('--content', required=True, help='formal-content.md')
    ap.add_argument('--out', required=True, help='输出 docx')
    ap.add_argument('--template', default=str(DEFAULT_TEMPLATE))
    ap.add_argument('--req-no')
    ap.add_argument('--req-name')
    ap.add_argument('--title')
    ap.add_argument('--subtitle', default='系统设计说明书')
    ap.add_argument('--version', default='V1.0')
    ap.add_argument('--author', default='')
    ap.add_argument('--date', default=_dt.date.today().isoformat())
    ap.add_argument('--revision-note', default='初版')
    ap.add_argument('--revision', action='append',
                    help='修订记录行：日期|说明|作者|版本，可重复，用于多版本')
    ap.add_argument('--no-toc-update', action='store_true')
    args = ap.parse_args(argv)

    content_path = Path(args.content)
    template_path = Path(args.template)
    if not content_path.is_file():
        print(f'中间稿不存在：{content_path}', file=sys.stderr)
        return 2
    if not template_path.is_file():
        print(f'模板不存在：{template_path}', file=sys.stderr)
        return 2

    try:
        blocks = parse_markdown(content_path.read_text(encoding='utf-8'))
        ch3 = find_section(blocks, 1, '功能的设计说明')
        ch61 = find_section(blocks, 2, '表结构变更')
        ch62 = find_section(blocks, 2, '码值变更')
    except ValueError as e:
        print(f'解析中间稿失败：{e}', file=sys.stderr)
        return 2

    title = build_title(args)
    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    doc = Document(str(template_path))
    fill_cover(doc, title, args.subtitle)

    try:
        h3 = find_heading(doc, 1, '功能的设计说明')
        h4 = find_heading(doc, 1, '状态图')
        remove_between(doc, h3, h4)
        print('第3章：')
        render_ch3(Writer(doc, h4), ch3)

        h61 = find_heading(doc, 2, '表结构变更')
        h62 = find_heading(doc, 2, '码值变更')
        remove_between(doc, h61, h62)
        print('6.1：')
        render_ch61(Writer(doc, h62), ch61)

        h7 = find_heading(doc, 1, '表的数据流图')
        remove_between(doc, h62, h7)
        print('6.2：')
        render_ch62(Writer(doc, h7), ch62)
    except (LookupError, SectionError) as e:
        print(f'渲染失败：{e}', file=sys.stderr)
        return 3

    note = args.revision_note or '初版'
    if args.revision:
        rows = []
        for item in args.revision:
            parts = [p.strip() for p in item.split('|')]
            if len(parts) != 4:
                print('--revision 格式必须为 日期|说明|作者|版本：' + item, file=sys.stderr)
                return 2
            rows.append(parts)
    else:
        rows = [[args.date, note, args.author, args.version]]
    if not fill_revisions(doc, rows):
        print('  ! 未找到“修订记录”表格，跳过修订记录填写', file=sys.stderr)
    if not args.no_toc_update:
        set_update_fields(doc)

    try:
        doc.save(str(out_path))
    except OSError as e:
        print(f'保存失败：{e}', file=sys.stderr)
        return 2

    print(f'\n已生成：{out_path}')
    print(f'标题：{title}')
    if args.revision:
        print(f'修订记录：{len(rows)} 行')
    else:
        print(f'版本：{args.version} / {args.date} / {args.author or "未署名"}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
