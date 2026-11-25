"""Smoke tests for extract_context / formal renderer / DDL parser.

Run with: python tests/test_smoke.py
python-docx 缺失时，正式文档相关用例会跳过。
"""
from __future__ import annotations

import os
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'scripts'))

import extract_context as ec  # noqa: E402

try:
    from docx import Document  # noqa: E402
    import render_formal_design as rfd  # noqa: E402
    from formal_markdown import parse_markdown  # noqa: E402
    HAS_DOCX = True
except ImportError:
    HAS_DOCX = False

import build_table_dict as btd  # noqa: E402
from git_evidence import parse_services  # noqa: E402
from strip_code_linenos import strip_line_numbers  # noqa: E402


def _write(path: Path, text: str, encoding: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(text.encode(encoding))


def test_gbk_java():
    """GBK 编码 Java：中文注释不乱码，行号范围正确。"""
    lines = [f'\t// 中文注释 第{i}行' if i % 3 == 0 else f'\tint v{i} = {i};'
             for i in range(1, 21)]
    lines[11] = '\tcaseinfo += "&enterpriseFlag=" + enterpriseFlag;'  # 第12行
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / 'Demo.java'
        _write(f, '\n'.join(lines), 'gbk')
        out, err = ec.run_one({'file': str(f), 'anchor': 'enterpriseFlag'})
        assert out, err
        # 定位行：:7-17（第12行前后各5行）
        assert ':7-17' in out, out
        # 中文正常（GBK 回退解码成功）
        assert '中文注释' in out, out
        # 行号前缀存在且覆盖 7..17
        for n in (7, 12, 17):
            assert f'{n}\t' in out, out
        # 行数 = before + 1 + after
        body = [ln for ln in out.splitlines() if ln and ln[0].isdigit()]
        assert len(body) == 11, body


def test_utf8_xml():
    """UTF-8 XML：不误判编码，原文完整。"""
    lines = [f'\t<!-- 注释{i} --><a id="{i}"/>' for i in range(1, 11)]
    lines[4] = '\t<result column="ISSPECIAL" jdbcType="VARCHAR" property="ISSPECIAL" />'
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / 'Mapper.xml'
        _write(f, '\n'.join(lines), 'utf-8')
        out, err = ec.run_one({'file': str(f), 'anchor': 'ISSPECIAL'})
        assert out, err
        assert '<!-- 注释' in out, out
        assert 'ISSPECIAL' in out, out
        assert 'UTF-8' not in out.split('\n')[0]  # utf-8 不触发转码告警
        assert ':1-10' in out, out


def test_path_with_spaces():
    """路径含空格/中文：能正常读取。"""
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / '目录 带空格' / '文件 名.js'
        _write(f, 'var a = 1;\nvar target = 2;\nvar c = 3;\n', 'utf-8')
        out, err = ec.run_one({'file': str(f), 'anchor': 'target'})
        assert out, err
        assert 'target' in out, out
        assert '目录 带空格' in out, out


def test_anchor_by_line_number():
    """锚点 :N 直接按行号定位。"""
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / 'a.sql'
        _write(f, '\n'.join(f'select {i} from dual;' for i in range(1, 8)), 'utf-8')
        out, err = ec.run_one({'file': str(f), 'anchor': ':4', 'before': 1, 'after': 1})
        assert out, err
        assert ':3-5' in out, out
        assert 'select 4 from dual;' in out, out


def test_anchor_not_found():
    """锚点未找到：返回错误而不是空块。"""
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / 'b.txt'
        _write(f, 'hello\nworld\n', 'utf-8')
        out, err = ec.run_one({'file': str(f), 'anchor': '不存在的内容'})
        assert out is None
        assert '锚点未找到' in err, err


def test_multiple_hits_note():
    """多处命中：输出提示并取第一处。"""
    with tempfile.TemporaryDirectory() as td:
        f = Path(td) / 'c.java'
        _write(f, 'x\nTARGET\ny\nTARGET\nz\n', 'utf-8')
        out, err = ec.run_one({'file': str(f), 'anchor': 'TARGET'})
        assert out, err
        assert '命中 2 处' in out, out


def test_markdown_parser_blocks():
    """正式中间稿：标题/表格/代码块/列表能解析。"""
    md = (
        '# 3 功能的设计说明\n\n'
        '## 功能一\n\n'
        '**功能位置**：菜单\n\n'
        '| 条件 | 结果 |\n| --- | --- |\n| A | B |\n\n'
        '```java\nint a = 1;\n```\n\n'
        '1. 第一项\n2. 第二项\n'
    )
    blocks = parse_markdown(md)
    kinds = [b.kind for b in blocks]
    assert 'heading' in kinds and 'table' in kinds and 'code' in kinds and 'list' in kinds
    table = [b for b in blocks if b.kind == 'table'][0]
    assert table.headers == ['条件', '结果']
    assert table.rows == [['A', 'B']]


def test_formal_render_sample():
    """formal-content.md → docx：标题、章节、表格、修订记录、新增字段底色。"""
    if not HAS_DOCX:
        print('SKIP python-docx 未安装')
        return
    fixture = HERE / 'fixtures' / 'formal-content-sample.md'
    assert fixture.is_file(), fixture
    with tempfile.TemporaryDirectory() as td:
        out = Path(td) / 'out.docx'
        rc = rfd.main([
            '--content', str(fixture), '--out', str(out),
            '--req-no', 'RCP-TEST', '--req-name', '正式模板冒烟',
            '--version', 'V1.0', '--author', 'tester', '--date', '2026-11-24',
        ])
        assert rc == 0, rc
        doc = Document(str(out))
        texts = [p.text for p in doc.paragraphs]
        assert 'RCP-TEST 正式模板冒烟' in texts
        assert '系统设计说明书' in texts
        headings = [p.text for p in doc.paragraphs
                    if p.style.name.lower().startswith('heading')]
        assert '是否特需部就诊' in headings
        assert 'LCCLAIMBENEFIT（新增字段）' in headings
        assert '免赔额抵扣顺序（新增码值配置）' in headings
        # 修订记录首行
        row1 = doc.tables[0].rows[1]
        assert [c.text for c in row1.cells] == ['2026-11-24', '初版', 'tester', 'V1.0']
        # 6.1 新字段行有底色
        from docx.oxml.ns import qn
        shaded = False
        merged = False
        for table in doc.tables:
            if table.rows and table.rows[0].cells and table.rows[0].cells[0].text == 'LCCLAIMBENEFIT':
                merged = any(
                    el.get(qn('w:val')) == 'restart' or el is not None
                    for el in table._tbl.iter(qn('w:gridSpan'))
                )
                for row in table.rows:
                    if row.cells[0].text == 'ISSPECIALDEPT':
                        tcPr = row.cells[0]._tc.tcPr
                        shd = tcPr.find(qn('w:shd')) if tcPr is not None else None
                        shaded = shd is not None and shd.get(qn('w:fill')) == 'FFF2CC'
        assert merged, '6.1 表头未合并'
        assert shaded, '6.1 新增字段行未加底色'


def test_formal_render_bad_61_header():
    """6.1 列顺序不对：渲染失败，不产出坏文档。"""
    if not HAS_DOCX:
        print('SKIP python-docx 未安装')
        return
    md = (
        '# 3 功能的设计说明\n\n## 功能一\n\n**功能简述**：x\n\n'
        '# 6 数据库设计\n\n## 6.1 表结构变更\n\n### T（新增字段）\n\n'
        '| 字段 | 类型 | 非空 | 注释 | 备注 |\n| --- | --- | --- | --- | --- |\n'
        '| A | VARCHAR2 | 是 | 说明 |  |\n\n## 6.2 码值变更\n\n无。\n'
    )
    with tempfile.TemporaryDirectory() as td:
        content = Path(td) / 'bad.md'
        content.write_text(md, encoding='utf-8')
        out = Path(td) / 'bad.docx'
        rc = rfd.main(['--content', str(content), '--out', str(out)])
        assert rc == 3, rc


def test_ddl_parser():
    """DDL → 表结构字典：主键、非空、注释、类型长度。"""
    ddl = (
        'CREATE TABLE T_DEMO (\n'
        '  SERIALNO VARCHAR2(20) NOT NULL,\n'
        '  NAME VARCHAR2(50),\n'
        '  AMT NUMBER(10,2),\n'
        '  CONSTRAINT PK_T_DEMO PRIMARY KEY (SERIALNO)\n'
        ');\n'
        "COMMENT ON COLUMN T_DEMO.SERIALNO IS '序列号';\n"
        "COMMENT ON COLUMN T_DEMO.NAME IS '名称';\n"
    )
    tables = btd.parse_ddl(ddl)
    assert len(tables) == 1
    t = tables[0]
    assert t['table'] == 'T_DEMO'
    fields = {f['name']: f for f in t['fields']}
    assert fields['SERIALNO']['pk'] is True
    assert fields['SERIALNO']['nullable'] == '否'
    assert fields['SERIALNO']['comment'] == '序列号'
    assert fields['NAME']['nullable'] == '是'
    assert fields['AMT']['raw_type'] == 'NUMBER(10,2)'


def test_parse_services():
    """服务/分支参数解析：简写、默认分支、重复报错。"""
    items = parse_services('repo1:feature/a,repo2:feature/b', None, None)
    assert items == [
        {'name': 'repo1', 'branch': 'feature/a'},
        {'name': 'repo2', 'branch': 'feature/b'},
    ]
    items = parse_services('repo1,repo2', None, 'feature/x')
    assert all(i['branch'] == 'feature/x' for i in items)
    try:
        parse_services('repo1:a,repo1:b', None, None)
        assert False, '重复服务应报错'
    except ValueError:
        pass


def test_strip_code_line_numbers():
    """代码块去掉行号，代码块外的数字不动。"""
    md = (
        '说明 123\n\n'
        '```java\n'
        '2510\t\tcaseinfo += "&x=" + x;\n'
        '2511\t\t// 注释\n'
        '```\n\n'
        '结尾 456\n'
    )
    out = strip_line_numbers(md)
    assert '2510\t' not in out
    assert 'caseinfo += "&x=" + x;' in out
    assert '// 注释' in out
    assert '说明 123' in out
    assert '结尾 456' in out


def main() -> int:
    tests = [v for k, v in sorted(globals().items()) if k.startswith('test_')]
    failed = 0
    for t in tests:
        try:
            t()
            print(f'PASS {t.__name__}')
        except Exception as e:  # noqa: BLE001
            failed += 1
            print(f'FAIL {t.__name__}: {e}')
    print(f'\n{len(tests) - failed}/{len(tests)} passed')
    return 0 if failed == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
