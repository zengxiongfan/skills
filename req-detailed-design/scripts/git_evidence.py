#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""模式 B 取证核心：提交聚合、diff 导出、只读 worktree。"""

from __future__ import annotations

import hashlib
import json
import re
import subprocess
from pathlib import Path

EMPTY_TREE = '4b825dc642cb6eb9a060e54bf8d69288fbee4904'


def decode(raw: bytes) -> str:
    try:
        return raw.decode('utf-8')
    except UnicodeDecodeError:
        return raw.decode('gbk', errors='replace')


def git(repo: Path, *args: str) -> subprocess.CompletedProcess:
    cmd = ['git', '-C', str(repo), '-c', 'core.quotepath=false', '--no-pager', *args]
    return subprocess.run(cmd, capture_output=True)


def git_out(repo: Path, *args: str) -> str:
    p = git(repo, *args)
    if p.returncode != 0:
        raise RuntimeError('git ' + ' '.join(args) + ' 失败: ' + decode(p.stderr).strip())
    return decode(p.stdout)


def parse_services(raw: str | None, file: str | None, default_branch: str | None) -> list[dict]:
    items: list[dict] = []
    if file:
        data = json.loads(Path(file).read_text(encoding='utf-8'))
        if not isinstance(data, list):
            raise ValueError('services JSON 必须是数组')
        for row in data:
            if isinstance(row, str):
                name, _, branch = row.partition(':')
                items.append({'name': name.strip(), 'branch': (branch or default_branch or '').strip()})
            elif isinstance(row, dict):
                items.append({
                    'name': str(row.get('name', '')).strip(),
                    'branch': str(row.get('branch', default_branch or '')).strip(),
                })
    if raw:
        for part in raw.split(','):
            part = part.strip()
            if not part:
                continue
            name, _, branch = part.partition(':')
            items.append({'name': name.strip(), 'branch': (branch or default_branch or '').strip()})
    seen = set()
    out = []
    for item in items:
        if not item['name'] or not item['branch']:
            raise ValueError('服务名和分支不能为空: ' + repr(item))
        key = item['name']
        if key in seen:
            raise ValueError('服务重复: ' + key)
        seen.add(key)
        out.append(item)
    return out


def resolve_ref(repo: Path, branch: str) -> str:
    for ref in ('origin/' + branch, branch):
        p = git(repo, 'rev-parse', '--verify', '--quiet', ref)
        if p.returncode == 0:
            return decode(p.stdout).strip()
    raise RuntimeError('分支不存在: ' + branch)


def find_commits(repo: Path, ref: str, keywords: list[str]) -> list[dict]:
    args = ['log', ref, '--no-merges', '--date=short', '--pretty=format:%H%x09%ad%x09%s']
    for kw in keywords:
        args += ['--fixed-strings', '--grep=' + kw]
    text = git_out(repo, *args)
    rows = []
    for line in text.splitlines():
        if not line.strip():
            continue
        parts = line.split('\t', 2)
        if len(parts) < 3:
            continue
        rows.append({'sha': parts[0], 'date': parts[1], 'subject': parts[2]})
    return rows


def commit_files(repo: Path, sha: str) -> list[str]:
    text = git_out(repo, 'show', '--name-only', '--pretty=format:', sha)
    return [ln.strip() for ln in text.splitlines() if ln.strip()]


def range_base(repo: Path, earliest_sha: str) -> str:
    p = git(repo, 'rev-parse', '--verify', '--quiet', earliest_sha + '^')
    if p.returncode == 0:
        return decode(p.stdout).strip()
    return EMPTY_TREE


def diff_files(repo: Path, base: str, head: str) -> list[dict]:
    text = git_out(repo, 'diff', '--name-status', base + '..' + head)
    rows = []
    for line in text.splitlines():
        if not line.strip():
            continue
        parts = line.split('\t')
        status = parts[0]
        path = parts[-1]
        rows.append({'status': status, 'path': path})
    return rows


def safe_name(path: str) -> str:
    name = re.sub(r'[^A-Za-z0-9._-]+', '__', path).strip('_')
    if len(name) > 120:
        digest = hashlib.md5(path.encode('utf-8')).hexdigest()[:8]
        name = name[:100] + '_' + digest
    return name or 'file'


def prepare_worktree(repo: Path, name: str, ref: str, worktree_root: Path) -> str | None:
    path = worktree_root / name
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists():
        p = git(path, 'checkout', '--detach', '--force', ref)
        if p.returncode == 0:
            return str(path)
    else:
        p = git(repo, 'worktree', 'add', '--force', '--detach', str(path), ref)
        if p.returncode == 0:
            return str(path)
    return None


def collect_service(workspace: Path, service: dict, keywords: list[str],
                    out_dir: Path, worktree_root: Path) -> dict:
    name = service['name']
    branch = service['branch']
    repo = workspace / name
    info = {
        'name': name, 'repo': str(repo), 'branch': branch, 'ref': None,
        'head': None, 'base': None, 'commits': [], 'files': [],
        'worktree': None, 'error': None,
    }
    if not repo.is_dir():
        info['error'] = '仓库不存在: ' + str(repo)
        return info
    if git(repo, 'rev-parse', '--is-inside-work-tree').returncode != 0:
        info['error'] = '不是 git 仓库: ' + str(repo)
        return info
    try:
        git(repo, 'fetch', 'origin', branch, '--quiet')
        info['ref'] = branch
        info['head'] = resolve_ref(repo, branch)
        info['commits'] = find_commits(repo, info['head'], keywords)
        if not info['commits']:
            info['error'] = '分支上未匹配到提交关键字'
            return info
        earliest = info['commits'][-1]['sha']
        info['base'] = range_base(repo, earliest)
        whitelist = set()
        for c in info['commits']:
            whitelist.update(commit_files(repo, c['sha']))
        files = diff_files(repo, info['base'], info['head'])
        if whitelist:
            files = [f for f in files if f['path'] in whitelist]
        info['files'] = files
        diff_dir = out_dir / 'diffs' / name
        diff_dir.mkdir(parents=True, exist_ok=True)
        for f in files:
            p = git(repo, 'diff', '-U5', info['base'] + '..' + info['head'], '--', f['path'])
            if p.returncode == 0 and p.stdout:
                (diff_dir / (safe_name(f['path']) + '.diff')).write_bytes(p.stdout)
        commit_dir = diff_dir / 'commits'
        commit_dir.mkdir(parents=True, exist_ok=True)
        for c in info['commits']:
            p = git(repo, 'show', '-U5', '--format=', c['sha'])
            if p.returncode == 0 and p.stdout:
                (commit_dir / (c['sha'][:12] + '.diff')).write_bytes(p.stdout)
        info['worktree'] = prepare_worktree(repo, name, info['head'], worktree_root)
    except Exception as e:  # noqa: BLE001
        info['error'] = str(e)
    return info


def write_reports(workspace: Path, keyword: str, services: list[dict], out_dir: Path) -> dict:
    total_commits = sum(len(s['commits']) for s in services)
    total_files = sum(len(s['files']) for s in services)
    payload = {
        'keyword': keyword,
        'workspace': str(workspace),
        'generated_at': __import__('datetime').datetime.now().isoformat(timespec='seconds'),
        'services': services,
        'totals': {'services': len(services), 'commits': total_commits, 'files': total_files},
    }
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / 'git-evidence.json').write_text(
        json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')

    lines = [
        '# 需求代码取证报告', '',
        '- 关键字：' + keyword,
        '- 工作区：' + str(workspace),
        '- 生成时间：' + payload['generated_at'],
        '- 汇总：' + str(len(services)) + ' 个服务 / ' + str(total_commits) + ' 个提交 / ' + str(total_files) + ' 个文件',
        '',
        '| 服务 | 分支 | head | 提交数 | 文件数 | worktree |',
        '| --- | --- | --- | --- | --- | --- |',
    ]
    for s in services:
        lines.append('| ' + s['name'] + ' | ' + s['branch'] + ' | ' + (s['head'] or '-')[:12] +
                     ' | ' + str(len(s['commits'])) + ' | ' + str(len(s['files'])) +
                     ' | ' + (s['worktree'] or '-') + ' |')
    for s in services:
        lines += ['', '## ' + s['name'], '']
        if s['error']:
            lines += ['> **问题**：' + s['error'], '']
        lines += [
            '- 仓库：' + s['repo'],
            '- 分支：' + s['branch'],
            '- ref：' + (s['ref'] or '-'),
            '- base：' + (s['base'] or '-'),
            '- head：' + (s['head'] or '-'),
            '- worktree：' + (s['worktree'] or '-'),
            '',
        ]
        if s['commits']:
            lines += ['### 匹配提交', '', '| SHA | 日期 | 说明 |', '| --- | --- | --- |']
            for c in s['commits']:
                lines.append('| ' + c['sha'][:12] + ' | ' + c['date'] + ' | ' + c['subject'].replace('|', '\\|') + ' |')
            lines.append('')
        if s['files']:
            lines += ['### 改动文件', '', '| 状态 | 文件 | diff |', '| --- | --- | --- |']
            for f in s['files']:
                diff_name = 'diffs/' + s['name'] + '/' + safe_name(f['path']) + '.diff'
                lines.append('| ' + f['status'] + ' | `' + f['path'].replace('|', '\\|') + '` | ' + diff_name + ' |')
    (out_dir / 'git-evidence.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return payload
