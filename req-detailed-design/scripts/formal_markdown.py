#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""formal-content.md 的受控 Markdown 解析器。

只支持正式设计文档需要的子集：标题、段落、列表、管道表、围栏代码块。
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field

HEADING_RE = re.compile(r'^(#{1,6})\s+(.*?)\s*$')
LIST_RE = re.compile(r'^(\s*)([-*+]|\d+[.)])\s+(.*)$')
SEP_CELL_RE = re.compile(r'^:?-{1,}:?$')


@dataclass
class Block:
    kind: str  # heading | paragraph | list | table | code
    level: int = 0
    text: str = ''
    items: list[tuple[int, str, str]] = field(default_factory=list)
    ordered: bool = False
    headers: list[str] = field(default_factory=list)
    rows: list[list[str]] = field(default_factory=list)
    lang: str = ''
    lines: list[str] = field(default_factory=list)


def _split_row(line: str) -> list[str]:
    s = line.strip()
    if s.startswith('|'):
        s = s[1:]
    if s.endswith('|'):
        s = s[:-1]
    cells = re.split(r'(?<!\\)\|', s)
    return [c.strip().replace('\\|', '|') for c in cells]


def _is_sep(line: str) -> bool:
    s = line.strip().strip('|')
    if not s:
        return False
    cells = [c.strip() for c in s.split('|')]
    return bool(cells) and all(SEP_CELL_RE.match(c) for c in cells)


def _is_table_start(lines: list[str], i: int) -> bool:
    return '|' in lines[i] and i + 1 < len(lines) and _is_sep(lines[i + 1])


def _is_block_start(lines: list[str], i: int) -> bool:
    line = lines[i]
    if not line.strip():
        return True
    if HEADING_RE.match(line):
        return True
    if line.strip().startswith('```'):
        return True
    if _is_table_start(lines, i):
        return True
    if LIST_RE.match(line):
        return True
    return False


def _parse_table(lines: list[str], i: int) -> tuple[list[str], list[list[str]], int]:
    headers = _split_row(lines[i])
    rows: list[list[str]] = []
    i += 2
    while i < len(lines) and lines[i].strip().startswith('|'):
        row = _split_row(lines[i])
        if len(row) < len(headers):
            row += [''] * (len(headers) - len(row))
        elif len(row) > len(headers):
            row = row[:len(headers)]
        rows.append(row)
        i += 1
    return headers, rows, i


def parse_markdown(text: str) -> list[Block]:
    lines = text.replace('\r\n', '\n').replace('\r', '\n').split('\n')
    blocks: list[Block] = []
    i = 0
    while i < len(lines):
        line = lines[i]

        if line.strip().startswith('```'):
            lang = line.strip()[3:].strip()
            i += 1
            code: list[str] = []
            while i < len(lines) and not lines[i].strip().startswith('```'):
                code.append(lines[i])
                i += 1
            if i < len(lines):
                i += 1
            blocks.append(Block(kind='code', lang=lang, lines=code))
            continue

        m = HEADING_RE.match(line)
        if m:
            blocks.append(Block(kind='heading', level=len(m.group(1)), text=m.group(2)))
            i += 1
            continue

        if _is_table_start(lines, i):
            headers, rows, i = _parse_table(lines, i)
            blocks.append(Block(kind='table', headers=headers, rows=rows))
            continue

        if LIST_RE.match(line):
            items: list[tuple[int, str, str]] = []
            ordered = False
            while i < len(lines):
                lm = LIST_RE.match(lines[i])
                if not lm:
                    break
                indent, marker, item_text = lm.groups()
                if marker[0].isdigit():
                    ordered = True
                items.append((len(indent), marker, item_text.strip()))
                i += 1
            blocks.append(Block(kind='list', items=items, ordered=ordered))
            continue

        if not line.strip():
            i += 1
            continue

        para = [line.strip()]
        i += 1
        while i < len(lines) and not _is_block_start(lines, i):
            para.append(lines[i].strip())
            i += 1
        blocks.append(Block(kind='paragraph', text=' '.join(para)))

    return blocks


def find_section(blocks: list[Block], level: int, contains: str) -> list[Block]:
    """返回指定标题（含）到下一个同级/更高级标题之间的块，不含标题本身。"""
    start = -1
    for idx, b in enumerate(blocks):
        if b.kind == 'heading' and b.level == level and contains in b.text:
            start = idx
            break
    if start < 0:
        raise ValueError(f'找不到标题：level={level} contains={contains!r}')
    end = len(blocks)
    for idx in range(start + 1, len(blocks)):
        b = blocks[idx]
        if b.kind == 'heading' and b.level <= level:
            end = idx
            break
    return blocks[start + 1:end]


def group_by_heading(blocks: list[Block], level: int) -> list[tuple[str, list[Block]]]:
    """按指定级别标题分组；标题前的块归入空标题组。"""
    groups: list[tuple[str, list[Block]]] = []
    current_title = ''
    current: list[Block] = []
    for b in blocks:
        if b.kind == 'heading' and b.level == level:
            if current_title or current:
                groups.append((current_title, current))
            current_title = b.text
            current = []
        else:
            current.append(b)
    if current_title or current:
        groups.append((current_title, current))
    return groups


def strip_heading_number(text: str) -> str:
    return re.sub(r'^\s*\d+(?:\.\d+)*\s*', '', text).strip()


def clean_inline(text: str) -> str:
    return text.replace('**', '').replace('`', '')
