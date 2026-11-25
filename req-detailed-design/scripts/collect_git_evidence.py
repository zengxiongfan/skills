#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""模式 B（代码后补）CLI：按服务/分支/提交关键字取证。"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

from git_evidence import collect_service, parse_services, write_reports  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description='模式 B：按服务+分支+提交关键字导出代码取证')
    ap.add_argument('--workspace', required=True, help='包含各仓库的根目录')
    ap.add_argument('--services', help='服务:分支,服务:分支,...')
    ap.add_argument('--services-file', help='JSON 数组：[{name,branch}]')
    ap.add_argument('--branch', help='services 未写分支时的默认分支')
    ap.add_argument('--keyword', required=True, help='需求提交注释关键字，多个用逗号分隔')
    ap.add_argument('--out', help='输出目录，默认 <workspace>/_design_evidence')
    ap.add_argument('--worktree-root', help='worktree 根目录，默认 <workspace>/_design_worktrees')
    args = ap.parse_args(argv)

    workspace = Path(args.workspace).resolve()
    if not workspace.is_dir():
        print('工作区不存在: ' + str(workspace), file=sys.stderr)
        return 2
    if not args.services and not args.services_file:
        print('必须提供 --services 或 --services-file', file=sys.stderr)
        return 2

    try:
        services = parse_services(args.services, args.services_file, args.branch)
    except Exception as e:  # noqa: BLE001
        print('服务参数错误: ' + str(e), file=sys.stderr)
        return 2
    if not services:
        print('没有解析到服务', file=sys.stderr)
        return 2

    keywords = [k.strip() for k in args.keyword.split(',') if k.strip()]
    if not keywords:
        print('关键字不能为空', file=sys.stderr)
        return 2

    out_dir = Path(args.out).resolve() if args.out else workspace / '_design_evidence'
    worktree_root = Path(args.worktree_root).resolve() if args.worktree_root else workspace / '_design_worktrees'

    results = []
    for svc in services:
        print('取证：' + svc['name'] + ' @ ' + svc['branch'])
        info = collect_service(workspace, svc, keywords, out_dir, worktree_root)
        if info['error']:
            print('  ! ' + info['error'], file=sys.stderr)
        else:
            print('  head=' + str(info['head'])[:12] + ' commits=' + str(len(info['commits'])) +
                  ' files=' + str(len(info['files'])))
        results.append(info)

    payload = write_reports(workspace, ','.join(keywords), results, out_dir)
    total = payload['totals']['commits']
    print('\n取证完成：' + str(payload['totals']['services']) + ' 个服务 / ' +
          str(total) + ' 个提交 / ' + str(payload['totals']['files']) + ' 个文件')
    print('报告：' + str(out_dir / 'git-evidence.md'))
    if total == 0:
        print('没有任何服务匹配到提交关键字，停止。', file=sys.stderr)
        return 4
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
