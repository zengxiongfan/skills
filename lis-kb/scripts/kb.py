#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
LIS 知识库 CLI（lis-kb）— 固化配置数据(SQLite) + 业务文档(MD) 的查询与维护工具

知识库根目录 = 本脚本所在 scripts/ 的上一级：
  knowledge.db   SQLite：配置数据表 + 元数据登记（kb_table_registry / kb_column_doc / kb_doc_registry）
  业务知识/      MD 业务文档（带 YAML frontmatter）

【常用查询】
  python scripts/kb.py info                        # 知识库概览
  python scripts/kb.py tables [域]                 # 配置表清单
  python scripts/kb.py schema LDMENU               # 表结构 + 字段中文说明（已导入的配置数据表）
  python scripts/kb.py struct LCCont               # 关键表卡片：关键字段+双向关联+关联文档（表结构/ 图谱）
  python scripts/kb.py field ContNo                # 字段反查：出现在哪些表、含义（图谱+配置表）
  python scripts/kb.py rel LCCont --depth 2        # 表关联邻域（顺着外键跳 N 跳）
  python scripts/kb.py sql "SELECT ..."             # 任意只读查询（仅 SELECT/WITH）
  python scripts/kb.py menu 关键字                  # 查菜单（编号/名称/JSP路径）
  python scripts/kb.py menu-tree [编号] [--module POS]  # 菜单树
  python scripts/kb.py task 关键字                  # 查批处理作业（跨 LDTASK/LDEDORTASK）
  python scripts/kb.py iface 关键字                  # 查接口路由（跨两张 ServiceInfo）
  python scripts/kb.py edor 关键字                   # 查保全项编码（BQoption 码表）
  python scripts/kb.py code BQoption 关键字          # 通用码表查询
  python scripts/kb.py docs [域] [类型] [关键字]      # 查业务文档索引
  python scripts/kb.py find 关键字                   # 全库检索（配置表 + 图谱 + 文档；不含项目/）
  python scripts/kb.py projects                     # 项目清单（项目/ 目录，互相独立）
  python scripts/kb.py project 示例项目             # 项目索引（概览+资料地图+MD 文件树）
  python scripts/kb.py project 示例项目 find 关键字  # 项目内全文检索（只搜该项目）
  python scripts/kb.py log [N]                      # 查询日志（最近 N 条 + 零命中统计）

【维护（知识补充引导）】
  python scripts/kb.py add config --file 数据.xlsx --domain 保全 [--table LDMENU]
  python scripts/kb.py add doc 业务知识/保全/xxx.md
  python scripts/kb.py add domain 理赔
  python scripts/kb.py add project 示例项目 --alias 示例项目,直赔二期
  python scripts/kb.py coldoc LDMENU [列 --set 说明]   # 维护字段中文说明
  python scripts/kb.py reindex                      # 重建文档索引
  python scripts/kb.py sync-refs                    # 同步技能文档中的自动区块
  python scripts/kb.py doctor                       # 知识库健康检查
"""
import sys
import os
import re
import json
import csv
import io
import shutil
import sqlite3
import argparse
import datetime
from pathlib import Path

KB_ROOT = Path(__file__).resolve().parent.parent
DB_PATH = KB_ROOT / "knowledge.db"
DOCS_DIR = KB_ROOT / "业务知识"
GRAPH_DIR = KB_ROOT / "表结构"
PROJECTS_DIR = KB_ROOT / "项目"
LOG_DB = Path.home() / ".lis-ui" / "logs" / "query-log.db"
SKILL_KB_SRC = KB_ROOT

BASE_DOMAINS = ["通用", "出单", "保全", "理赔"]

META_SQL = """
CREATE TABLE IF NOT EXISTS kb_table_registry (
    table_name   TEXT PRIMARY KEY,
    source_table TEXT,
    domain       TEXT NOT NULL,
    title        TEXT,
    description  TEXT,
    key_columns  TEXT,
    table_kind   TEXT,
    source_file  TEXT,
    row_count    INTEGER,
    imported_at  TEXT
);
CREATE TABLE IF NOT EXISTS kb_column_doc (
    table_name  TEXT NOT NULL,
    column_name TEXT NOT NULL,
    meaning     TEXT,
    PRIMARY KEY (table_name, column_name)
);
CREATE TABLE IF NOT EXISTS kb_doc_registry (
    doc_id         TEXT PRIMARY KEY,
    title          TEXT,
    domain         TEXT,
    doc_type       TEXT,
    path           TEXT,
    tags           TEXT,
    related_codes  TEXT,
    related_tables TEXT,
    summary        TEXT,
    updated        TEXT
);
"""

# 关键表图谱：表结构/ 下每表一篇 MD 卡片，reindex 全量重建这三张表（纯派生索引）
# 边类型 edge_type：fk=表间外键（写在子表卡片「表关联」区块）
#                  coderef=字段→码表（写在字段行「码表」列，必须带「证据」）
#                  docref=表↔业务文档（卡片 frontmatter related_docs 与文档 frontmatter related_tables 双向汇聚）
GRAPH_SQL = """
CREATE TABLE IF NOT EXISTS kb_graph_table (
    table_name   TEXT PRIMARY KEY,
    cn_name      TEXT,
    schema_owner TEXT,
    domains      TEXT,
    pk           TEXT,
    summary      TEXT,
    doc_path     TEXT,
    updated      TEXT
);
CREATE TABLE IF NOT EXISTS kb_graph_field (
    table_name  TEXT NOT NULL,
    column_name TEXT NOT NULL,
    meaning     TEXT,
    codetype    TEXT,
    evidence    TEXT,
    note        TEXT,
    PRIMARY KEY (table_name, column_name)
);
CREATE TABLE IF NOT EXISTS kb_graph_edge (
    edge_type   TEXT NOT NULL,
    src_table   TEXT NOT NULL,
    src_col     TEXT DEFAULT '',
    dst_table   TEXT NOT NULL,
    dst_col     TEXT DEFAULT '',
    cardinality TEXT,
    note        TEXT,
    source_file TEXT,
    PRIMARY KEY (edge_type, src_table, src_col, dst_table, dst_col)
);
"""


def ensure_graph_tables(conn):
    """确保图谱三张表存在（老库升级 / reindex 前调用）"""
    conn.executescript(GRAPH_SQL)
    conn.commit()

# 已知 LIS 配置表的字段中文说明（导入时自动补入 kb_column_doc，可后续用 coldoc 命令增改）
COLUMN_DOC_SEED = {
    "LDMENU": {
        "NODECODE": "菜单编号（主键）",
        "PARENTNODECODE": "父菜单编号，构成菜单树",
        "NODENAME": "菜单名称",
        "RUNSCRIPT": "菜单打开的 JSP 页面相对路径：../<目录>/x.jsp → 对应系统源码 ui/<目录>/x.jsp（系统源码根见技能速查表）",
        "MENUSTATE": "菜单状态：Y/空=启用，N=下线",
        "NODEORDER": "同级排序号",
        "SOURCEMODULE": "菜单归属模块（定位菜单属于哪个系统的关键列）：NBS=出单，POS=保全，NCM=理赔，NBSREPORT=出单报表，CBS=统一登录，空=公共",
    },
    "LDCODE1": {
        "CODETYPE": "码值类型（码值表按此列分组，查询必带；当前导出为 BQoption=保全项，线上同性质的通用码表为 ICIS_PRD.LDCODE）",
        "CODE": "显示序号",
        "CODE1": "编码（保全项两位编码，如 BM/AE/PC）",
        "CODENAME": "编码中文名",
        "CODEALIAS": "别名",
        "COMCODE": "通用标记",
        "OTHERSIGN": "业务分类标记（TF/BD/QT/KH/JH/TZ）",
    },
    "LDEDORTASK": {
        "TASKCODE": "批处理作业编号（6位）",
        "TASKDESCRIBE": "作业中文名",
        "TASKCLASS": "批处理总入口 Java 类（调度时反射加载，分析批处理业务逻辑从该类入手）",
        "OPERATOR": "创建人",
        "MAKEDATE": "创建日期",
        "MAKETIME": "创建时间",
        "MODIFYDATE": "修改日期",
        "MODIFYTIME": "修改时间",
    },
    "LDTASK": {
        "TASKCODE": "批处理任务编号（6位）",
        "TASKDESCRIBE": "任务中文名",
        "TASKCLASS": "批处理总入口 Java 类（调度时反射加载，分析批处理业务逻辑从该类入手）",
        "OPERATOR": "创建人",
        "MAKEDATE": "创建日期",
        "MAKETIME": "创建时间",
        "MODIFYDATE": "修改日期",
        "MODIFYTIME": "修改时间",
    },
    "LPSERVICEINFO": {
        "TRADECODE": "交易码（入站接口编号）",
        "TRADENAME": "接口中文名",
        "DEALTYPE": "处理类型，C=走 Java 类",
        "CLASSNAME": "处理类全限定名（为空表示接口已注册但未配置实现）",
    },
    "LDSERVICEINFO": {
        "TRADETYPE": "交易类型分组（01契约交易 / 02保全交易 / 03理赔交易 / 04查询交易）",
        "TRADECODE": "交易码（入站接口编号）",
        "TRADENAME": "接口中文名",
        "DEALTYPE": "处理类型，C=走 Java 类",
        "CLASSNAME": "处理类全限定名",
        "CONFIGFILE": "配置文件（基本为空）",
        "REMARK": "备注",
        "SERVICESTATE": "接口状态，Y/空=启用",
        "OPERATOR": "操作人",
    },
    "LDCLMTASK": {
        "TASKCODE": "理赔批处理任务编号",
        "TASKDESCRIBE": "任务中文名",
        "TASKCLASS": "批处理总入口 Java 类（调度时反射加载，分析批处理业务逻辑从该类入手）",
    },
    "LDCLMSERVICEINFO": {
        "TRADETYPE": "交易类型（01契约交易 02保全交易 03理赔交易 04查询交易）",
        "TRADECODE": "交易码（理赔入站接口编号）",
        "TRADENAME": "接口中文名",
        "DEALTYPE": "处理类型，C=走 Java 类",
        "CLASSNAME": "处理类全限定名",
    },
    "LDCLMCLIENTINFO": {
        "TRADETYPE": "接口类型（codetype 为 clientsource，客户端/渠道来源）",
        "TRADECODE": "交易代码",
        "TRADENAME": "接口中文名",
        "DEALTYPE": "处理方式：S=SQL 处理，C=程序处理",
        "CLASSNAME": "处理类",
        "SERVERURL": "目标服务 URL",
        "SERVERFUNCTION": "目标服务方法",
    },
}

# 已知 LIS 配置表的关键列说明（登记簿展示用）
KEY_COLUMNS_SEED = {
    "LDMENU": "NODECODE(菜单编号), PARENTNODECODE(父菜单), NODENAME(菜单名), RUNSCRIPT(JSP页面路径), MENUSTATE(状态Y/空=启用), NODEORDER(排序), SOURCEMODULE(模块NBS出单/POS保全/NCM理赔)",
    "LDCODE1": "CODETYPE(码型,查询必带), CODE1(编码), CODENAME(中文名), CODE(序号), OTHERSIGN(业务分类)",
    "LDEDORTASK": "TASKCODE(作业编号), TASKDESCRIBE(作业名), TASKCLASS(Java实现类)",
    "LDTASK": "TASKCODE(任务编号), TASKDESCRIBE(任务名), TASKCLASS(Java实现类)",
    "LPSERVICEINFO": "TRADECODE(交易码), TRADENAME(接口名), CLASSNAME(处理类)",
    "LDSERVICEINFO": "TRADETYPE(交易类型), TRADECODE(交易码), TRADENAME(接口名), CLASSNAME(处理类)",
    "LDCLMTASK": "TASKCODE(任务编号), TASKDESCRIBE(任务名), TASKCLASS(Java实现类)",
    "LDCLMSERVICEINFO": "TRADETYPE(交易类型), TRADECODE(交易码), TRADENAME(接口名), CLASSNAME(处理类)",
    "LDCLMCLIENTINFO": "TRADETYPE(接口类型), TRADECODE(交易代码), TRADENAME(接口名), DEALTYPE(处理方式S/C), CLASSNAME(处理类), SERVERURL(目标服务URL), SERVERFUNCTION(目标服务方法)",
}

# 系统 → 源码路径：唯一配置在 config/sources.json（Web 配置页可改，保存即同步技能文档）；
# 此处仅作该文件缺失/损坏时的兜底缺省值。「核心系统」即出单系统
DOMAIN_SOURCE_FALLBACK = dict.fromkeys(("出单", "保全", "理赔"), "未配置源码路径")


def domain_sources():
    """读取 config/sources.json 的源码路径配置；异常时退回内置缺省值"""
    try:
        data = json.loads((KB_ROOT / "config" / "sources.json").read_text(encoding="utf-8"))
        merged = dict(DOMAIN_SOURCE_FALLBACK)
        for name, v in (data.get("systems") or {}).items():
            path = str(v.get("source_path", "")).strip() if isinstance(v, dict) else ""
            if path:
                merged[name] = path
        return merged
    except Exception:
        return dict(DOMAIN_SOURCE_FALLBACK)


def menu_module_hint():
    """菜单归属定位提示：引导 SOURCEMODULE→系统→源码 的定位链路（路径取自 sources.json）"""
    s = domain_sources()
    return (
        "\n💡 菜单归属看 SOURCEMODULE 列 → 系统源码：NBS=出单 " + s.get("出单", "?")
        + "｜POS=保全 " + s.get("保全", "?") + "｜NCM=理赔 " + s.get("理赔", "?")
        + "\n💡 RUNSCRIPT 为 JSP 相对路径：../<目录>/x.jsp → <系统源码>\\ui\\<目录>\\x.jsp（理赔为 <源码>\\NCM\\ui\\...；找文件认 ui/ 源码目录，out/target 是构建产物）"
    )


def source_note(conn, tables):
    """把命中表映射到所属域的源码路径，用于命令输出尾部提示"""
    parts = []
    src = domain_sources()
    for t in tables:
        r = conn.execute("SELECT domain FROM kb_table_registry WHERE table_name=?", (t,)).fetchone()
        dom = r["domain"] if r else "?"
        parts.append(f"{t}({dom})→{src.get(dom, '未知，用 kb.py tables 查所属域')}")
    return "｜".join(parts)


def now_str():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


def die(msg, code=1):
    print(f"❌ {msg}")
    sys.exit(code)


def out(*args):
    print(*args)


def read_text_sniff(path):
    """按 utf-8-sig / utf-8 / gbk 顺序探测编码并读取文本"""
    raw = path.read_bytes()
    for enc in ("utf-8-sig", "utf-8", "gbk"):
        try:
            return raw.decode(enc), enc
        except (UnicodeDecodeError, ValueError):
            continue
    return raw.decode("utf-8", errors="replace"), "utf-8(replace)"


def connect_db(must_exist=True):
    if must_exist and not DB_PATH.exists():
        die(f"未找到 {DB_PATH}\n请先初始化: python scripts/kb.py init")
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA encoding='UTF-8'")
    return conn


def known_domains(conn=None):
    domains = list(BASE_DOMAINS)
    if DOCS_DIR.exists():
        for p in DOCS_DIR.iterdir():
            if p.is_dir() and p.name not in domains:
                domains.append(p.name)
    if conn is not None:
        try:
            for r in conn.execute("SELECT DISTINCT domain FROM kb_table_registry"):
                if r["domain"] and r["domain"] not in domains:
                    domains.append(r["domain"])
        except sqlite3.OperationalError:
            pass
    return domains


# ---------------------------------------------------------------- 输出格式化

def fmt_cell(v, max_width=48):
    if v is None:
        return ""
    s = str(v).replace("\r", " ").replace("\n", " ").replace("\t", " ")
    if len(s) > max_width:
        s = s[:max_width] + "…"
    return s


def print_rows(rows, cols=None, max_width=48, max_rows=300):
    if not rows:
        out("(无结果)")
        return
    if cols is None:
        cols = list(rows[0].keys())
    widths = {}
    for c in cols:
        w = len(str(c))
        for r in rows[:60]:
            w = max(w, len(fmt_cell(r[c], max_width)))
        widths[c] = min(w, max_width)
    header = " | ".join(str(c).ljust(widths[c]) for c in cols)
    out(header)
    out("-" * min(len(header), 200))
    for r in rows[:max_rows]:
        out(" | ".join(fmt_cell(r[c], max_width).ljust(widths[c]) for c in cols))
    if len(rows) > max_rows:
        out(f"… 共 {len(rows)} 行，仅显示前 {max_rows} 行（可用 sql 命令加条件收窄）")


def print_registry_rows(rows):
    print_rows(rows, cols=["domain", "table_name", "table_kind", "title", "row_count", "key_columns"], max_width=60)


# ---------------------------------------------------------------- 只读保护

def guard_select(sql):
    s = sql.strip()
    while s.endswith(";"):
        s = s[:-1].strip()
    if not s:
        die("空 SQL")
    if ";" in s:
        die("拒绝执行：不允许一次执行多条语句（检测到分号）")
    first = s.split(None, 1)[0].upper()
    if first not in ("SELECT", "WITH"):
        die(f"拒绝执行：仅允许 SELECT / WITH 只读查询（检测到 {first}）")
    if re.search(r"\bFOR\s+UPDATE\b", s, re.IGNORECASE):
        die("拒绝执行：不允许 FOR UPDATE")
    return s


# ---------------------------------------------------------------- 数据读取

def read_delimited(path):
    text, enc = read_text_sniff(path)
    suffix = path.suffix.lower()
    delim = "\t" if suffix in (".txt", ".tsv") else ","
    rows = list(csv.reader(io.StringIO(text), delimiter=delim))
    while rows and not any((c or "").strip() for c in rows[-1]):
        rows.pop()
    return rows, [enc], None


def read_xlsx(path, sheet=0):
    try:
        import openpyxl
    except ImportError:
        die("读取 xlsx 需要 openpyxl，请先安装：python -m pip install openpyxl")
    wb = openpyxl.load_workbook(path, read_only=True, data_only=True)
    names = wb.sheetnames
    if isinstance(sheet, int):
        idx = sheet if sheet < len(names) else 0
        ws = wb.worksheets[idx]
    else:
        if sheet in names:
            ws = wb[sheet]
        else:
            die(f"工作表 {sheet} 不存在，可用: {names}")
    rows = []
    for row in ws.iter_rows(values_only=True):
        rows.append([("" if c is None else str(c)) for c in row])
    while rows and not any((c or "").strip() for c in rows[-1]):
        rows.pop()
    # 自动识别「字段说明」sheet
    doc_rows = None
    for name in names:
        if "字段说明" in name or "列说明" in name:
            ws2 = wb[name]
            doc_rows = [[("" if c is None else str(c)) for c in row] for row in ws2.iter_rows(values_only=True)]
            break
    return rows, names, doc_rows


def read_data_file(path, sheet):
    if path.suffix.lower() == ".xlsx":
        return read_xlsx(path, sheet)
    return read_delimited(path)


def guess_table_and_title(path):
    """从文件名猜表名与中文标题：ICIS_PRD.LDMENU-出单功能菜单.txt → (LDMENU, 出单功能菜单)"""
    stem = path.stem
    m = re.match(r"^(?:[A-Za-z0-9_]+?\.)?([A-Za-z][A-Za-z0-9_]*)", stem)
    table = m.group(1).upper() if m else re.sub(r"\W+", "_", stem)[:30].upper()
    title = None
    if "-" in stem:
        cand = stem.split("-", 1)[1].strip("()- ")
        if cand:
            title = cand
    return table, title


def normalize_header(raw_header):
    cols, seen = [], {}
    for i, h in enumerate(raw_header):
        name = re.sub(r"\W+", "_", (h or "").strip().upper()) or f"COL{i + 1}"
        if name in seen:
            seen[name] += 1
            name = f"{name}_{seen[name]}"
        else:
            seen[name] = 0
        cols.append(name)
    return cols


# ---------------------------------------------------------------- 导入

def do_import(conn, args, quiet=False):
    path = Path(args.file)
    if not path.is_absolute():
        path = (Path.cwd() / path).resolve()
    if not path.exists():
        die(f"文件不存在: {path}")
    rows, sheet_names, doc_rows = read_data_file(path, getattr(args, "sheet", 0) or 0)
    if not rows or len(rows) < 1:
        die("文件无内容")
    header = normalize_header(rows[0])
    data = rows[1:]

    table, title_guess = guess_table_and_title(path)
    if getattr(args, "table", None):
        table = args.table.strip().upper()
    title = getattr(args, "title", None) or title_guess or table

    cur = conn.cursor()
    exists = cur.execute(
        "SELECT name FROM sqlite_master WHERE type='table' AND upper(name)=upper(?)", (table,)
    ).fetchone()
    reg = cur.execute("SELECT * FROM kb_table_registry WHERE table_name=?", (table,)).fetchone()

    domain = getattr(args, "domain", None) or (reg["domain"] if reg else None)
    if not domain:
        die(f"新表 {table} 需要指定业务域：--domain {'/'.join(known_domains(conn))}")

    if not exists:
        cols_sql = ", ".join(f'"{c}" TEXT' for c in header)
        cur.execute(f'CREATE TABLE "{table}" ({cols_sql})')
    else:
        existing = {r[1].upper() for r in cur.execute(f'PRAGMA table_info("{table}")')}
        for c in header:
            if c not in existing:
                cur.execute(f'ALTER TABLE "{table}" ADD COLUMN "{c}" TEXT')

    # 快照替换：默认全量替换；--replace-where 按条件替换（如合并导入 LDMENU 时 SOURCEMODULE='POS'）
    if getattr(args, "replace_where", None):
        cur.execute(f'DELETE FROM "{table}" WHERE {args.replace_where}')
    else:
        cur.execute(f'DELETE FROM "{table}"')

    cols_sql = ", ".join(f'"{c}"' for c in header)
    ph = ", ".join("?" * len(header))
    n = 0
    for r in data:
        vals = [(v.strip() if isinstance(v, str) else v) or None for v in r]
        if len(vals) < len(header):
            vals += [None] * (len(header) - len(vals))
        vals = vals[: len(header)]
        if all(v is None for v in vals):
            continue
        cur.execute(f'INSERT INTO "{table}" ({cols_sql}) VALUES ({ph})', vals)
        n += 1

    key_cols = getattr(args, "key_columns", None) or KEY_COLUMNS_SEED.get(table) or header[0]
    total = cur.execute(f'SELECT COUNT(*) c FROM "{table}"').fetchone()["c"]
    # 表性质：码值表（含 CODETYPE+CODENAME 列，字典性质）vs 配置表（每行一个实体）
    kind = getattr(args, "kind", None)
    if not kind:
        kind = (reg["table_kind"] if reg and "table_kind" in reg.keys() else None)
    if not kind:
        kind = "码值表" if {"CODETYPE", "CODENAME"}.issubset(set(header)) else "配置表"
    cur.execute(
        """INSERT INTO kb_table_registry(table_name, source_table, domain, title, description,
               key_columns, table_kind, source_file, row_count, imported_at)
           VALUES(?,?,?,?,?,?,?,?,?,?)
           ON CONFLICT(table_name) DO UPDATE SET
               domain=excluded.domain, title=excluded.title, description=excluded.description,
               key_columns=excluded.key_columns, table_kind=excluded.table_kind,
               source_file=excluded.source_file, row_count=excluded.row_count,
               imported_at=excluded.imported_at""",
        (table, getattr(args, "source_table", None) or table, domain, title,
         getattr(args, "description", None) or (reg["description"] if reg and reg["description"] else ""),
         key_cols, kind, str(path), total, now_str()),
    )

    # 内置字段说明自动补入（不覆盖已有）
    seed = COLUMN_DOC_SEED.get(table, {})
    for col, meaning in seed.items():
        if col in header:
            cur.execute(
                "INSERT OR IGNORE INTO kb_column_doc(table_name, column_name, meaning) VALUES(?,?,?)",
                (table, col, meaning),
            )
    # xlsx「字段说明」sheet（覆盖内置）
    if doc_rows:
        cnt = 0
        for r in doc_rows:
            if not r or len(r) < 2 or not (r[0] or "").strip():
                continue
            col = normalize_header([r[0]])[0]
            cur.execute(
                """INSERT INTO kb_column_doc(table_name, column_name, meaning) VALUES(?,?,?)
                   ON CONFLICT(table_name, column_name) DO UPDATE SET meaning=excluded.meaning""",
                (table, col, (r[1] or "").strip()),
            )
            cnt += 1
        if not quiet:
            out(f"📝 字段说明已载入 {cnt} 条（来自「字段说明」sheet）")

    conn.commit()
    if not quiet:
        out(f"✅ 导入完成：{table} ← {path.name}（{n} 行，域={domain}）")
    return table, n


# ---------------------------------------------------------------- 查询命令

def cmd_init(args):
    if DB_PATH.exists():
        out(f"ℹ️ {DB_PATH.name} 已存在，补建缺失的元数据表")
    conn = connect_db(must_exist=False)
    conn.executescript(META_SQL)
    conn.commit()
    out(f"✅ 知识库已初始化：{DB_PATH}")
    out("下一步：")
    out("  1) 导入配置数据: python scripts/kb.py add config --file 数据.xlsx --domain 保全")
    out("  2) 添加业务文档: 把 md 放入 业务知识/<域>/ 后运行 python scripts/kb.py reindex")
    out("  3) 健康检查:     python scripts/kb.py doctor")


def cmd_info(args):
    conn = connect_db()
    out("=== LIS 知识库概览 ===")
    try:
        regs = conn.execute("SELECT * FROM kb_table_registry ORDER BY domain, table_name").fetchall()
    except sqlite3.OperationalError:
        die("元数据表缺失，请先运行: python scripts/kb.py init")
    total_rows = sum(r["row_count"] or 0 for r in regs)
    out(f"\n📦 配置数据（{len(regs)} 张表 / {total_rows} 行）")
    by_domain = {}
    for r in regs:
        by_domain.setdefault(r["domain"], []).append(r)
    for domain, items in by_domain.items():
        names = "、".join(f"{r['table_name']}({r['row_count']}行)" for r in items)
        out(f"  [{domain}] {names}")

    docs = conn.execute("SELECT * FROM kb_doc_registry ORDER BY domain, doc_type, title").fetchall()
    out(f"\n📄 业务文档（{len(docs)} 篇，位于 业务知识/）")
    by_dom = {}
    for d in docs:
        by_dom.setdefault(d["domain"], []).append(d)
    for domain, items in by_dom.items():
        out(f"  [{domain}] " + "、".join(d["title"] or d["doc_id"] for d in items))

    # 关键表图谱
    try:
        g_tables = conn.execute("SELECT * FROM kb_graph_table ORDER BY schema_owner, table_name").fetchall()
        if g_tables:
            n_fields = conn.execute("SELECT COUNT(*) c FROM kb_graph_field").fetchone()["c"]
            n_edges = conn.execute("SELECT COUNT(*) c FROM kb_graph_edge").fetchone()["c"]
            out(f"\n🧩 关键表图谱（{len(g_tables)} 张表卡片 / {n_fields} 个关键字段 / {n_edges} 条边，位于 表结构/）")
            by_schema = {}
            for g in g_tables:
                by_schema.setdefault(g["schema_owner"] or "?", []).append(g["table_name"])
            for schema, names in by_schema.items():
                out(f"  [{schema}] {'、'.join(names)}")
            out("  查询：kb.py struct <表名> / field <字段名> / rel <表名>")
    except sqlite3.OperationalError:
        pass

    # 项目资料（项目/，与主库隔离）
    projects = scan_projects()
    if projects:
        out(f"\n🗂 项目（{len(projects)} 个，位于 项目/，互相独立、与主库隔离）")
        for p in projects:
            out(f"  {p['name']}　[{p['status'] or '?'}]　MD {p['md_count']} 篇　别名: {'、'.join(p['aliases']) or '—'}")
        out("  查看：kb.py project <名称或别名>　清单：kb.py projects")

    out("\n离线快照只供定位。ZSXN 实时数据按项目 AGENTS.md 选择同环境 DBX 只读连接。")
    out("\n🛠 维护入口：python scripts/kb.py add ...（补充知识）/ doctor（健康检查）")


def cmd_tables(args):
    conn = connect_db()
    sql = "SELECT domain, table_name, table_kind, title, row_count, key_columns, imported_at FROM kb_table_registry"
    params = []
    if args.domain:
        sql += " WHERE domain=?"
        params.append(args.domain)
    sql += " ORDER BY domain, table_name"
    rows = conn.execute(sql, params).fetchall()
    if not rows:
        out("（尚未登记任何配置表）导入：python scripts/kb.py add config --file 数据.xlsx --domain 保全")
        return
    print_registry_rows(rows)


def tables_with_columns(conn, required):
    """在已登记的配置表中，找出含有指定列的表"""
    result = []
    for r in conn.execute("SELECT table_name FROM kb_table_registry"):
        t = r["table_name"]
        cols = {c[1].upper() for c in conn.execute(f'PRAGMA table_info("{t}")')}
        if required.issubset(cols):
            result.append(t)
    return result


def cmd_schema(args):
    conn = connect_db()
    table = args.table.strip().upper()
    reg = conn.execute("SELECT * FROM kb_table_registry WHERE table_name=?", (table,)).fetchone()
    if not reg:
        known = [r["table_name"] for r in conn.execute("SELECT table_name FROM kb_table_registry")]
        die(f"表 {table} 未登记。已登记：{', '.join(known) or '（无）'}")
    out(f"【{table}】{reg['title']}  （域={reg['domain']}，{reg['row_count']} 行，源表 {reg['source_table']}）")
    if reg["description"]:
        out(f"说明：{reg['description']}")
    if reg["key_columns"]:
        out(f"关键列：{reg['key_columns']}")
    rows = conn.execute(
        """SELECT c.name AS 列名, c.type AS 类型, d.meaning AS 中文说明
           FROM pragma_table_info(?) c
           LEFT JOIN kb_column_doc d ON d.table_name=? AND upper(d.column_name)=upper(c.name)
           ORDER BY c.cid""",
        (table, table),
    ).fetchall()
    out("")
    print_rows(rows, max_width=60)


def cmd_sql(args):
    conn = connect_db()
    sql = guard_select(args.sql)
    try:
        cur = conn.execute(sql)
        rows = cur.fetchmany(args.max_rows)
        rest = cur.fetchone()
    except sqlite3.Error as e:
        die(f"SQL 执行失败：{e}")
    print_rows(rows, max_rows=args.max_rows)
    if rest is not None:
        out(f"… 结果超过 {args.max_rows} 行已截断，建议加 WHERE/LIMIT 收窄")


def cmd_menu(args):
    conn = connect_db()
    tables = tables_with_columns(conn, {"NODECODE", "NODENAME"})
    if not tables:
        die("知识库中尚无菜单表（需含 NODECODE/NODENAME 列，如 LDMENU）。导入：kb.py add config --file 菜单.xlsx --domain 出单")
    kw = args.keyword
    for t in tables:
        sql = f"""SELECT NODECODE, PARENTNODECODE, NODENAME, RUNSCRIPT, MENUSTATE, SOURCEMODULE
                  FROM "{t}"
                  WHERE NODECODE=? OR NODENAME LIKE ? OR RUNSCRIPT LIKE ?
                  ORDER BY NODECODE LIMIT {args.limit}"""
        kwl = f"%{kw}%"
        rows = conn.execute(sql, (kw, kwl, kwl)).fetchall()
        if rows:
            out(f"—— {t} ——")
            print_rows(rows, max_width=60)
    out(menu_module_hint())
    out("💡 菜单树展开：kb.py menu-tree <父编号>")


def cmd_menu_tree(args):
    conn = connect_db()
    tables = tables_with_columns(conn, {"NODECODE", "PARENTNODECODE"})
    if not tables:
        die("知识库中尚无菜单表。导入：kb.py add config --file 菜单.xlsx --domain 出单")
    t = tables[0]
    module = args.module.upper() if args.module else None

    q = f"""
    WITH RECURSIVE tree(nodecode, nodename, runscript, state, module, depth, path) AS (
        SELECT NODECODE, NODENAME, RUNSCRIPT, MENUSTATE, SOURCEMODULE, 0, '|' || NODECODE
        FROM "{t}" WHERE NODECODE = ?
        UNION ALL
        SELECT m.NODECODE, m.NODENAME, m.RUNSCRIPT, m.MENUSTATE, m.SOURCEMODULE, t.depth+1, t.path || '|' || m.NODECODE
        FROM "{t}" m JOIN tree t ON m.PARENTNODECODE = t.nodecode
    )
    SELECT nodecode, nodename, runscript, state, module, depth, path FROM tree ORDER BY path
    """

    def children(code):
        sql = f'SELECT NODECODE FROM "{t}" WHERE PARENTNODECODE=?'
        par = [code]
        if module:
            sql += " AND SOURCEMODULE=?"
            par.append(module)
        return [r["NODECODE"] for r in conn.execute(sql, par)]

    if args.code:
        exists = conn.execute(f'SELECT COUNT(*) c FROM "{t}" WHERE NODECODE=?', (args.code,)).fetchone()["c"]
        if exists:
            roots = [args.code]
        else:
            roots = children(args.code)
            if not roots:
                die(f"未找到菜单编号 {args.code}" + (f"（模块 {args.module}）" if args.module else ""))
            out(f"ℹ️ {args.code} 本身不在数据中（虚拟父节点），直接展开其子菜单：")
    else:
        sql = f'''SELECT m.NODECODE FROM "{t}" m WHERE NOT EXISTS
                  (SELECT 1 FROM "{t}" p WHERE p.NODECODE = m.PARENTNODECODE)'''
        par = []
        if module:
            sql += " AND m.SOURCEMODULE=?"
            par.append(module)
        sql += " ORDER BY m.NODECODE LIMIT 30"
        roots = [r["NODECODE"] for r in conn.execute(sql, par)]
        if not roots:
            die("未找到根菜单")

    shown = 0
    for root in roots:
        rows = conn.execute(q, (root,)).fetchall()
        for r in rows:
            if shown >= args.max_rows:
                out(f"… 已显示 {args.max_rows} 行，收窄范围：menu-tree <编号>")
                out(menu_module_hint())
                return
            mark = "" if (r["state"] or "").upper() == "Y" else " [停用]"
            script = f"  → {r['runscript']}" if r["runscript"] else ""
            out(f"{'  ' * r['depth']}{r['nodecode']} {r['nodename']}{mark}{script}")
            shown += 1
    out(menu_module_hint())


def cmd_task(args):
    conn = connect_db()
    tables = tables_with_columns(conn, {"TASKCODE", "TASKDESCRIBE"})
    if not tables:
        die("知识库中尚无批处理表（需含 TASKCODE/TASKDESCRIBE 列，如 LDTASK/LDEDORTASK）")
    kwl = f"%{args.keyword}%"
    found = []
    for t in tables:
        sql = f"""SELECT TASKCODE, TASKDESCRIBE, TASKCLASS FROM "{t}"
                  WHERE TASKCODE LIKE ? OR TASKDESCRIBE LIKE ? OR TASKCLASS LIKE ?
                  ORDER BY TASKCODE LIMIT {args.limit}"""
        rows = conn.execute(sql, (kwl, kwl, kwl)).fetchall()
        if rows:
            found.append(t)
            out(f"—— {t} ——")
            print_rows(rows)
    if found:
        out("\n💡 TASKCLASS 即批处理总入口 Java 类（调度时反射加载）——分析批处理业务逻辑从该类入手")
        out("💡 类所在源码随表所属域：" + source_note(conn, found))
    else:
        out(f"（未命中批处理作业：{args.keyword}）")


def cmd_iface(args):
    conn = connect_db()
    tables = tables_with_columns(conn, {"TRADECODE", "TRADENAME"})
    if not tables:
        die("知识库中尚无接口路由表（需含 TRADECODE/TRADENAME 列，如 LDServiceInfo/LPServiceInfo）")
    kwl = f"%{args.keyword}%"
    found = []
    for t in tables:
        has_type = {c[1].upper() for c in conn.execute(f'PRAGMA table_info("{t}")')}
        type_col = ", TRADETYPE" if "TRADETYPE" in has_type else ""
        sql = f"""SELECT TRADECODE{type_col}, TRADENAME, CLASSNAME FROM "{t}"
                  WHERE TRADECODE LIKE ? OR TRADENAME LIKE ? OR CLASSNAME LIKE ?
                  ORDER BY TRADECODE LIMIT {args.limit}"""
        rows = conn.execute(sql, (kwl, kwl, kwl)).fetchall()
        if rows:
            found.append(t)
            out(f"—— {t} ——")
            print_rows(rows, max_width=60)
    if found:
        out("\n💡 CLASSNAME 为该交易码的处理类（入站接口总入口）；为空表示接口已注册但未配置实现")
        out("💡 处理类所在源码随表所属域：" + source_note(conn, found))
    else:
        out(f"（未命中接口：{args.keyword}）")


def cmd_edor(args):
    conn = connect_db()
    tables = tables_with_columns(conn, {"CODETYPE", "CODE1", "CODENAME"})
    if not tables:
        die("知识库中尚无保全项码表（需含 CODETYPE/CODE1/CODENAME 列，如 LDCODE1）")
    kw = args.keyword
    kwl = f"%{kw}%"
    found = False
    for t in tables:
        sql = f"""SELECT CODE1 AS 编码, CODENAME AS 名称, CODE AS 序号, OTHERSIGN AS 分类
                  FROM "{t}"
                  WHERE CODETYPE='BQoption' AND (CODE1=? OR CODENAME LIKE ?)
                  ORDER BY CODE LIMIT {args.limit}"""
        rows = conn.execute(sql, (kw, kwl)).fetchall()
        if rows:
            found = True
            out(f"—— {t}（BQoption 保全项）——")
            print_rows(rows)
    if found:
        out("\n💡 保全项命名约定：后端类 PEdor{编码}DetailBL / ConfirmBL / PrintBL 等；详见 业务知识/保全/业务流程/")
    else:
        out(f"（未命中保全项：{kw}）")


def cmd_code(args):
    conn = connect_db()
    tables = tables_with_columns(conn, {"CODETYPE", "CODENAME"})
    if not tables:
        die("知识库中尚无码表（需含 CODETYPE/CODENAME 列，如 LDCODE1/LDCODE）")
    for t in tables:
        # 两种码表列结构：LDCODE1(保全) CODE1=编码/CODE=序号；LDCODE(理赔) CODE=编码/CODEALIAS=别名
        cols = {r[1] for r in conn.execute(f'PRAGMA table_info("{t}")')}
        if "CODE1" in cols:
            sel = "CODE AS 序号, CODE1 AS 编码"
            search = ["CODE", "CODE1", "CODENAME"]
        else:
            sel = "CODE AS 编码" + (", CODEALIAS AS 别名" if "CODEALIAS" in cols else "")
            search = ["CODE", "CODENAME"] + (["CODEALIAS"] if "CODEALIAS" in cols else [])
        # 码型大小写不敏感（LDCODE 线上 codetype 为小写存储，LDCODE1 为 BQoption 混合大小写）
        cond = "UPPER(CODETYPE)=UPPER(?)"
        params = [args.codetype]
        if args.keyword:
            cond += " AND (" + " OR ".join(f"{c} LIKE ?" for c in search) + ")"
            kwl = f"%{args.keyword}%"
            params += [kwl] * len(search)
        sql = f"""SELECT CODETYPE AS 码型, {sel}, CODENAME AS 名称
                  FROM "{t}" WHERE {cond} ORDER BY CODE LIMIT {args.limit}"""
        rows = conn.execute(sql, params).fetchall()
        if rows:
            reg = conn.execute(
                "SELECT source_table FROM kb_table_registry WHERE upper(table_name)=upper(?)", (t,)).fetchone()
            src = f"（线上源表 {reg['source_table']}）" if reg and reg["source_table"] else ""
            out(f"—— {t} ——{src}")
            print_rows(rows)


def cmd_docs(args):
    conn = connect_db()
    sql = "SELECT title, domain, doc_type, path, summary, updated FROM kb_doc_registry WHERE 1=1"
    params = []
    if args.domain:
        sql += " AND domain=?"
        params.append(args.domain)
    if args.type:
        sql += " AND doc_type=?"
        params.append(args.type)
    if args.keyword:
        sql += " AND (title LIKE ? OR summary LIKE ? OR tags LIKE ? OR related_codes LIKE ? OR related_tables LIKE ?)"
        kwl = f"%{args.keyword}%"
        params += [kwl, kwl, kwl, kwl, kwl]
    sql += " ORDER BY domain, doc_type, title"
    rows = conn.execute(sql, params).fetchall()
    if not rows:
        out("（未命中文档。全部清单：kb.py docs；或先 reindex 重建索引）")
        return
    for r in rows:
        out(f"[{r['domain']}/{r['doc_type']}] {r['title']}")
        out(f"  路径: {KB_ROOT / r['path']}")
        if r["summary"]:
            out(f"  摘要: {r['summary']}")
        out("")


def cmd_find(args):
    kw = args.keyword
    kwl = f"%{kw}%"
    conn = connect_db()
    hits = 0
    # 1) 配置数据表
    for r in conn.execute("SELECT table_name, domain, source_table FROM kb_table_registry"):
        t = r["table_name"]
        cols = [c[1] for c in conn.execute(f'PRAGMA table_info("{t}")')]
        if not cols:
            continue
        where = " OR ".join(f'"{c}" LIKE ?' for c in cols)
        sql = f'SELECT * FROM "{t}" WHERE {where} LIMIT 3'
        rows = conn.execute(sql, [kwl] * len(cols)).fetchall()
        if rows:
            hits += 1
            src = f"｜线上 {r['source_table']}" if r["source_table"] else ""
            out(f"📦 配置表 {t} [{r['domain']}]{src}（前3条）:")
            print_rows(rows, max_width=40, max_rows=3)
            out("")
    # 2) 文档登记（标题/摘要/标签）
    drows = conn.execute(
        """SELECT title, domain, doc_type, path FROM kb_doc_registry
           WHERE title LIKE ? OR summary LIKE ? OR tags LIKE ?""",
        (kwl, kwl, kwl),
    ).fetchall()
    if drows:
        hits += 1
        out("📄 文档索引命中:")
        for d in drows:
            out(f"  [{d['domain']}/{d['doc_type']}] {d['title']} → {d['path']}")
        out("")
    # 2.5) 关键表图谱（表名/中文名/摘要/字段含义/备注）
    try:
        g_tables = conn.execute(
            """SELECT table_name, cn_name, schema_owner, summary FROM kb_graph_table
               WHERE table_name LIKE ? OR cn_name LIKE ? OR summary LIKE ?""", (kwl, kwl, kwl)).fetchall()
        g_fields = conn.execute(
            """SELECT table_name, column_name, meaning, note FROM kb_graph_field
               WHERE column_name LIKE ? OR meaning LIKE ? OR note LIKE ?""",
            (kwl, kwl, kwl)).fetchall()
    except sqlite3.OperationalError:
        g_tables, g_fields = [], []
    if g_tables or g_fields:
        hits += 1
        out("🧩 关键表图谱命中:")
        for r in g_tables[:15]:
            out(f"  [表] {r['table_name']} {r['cn_name'] or ''}（{r['schema_owner']}）{r['summary'] or ''}")
        for r in g_fields[:15]:
            note = f"｜{r['note']}" if r["note"] else ""
            out(f"  [字段] {r['table_name']}.{r['column_name']}　{r['meaning'] or ''}{note}")
        if len(g_tables) + len(g_fields) > 30:
            out("  … 命中较多，换更具体关键字，或用 kb.py struct <表名> / kb.py field <字段名> 精查")
        out("")
    # 3) 文档正文（业务知识/ + 表结构/ 卡片）
    for scan_dir in (DOCS_DIR, GRAPH_DIR):
        if not scan_dir.exists():
            continue
        file_hits = 0
        for md in sorted(scan_dir.rglob("*.md")):
            if md.name.startswith("_"):
                continue
            text, _ = read_text_sniff(md)
            lines = []
            for i, line in enumerate(text.splitlines(), 1):
                if kw in line:
                    snippet = line.strip()
                    if len(snippet) > 80:
                        snippet = snippet[:80] + "…"
                    lines.append(f"  {md.relative_to(KB_ROOT)}:{i}: {snippet}")
                    if len(lines) >= 5:
                        break
            if lines:
                file_hits += 1
                hits += 1
                out(f"📄 {md.relative_to(KB_ROOT)}:")
                out("\n".join(lines))
                out("")
            if file_hits >= 10:
                out("… 文档命中超过 10 个文件，请换更具体的关键字")
                break
    if hits == 0:
        out(f"（全库未命中：{kw}）")


# ---------------------------------------------------------------- 文档索引

FM_KEYS = {"title", "domain", "type", "tags", "related_codes", "related_tables", "related_menus", "summary", "updated", "source"}


def parse_frontmatter(text):
    """解析 YAML frontmatter 子集（key: value / [a,b] 列表 / - item 列表行）"""
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end < 0:
        return None
    fm = {}
    last_key = None
    for line in text[4:end].splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line.startswith((" ", "\t")) and line.strip().startswith("-") and last_key:
            item = line.strip()[1:].strip().strip('"\'')
            if not isinstance(fm[last_key], list):
                fm[last_key] = [fm[last_key]]
            fm[last_key].append(item)
            continue
        m = re.match(r"^([A-Za-z_][\w]*)\s*:\s*(.*)$", line)
        if not m:
            continue
        key = m.group(1).lower()
        val = m.group(2).strip()
        last_key = key
        if val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            fm[key] = [x.strip().strip('"\'') for x in inner.split(",")] if inner else []
        else:
            fm[key] = val.strip('"\'')
    return fm


def guess_domain_from_path(path):
    for part in path.parts:
        if part in BASE_DOMAINS:
            return part
    for d in known_domains():
        if d in path.parts:
            return d
    return None


def cmd_reindex(args):
    conn = connect_db()
    if not DOCS_DIR.exists():
        die(f"文档目录不存在: {DOCS_DIR}")
    indexed = {}
    for md in DOCS_DIR.rglob("*.md"):
        if md.name.startswith("_"):
            continue
        text, _ = read_text_sniff(md)
        fm = parse_frontmatter(text) or {}
        rel = md.relative_to(KB_ROOT).as_posix()
        doc_id = md.stem
        domain = fm.get("domain") or guess_domain_from_path(md) or "未分类"
        title = fm.get("title") or md.stem
        doc_type = fm.get("type") or "未标注"
        tags = fm.get("tags", [])
        rel_codes = fm.get("related_codes", [])
        rel_tables = fm.get("related_tables", [])
        if isinstance(tags, str):
            tags = [tags]
        if isinstance(rel_codes, str):
            rel_codes = [rel_codes]
        if isinstance(rel_tables, str):
            rel_tables = [rel_tables]
        indexed[doc_id] = True
        conn.execute(
            """INSERT INTO kb_doc_registry(doc_id, title, domain, doc_type, path, tags,
                   related_codes, related_tables, summary, updated)
               VALUES(?,?,?,?,?,?,?,?,?,?)
               ON CONFLICT(doc_id) DO UPDATE SET
                   title=excluded.title, domain=excluded.domain, doc_type=excluded.doc_type,
                   path=excluded.path, tags=excluded.tags, related_codes=excluded.related_codes,
                   related_tables=excluded.related_tables, summary=excluded.summary, updated=excluded.updated""",
            (doc_id, title, domain, doc_type, rel, json.dumps(tags, ensure_ascii=False),
             json.dumps(rel_codes, ensure_ascii=False), json.dumps(rel_tables, ensure_ascii=False),
             fm.get("summary", ""), fm.get("updated", "")),
        )
    # 清理已删除的文档
    for r in conn.execute("SELECT doc_id, path FROM kb_doc_registry"):
        if r["doc_id"] not in indexed:
            conn.execute("DELETE FROM kb_doc_registry WHERE doc_id=?", (r["doc_id"],))
    conn.commit()
    n = conn.execute("SELECT COUNT(*) c FROM kb_doc_registry").fetchone()["c"]
    out(f"✅ 文档索引已重建：{len(indexed)} 篇（库中共 {n} 篇）")
    # 关键表图谱（表结构/ 卡片 + 文档 related_tables → docref 边）
    n_cards = rebuild_graph(conn)
    n_fields = conn.execute("SELECT COUNT(*) c FROM kb_graph_field").fetchone()["c"]
    n_edges = conn.execute("SELECT COUNT(*) c FROM kb_graph_edge").fetchone()["c"]
    out(f"✅ 关键表图谱已重建：{n_cards} 张表卡片 / {n_fields} 个关键字段 / {n_edges} 条边（fk+coderef+docref）")


# ---------------------------------------------------------------- 关键表图谱

CARD_FIELD_COLS = ["字段", "含义", "码表", "证据", "备注"]
CARD_REL_COLS = ["本表字段", "对端表.字段", "基数", "说明"]


def _md_table_rows(text, heading, header_names):
    """提取 '## <heading>' 区块内的 markdown 表格数据行 → [[单元格,...]]
    跳过分隔行与表头行（表头须与 header_names 一致，结构规约的一部分）"""
    rows = []
    in_sec = False
    for line in text.splitlines():
        if line.startswith("## "):
            in_sec = line[3:].strip() == heading
            continue
        if in_sec and line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if cells and all(re.fullmatch(r"[-: ]*", c) for c in cells):
                continue
            rows.append(cells)
    if rows and [c.lower() for c in rows[0]] == [h.lower() for h in header_names]:
        rows = rows[1:]
    return rows


def _pad(cells, n):
    cells = list(cells)[:n]
    return cells + [""] * (n - len(cells))


def parse_card(md):
    """解析一张表结构卡片 → dict(table/cn_name/schema/domains/pk/summary/related_docs/fields/relations)"""
    text, _ = read_text_sniff(md)
    fm = parse_frontmatter(text) or {}
    table = (fm.get("table") or md.stem).strip()
    if not table:
        return None
    domains = fm.get("domains", [])
    if isinstance(domains, str):
        domains = [domains] if domains else []
    pk = fm.get("pk", [])
    if isinstance(pk, str):
        pk = [pk] if pk else []
    related_docs = fm.get("related_docs", [])
    if isinstance(related_docs, str):
        related_docs = [related_docs] if related_docs else []
    fields = []
    for cells in _md_table_rows(text, "关键字段", CARD_FIELD_COLS):
        col, meaning, codetype, evidence, note = _pad(cells, 5)
        if not col:
            continue
        fields.append({"column": col, "meaning": meaning, "codetype": codetype,
                       "evidence": evidence, "note": note})
    relations = []
    for cells in _md_table_rows(text, "表关联", CARD_REL_COLS):
        src_col, dst, card, note = _pad(cells, 4)
        if not src_col or not dst:
            continue
        if "." in dst:
            dst_table, dst_col = dst.split(".", 1)
        else:
            dst_table, dst_col = dst, ""
        relations.append({"src_col": src_col, "dst_table": dst_table.strip(),
                          "dst_col": dst_col.strip(), "cardinality": card, "note": note})
    return {"table": table, "cn_name": fm.get("cn_name", ""), "schema": fm.get("schema", ""),
            "domains": domains, "pk": pk, "summary": fm.get("summary", ""),
            "related_docs": related_docs, "updated": fm.get("updated", ""),
            "fields": fields, "relations": relations, "rel": md.relative_to(KB_ROOT).as_posix()}


def rebuild_graph(conn):
    """全量重建图谱三张表（纯派生索引：表结构/ 卡片 + 文档 frontmatter 的 related_tables）"""
    ensure_graph_tables(conn)
    conn.execute("DELETE FROM kb_graph_table")
    conn.execute("DELETE FROM kb_graph_field")
    conn.execute("DELETE FROM kb_graph_edge")
    cards = []
    if GRAPH_DIR.exists():
        for md in sorted(GRAPH_DIR.glob("*.md")):
            if md.name.startswith("_"):
                continue
            card = parse_card(md)
            if card and card["schema"]:
                cards.append(card)
            elif card:
                out(f"⚠️ 跳过 {md.name}：frontmatter 缺 schema（归属库），参考 表结构/_模板.md")
    # 1) 表节点 + 关键字段（先建 canonical 名映射，供边端点规范化）
    canonical = {}
    for c in cards:
        t = c["table"]
        canonical[t.upper()] = t
        conn.execute(
            """INSERT INTO kb_graph_table(table_name, cn_name, schema_owner, domains, pk, summary, doc_path, updated)
               VALUES(?,?,?,?,?,?,?,?)""",
            (t, c["cn_name"], c["schema"], json.dumps(c["domains"], ensure_ascii=False),
             json.dumps(c["pk"], ensure_ascii=False), c["summary"], c["rel"], c["updated"]))
        for f in c["fields"]:
            conn.execute(
                "INSERT OR REPLACE INTO kb_graph_field(table_name, column_name, meaning, codetype, evidence, note) VALUES(?,?,?,?,?,?)",
                (t, f["column"], f["meaning"], f["codetype"] or None, f["evidence"] or None, f["note"] or None))
    # 2) fk 边（子表卡片「表关联」区块；对端名规范化到已登记卡片）
    for c in cards:
        for r in c["relations"]:
            dst = canonical.get(r["dst_table"].upper(), r["dst_table"])
            conn.execute(
                """INSERT OR REPLACE INTO kb_graph_edge(edge_type, src_table, src_col, dst_table, dst_col, cardinality, note, source_file)
                   VALUES('fk',?,?,?,?,?,?,?)""",
                (c["table"], r["src_col"], dst, r["dst_col"], r["cardinality"], r["note"], c["rel"]))
    # 3) coderef 边（字段行「码表」列非空即建；证据列必须非空，doctor 会红牌）
    for c in cards:
        for f in c["fields"]:
            if f["codetype"]:
                conn.execute(
                    """INSERT OR REPLACE INTO kb_graph_edge(edge_type, src_table, src_col, dst_table, dst_col, cardinality, note, source_file)
                       VALUES('coderef',?,?, 'LDCODE', ?, NULL, ?, ?)""",
                    (c["table"], f["column"], f["codetype"],
                     f"证据：{f['evidence']}" if f["evidence"] else "", c["rel"]))
    # 4) docref 边（卡片 related_docs + 业务文档 frontmatter related_tables，双向汇聚去重）
    for c in cards:
        for d in c["related_docs"]:
            conn.execute(
                """INSERT OR IGNORE INTO kb_graph_edge(edge_type, src_table, src_col, dst_table, dst_col, note, source_file)
                   VALUES('docref', ?, '', ?, '', '卡片声明', ?)""",
                (c["table"], d, c["rel"]))
    for row in conn.execute("SELECT doc_id, related_tables, path FROM kb_doc_registry"):
        try:
            tables = json.loads(row["related_tables"] or "[]")
        except (TypeError, ValueError):
            tables = []
        for t in tables:
            t = canonical.get(t.upper(), t)
            conn.execute(
                """INSERT OR IGNORE INTO kb_graph_edge(edge_type, src_table, src_col, dst_table, dst_col, note, source_file)
                   VALUES('docref', ?, '', ?, '', '文档声明', ?)""",
                (t, row["doc_id"], row["path"]))
    conn.commit()
    return len(cards)


def graph_table_row(conn, name):
    """按表名（大小写不敏感）取图谱表节点"""
    return conn.execute(
        "SELECT * FROM kb_graph_table WHERE upper(table_name)=upper(?)", (name,)).fetchone()


def codetype_local(conn, codetype):
    """码型是否已固化在本地（LDCODE / LDCODE1），返回可用的查询命令或 None"""
    for t in ("LDCODE", "LDCODE1"):
        try:
            hit = conn.execute(
                f'SELECT 1 FROM "{t}" WHERE upper(CODETYPE)=upper(?) LIMIT 1', (codetype,)).fetchone()
        except sqlite3.OperationalError:
            hit = None
        if hit:
            return t
    return None


def cmd_struct(args):
    conn = connect_db()
    ensure_graph_tables(conn)
    name = (args.table or "").strip()
    if not name or args.list:
        rows = conn.execute("SELECT * FROM kb_graph_table ORDER BY schema_owner, table_name").fetchall()
        if not rows:
            out("（图谱尚无表卡片）新增：复制 表结构/_模板.md → 填写 → kb.py reindex")
            return
        out(f"=== 关键表图谱：{len(rows)} 张表卡片（表结构/）===")
        cur_schema = None
        for r in rows:
            if r["schema_owner"] != cur_schema:
                cur_schema = r["schema_owner"]
                out(f"\n[{cur_schema}]")
            nf = conn.execute("SELECT COUNT(*) c FROM kb_graph_field WHERE table_name=?", (r["table_name"],)).fetchone()["c"]
            deg = conn.execute(
                "SELECT COUNT(*) c FROM kb_graph_edge WHERE edge_type='fk' AND (upper(src_table)=upper(?) OR upper(dst_table)=upper(?))",
                (r["table_name"], r["table_name"])).fetchone()["c"]
            dom = "、".join(json.loads(r["domains"] or "[]"))
            out(f"  {r['table_name']:<22} {r['cn_name'] or '':<14} 域:{dom or '?'}  字段{nf} 关联{deg}")
        out("\n查卡片：kb.py struct <表名>　关联邻域：kb.py rel <表名>")
        return
    row = graph_table_row(conn, name)
    if not row:
        reg = conn.execute("SELECT table_name FROM kb_table_registry WHERE upper(table_name)=upper(?)", (name,)).fetchone()
        if reg:
            out(f"（{name} 是已导入的配置数据表，看列说明用：kb.py schema {reg['table_name']}）")
        else:
            out(f"（图谱中无 {name} 的卡片。已登记卡片见 kb.py struct --list；线上表结构按项目规则通过 DBX 核实）")
        return
    t = row["table_name"]
    out(f"=== {t} {row['cn_name'] or ''} ===")
    out(f"schema：{row['schema_owner']}　域：{'、'.join(json.loads(row['domains'] or '[]'))}　主键：{', '.join(json.loads(row['pk'] or '[]')) or '?'}")
    if row["summary"]:
        out(f"摘要：{row['summary']}")
    fields = conn.execute("SELECT * FROM kb_graph_field WHERE table_name=? ORDER BY rowid", (t,)).fetchall()
    if fields:
        out(f"\n关键字段（{len(fields)} 个）：")
        for f in fields:
            line = f"  {f['column_name']:<20} {f['meaning'] or ''}"
            if f["codetype"]:
                local = codetype_local(conn, f["codetype"])
                hint = f"kb.py code {f['codetype']}" if local else "按项目规则通过 DBX 核对目标环境码表"
                line += f"　[码表 {f['codetype']} → {hint}]"
            out(line)
            if f["note"]:
                out(f"  {'':<20} ↳ {f['note']}")
    out_edges = conn.execute(
        "SELECT * FROM kb_graph_edge WHERE edge_type='fk' AND upper(src_table)=upper(?) ORDER BY src_col", (t,)).fetchall()
    in_edges = conn.execute(
        "SELECT * FROM kb_graph_edge WHERE edge_type='fk' AND upper(dst_table)=upper(?) AND upper(src_table)!=upper(?) ORDER BY src_table",
        (t, t)).fetchall()
    if out_edges or in_edges:
        out(f"\n表关联（出 {len(out_edges)} / 入 {len(in_edges)}）：")
        for e in out_edges:
            out(f"  → {e['dst_table']}.{e['dst_col']}（{e['src_col']}，{e['cardinality'] or '?'}）{e['note'] or ''}")
        for e in in_edges:
            out(f"  ← {e['src_table']}.{e['src_col']}（{e['cardinality'] or '?'}）{e['note'] or ''}")
    docs = conn.execute(
        "SELECT DISTINCT dst_table FROM kb_graph_edge WHERE edge_type='docref' AND upper(src_table)=upper(?)", (t,)).fetchall()
    if docs:
        out("\n关联文档：")
        for d in docs:
            doc = conn.execute("SELECT title, path FROM kb_doc_registry WHERE doc_id=?", (d["dst_table"],)).fetchone()
            if doc:
                out(f"  [{doc['title']}] {doc['path']}")
    out(f"\n深读全文：{row['doc_path']}　关联邻域：kb.py rel {t} --depth 2")


def cmd_field(args):
    conn = connect_db()
    ensure_graph_tables(conn)
    col = args.column.strip()
    out(f"=== 字段反查：{col}（图谱 + 配置表）===")
    g_rows = conn.execute(
        """SELECT f.*, t.schema_owner, t.cn_name FROM kb_graph_field f
           LEFT JOIN kb_graph_table t ON t.table_name=f.table_name
           WHERE upper(f.column_name)=upper(?) ORDER BY f.table_name""", (col,)).fetchall()
    if g_rows:
        out(f"\n🧩 关键表图谱（{len(g_rows)} 处）：")
        for r in g_rows:
            line = f"  {r['table_name']}.{r['column_name']}　{r['meaning'] or ''}"
            if r["codetype"]:
                line += f"　[码表 {r['codetype']}]"
            if r["schema_owner"]:
                line += f"（{r['schema_owner']}）"
            out(line)
            if r["note"]:
                out(f"    ↳ {r['note']}")
    c_rows = conn.execute(
        "SELECT table_name, meaning FROM kb_column_doc WHERE upper(column_name)=upper(?) ORDER BY table_name",
        (col,)).fetchall()
    if c_rows:
        out(f"\n📦 配置数据表（{len(c_rows)} 处）：")
        for r in c_rows:
            out(f"  {r['table_name']}.{col}　{r['meaning'] or ''}")
    if not g_rows and not c_rows:
        out("（全库未命中。图谱卡片见 kb.py struct --list；线上列结构按项目规则通过 DBX 核实）")


def cmd_rel(args):
    conn = connect_db()
    ensure_graph_tables(conn)
    name = args.table.strip()
    row = graph_table_row(conn, name)
    if not row:
        out(f"（图谱中无 {name} 的卡片，见 kb.py struct --list）")
        return
    t = row["table_name"]
    depth = args.depth
    out(f"=== {t} 关联邻域（fk 边，{depth} 跳）===")
    # 递归收集 depth 跳内的表节点
    nodes = {}
    edges = []
    frontier = {t}
    nodes[t] = 0
    for d in range(1, depth + 1):
        nxt = set()
        for n in frontier:
            for e in conn.execute(
                """SELECT * FROM kb_graph_edge WHERE edge_type='fk'
                   AND (upper(src_table)=upper(?) OR upper(dst_table)=upper(?))""", (n, n)).fetchall():
                other = e["dst_table"] if e["src_table"].upper() == n.upper() else e["src_table"]
                edges.append((n, other, e))
                if other not in nodes:
                    nodes[other] = d
                    nxt.add(other)
        frontier = nxt
        if not frontier:
            break
    for d in range(1, depth + 1):
        level = [n for n, lv in nodes.items() if lv == d]
        if not level:
            continue
        out(f"\n[{d} 跳]")
        for n in sorted(level):
            card = graph_table_row(conn, n)
            tag = f" {card['cn_name']}" if card and card["cn_name"] else ""
            no_card = "" if card else "（未建卡片）"
            out(f"  {n}{tag}{no_card}")
            seen = set()
            for src, dst, e in edges:
                key = (e["src_table"], e["src_col"], e["dst_table"], e["dst_col"])
                if key in seen:
                    continue
                seen.add(key)
                if e["src_table"].upper() == n.upper():
                    out(f"    → {e['dst_table']}.{e['dst_col']}（{e['src_col']}，{e['cardinality'] or '?'}）{e['note'] or ''}")
                elif e["dst_table"].upper() == n.upper():
                    out(f"    ← {e['src_table']}.{e['src_col']}（{e['cardinality'] or '?'}）{e['note'] or ''}")
    docs = conn.execute(
        "SELECT DISTINCT dst_table FROM kb_graph_edge WHERE edge_type='docref' AND upper(src_table)=upper(?)", (t,)).fetchall()
    if docs:
        out("\n关联文档：")
        for d in docs:
            doc = conn.execute("SELECT title FROM kb_doc_registry WHERE doc_id=?", (d["dst_table"],)).fetchone()
            out(f"  {doc['title'] if doc else d['dst_table']}")
    out(f"\n表卡片：kb.py struct {t}")


# ---------------------------------------------------------------- 项目资料（项目/，与主库完全隔离）

# 项目目录约定：
#   项目/<项目名>/PROJECT.md  项目索引（frontmatter: title/aliases/status/summary/created/updated + 正文资料地图）
#   项目/<项目名>/_规则.md     本项目资料维护规则（创建时从 项目/_模板/规则.md 初始化，按项目改写）
#   其余资料任意组织；MD 是唯一维护格式，源文件（docx 等）只是原始材料（维护前先用 req-doc2md 技能转同名 MD）
# 硬边界：项目资料不进 knowledge.db、不进主库索引（reindex/find 只扫 业务知识/ 与 表结构/）


def project_files(pdir):
    """项目目录内文件清单 → ([(相对路径, Path)], [(相对路径, Path)])：MD 文档 / 非 MD 文件"""
    mds, srcs = [], []
    for f in sorted(pdir.rglob("*")):
        if not f.is_file() or f.name.startswith(".") or f.name.lower() in ("thumbs.db", "desktop.ini"):
            continue
        rel = f.relative_to(pdir).as_posix()
        (mds if f.suffix.lower() == ".md" else srcs).append((rel, f))
    return mds, srcs


# 可转 MD 的源文档类型（req-doc2md 技能支持）；图片等附件不属于「待转换源文件」
SOURCE_DOC_SUFFIXES = {".doc", ".docx", ".docm", ".xlsx", ".xls", ".pdf"}


def unpaired_source_docs(srcs):
    """可转换源文档中尚无同名 MD 的清单（图片等附件不算，它们是 MD 的配套材料）"""
    return [rel for rel, f in srcs
            if f.suffix.lower() in SOURCE_DOC_SUFFIXES
            and not (f.parent / (f.stem + ".md")).exists()]


def scan_projects():
    """扫描 项目/*/PROJECT.md → 项目清单（文件系统即事实源，不入 knowledge.db）"""
    projects = []
    if not PROJECTS_DIR.exists():
        return projects
    for pdir in sorted(PROJECTS_DIR.iterdir()):
        if not pdir.is_dir() or pdir.name.startswith(("_", ".")):
            continue
        info = {"name": pdir.name, "path": str(pdir), "md_count": 0, "src_count": 0,
                "aliases": [], "status": "", "summary": "", "updated": "", "has_manifest": False}
        mds, srcs = project_files(pdir)
        info["md_count"] = len(mds)
        info["src_count"] = len(srcs)
        manifest = pdir / "PROJECT.md"
        if manifest.exists():
            info["has_manifest"] = True
            text, _ = read_text_sniff(manifest)
            fm = parse_frontmatter(text) or {}
            aliases = fm.get("aliases", [])
            if isinstance(aliases, str):
                aliases = [aliases] if aliases else []
            info["aliases"] = [a for a in aliases if a]
            info["status"] = fm.get("status", "")
            info["summary"] = fm.get("summary", "")
            info["updated"] = fm.get("updated", "")
        projects.append(info)
    return projects


def resolve_project(query):
    """名称/别名 → 项目；返回 (命中项目或 None, 多义候选列表)。匹配顺序：精确名 → 精确别名 → 子串"""
    q = (query or "").strip()
    projects = scan_projects()
    for p in projects:
        if p["name"] == q:
            return p, []
    for p in projects:
        if q in p["aliases"]:
            return p, []
    cands = [p for p in projects if q in p["name"] or any(q in a for a in p["aliases"])]
    if len(cands) == 1:
        return cands[0], []
    return None, cands


def cmd_projects(args):
    projects = scan_projects()
    if not projects:
        out("（尚无项目。新建：python scripts/kb.py add project <名称> --alias 别名1,别名2）")
        return
    out(f"=== 项目清单（{len(projects)} 个，位于 项目/，互相独立）===")
    for p in projects:
        alias = "、".join(p["aliases"]) if p["aliases"] else "—"
        out(f"\n📦 {p['name']}　[{p['status'] or '?'}]　MD {p['md_count']} 篇　源文件 {p['src_count']} 个")
        out(f"   别名: {alias}")
        if p["summary"]:
            out(f"   摘要: {p['summary']}")
        if not p["has_manifest"]:
            out("   ⚠️ 缺 PROJECT.md 索引（参考 项目/_模板/项目.md）")
    out("\n查看项目：kb.py project <名称或别名>　项目内检索：kb.py project <名称> find <关键字>")


def cmd_project(args):
    name = (args.name or "").strip()
    p, cands = resolve_project(name)
    if p is None:
        if cands:
            out(f"（“{name}” 匹配到多个项目，请指定其一：）")
            for c in cands:
                out(f"  {c['name']}（别名: {'、'.join(c['aliases']) or '无'}）")
        else:
            out(f"（未找到项目 “{name}”。全部项目：kb.py projects）")
        return
    pdir = Path(p["path"])
    if args.action == "find":
        kw = (args.keyword or "").strip()
        if not kw:
            die("用法: kb.py project <名称> find <关键字>")
        mds, _ = project_files(pdir)
        hits = 0
        for rel, f in mds:
            text, _ = read_text_sniff(f)
            lines = []
            for i, line in enumerate(text.splitlines(), 1):
                if kw in line:
                    snippet = line.strip()
                    if len(snippet) > 80:
                        snippet = snippet[:80] + "…"
                    lines.append(f"  {rel}:{i}: {snippet}")
                    if len(lines) >= 5:
                        break
            if lines:
                hits += 1
                out(f"📄 {rel}:")
                out("\n".join(lines))
                out("")
        if hits == 0:
            out(f"（项目 {p['name']} 内未命中：{kw}）")
        return
    if args.action:
        die(f"未知子动作: {args.action}（仅支持 find）")
    # 项目索引：manifest + PROJECT.md 正文（含资料地图）+ 文件清单
    out(f"=== 项目：{p['name']} ===")
    out(f"状态: {p['status'] or '?'}　别名: {'、'.join(p['aliases']) or '无'}")
    if p["summary"]:
        out(f"摘要: {p['summary']}")
    out(f"目录: {pdir}")
    rules = pdir / "_规则.md"
    out(f"规则: {rules}（维护本项目资料前先读它）" if rules.exists()
        else f"规则: {rules}（缺失，按通用规则：见技能 references/项目.md）")
    manifest = pdir / "PROJECT.md"
    if manifest.exists():
        text, _ = read_text_sniff(manifest)
        body = text
        if text.startswith("---"):
            end = text.find("\n---", 3)
            if end >= 0:
                body = text[end + 4:].lstrip("\n")
        out("\n—— PROJECT.md（项目索引正文，含资料地图）——")
        out(body.rstrip())
    else:
        out("\n⚠️ 缺 PROJECT.md 索引（参考 项目/_模板/项目.md）")
    mds, srcs = project_files(pdir)
    out(f"\n—— MD 文档（{len(mds)} 篇，唯一维护格式）——")
    for rel, f in mds:
        out(f"  {rel}")
    if srcs:
        out(f"\n—— 附件与源文件（{len(srcs)} 个，非 MD：图片附件 / 待转源文档，Web 端不显示）——")
        for rel, f in srcs:
            out(f"  {rel}")
        unpaired = unpaired_source_docs(srcs)
        if unpaired:
            out(f"  ⚠️ 其中 {len(unpaired)} 个源文档尚无同名 MD：可用 req-doc2md 技能转换后按项目规则登记")
    out(f"\n💡 深读某篇：直接 Read {pdir}\\<相对路径>")
    out(f"💡 项目内检索：kb.py project {p['name']} find <关键字>")


def cmd_add_project(args):
    name = (args.path or "").strip()
    if not name:
        die('用法: kb.py add project <项目名称> [--alias 别名1,别名2] [--status 进行中] [--summary "一句话摘要"]')
    if not re.match(r"^[\u4e00-\u9fa5A-Za-z0-9_\-（）()]+$", name):
        die(f"项目名不合法: {name}（可用中文/字母/数字/_-（），不能含空格与路径分隔符）")
    pdir = PROJECTS_DIR / name
    if pdir.exists():
        die(f"项目已存在: {pdir}")
    tpl_dir = PROJECTS_DIR / "_模板"
    tpl_project = tpl_dir / "项目.md"
    tpl_rules = tpl_dir / "规则.md"
    if not tpl_project.exists() or not tpl_rules.exists():
        die(f"项目模板缺失: {tpl_dir}（需 项目.md 与 规则.md）")
    aliases = [a.strip() for a in (args.alias or "").replace("，", ",").split(",") if a.strip()]
    status = args.status or "进行中"
    summary = (args.summary or "").strip()
    today = datetime.date.today().isoformat()
    pdir.mkdir(parents=True)
    text = tpl_project.read_text(encoding="utf-8")
    text = (text.replace("{{TITLE}}", name)
                .replace("{{ALIASES}}", ", ".join(aliases))
                .replace("{{STATUS}}", status)
                .replace("{{SUMMARY}}", summary or "（待补充）")
                .replace("{{DATE}}", today))
    (pdir / "PROJECT.md").write_text(text, encoding="utf-8")
    shutil.copyfile(tpl_rules, pdir / "_规则.md")
    out(f"✅ 项目已创建：{name}")
    out(f"  索引: {pdir / 'PROJECT.md'}")
    out(f"  规则: {pdir / '_规则.md'}（从通用模板初始化，请按本项目情况改写）")
    out("ℹ️ 同步技能项目路由表…")
    cmd_sync_refs(argparse.Namespace())
    out("下一步：")
    out(f"  - 查看项目: kb.py project {name}")
    out("  - 资料放入项目目录（源文件先用 req-doc2md 技能转同名 MD），并在 PROJECT.md 资料地图登记")


def gen_projects_block():
    """生成 SKILL.md 的 AUTO:PROJECTS 区块：项目路由表（提到项目名/别名即由此命中）"""
    projects = scan_projects()
    if not projects:
        return "（尚无项目。新建：python scripts/kb.py add project <名称> --alias 别名1,别名2）\n"
    L = ["| 项目 | 别名 | 状态 | 目录（绝对路径） |", "|---|---|---|---|"]
    for p in projects:
        L.append(f"| {p['name']} | {'、'.join(p['aliases']) or '—'} | {p['status'] or '—'} | `{p['path']}` |")
    return "\n".join(L) + "\n"


def project_map_issues(p):
    """资料地图一致性 → (登记但不存在的路径, 存在但未登记的 MD)。
    登记口径：PROJECT.md 正文（去 frontmatter）中出现过的 .md 路径 token，视为已登记。"""
    pdir = Path(p["path"])
    manifest = pdir / "PROJECT.md"
    if not manifest.exists():
        return [], []
    text, _ = read_text_sniff(manifest)
    body = text
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end >= 0:
            body = text[end + 4:]
    registered = set()
    for m in re.finditer(r"[\w\-（）()、/\\.\u4e00-\u9fff]+\.md", body):
        tok = m.group(0).lstrip("./").replace("\\", "/")
        if tok:
            registered.add(tok)
    mds, _srcs = project_files(pdir)
    broken = sorted(r for r in registered if not (pdir / r).is_file())
    unregistered = sorted(rel for rel, _f in mds if rel != "PROJECT.md" and rel not in registered)
    return broken, unregistered


# ---------------------------------------------------------------- 技能文档同步

def gen_tables_block(conn, domain):
    rows = conn.execute(
        "SELECT table_name, table_kind, title, source_table, row_count, key_columns FROM kb_table_registry WHERE domain=? ORDER BY table_name",
        (domain,),
    ).fetchall()
    if not rows:
        return "（该域暂无固化配置表）\n"
    lines = ["| 表 | 性质 | 中文名 | 生产源表 | 行数 | 关键列 |", "|---|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['table_name']} | {r['table_kind'] or '配置表'} | {r['title'] or ''} | `{r['source_table'] or '（未登记）'}` | {r['row_count'] or 0} | {r['key_columns'] or ''} |")
    lines.append("")
    lines.append("> **拼线上 SQL 的表前缀以「生产源表」列为准，不要按域 schema 前缀推断**（域归属≠物理 schema：如理赔码表 LDCODE 物理在 ICIS_PRD，NCM 跨 schema 读核心库）。")
    return "\n".join(lines) + "\n"


def gen_docs_block(conn, domain):
    rows = conn.execute(
        "SELECT title, doc_type, path, summary FROM kb_doc_registry WHERE domain=? ORDER BY doc_type, title",
        (domain,),
    ).fetchall()
    if not rows:
        return "（该域暂无业务文档）\n"
    lines = ["| 文档 | 类型 | 摘要 |", "|---|---|---|"]
    for r in rows:
        s = (r["summary"] or "")[:60]
        lines.append(f"| {r['title']} | {r['doc_type']} | {s} |")
    return "\n".join(lines) + "\n"


def replace_block(text, begin, end, content):
    b = text.find(begin)
    if b < 0:
        return text + f"\n{begin}\n{content}{end}\n"
    e = text.find(end, b)
    if e < 0:
        return text
    return text[: b + len(begin)] + "\n" + content + text[e:]


DOMAIN_REF_TEMPLATE = """# {domain} 域参考

> 本文件由 kb.py add domain 生成骨架；`AUTO` 区块由 `kb.py sync-refs` 自动维护，可手工补充其他内容。

## 配置数据表

<!-- AUTO:TABLES:{domain} -->
<!-- /AUTO:TABLES:{domain} -->

## 业务文档

<!-- AUTO:DOCS:{domain} -->
<!-- /AUTO:DOCS:{domain} -->

## 查询指引

- 用 `python scripts/kb.py tables {domain}` 查看本域配置表
- 用 `python scripts/kb.py docs {domain}` 查看本域业务文档
- 实时数据按项目规则选择 DBX 只读连接，核实环境和表归属。
"""


def gen_graphtables_block(conn):
    """生成 通用.md 的 AUTO:GRAPHTABLES 区块：已建卡片的表清单（AI 发现图谱覆盖面的入口）"""
    rows = conn.execute("SELECT * FROM kb_graph_table ORDER BY schema_owner, table_name").fetchall()
    if not rows:
        return "（尚无表卡片。新增：复制 表结构/_模板.md → 填写 → kb.py reindex）\n"
    L = ["| 表 | 中文名 | schema | 域 | 关键字段数 | 关联数 |", "|---|---|---|---|---|---|"]
    for r in rows:
        t = r["table_name"]
        nf = conn.execute("SELECT COUNT(*) c FROM kb_graph_field WHERE table_name=?", (t,)).fetchone()["c"]
        deg = conn.execute(
            "SELECT COUNT(*) c FROM kb_graph_edge WHERE edge_type='fk' AND (upper(src_table)=upper(?) OR upper(dst_table)=upper(?))",
            (t, t)).fetchone()["c"]
        dom = "、".join(json.loads(r["domains"] or "[]"))
        L.append(f"| {t} | {r['cn_name'] or ''} | {r['schema_owner'] or ''} | {dom} | {nf} | {deg} |")
    return "\n".join(L) + "\n"


def cmd_sync_refs(args):
    conn = connect_db()
    refs_dir = SKILL_KB_SRC / "references"
    refs_dir.mkdir(parents=True, exist_ok=True)
    domains = known_domains(conn)
    for domain in domains:
        ref = refs_dir / f"{domain}.md"
        if not ref.exists():
            ref.write_text(DOMAIN_REF_TEMPLATE.format(domain=domain), encoding="utf-8")
        text = ref.read_text(encoding="utf-8")
        text = replace_block(text, f"<!-- AUTO:TABLES:{domain} -->", f"<!-- /AUTO:TABLES:{domain} -->",
                             gen_tables_block(conn, domain))
        text = replace_block(text, f"<!-- AUTO:DOCS:{domain} -->", f"<!-- /AUTO:DOCS:{domain} -->",
                             gen_docs_block(conn, domain))
        if domain == "通用":
            text = replace_block(text, "<!-- AUTO:GRAPHTABLES -->", "<!-- /AUTO:GRAPHTABLES -->",
                                 gen_graphtables_block(conn))
        ref.write_text(text, encoding="utf-8")
    # SKILL.md 域路由表（相对 SKILL.md）
    skill_md = SKILL_KB_SRC / "SKILL.md"
    if skill_md.exists():
        text = skill_md.read_text(encoding="utf-8")
        lines = ["| 业务域 | 参考文件（相对本技能目录） | 说明 |", "|---|---|---|"]
        desc_map = {"通用": "跨域系统架构、表结构、开发规范", "出单": "核保/团单/报表等出单配置与知识",
                    "保全": "保全项/批处理/接口等保全配置与知识", "理赔": "理赔配置与知识"}
        for d in domains:
            ref_path = f"references/{d}.md"
            lines.append(f"| {d} | {ref_path} | {desc_map.get(d, '')} |")
        text = replace_block(text, "<!-- AUTO:DOMAINS -->", "<!-- /AUTO:DOMAINS -->", "\n".join(lines) + "\n")
        # 在共享文档中引用本机配置，避免写入个人绝对路径。
        sys_rows = [
            ("出单", "**核心系统**、核心、ICIS、CIIS、NBS", "`ICIS_PRD.`", "NBS"),
            ("保全", "POSA、POS", "`POS.`", "POS"),
            ("理赔", "NCM、CLM", "`CLM.`", "NCM"),
        ]
        sys_lines = ["| 系统 | 常见别名/代号 | 源码路径 | schema 前缀 | 菜单模块码 |",
                     "|---|---|---|---|---|"]
        for name, alias, prefix, mod in sys_rows:
            sys_lines.append(f"| {name} | {alias} | `config/sources.json → {name}` | {prefix} | {mod} |")
        sys_lines.append("")
        sys_lines.append("> 表归属按项目映射和目标环境核实。离线登记的源表仅供定位。")
        text = replace_block(text, "<!-- AUTO:SYSPATH -->", "<!-- /AUTO:SYSPATH -->", "\n".join(sys_lines) + "\n")
        # 项目路由表（项目/ 目录扫描；提到项目名/别名即由此命中）
        if PROJECTS_DIR.exists() or "<!-- AUTO:PROJECTS -->" in text:
            text = replace_block(text, "<!-- AUTO:PROJECTS -->", "<!-- /AUTO:PROJECTS -->", gen_projects_block())
        skill_md.write_text(text, encoding="utf-8")
    out(f"✅ 技能参考文档已同步（域：{'、'.join(domains)}）")


# ---------------------------------------------------------------- 结构文档生成

def gen_db_doc_content(conn):
    """从登记簿生成人可读的数据库结构文档内容（docs/数据库结构.md）"""
    regs = conn.execute("SELECT * FROM kb_table_registry ORDER BY domain, table_name").fetchall()
    L = []
    ap = L.append
    ap("# 知识库数据库结构（knowledge.db）")
    ap("")
    ap("> 本文档由 `python scripts/kb.py gen-doc` 从登记簿自动生成，**请勿手改**；")
    ap("> `add config` 导入/覆盖数据后会自动重新生成，也可随时手动运行 gen-doc 刷新。")
    ap("")
    ap("## 一、总览")
    ap("")
    ap("| 表 | 性质 | 中文名 | 业务域 | 生产源表 | 行数 |")
    ap("|---|---|---|---|---|---|")
    for r in regs:
        ap(f"| [{r['table_name']}](#{r['table_name'].lower()}) | {r['table_kind'] or '配置表'} | {r['title'] or ''} | {r['domain']} | {r['source_table'] or ''} | {r['row_count'] or 0} |")
    ap("")
    ap("另有 6 张框架固定的元数据/图谱表（结构见[文末](#四元数据表框架固定)）：`kb_table_registry` / `kb_column_doc` / `kb_doc_registry` / `kb_graph_table` / `kb_graph_field` / `kb_graph_edge`（图谱三表由 `kb.py reindex` 从 `表结构/` 卡片全量重建，派生索引）。")
    ap("")
    ap("## 二、配置数据表明细")
    ap("")
    for r in regs:
        t = r["table_name"]
        ap(f"### {t}")
        ap("")
        ap(f"- **中文名**：{r['title'] or '（无）'}　**业务域**：{r['domain']}　**性质**：{r['table_kind'] or '配置表'}　**行数**：{r['row_count'] or 0}")
        ap(f"- **生产源表**：`{r['source_table'] or '（无）'}`")
        if r["description"]:
            ap(f"- **说明**：{r['description']}")
        if r["key_columns"]:
            ap(f"- **关键列**：{r['key_columns']}")
        ap(f"- **数据来源**：`{r['source_file'] or '（无）'}`（导入于 {r['imported_at'] or '?'}）")
        ap("")
        cols = conn.execute(
            """SELECT c.name, d.meaning FROM pragma_table_info(?) c
               LEFT JOIN kb_column_doc d ON d.table_name=? AND upper(d.column_name)=upper(c.name)
               ORDER BY c.cid""", (t, t)).fetchall()
        ap("| 列名 | 中文说明 |")
        ap("|---|---|")
        for c in cols:
            meaning = c["meaning"] or f"（待补充：`kb.py coldoc {t} {c['name']} --set \"说明\"`）"
            ap(f"| {c['name']} | {meaning} |")
        ap("")
    ap("## 三、命名约定与易混表")
    ap("")
    ap("**表性质分两类**（登记簿 `table_kind` 列）：")
    ap("- **码值表**：字典性质（同线上 ICIS_PRD.LDCODE），一张表按 `CODETYPE` 分组存多套码值，查询**必须先定码型**（大小写不敏感）：`kb.py code <码型> [关键字]`。LDCODE1 含 BQoption=保全项；LDCODE 含理赔主流程码型（rgtclmstate 状态机/claimtype 理赔类型/pipeikaiguan 理算开关/auditconclusion 审核结论等 74 种）")
    ap("- **配置表**：每行一个配置实体（菜单/批处理/接口），按编号或名称直接查：`kb.py menu / task / iface`")
    ap("")
    ap("- `LD` 前缀 = 出单（ICIS_PRD.）统一管理的配置表；`LP` 前缀 = 保全（POS.）自己的表")
    ap("- **例外**：`LDEDORTASK`（保全批处理）虽带 LD 前缀，但物理上在 `POS.` schema——判断表归属以本文档/登记簿的「生产源表」为准，不要只看命名")
    ap("- 易混对 ①：`LDTASK`（出单批处理）vs `LDEDORTASK`（保全批处理）——8 列结构完全相同，仅 schema 与归属不同")
    ap("- 易混对 ②：`LDSERVICEINFO`（出单接口路由，22 列）vs `LPSERVICEINFO`（保全接口路由，4 列）")
    ap("- `LDMENU` 为三系统共用的菜单表（`SOURCEMODULE` 区分：NBS=出单 / POS=保全 / NCM=理赔 / NBSREPORT=出单报表 / 空=公共），登记在通用域")
    ap("")
    ap("## 四、元数据表（框架固定）")
    ap("")
    ap("| 表 | 作用 |")
    ap("|---|---|")
    ap("| kb_table_registry | 配置表登记簿：表名 / 生产源表 / 业务域 / 中文名 / 用途 / 关键列 / 行数 / 导入信息（`kb.py tables` 的数据源） |")
    ap("| kb_column_doc | 字段级中文说明（`kb.py schema` 与本文档「列名｜中文说明」的来源；用 `coldoc` 或 xlsx「字段说明」sheet 维护） |")
    ap("| kb_doc_registry | 业务文档索引（`kb.py reindex` 扫描 业务知识/ MD frontmatter 自动生成，`kb.py docs` 的数据源） |")
    ap("| kb_graph_table | 关键表图谱·表节点（表名/中文名/schema 归属/域/主键/摘要，`kb.py struct` 的数据源） |")
    ap("| kb_graph_field | 关键表图谱·关键字段（含义/码型/证据/备注，`kb.py field` 的数据源；字段→码表边必须带证据） |")
    ap("| kb_graph_edge | 关键表图谱·边（fk 表间外键 / coderef 字段→码表 / docref 表↔文档；`kb.py rel` 的数据源，reindex 从 表结构/ 卡片全量重建） |")
    ap("")
    return "\n".join(L)


def cmd_gen_doc(args):
    conn = connect_db()
    path = KB_ROOT / "docs" / "数据库结构.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(gen_db_doc_content(conn), encoding="utf-8")
    out(f"✅ 数据库结构文档已生成：{path}")


# ---------------------------------------------------------------- add 引导

def cmd_add(args):
    if args.what == "config":
        conn = connect_db()
        do_import(conn, args)
        out("ℹ️ 同步技能文档…")
        cmd_sync_refs(argparse.Namespace())
        out("ℹ️ 重新生成数据库结构文档…")
        cmd_gen_doc(argparse.Namespace())
        out("✅ 完成。技能为链接部署，源改动即时全局生效")
    elif args.what == "doc":
        path = Path(args.path)
        if not path.is_absolute():
            path = (Path.cwd() / path).resolve()
        if not path.exists():
            die(f"文件不存在: {path}\n新建文档请参考模板：业务知识/_模板.md（写好 frontmatter 后放入对应域目录）")
        text, _ = read_text_sniff(path)
        fm = parse_frontmatter(text)
        missing = []
        if fm is None:
            missing = ["frontmatter（参考 业务知识/_模板.md）"]
        else:
            for k in ("title", "domain", "type"):
                if not fm.get(k):
                    missing.append(k)
        if missing:
            out(f"⚠️ 文档缺少元数据：{', '.join(missing)}（不影响登记，但建议补全以便 AI 检索）")
        if path.suffix.lower() != ".md":
            out(f"⚠️ 非 .md 文件（{path.suffix}），仍按文本登记")
        if DOCS_DIR not in path.parents:
            out(f"⚠️ 文档不在 {DOCS_DIR} 下，已按路径推断域")
        cmd_reindex(argparse.Namespace())
        domain = (fm or {}).get("domain") or guess_domain_from_path(path) or "未分类"
        out(f"✅ 文档已登记：[{domain}] {path.name}")
        out("验证：python scripts/kb.py docs")
    elif args.what == "domain":
        domain = (args.path or "").strip()
        if not domain:
            die("用法: kb.py add domain <域名>，如: kb.py add domain 理赔")
        if not re.match(r"^[\u4e00-\u9fa5A-Za-z0-9_-]+$", domain):
            die(f"域名不合法: {domain}")
        ddir = DOCS_DIR / domain
        ddir.mkdir(parents=True, exist_ok=True)
        conn = connect_db()
        cmd_sync_refs(argparse.Namespace())
        out(f"✅ 新域已接入：{domain}")
        out("三件套已就绪：")
        out(f"  1. 文档目录 {ddir}")
        out(f"  2. 技能参考 references/{domain}.md（AUTO 区块已生成）")
        out("  3. SKILL.md 域路由已更新")
        out("下一步：")
        out(f"  - 导入配置表: kb.py add config --file 数据.xlsx --domain {domain}")
        out(f"  - 添加业务文档: 写好 md 放入 业务知识/{domain}/ 后运行 kb.py add doc <路径>")
    elif args.what == "project":
        cmd_add_project(args)
    else:
        die("用法: kb.py add config|doc|domain|project …")


def cmd_coldoc(args):
    conn = connect_db()
    table = args.table.strip().upper()
    if args.column and args.set:
        col = normalize_header([args.column])[0]
        conn.execute(
            """INSERT INTO kb_column_doc(table_name, column_name, meaning) VALUES(?,?,?)
               ON CONFLICT(table_name, column_name) DO UPDATE SET meaning=excluded.meaning""",
            (table, col, args.set),
        )
        conn.commit()
        out(f"✅ 已更新字段说明：{table}.{col} = {args.set}")
        return
    rows = conn.execute(
        "SELECT column_name, meaning FROM kb_column_doc WHERE table_name=? ORDER BY column_name", (table,)
    ).fetchall()
    if not rows:
        out(f"（{table} 暂无字段说明。添加：kb.py coldoc {table} 列名 --set \"中文说明\"；")
        out("  或在导入的 xlsx 中加「字段说明」sheet（列名|说明），导入时自动载入）")
        return
    print_rows(rows, max_width=80)


# ---------------------------------------------------------------- doctor

def cmd_doctor(args):
    conn_ok = True
    issues = []

    def check(name, ok, hint=""):
        mark = "✅" if ok else "❌"
        out(f"{mark} {name}" + (f"  → {hint}" if not ok and hint else ""))
        if not ok:
            nonlocal conn_ok
            conn_ok = False
            issues.append(name)

    out("=== 知识库健康检查 ===\n")
    check("knowledge.db 存在", DB_PATH.exists(), "运行: python scripts/kb.py init")
    if not DB_PATH.exists():
        sys.exit(1)
    conn = connect_db()
    for t in ("kb_table_registry", "kb_column_doc", "kb_doc_registry"):
        exists = conn.execute(
            "SELECT COUNT(*) c FROM sqlite_master WHERE type='table' AND name=?", (t,)
        ).fetchone()["c"]
        check(f"元数据表 {t}", exists == 1, "运行: python scripts/kb.py init")

    regs = conn.execute("SELECT table_name, row_count FROM kb_table_registry").fetchall()
    reg_names = {r["table_name"].upper() for r in regs}
    actual_tables = {
        r["name"].upper()
        for r in conn.execute("SELECT name FROM sqlite_master WHERE type='table'")
        if not r["name"].startswith("kb_") and not r["name"].startswith("sqlite_")
    }
    orphan = actual_tables - reg_names
    check("配置表均已登记（无孤儿表）", not orphan, f"未登记的表: {', '.join(sorted(orphan))}（重新导入或手动登记）")
    missing_tables = {r["table_name"].upper() for r in regs} - actual_tables
    check("登记表均实际存在", not missing_tables, f"登记了但不存在: {', '.join(sorted(missing_tables))}")
    count_bad = []
    for r in regs:
        if r["table_name"].upper() in actual_tables:
            c = conn.execute(f'SELECT COUNT(*) c FROM "{r["table_name"]}"').fetchone()["c"]
            if c != r["row_count"]:
                count_bad.append(f"{r['table_name']}(登记{r['row_count']}/实际{c})")
    check("登记行数与实际一致", not count_bad, "; ".join(count_bad))

    # 文档索引
    fs_docs = {p.stem for p in DOCS_DIR.rglob("*.md") if not p.name.startswith("_")} if DOCS_DIR.exists() else set()
    idx_docs = {r["doc_id"] for r in conn.execute("SELECT doc_id FROM kb_doc_registry")}
    check("文档索引与文件一致", fs_docs == idx_docs,
          f"差异: {', '.join(sorted((fs_docs ^ idx_docs)))[:200]}（运行: kb.py reindex）")
    bad_fm = []
    for r in conn.execute("SELECT doc_id, domain, doc_type, path FROM kb_doc_registry"):
        if r["domain"] in ("未分类", None, "") or r["doc_type"] in ("未标注", None, ""):
            bad_fm.append(r["doc_id"])
    check("文档 frontmatter 完整（域/类型）", not bad_fm, f"缺元数据: {', '.join(bad_fm)}（参考 业务知识/_模板.md）")

    # 关键表图谱（表结构/）
    graph_ok = conn.execute(
        "SELECT COUNT(*) c FROM sqlite_master WHERE type='table' AND name='kb_graph_table'").fetchone()["c"]
    if graph_ok:
        fs_cards = {p.stem for p in GRAPH_DIR.glob("*.md") if not p.name.startswith("_")} if GRAPH_DIR.exists() else set()
        idx_cards = {r["table_name"] for r in conn.execute("SELECT table_name FROM kb_graph_table")}
        check("图谱卡片与文件一致（文件名=表名）", fs_cards == idx_cards,
              f"差异: {', '.join(sorted(fs_cards ^ idx_cards))[:200]}（运行: kb.py reindex；卡片文件名须等于表名）")
        bad_card = []
        for r in conn.execute("SELECT table_name, cn_name, schema_owner, domains, pk, summary FROM kb_graph_table"):
            missing = [k for k, v in (("schema", r["schema_owner"]), ("cn_name", r["cn_name"]),
                                      ("domains", r["domains"]), ("pk", r["pk"]), ("summary", r["summary"])) if not v]
            if missing:
                bad_card.append(f"{r['table_name']}(缺{'/'.join(missing)})")
        check("卡片 frontmatter 完整（schema/中文名/域/主键/摘要）", not bad_card,
              "; ".join(bad_card) + "（参考 表结构/_模板.md）")
        no_ev = [f"{r['table_name']}.{r['column_name']}→{r['codetype']}" for r in conn.execute(
            "SELECT table_name, column_name, codetype FROM kb_graph_field WHERE codetype IS NOT NULL AND (evidence IS NULL OR evidence='')")]
        check("字段→码表边均有业务证据", not no_ev,
              "; ".join(no_ev) + "（补「证据」列：代码位置/验证方式，光凭 Oracle 注释不够）")
        bad_doc = [r["dst_table"] for r in conn.execute(
            """SELECT DISTINCT e.dst_table FROM kb_graph_edge e WHERE e.edge_type='docref'
               AND NOT EXISTS (SELECT 1 FROM kb_doc_registry d WHERE d.doc_id=e.dst_table)""")]
        check("docref 边指向已登记文档", not bad_doc, f"不存在的文档: {', '.join(bad_doc)}（检查 related_docs/related_tables 拼写）")
        endpoints = set()
        for r in conn.execute("SELECT src_table, dst_table FROM kb_graph_edge WHERE edge_type='fk'"):
            endpoints.add(r["src_table"])
            endpoints.add(r["dst_table"])
        carded = {r["table_name"].upper() for r in conn.execute("SELECT table_name FROM kb_graph_table")}
        uncarded = sorted(t for t in endpoints if t.upper() not in carded)
        if uncarded:
            out(f"ℹ️ 关联边指向未建卡片的表（增量生长正常，需要时补卡）: {', '.join(uncarded)}")
    else:
        check("图谱表 kb_graph_table 存在", False, "运行: python scripts/kb.py reindex")

    # 技能文档同步
    refs_dir = SKILL_KB_SRC / "references"
    if refs_dir.exists():
        desync = []
        for d in known_domains(conn):
            ref = refs_dir / f"{d}.md"
            if not ref.exists():
                desync.append(f"{d}.md 缺失")
                continue
            text = ref.read_text(encoding="utf-8")
            if f"AUTO:TABLES:{d}" in text:
                import tempfile
                expect = replace_block("", f"<!-- AUTO:TABLES:{d} -->", f"<!-- /AUTO:TABLES:{d} -->",
                                       gen_tables_block(conn, d))
                actual = ""
                b = text.find(f"<!-- AUTO:TABLES:{d} -->")
                e = text.find(f"<!-- /AUTO:TABLES:{d} -->", b)
                if b >= 0 and e > 0:
                    actual = text[b: e + len(f"<!-- /AUTO:TABLES:{d} -->")]
                if expect.strip() != actual.strip():
                    desync.append(f"{d}.md 表目录过期")
        check("技能参考文档 AUTO 区块已同步", not desync, "; ".join(desync) + "（运行: kb.py sync-refs）")
    else:
        check("技能参考目录存在", False, "references/ 缺失")

    # 项目资料（项目/）
    if PROJECTS_DIR.exists():
        projects = scan_projects()
        no_manifest = [p["name"] for p in projects if not p["has_manifest"]]
        check("项目均有 PROJECT.md 索引", not no_manifest,
              f"缺索引: {', '.join(no_manifest)}（参考 项目/_模板/项目.md）")
        seen = {}
        conflict = []
        for p in projects:
            for a in [p["name"]] + p["aliases"]:
                key = (a or "").strip().lower()
                if not key:
                    continue
                if key in seen and seen[key] != p["name"]:
                    conflict.append(f"{a}({seen[key]}/{p['name']})")
                else:
                    seen[key] = p["name"]
        check("项目名/别名无冲突", not conflict, "; ".join(conflict))
        missing_tpl = [t for t in ("项目.md", "规则.md") if not (PROJECTS_DIR / "_模板" / t).exists()]
        check("项目模板齐全（项目/_模板/）", not missing_tpl, f"缺: {', '.join(missing_tpl)}")
        # 资料地图一致性（把「新增资料必须登记」的约定变成机器检查）
        map_bad = []
        for p in projects:
            broken, unreg = project_map_issues(p)
            if broken:
                map_bad.append(f"{p['name']} 登记路径不存在: {', '.join(broken[:3])}")
            if unreg:
                map_bad.append(f"{p['name']} 未登记 MD: {', '.join(unreg[:3])}")
        check("项目资料地图一致（登记路径存在 / MD 均已登记）", not map_bad,
              "; ".join(map_bad) + "（在 PROJECT.md 资料地图登记，路径用相对本项目目录）")
        skill_md = SKILL_KB_SRC / "SKILL.md"
        if skill_md.exists():
            text = skill_md.read_text(encoding="utf-8")
            b = text.find("<!-- AUTO:PROJECTS -->")
            if b >= 0:
                expect = replace_block("", "<!-- AUTO:PROJECTS -->", "<!-- /AUTO:PROJECTS -->", gen_projects_block())
                e = text.find("<!-- /AUTO:PROJECTS -->", b)
                actual = text[b: e + len("<!-- /AUTO:PROJECTS -->")] if e > 0 else ""
                check("SKILL.md 项目路由表（AUTO:PROJECTS）已同步", expect.strip() == actual.strip(), "运行: kb.py sync-refs")
        for p in projects:
            _, srcs = project_files(Path(p["path"]))
            unpaired = unpaired_source_docs(srcs)
            if unpaired:
                out(f"ℹ️ 项目 {p['name']}：{len(unpaired)} 个源文档未转 MD（可用 req-doc2md 技能转换）: {', '.join(unpaired[:5])}")
    else:
        out("ℹ️ 项目目录尚未创建（项目管理未启用；新建: kb.py add project <名称>）")

    # 数据库结构文档（人可读）
    doc = KB_ROOT / "docs" / "数据库结构.md"
    if doc.exists():
        same = doc.read_text(encoding="utf-8") == gen_db_doc_content(conn)
        check("docs/数据库结构.md 与登记簿同步", same, "运行: python scripts/kb.py gen-doc")
    else:
        check("docs/数据库结构.md 存在", False, "运行: python scripts/kb.py gen-doc")

    check("技能入口 SKILL.md", (KB_ROOT / "SKILL.md").is_file(), "请检查技能目录")
    if (KB_ROOT / "config" / "sources.json").exists():
        for domain, path in domain_sources().items():
            base = Path(path) / "NCM" if domain == "理赔" else Path(path)
            check(f"{domain} 源码目录", all((base / d).is_dir() for d in ("java", "ui")),
                  "请检查 config/sources.json")

    out("")
    if issues:
        out(f"共 {len(issues)} 项待处理（见上方 ❌）")
        sys.exit(1)
    out("🎉 全部通过")


# ---------------------------------------------------------------- 查询日志（使用观测）

# 记入使用日志的查询命令（维护类命令不记）；日志落独立库 logs/query-log.db（gitignore，
# 不进 knowledge.db——查询是高频写操作，避免知识库文件被日志弄脏、git 二进制膨胀）
QUERY_CMDS = {"info", "tables", "schema", "sql", "menu", "menu-tree", "task", "iface",
              "edor", "code", "docs", "struct", "field", "rel", "find", "projects", "project"}
LOG_MAX_ROWS = 10000

LOG_SQL = """
CREATE TABLE IF NOT EXISTS kb_query_log (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    cmd        TEXT NOT NULL,
    keyword    TEXT,
    hits       INTEGER,
    exit_code  INTEGER DEFAULT 0,
    queried_at TEXT NOT NULL
);
"""


def log_query(cmd, keyword, hits, exit_code=0):
    """落一行查询日志（失败静默——日志绝不影响查询本身）"""
    try:
        LOG_DB.parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(LOG_DB, timeout=5)
        conn.execute(LOG_SQL)
        conn.execute(
            "INSERT INTO kb_query_log(cmd, keyword, hits, exit_code, queried_at) VALUES(?,?,?,?,?)",
            (cmd, (keyword or "")[:200], hits, exit_code, now_str()))
        n = conn.execute("SELECT COUNT(*) FROM kb_query_log").fetchone()[0]
        if n > LOG_MAX_ROWS:
            conn.execute(
                "DELETE FROM kb_query_log WHERE id <= "
                "(SELECT id FROM kb_query_log ORDER BY id DESC LIMIT 1 OFFSET ?)", (LOG_MAX_ROWS - 1,))
        conn.commit()
        conn.close()
    except Exception:
        pass


def run_query_logged(args):
    """执行查询命令：捕获输出统计命中规模，落一行使用日志后原样回放输出。

    命中行 = 输出中的内容行（排除提示💡/标题===/分隔——/未命中（……）/表格分隔线），
    是规模信号而非精确行数；零命中即知识缺口信号。
    """
    buf = io.StringIO()
    old_stdout = sys.stdout
    exit_code = 0
    sys.stdout = buf
    try:
        args.func(args)
    except SystemExit as e:
        exit_code = e.code if isinstance(e.code, int) else (0 if e.code is None else 1)
    finally:
        sys.stdout = old_stdout
    output = buf.getvalue()
    if output:
        old_stdout.write(output)
        old_stdout.flush()
    hits = 0
    for line in output.splitlines():
        s = line.strip()
        if (not s or s.startswith(("💡", "⚠", "ℹ", "✅", "❌", "（", "＝", "——", "==="))
                or re.fullmatch(r"[-\s|:]+", s)):
            continue
        hits += 1
    parts = [str(getattr(args, a, None) or "").strip()
             for a in ("codetype", "keyword", "table", "column", "name", "code", "domain", "type")]
    if args.cmd == "sql":
        parts.append((args.sql or "")[:100])
    keyword = " ".join(p for p in parts if p)[:120]
    log_query(args.cmd, keyword, hits, exit_code)
    if exit_code:
        sys.exit(exit_code)


def cmd_log(args):
    if not LOG_DB.exists():
        out("（尚无查询日志。执行任意查询命令后自动记录，如 kb.py menu 保全）")
        return
    conn = sqlite3.connect(f"file:{LOG_DB}?mode=ro", uri=True)
    conn.row_factory = sqlite3.Row
    total = conn.execute("SELECT COUNT(*) c FROM kb_query_log").fetchone()["c"]
    zero = conn.execute("SELECT COUNT(*) c FROM kb_query_log WHERE hits=0").fetchone()["c"]
    out(f"=== 查询日志（共 {total} 条，零命中 {zero} 条，位于 logs/query-log.db）===")
    rows = conn.execute(
        "SELECT queried_at, cmd, keyword, hits FROM kb_query_log ORDER BY id DESC LIMIT ?",
        (args.limit,)).fetchall()
    print_rows(rows, cols=["queried_at", "cmd", "keyword", "hits"], max_width=60, max_rows=args.limit)
    zk = conn.execute(
        """SELECT keyword, COUNT(*) c FROM kb_query_log WHERE hits=0 AND keyword != ''
           GROUP BY keyword ORDER BY c DESC, keyword LIMIT 10""").fetchall()
    if zk:
        out("\n🎯 零命中关键字 Top（知识缺口信号，考虑固化/补文档）:")
        for r in zk:
            out(f"  {r['keyword']}（{r['c']} 次）")
    conn.close()


# ---------------------------------------------------------------- 入口

def main():
    if sys.stdout and hasattr(sys.stdout, "reconfigure"):
        try:
            sys.stdout.reconfigure(encoding="utf-8")
        except Exception:
            pass
    p = argparse.ArgumentParser(prog="kb.py", description="LIS 知识库 CLI（配置数据 SQLite + 业务文档 MD）",
                               formatter_class=argparse.RawDescriptionHelpFormatter,
                               epilog=__doc__.split("【常用查询】")[-1] if __doc__ else None)
    sub = p.add_subparsers(dest="cmd", required=True)

    sub.add_parser("init", help="初始化 knowledge.db（建元数据表）")

    sp = sub.add_parser("info", help="知识库概览")
    sp.set_defaults(func=cmd_info)

    sp = sub.add_parser("tables", help="配置表清单")
    sp.add_argument("domain", nargs="?", default=None, help="按业务域过滤：通用/出单/保全/理赔")
    sp.set_defaults(func=cmd_tables)

    sp = sub.add_parser("schema", help="表结构 + 字段中文说明")
    sp.add_argument("table", help="表名，如 LDMENU")
    sp.set_defaults(func=cmd_schema)

    sp = sub.add_parser("sql", help="执行只读 SQL（仅 SELECT/WITH）")
    sp.add_argument("sql", help='SQL 语句，如 "SELECT * FROM LDMENU LIMIT 5"')
    sp.add_argument("--max-rows", type=int, default=300)
    sp.set_defaults(func=cmd_sql)

    sp = sub.add_parser("menu", help="查菜单（编号/名称/JSP路径）")
    sp.add_argument("keyword", help="菜单编号、名称关键字或 JSP 路径片段")
    sp.add_argument("--limit", type=int, default=30)
    sp.set_defaults(func=cmd_menu)

    sp = sub.add_parser("menu-tree", help="菜单树（默认列根节点）")
    sp.add_argument("code", nargs="?", default=None, help="根菜单编号，如 1014")
    sp.add_argument("--module", default=None, help="按模块过滤：NBS/POS")
    sp.add_argument("--max-rows", type=int, default=200)
    sp.set_defaults(func=cmd_menu_tree)

    sp = sub.add_parser("task", help="查批处理作业（跨 LDTASK/LDEDORTASK）")
    sp.add_argument("keyword", help="作业编号/名称/类名关键字")
    sp.add_argument("--limit", type=int, default=30)
    sp.set_defaults(func=cmd_task)

    sp = sub.add_parser("iface", help="查接口路由（跨 LDServiceInfo/LPServiceInfo）")
    sp.add_argument("keyword", help="交易码/接口名/处理类关键字")
    sp.add_argument("--limit", type=int, default=30)
    sp.set_defaults(func=cmd_iface)

    sp = sub.add_parser("edor", help="查保全项编码（BQoption 码表）")
    sp.add_argument("keyword", help="保全项编码（如 BM）或中文名关键字")
    sp.add_argument("--limit", type=int, default=30)
    sp.set_defaults(func=cmd_edor)

    sp = sub.add_parser("code", help="通用码表查询")
    sp.add_argument("codetype", help="码型，如 BQoption")
    sp.add_argument("keyword", nargs="?", default=None, help="编码/名称关键字")
    sp.add_argument("--limit", type=int, default=50)
    sp.set_defaults(func=cmd_code)

    sp = sub.add_parser("docs", help="查业务文档索引")
    sp.add_argument("domain", nargs="?", default=None)
    sp.add_argument("type", nargs="?", default=None)
    sp.add_argument("keyword", nargs="?", default=None)
    sp.set_defaults(func=cmd_docs)

    sp = sub.add_parser("struct", help="关键表卡片（表结构图谱：关键字段+双向关联+关联文档；不带表名列清单）")
    sp.add_argument("table", nargs="?", default=None, help="表名，如 LCCont（大小写不敏感）")
    sp.add_argument("--list", action="store_true", help="列出全部已建卡片的表")
    sp.set_defaults(func=cmd_struct)

    sp = sub.add_parser("field", help="字段反查（跨图谱卡片+配置表：某字段出现在哪些表、含义）")
    sp.add_argument("column", help="字段名，如 ContNo / AppFlag（大小写不敏感）")
    sp.set_defaults(func=cmd_field)

    sp = sub.add_parser("rel", help="表关联邻域（顺着外键边跳 N 跳，默认 1 跳）")
    sp.add_argument("table", help="表名，如 LCCont")
    sp.add_argument("--depth", type=int, default=1, help="跳数（默认 1，建议 ≤3）")
    sp.set_defaults(func=cmd_rel)

    sp = sub.add_parser("find", help="全库检索（配置表 + 图谱 + 文档标题 + 文档正文；不含项目/）")
    sp.add_argument("keyword")
    sp.set_defaults(func=cmd_find)

    sp = sub.add_parser("projects", help="项目清单（项目/ 目录，互相独立、与主库隔离）")
    sp.set_defaults(func=cmd_projects)

    sp = sub.add_parser("project", help="项目索引（概览+资料地图+MD 文件树）；project <名> find <关键字> 项目内检索")
    sp.add_argument("name", help="项目名称或别名（支持子串匹配，如 示例项目）")
    sp.add_argument("action", nargs="?", default=None, help="子动作：find")
    sp.add_argument("keyword", nargs="?", default=None, help="find 时的检索关键字")
    sp.set_defaults(func=cmd_project)

    # add / import
    sp = sub.add_parser("add", help="知识补充引导入口")
    sp.add_argument("what", choices=["config", "doc", "domain", "project"])
    sp.add_argument("path", nargs="?", default=None, help="add doc: 文档路径 / add domain: 域名 / add project: 项目名")
    sp.add_argument("--alias", default=None, help="add project: 项目别名，逗号分隔（路由命中用）")
    sp.add_argument("--status", default=None, help="add project: 项目状态（默认 进行中）")
    sp.add_argument("--summary", default=None, help="add project: 一句话摘要")
    sp.add_argument("--file", default=None, help="add config: 数据文件路径 xlsx/txt/tsv/csv")
    sp.add_argument("--table", default=None, help="目标表名（默认从文件名解析）")
    sp.add_argument("--title", default=None, help="表中文名（登记用，默认从文件名解析）")
    sp.add_argument("--domain", default=None, help="业务域：通用/出单/保全/理赔")
    sp.add_argument("--sheet", default=0, help="xlsx 工作表（序号或名称，默认第一个）")
    sp.add_argument("--replace-where", default=None, help="按条件替换已有数据，如 \"SOURCEMODULE='POS'\"（默认全量替换）")
    sp.add_argument("--key-columns", default=None, help="关键列说明（登记用）")
    sp.add_argument("--kind", default=None, choices=["配置表", "码值表"],
                    help="表性质（默认自动识别：含 CODETYPE+CODENAME 列 → 码值表）")
    sp.add_argument("--description", default=None, help="表用途说明（登记用）")
    sp.add_argument("--source-table", default=None, help="生产库源表名（如 ICIS_PRD.LDMENU）")
    sp.set_defaults(func=cmd_add)

    sp = sub.add_parser("import", help="导入配置数据（add config 的底层命令，不同步技能文档）")
    sp.add_argument("--file", required=True)
    sp.add_argument("--table", default=None)
    sp.add_argument("--title", default=None)
    sp.add_argument("--domain", default=None)
    sp.add_argument("--sheet", default=0)
    sp.add_argument("--replace-where", default=None)
    sp.add_argument("--key-columns", default=None)
    sp.add_argument("--kind", default=None, choices=["配置表", "码值表"])
    sp.add_argument("--description", default=None)
    sp.add_argument("--source-table", default=None)
    sp.set_defaults(func=lambda a: do_import(connect_db(), a))

    sp = sub.add_parser("coldoc", help="查看/维护字段中文说明")
    sp.add_argument("table")
    sp.add_argument("column", nargs="?", default=None)
    sp.add_argument("--set", default=None, help="设置说明，如 --set \"菜单编号（主键）\"")
    sp.set_defaults(func=cmd_coldoc)

    sp = sub.add_parser("reindex", help="扫描 业务知识/ 重建文档索引")
    sp.set_defaults(func=cmd_reindex)

    sp = sub.add_parser("sync-refs", help="把登记簿同步进技能参考文档的 AUTO 区块")
    sp.set_defaults(func=cmd_sync_refs)

    sp = sub.add_parser("gen-doc", help="从登记簿生成 docs/数据库结构.md（人可读的库结构文档）")
    sp.set_defaults(func=cmd_gen_doc)

    sp = sub.add_parser("doctor", help="知识库健康检查")
    sp.set_defaults(func=cmd_doctor)

    sp = sub.add_parser("log", help="查询日志（最近 N 条 + 零命中统计）")
    sp.add_argument("limit", nargs="?", type=int, default=30, help="显示条数（默认 30）")
    sp.set_defaults(func=cmd_log)

    args = p.parse_args()
    if args.cmd == "init":
        cmd_init(args)
        return
    if args.cmd in QUERY_CMDS:
        args.func(args)  # Team distribution omits local query logging.
        return
    args.func(args)


if __name__ == "__main__":
    main()
