#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""从 Oracle DDL 生成表结构字典（JSON / Markdown），供 6.1 使用。"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from extract_context import read_text  # noqa: E402


def strip_comments(text: str) -> str:
    text = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S)
    text = re.sub(r'--[^\n]*', ' ', text)
    return text


def extract_paren(text: str, start: int) -> tuple[str, int]:
    depth = 0
    quote = False
    for i in range(start, len(text)):
        ch = text[i]
        if ch == "'":
            quote = not quote
            continue
        if quote:
            continue
        if ch == '(':
            depth += 1
        elif ch == ')':
            depth -= 1
            if depth == 0:
                return text[start + 1:i], i + 1
    raise ValueError('括号不匹配')


def split_top(body: str) -> list[str]:
    parts = []
    buf = []
    depth = 0
    quote = False
    for ch in body:
        if ch == "'":
            quote = not quote
        if not quote:
            if ch == '(':
                depth += 1
            elif ch == ')':
                depth -= 1
            elif ch == ',' and depth == 0:
                parts.append(''.join(buf))
                buf = []
                continue
        buf.append(ch)
    if buf:
        parts.append(''.join(buf))
    return parts


def unquote(name: str) -> str:
    name = name.strip()
    if len(name) >= 2 and name[0] == '"' and name[-1] == '"':
        return name[1:-1]
    return name


def parse_column(part: str) -> dict | None:
    part = part.strip()
    if not part:
        return None
    if re.match(r'^(CONSTRAINT|PRIMARY\s+KEY|UNIQUE|CHECK|FOREIGN\s+KEY)\b', part, re.I):
        return None
    m = re.match(r'^("?[A-Za-z0-9_$#]+"?)\s+([A-Za-z0-9_]+)', part)
    if not m:
        return None
    name = unquote(m.group(1))
    base_type = m.group(2)
    rest = part[m.end():]
    length = ''
    if rest.lstrip().startswith('('):
        start = part.index('(', m.end())
        try:
            inner, end = extract_paren(part, start)
            length = '(' + inner + ')'
            rest = part[end:]
        except ValueError:
            pass
    upper_rest = rest.upper()
    pk = 'PRIMARY KEY' in upper_rest
    nullable = '否' if ('NOT NULL' in upper_rest or pk) else '是'
    comment = ''
    cm = re.search(r"COMMENT\s+'((?:[^']|'')*)'", rest, re.I)
    if cm:
        comment = cm.group(1).replace("''", "'")
    return {
        'name': name,
        'type': base_type.upper(),
        'length': length,
        'raw_type': (base_type.upper() + length),
        'nullable': nullable,
        'comment': comment,
        'pk': pk,
    }


def parse_ddl(text: str) -> list[dict]:
    text = strip_comments(text)
    tables: list[dict] = []
    for m in re.finditer(r'CREATE\s+TABLE\s+([A-Za-z0-9_$#"]+(?:\.[A-Za-z0-9_$#"]+)*)\s*\(', text, re.I):
        full_name = m.group(1)
        table_name = unquote(full_name.split('.')[-1])
        start = text.index('(', m.end() - 1)
        try:
            body, end = extract_paren(text, start)
        except ValueError:
            continue
        fields = []
        pk_names = set()
        for part in split_top(body):
            p = part.strip()
            pm = re.match(r'^(?:CONSTRAINT\s+"?[A-Za-z0-9_$#]+"?\s+)?PRIMARY\s+KEY\s*\((.*?)\)', p, re.I | re.S)
            if pm:
                for name in pm.group(1).split(','):
                    pk_names.add(unquote(name.strip()))
                continue
            col = parse_column(part)
            if col:
                fields.append(col)
        for col in fields:
            if col['name'] in pk_names:
                col['pk'] = True
                col['nullable'] = '否'
        tables.append({'table': table_name, 'fields': fields, 'comment': ''})

    by_name = {t['table'].upper(): t for t in tables}
    for m in re.finditer(
            r"COMMENT\s+ON\s+COLUMN\s+([A-Za-z0-9_$#\".]+(?:\.[A-Za-z0-9_$#\".]+)+)\s+IS\s+'((?:[^']|'')*)'",
            text, re.I | re.S):
        parts = [unquote(x) for x in m.group(1).split('.')]
        if len(parts) < 2:
            continue
        table, column = parts[-2], parts[-1]
        t = by_name.get(table.upper())
        if not t:
            continue
        for col in t['fields']:
            if col['name'].upper() == column.upper():
                col['comment'] = m.group(2).replace("''", "'")
    for m in re.finditer(
            r"COMMENT\s+ON\s+TABLE\s+([A-Za-z0-9_$#\".]+(?:\.[A-Za-z0-9_$#\".]+)*)\s+IS\s+'((?:[^']|'')*)'",
            text, re.I | re.S):
        parts = [unquote(x) for x in m.group(1).split('.')]
        table = parts[-1]
        t = by_name.get(table.upper())
        if t:
            t['comment'] = m.group(2).replace("''", "'")
    return tables


def to_markdown(table: dict, variant: str, new_fields: set[str]) -> str:
    lines = [
        '### ' + table['table'] + '（' + variant + '）',
        '',
        '| 表字段 | 字段类型 | 注释 | 非空 | 备注 |',
        '| --- | --- | --- | --- | --- |',
    ]
    for f in table['fields']:
        remark = '主键 (PK)' if f['pk'] else ''
        if variant == '新增字段' and f['name'].upper() in new_fields:
            remark = ('本次新增字段' + ('；' + remark if remark else ''))
        typ = f['raw_type'] if variant == '新增表' else f['type']
        lines.append('| ' + ' | '.join([
            f['name'], typ, f['comment'], f['nullable'], remark]) + ' |')
    return '\n'.join(lines) + '\n'


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description='Oracle DDL → 表结构字典')
    ap.add_argument('--ddl', required=True, help='DDL 文件或目录')
    ap.add_argument('--out', required=True, help='输出目录')
    ap.add_argument('--table', help='只处理指定表')
    ap.add_argument('--new-fields', help='本次新增字段，逗号分隔（用于 Markdown 备注）')
    ap.add_argument('--variant', choices=['新增表', '新增字段'], default='新增表')
    ap.add_argument('--markdown', action='store_true', help='同时输出 6.1 用 Markdown')
    args = ap.parse_args(argv)

    src = Path(args.ddl)
    if not src.exists():
        print('DDL 路径不存在: ' + str(src), file=sys.stderr)
        return 2
    files = [src] if src.is_file() else sorted(src.rglob('*.sql'))
    if not files:
        print('没有找到 .sql 文件', file=sys.stderr)
        return 2

    tables: dict[str, dict] = {}
    for f in files:
        try:
            text, _, _ = read_text(str(f))
        except OSError as e:
            print('读取失败 ' + str(f) + ': ' + str(e), file=sys.stderr)
            continue
        for t in parse_ddl(text):
            if args.table and t['table'].upper() != args.table.upper():
                continue
            t['source'] = str(f)
            tables[t['table'].upper()] = t

    if not tables:
        print('没有解析到 CREATE TABLE', file=sys.stderr)
        return 3

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    new_fields = {x.strip().upper() for x in (args.new_fields or '').split(',') if x.strip()}
    for t in tables.values():
        (out / (t['table'] + '.json')).write_text(
            json.dumps(t, ensure_ascii=False, indent=2), encoding='utf-8')
        if args.markdown:
            (out / (t['table'] + '.md')).write_text(
                to_markdown(t, args.variant, new_fields), encoding='utf-8')
        print(t['table'] + ': ' + str(len(t['fields'])) + ' 个字段')
    print('输出：' + str(out))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
