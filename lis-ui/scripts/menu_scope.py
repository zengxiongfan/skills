"""Classify live LIS menus; lis-kb is optional metadata, never a startup dependency."""
import json
import os
import re
import subprocess
import sys
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit, parse_qs

from task_paths import task_output

# LIS core UI patterns, not task authorization or cached account permissions.
CORE_SHARED_BRANCHES = {
    '承保处理', '综合查询', '续期业务管理', '续保业务管理', '重核保处理', '契约导入',
    '出单处理', '出单管理', '新契约',
}
CORE_ROUTES = {
    'app', 'appgrp', 'uw', 'completequery', 'grpcompletequery',
    'yscont', 'xb', 'baineffectivecontdeal', 'contimporttest',
    'bq', 'pos', 'claim', 'clm', 'ncm',
}


def optional_kb_ids(warnings):
    configured = os.environ.get('LIS_KB_ROOT')
    if not configured:
        return None
    root = Path(configured).expanduser()
    script = root / 'scripts' / 'kb.py'
    if not script.is_file():
        warnings.append('Configured lis-kb is unavailable; using live-menu rules')
        return None
    try:
        result = subprocess.run(
            [sys.executable, str(script.resolve()), 'sql',
             "SELECT NODECODE,SOURCEMODULE FROM LDMENU WHERE SOURCEMODULE='NBS'", '--max-rows', '5000'],
            cwd=root, capture_output=True, encoding='utf-8', errors='replace',
            env={**os.environ, 'PYTHONUTF8': '1'}, check=False, timeout=15)
    except (OSError, subprocess.TimeoutExpired):
        warnings.append('Configured lis-kb could not be queried; using live-menu rules')
        return None
    ids = set(re.findall(r'^\s*(\d+)\s*\|\s*NBS\s*$', result.stdout, re.MULTILINE))
    if result.returncode != 0 or '截断' in result.stdout or not ids:
        warnings.append('Configured lis-kb returned incomplete or invalid metadata; using live-menu rules')
        return None
    return ids


def optional_approved_ids(warnings):
    configured = os.environ.get('LIS_MENU_SCOPE_FILE')
    if not configured:
        return set()
    try:
        data = json.loads(Path(configured).read_text('utf-8'))
        ids = data['approvedMenuIds']
        if not isinstance(ids, list) or any(not isinstance(x, (str, int)) for x in ids):
            raise ValueError('approvedMenuIds must be an array of menu ids')
        return {str(x) for x in ids}
    except (OSError, ValueError, KeyError, TypeError):
        warnings.append('Configured menu scope file is invalid; no additional menus approved')
        return set()


def route_info(url, allow_gateway=True):
    original = urlsplit(url)
    parsed = urlsplit(unquote(url))
    if parsed.scheme or parsed.netloc or parsed.path.startswith('/'):
        return None, 'Absolute/external menu route requires review'
    path = parsed.path.removeprefix('../')
    if not path or '..' in PurePosixPath(path).parts or '\\' in path:
        return None, 'Invalid relative menu route'
    # UAT menus retain the actual business route in Interface, behind an NBS gateway.
    if path.lower() == 'nbs/logintonbslinkpagemain.jsp':
        if not allow_gateway:
            return None, 'Nested NBS gateway requires review'
        targets = parse_qs(original.query, keep_blank_values=True).get('Interface', [])
        if len(targets) != 1 or not targets[0]:
            return None, 'NBS gateway requires one explicit Interface route'
        return route_info(targets[0], allow_gateway=False)
    return path, None


def classify(inventory):
    warnings = []
    nbs_ids = optional_kb_ids(warnings)
    approved_ids = optional_approved_ids(warnings)
    by_id = {str(n.get('sourceId') or n['key'].split('_', 1)[1]): n for n in inventory}
    allowed, excluded, unclassified = [], [], []
    for original in inventory:
        if not original.get('url'):
            continue
        node = dict(original)
        sid = str(node.get('sourceId') or node['key'].split('_', 1)[1])
        node['sourceId'] = sid
        chain, current, seen = [], node, set()
        cycle = False
        while current:
            key = current['key']
            if key in seen:
                cycle = True
                break
            seen.add(key)
            chain.insert(0, current['title'])
            current = by_id.get(str(current.get('parent', key.split('_', 1)[0])))
        node['path'] = chain
        route, route_problem = route_info(node['url'])
        if cycle or route_problem:
            unclassified.append({**node, 'scopeStatus': 'needs_review',
                                 'reason': 'Menu parent cycle' if cycle else route_problem})
            continue
        basis = None
        if sid in approved_ids:
            basis = 'Explicitly reviewed menu id in LIS_MENU_SCOPE_FILE'
        elif nbs_ids is not None and sid in nbs_ids:
            basis = 'Optional lis-kb NBS metadata supplement'
        elif any(any(domain in title for domain in ('出单', '承保', '新契约', '保全', '理赔')) for title in chain):
            basis = 'Live LIS core business branch'
        elif any(title in CORE_SHARED_BRANCHES for title in chain) and route.split('/')[0].lower() in CORE_ROUTES:
            basis = 'Live LIS core query branch and route prefix'
        if basis:
            allowed.append({**node, 'scopeStatus': 'core_candidate', 'reason': basis})
        else:
            unclassified.append({**node, 'scopeStatus': 'needs_review',
                                 'reason': 'LIS core ownership is not established; inspect menu/page/source before approving'})
    return {
        'source': 'live MenuTree; optional LIS_KB_ROOT and LIS_MENU_SCOPE_FILE',
        'classificationMode': 'optional_kb' if nbs_ids is not None else 'live_menu_rules',
        'kbNbsIds': len(nbs_ids) if nbs_ids is not None else None,
        'warnings': warnings,
        'rule': 'Admit LIS core candidates across underwriting, policy servicing and claims; review unknown or external routes',
        'allowed': allowed, 'excluded': excluded, 'unclassified': unclassified,
    }


if __name__ == '__main__':
    inventory_path = Path(sys.argv[1])
    scope = classify(json.loads(inventory_path.read_text('utf-8')))
    dest = task_output(str(inventory_path.resolve().with_name('core-menu-scope.json')))
    dest.write_text(json.dumps(scope, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'allowed': len(scope['allowed']), 'excluded': len(scope['excluded']),
                      'unclassified': len(scope['unclassified']), 'mode': scope['classificationMode'],
                      'warnings': scope['warnings'], 'artifact': str(dest)}, ensure_ascii=False))
