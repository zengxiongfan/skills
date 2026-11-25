#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""正式设计文档的 python-docx 基础操作。"""

from __future__ import annotations

import re
from copy import deepcopy

from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from docx.table import Table

INLINE_RE = re.compile(r'(\*\*.+?\*\*|`[^`]+`)')


def get_style(doc, names):
    for name in names:
        try:
            return doc.styles[name]
        except KeyError:
            pass
    wanted = {n.lower() for n in names}
    for style in doc.styles:
        if (style.name or '').lower() in wanted:
            return style
    return None


def heading_level(para) -> int:
    name = (para.style.name or '').strip().lower()
    m = re.match(r'heading\s+(\d+)', name)
    if m:
        return int(m.group(1))
    m = re.match(r'标题\s*(\d+)', name)
    if m:
        return int(m.group(1))
    return 0


def find_heading(doc, level: int, contains: str):
    for p in doc.paragraphs:
        if heading_level(p) == level and contains in p.text:
            return p
    raise LookupError(f'模板中找不到 heading {level} 且包含“{contains}”的标题')


def remove_between(doc, start_para, end_para) -> int:
    body = doc.element.body
    el = start_para._p.getnext()
    removed = 0
    while el is not None and el is not end_para._p:
        nxt = el.getnext()
        body.remove(el)
        removed += 1
        el = nxt
    return removed


def clear_runs(para) -> None:
    for child in list(para._p):
        if child.tag == qn('w:r') or child.tag == qn('w:hyperlink'):
            para._p.remove(child)


def add_inline(para, text: str) -> None:
    text = (text or '').replace('<br>', ' ').replace('<br/>', ' ')
    for token in INLINE_RE.split(text):
        if not token:
            continue
        if token.startswith('**') and token.endswith('**') and len(token) > 4:
            run = para.add_run(token[2:-2])
            run.bold = True
        elif token.startswith('`') and token.endswith('`') and len(token) > 2:
            run = para.add_run(token[1:-1])
            run.font.name = 'Consolas'
            run.font.size = Pt(10.5)
        else:
            para.add_run(token)


def replace_paragraph_text(para, text: str) -> None:
    """替换段落文字，保留原首个带格式 run 的 rPr（封面标题字号/字体不丢）。"""
    rpr = None
    for run in para.runs:
        if run._element.rPr is not None:
            rpr = deepcopy(run._element.rPr)
            break
    clear_runs(para)
    run = para.add_run(text)
    if rpr is not None:
        run._element.insert(0, rpr)


def text_units(text: str) -> int:
    """按显示宽度估算：中文 2 个单位，其它 1 个单位。"""
    return sum(2 if ord(ch) > 127 else 1 for ch in (text or ''))


def table_column_widths(headers: list[str], rows: list[list[str]], total_cm: float) -> list[float]:
    """按各列最长内容估算列宽，避免长配置键/URL 被挤在半页宽里。"""
    n = len(headers)
    weights = []
    for j in range(n):
        lens = [text_units(headers[j])]
        for row in rows:
            if j < len(row):
                lens.append(text_units(row[j]))
        weights.append(max(4, min(60, max(lens) if lens else 1)))
    total = sum(weights) or 1
    widths = [total_cm * w / total for w in weights]
    min_w = 1.2
    for _ in range(4):
        deficit = sum(min_w - w for w in widths if w < min_w)
        if deficit <= 0:
            break
        fixed = [i for i, w in enumerate(widths) if w < min_w]
        free = [i for i, w in enumerate(widths) if w >= min_w]
        if not free:
            break
        free_total = sum(widths[i] for i in free) or 1
        for i in fixed:
            widths[i] = min_w
        for i in free:
            widths[i] -= deficit * widths[i] / free_total
    return widths


def tighten_cell(cell) -> None:
    for p in cell.paragraphs:
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0


def shade_cell(cell, fill: str) -> None:
    tcPr = cell._tc.get_or_add_tcPr()
    shd = tcPr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        tcPr.append(shd)
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill)


def shade_paragraph(para, fill: str) -> None:
    pPr = para._p.get_or_add_pPr()
    shd = pPr.find(qn('w:shd'))
    if shd is None:
        shd = OxmlElement('w:shd')
        pPr.append(shd)
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill)


def copy_table_props(table, ref_table) -> None:
    if ref_table is None:
        return
    new_pr = deepcopy(ref_table._tbl.tblPr)
    table._tbl.replace(table._tbl.tblPr, new_pr)


def mark_header_row(row) -> None:
    """跨页时重复表头。"""
    trPr = row._tr.get_or_add_trPr()
    if trPr.find(qn('w:tblHeader')) is None:
        trPr.append(OxmlElement('w:tblHeader'))


class Writer:
    """在 anchor 标题之前顺序插入段落/表格。"""

    def __init__(self, doc, anchor):
        self.doc = doc
        self.anchor = anchor
        self.ref_table = doc.tables[0] if doc.tables else None
        self.code_style = get_style(doc, ['HTML Preformatted', 'HTML Code', 'Code'])
        if self.code_style is None:
            self.code_style = doc.styles.add_style('FormalCode', WD_STYLE_TYPE.PARAGRAPH)
            self.code_style.font.name = 'Consolas'
            self.code_style.font.size = Pt(9)
        self.stats = {'headings': 0, 'tables': 0, 'code_blocks': 0, 'new_fields': 0, 'config_tables': 0}

    def _insert(self, element) -> None:
        self.anchor._p.addprevious(element)

    def _usable_width_cm(self) -> float:
        sec = self.doc.sections[0]
        return sec.page_width.cm - sec.left_margin.cm - sec.right_margin.cm

    def heading(self, text: str, level: int) -> None:
        style = get_style(self.doc, [f'heading {level}', f'标题 {level}'])
        if style is None:
            raise LookupError(f'模板缺少 heading {level} 样式')
        p = self.doc.add_paragraph(style=style)
        p.add_run(text)
        self._insert(p._p)
        self.stats['headings'] += 1

    def paragraph(self, text: str, bold: bool = False) -> None:
        p = self.doc.add_paragraph()
        add_inline(p, text)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.5
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        if bold:
            for r in p.runs:
                r.bold = True
        self._insert(p._p)

    def code(self, lines: list[str], lang: str = '') -> None:
        for line in lines:
            p = self.doc.add_paragraph(style=self.code_style)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            shade_paragraph(p, 'F2F2F2')
            text = (line or ' ').replace('\t', '    ')
            run = p.add_run(text)
            run.font.name = 'Consolas'
            run.font.size = Pt(9)
            rPr = run._element.get_or_add_rPr()
            rFonts = rPr.find(qn('w:rFonts'))
            if rFonts is None:
                rFonts = OxmlElement('w:rFonts')
                rPr.insert(0, rFonts)
            rFonts.set(qn('w:eastAsia'), 'Consolas')
            for t in run._element.findall(qn('w:t')):
                t.set(qn('xml:space'), 'preserve')
            self._insert(p._p)
        self.stats['code_blocks'] += 1

    def list_items(self, items: list[tuple[int, str, str]], ordered: bool) -> None:
        style = get_style(self.doc, ['List Paragraph', 'Normal'])
        for idx, (indent, marker, text) in enumerate(items, 1):
            p = self.doc.add_paragraph(style=style)
            level = max(0, indent // 2)
            p.paragraph_format.left_indent = Cm(0.74 * (level + 1))
            p.paragraph_format.first_line_indent = Cm(-0.37)
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.5
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            if ordered:
                num = marker[:-1] if marker[0].isdigit() else str(idx)
                prefix = f'{num}. '
            else:
                prefix = '• '
            add_inline(p, prefix + text)
            self._insert(p._p)

    def table(self, headers: list[str], rows: list[list[str]], header_bold: bool = True) -> None:
        if not headers:
            return
        table = self.doc.add_table(rows=1 + len(rows), cols=len(headers))
        copy_table_props(table, self.ref_table)
        mark_header_row(table.rows[0])
        for j, head in enumerate(headers):
            cell = table.cell(0, j)
            cell.text = ''
            add_inline(cell.paragraphs[0], head)
            if header_bold:
                for r in cell.paragraphs[0].runs:
                    r.bold = True
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
        for i, row in enumerate(rows, 1):
            for j in range(len(headers)):
                cell = table.cell(i, j)
                cell.text = ''
                add_inline(cell.paragraphs[0], row[j] if j < len(row) else '')
        for row in table.rows:
            for cell in row.cells:
                tighten_cell(cell)
        widths = table_column_widths(headers, rows, self._usable_width_cm())
        table.autofit = False
        for j, w in enumerate(widths):
            table.columns[j].width = Cm(w)
        for row in table.rows:
            for j, w in enumerate(widths):
                if j < len(row.cells):
                    row.cells[j].width = Cm(w)
        self._insert(table._tbl)
        self.stats['tables'] += 1

    def field_table(self, table_name: str, headers: list[str], rows: list[list[str]],
                    mark_new: bool) -> None:
        """6.1 表结构表：首行表名跨列 + 表头 + 数据。"""
        table = self.doc.add_table(rows=2 + len(rows), cols=len(headers))
        copy_table_props(table, self.ref_table)

        merged = table.cell(0, 0).merge(table.cell(0, len(headers) - 1))
        merged.text = ''
        mp = merged.paragraphs[0]
        run = mp.add_run(table_name)
        run.bold = True
        mp.alignment = WD_ALIGN_PARAGRAPH.CENTER

        mark_header_row(table.rows[1])
        for j, head in enumerate(headers):
            cell = table.cell(1, j)
            cell.text = ''
            add_inline(cell.paragraphs[0], head)
            for r in cell.paragraphs[0].runs:
                r.bold = True
            cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER

        for i, row in enumerate(rows, 2):
            is_new = mark_new and len(row) > 4 and '本次新增' in row[4]
            for j in range(len(headers)):
                cell = table.cell(i, j)
                cell.text = ''
                add_inline(cell.paragraphs[0], row[j] if j < len(row) else '')
                if is_new:
                    shade_cell(cell, 'FFF2CC')
                    if j == 0:
                        for r in cell.paragraphs[0].runs:
                            r.bold = True
            if is_new:
                self.stats['new_fields'] += 1
        for row in table.rows:
            for cell in row.cells:
                tighten_cell(cell)
        widths = table_column_widths(headers, rows, self._usable_width_cm())
        table.autofit = False
        for j, w in enumerate(widths):
            table.columns[j].width = Cm(w)
        for row in table.rows:
            for j, w in enumerate(widths):
                if j < len(row.cells):
                    row.cells[j].width = Cm(w)
        self._insert(table._tbl)
        self.stats['tables'] += 1

    def config_table(self, headers: list[str], rows: list[list[str]]) -> None:
        self.table(headers, rows, header_bold=True)
        self.stats['config_tables'] += 1


def fill_cover(doc, title: str, subtitle: str) -> None:
    title_p = None
    for p in doc.paragraphs[:40]:
        if '系统设计文档' in p.text:
            title_p = p
            break
    if title_p is not None:
        replace_paragraph_text(title_p, title)
        pPr = title_p._p.pPr
        if pPr is not None:
            numPr = pPr.find(qn('w:numPr'))
            if numPr is not None:
                pPr.remove(numPr)
    sub_p = None
    for p in doc.paragraphs[:60]:
        if '用例概要设计说明书' in p.text or '系统设计说明书' in p.text:
            sub_p = p
            break
    if sub_p is not None:
        replace_paragraph_text(sub_p, subtitle)


def fill_revisions(doc, rows: list[list[str]]) -> bool:
    """按顺序填“修订记录”表的空行；空行不够则追加。"""
    body = doc.element.body
    prev_text = ''
    for child in body.iterchildren():
        if child.tag == qn('w:p'):
            prev_text = ''.join(t.text or '' for t in child.iter(qn('w:t')))
        elif child.tag == qn('w:tbl') and '修订记录' in prev_text:
            table = Table(child, doc)
            empty_rows = [r for r in table.rows
                          if all(not c.text.strip() for c in r.cells)]
            for i, values in enumerate(rows):
                target = empty_rows[i] if i < len(empty_rows) else table.add_row()
                for cell, value in zip(target.cells, values):
                    cell.text = ''
                    cell.paragraphs[0].add_run(value)
            return True
    return False


def fill_revision(doc, date: str, note: str, author: str, version: str) -> bool:
    return fill_revisions(doc, [[date, note, author, version]])


def set_update_fields(doc) -> None:
    settings = doc.settings.element
    update = settings.find(qn('w:updateFields'))
    if update is None:
        update = OxmlElement('w:updateFields')
        settings.append(update)
    update.set(qn('w:val'), 'true')
