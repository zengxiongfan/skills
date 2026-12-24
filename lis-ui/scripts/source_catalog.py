"""Inventory source-level interaction candidates for scoped issuance menu pages.

Matches identify candidates for live exploration, not validated capabilities.
"""
import json
import os
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit
from task_paths import task_output

def get_ui_root():
    configured = os.environ.get('LIS_SOURCE_ROOT')
    if not configured:
        raise ValueError('Set LIS_SOURCE_ROOT to the LIS source checkout before source inventory; browser operations do not require it')
    ui_root = Path(configured).expanduser().resolve() / 'ui'
    if not ui_root.is_dir():
        raise ValueError('Configured LIS_SOURCE_ROOT does not contain an ui directory')
    return ui_root
PATTERNS = {
    'native_select': r'<select\b',
    'checkbox': r'\btype\s*=\s*[\"\x27]?checkbox\b',
    'radio': r'\btype\s*=\s*[\"\x27]?radio\b',
    'file_upload': r'\btype\s*=\s*[\"\x27]?file\b',
    'textarea': r'<textarea\b',
    'code_picker': r'showCodeList[A-Za-z]*\s*\(',
    'date_picker': r'WdatePicker|coolDatePicker|timeDatePicker|multiDatePicker',
    'new_window': r'window\.open\s*\(|OpenWindowNew\s*\(',
    'grid': r'MulLineEnter|flexigrid',
    'pagination': r'(?:turnPage\w*|SortPage)\.(?:gotoPage|nextPage|previousPage|firstPage|lastPage)',
    'field_dependency': r'\bonchange\s*=|\bonpropertychange\s*=',
    'double_click': r'\bondblclick\s*=|\.dblclick\s*\(',
    'tabs': r'\.tabs\s*\(|easyui-tabs|onRiskTabChange\s*\(',
    'business_tree': r'\.tree\s*\(|\brole\s*=\s*["\x27]tree["\x27]',
    'context_menu': r'onContextMenu\s*:|\boncontextmenu\s*=',
    'html_message': r'\$\.messager\.|\.dialog\s*\(|\.window\s*\(|datagrid-mask',
    'confirm': r'\bconfirm\s*\(',
    'prompt': r'\bprompt\s*\(',
    'keyboard': r'\bonkey(?:up|down|press)\s*=|\.key(?:up|down|press)\s*\(|\bkeyCode\b',
    'print': r'\bwindow\.print\s*\(|\b(?:getLodop|LODOP|ExecWB)\b',
    'datetime': r'dateFmt\s*:\s*["\x27][^"\x27]*(?:HH|mm|ss)',
}


def main():
    try:
        ui_root = get_ui_root()
    except ValueError as error:
        raise SystemExit(str(error))
    source_path = Path(sys.argv[1])
    scope = json.loads(source_path.read_text(encoding='utf-8'))
    pages, missing = [], []
    seen = set()
    for node in scope['allowed']:
        relative = unquote(urlsplit(node['url']).path).removeprefix('../')
        if relative in seen:
            continue
        seen.add(relative)
        path = (ui_root / relative).resolve()
        if not path.is_relative_to(ui_root) or not path.is_file():
            missing.append({'sourceId': node['sourceId'], 'title': node['title'], 'url': node['url']})
            continue
        content = path.read_text(encoding='utf-8', errors='replace')
        files = {path: content}
        for link in re.findall(r'(?:src|file)\s*=\s*[\"\x27]([^\"\x27]+\.(?:js|jsp))[\"\x27]', content, re.I):
            if not link.startswith(('../', '/', 'http')):
                linked = (path.parent / link).resolve()
                if linked.is_relative_to(ui_root) and linked.is_file():
                    files[linked] = linked.read_text(encoding='utf-8', errors='replace')
        indicators = {}
        for file, text in files.items():
            text = re.sub(r'<%--.*?--%>|<!--.*?-->|/\*.*?\*/', lambda m: '\n' * m.group().count('\n'), text, flags=re.S)
            for kind, pattern in PATTERNS.items():
                for match in list(re.finditer(pattern, text, re.I))[:5]:
                    line = text.count('\n', 0, match.start()) + 1
                    excerpt = text.splitlines()[line-1].strip()[:180]
                    indicators.setdefault(kind, []).append({'file': str(file), 'line': line, 'excerpt': excerpt})
        pages.append({'sourceId': node['sourceId'], 'menu': node['path'], 'url': node['url'], 'source': str(path), 'indicators': indicators})
    summary = {kind: sum(kind in page['indicators'] for page in pages) for kind in PATTERNS}
    report = {'status': 'static candidates only; live verification required', 'uiRoot': str(ui_root),
              'pageCount': len(pages), 'missingCount': len(missing), 'summary': summary, 'pages': pages, 'missing': missing}
    dest = task_output(str(source_path.resolve().with_name('interaction-source-catalog.json')))
    dest.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'artifact': str(dest), 'pages': len(pages), 'missing': len(missing), 'summary': summary}, ensure_ascii=False))
    print(json.dumps({'nativeSelectCandidates': [{'id': p['sourceId'], 'menu':p['menu'], 'url':p['url']} for p in pages if 'native_select' in p['indicators']][:12]}, ensure_ascii=False))


if __name__ == '__main__':
    main()
