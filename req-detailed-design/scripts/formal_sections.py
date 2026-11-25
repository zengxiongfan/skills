#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把解析后的 Markdown 块渲染到正式文档的第 3、6.1、6.2 章。"""

from __future__ import annotations

import re
import sys

from formal_markdown import Block, clean_inline, group_by_heading, strip_heading_number

COLUMNS_61 = ['表字段', '字段类型', '注释', '非空', '备注']
HEADING_61_RE = re.compile(r'^(?P<name>.+?)\s*[（(]\s*(?P<variant>新增字段|新增表)\s*[)）]\s*$')


class SectionError(RuntimeError):
    pass


def _warn(msg: str) -> None:
    print(f'  ! {msg}', file=sys.stderr)


def _render_block(writer, block: Block) -> None:
    if block.kind == 'heading':
        writer.heading(clean_inline(strip_heading_number(block.text)), block.level)
    elif block.kind == 'paragraph':
        writer.paragraph(block.text)
    elif block.kind == 'list':
        writer.list_items(block.items, block.ordered)
    elif block.kind == 'table':
        writer.table(block.headers, block.rows)
    elif block.kind == 'code':
        writer.code(block.lines, block.lang)


def render_ch3(writer, blocks: list[Block]) -> None:
    if not blocks:
        raise SectionError('第 3 章没有内容')
    modules = 0
    for block in blocks:
        if block.kind == 'heading' and block.level == 2:
            modules += 1
        _render_block(writer, block)
    if modules == 0:
        _warn('第 3 章没有 ## 功能模块标题')
    print(f'  第3章：{modules} 个功能模块')


def _parse_61_heading(text: str) -> tuple[str, str]:
    text = clean_inline(strip_heading_number(text))
    m = HEADING_61_RE.match(text)
    if m:
        return m.group('name').strip(), m.group('variant')
    _warn(f'6.1 标题缺少“（新增字段/新增表）”后缀：{text}；按“新增字段”处理')
    return text.strip(), '新增字段'


def render_ch61(writer, blocks: list[Block]) -> None:
    if not blocks:
        writer.paragraph('无。')
        return
    groups = group_by_heading(blocks, 3)
    if not groups:
        writer.paragraph('无。')
        return
    valid = [(title, content) for title, content in groups if title]
    if not valid:
        writer.paragraph('无。')
        return
    tables = 0
    for title, content in valid:
        table_blocks = [b for b in content if b.kind == 'table']
        if not table_blocks:
            _warn(f'6.1 小节没有表格，已跳过：{title}')
            continue
        if len(table_blocks) > 1:
            raise SectionError(f'6.1 小节只能有一张字段表：{title}')
        table = table_blocks[0]
        if table.headers != COLUMNS_61:
            raise SectionError(
                f'6.1 表头列顺序必须为 {COLUMNS_61}，实际为 {table.headers}（{title}）')
        if not table.rows:
            raise SectionError(f'6.1 表格没有数据行：{title}')

        table_name, variant = _parse_61_heading(title)
        heading_text = f'{table_name}（{variant}）'
        writer.heading(heading_text, 3)
        mark_new = variant == '新增字段'
        writer.field_table(table_name, table.headers, table.rows, mark_new)
        tables += 1

        if variant == '新增字段':
            marked = sum(1 for r in table.rows if len(r) > 4 and '本次新增' in r[4])
            if marked == 0:
                _warn(f'6.1 {table_name} 是“新增字段”，但没有行标注“本次新增”')
    if tables == 0:
        writer.paragraph('无。')
    print(f'  6.1：{tables} 张表')


def render_ch62(writer, blocks: list[Block]) -> None:
    if not blocks:
        writer.paragraph('无。')
        return
    groups = group_by_heading(blocks, 3)
    if not groups:
        for block in blocks:
            _render_block(writer, block)
        return

    sections = 0
    for title, content in groups:
        content = [b for b in content if not (b.kind == 'paragraph' and not b.text.strip())]
        if not title:
            _warn('6.2 存在没有标题的内容，已忽略')
            continue
        if not content:
            _warn(f'6.2 小节没有内容，已跳过：{title}')
            continue
        writer.heading(clean_inline(strip_heading_number(title)), 3)
        sections += 1
        for block in content:
            if block.kind == 'heading':
                _warn(f'6.2 小节内出现多余标题，已按正文渲染：{block.text}')
                writer.paragraph(clean_inline(block.text), bold=True)
            else:
                _render_block(writer, block)
    if sections == 0:
        writer.paragraph('无。')
    print(f'  6.2：{sections} 个配置项')
