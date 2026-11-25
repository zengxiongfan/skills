#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""去掉 Markdown 围栏代码块里的“行号<TAB>”前缀。

详细设计的代码块由 extract_context.py 生成，带行号；正式文档不需要行号。
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

LINE_NO_RE = re.compile(r'^\s*\d+\t(.*)$')


def strip_line_numbers(text: str) -> str:
    out: list[str] = []
    in_code = False
    for line in text.replace('\r\n', '\n').replace('\r', '\n').split('\n'):
        if line.strip().startswith('```'):
            in_code = not in_code
            out.append(line)
            continue
        if in_code:
            m = LINE_NO_RE.match(line)
            if m:
                line = m.group(1)
        out.append(line)
    return '\n'.join(out) + ('\n' if text.endswith('\n') else '')


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description='去掉代码块行号前缀')
    ap.add_argument('input', help='输入 Markdown')
    ap.add_argument('-o', '--out', help='输出文件；默认 stdout')
    args = ap.parse_args(argv)
    src = Path(args.input)
    if not src.is_file():
        print('文件不存在: ' + str(src), file=sys.stderr)
        return 2
    text = strip_line_numbers(src.read_text(encoding='utf-8'))
    if args.out:
        Path(args.out).write_text(text, encoding='utf-8', newline='\n')
        print('已写入 ' + args.out)
    else:
        sys.stdout.write(text)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
