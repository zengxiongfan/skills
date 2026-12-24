---
name: lis-kb
description: 检索 LIS 出单、保全、理赔的离线菜单、码表、接口、批处理、表关系和业务流程，辅助定位源码和维护知识卡片。指定环境的实时数据按项目规则查询。
metadata:
  short-description: LIS 系统知识库（配置数据+业务知识+关键表图谱）
---

# LIS 知识库（lis-kb）

从任务目录用 `python "<技能目录>/scripts/kb.py" <命令>` 检索。下文省略脚本绝对路径。分发包内含离线 SQLite、业务文档和表结构卡片。

## 与项目协作

- ZSXN 项目按 `AGENTS.md` 和 `ZSXN知识库/` 定位系统与环境，按需在此查菜单、码表、接口、类名和表关系。快照含历史 UAT3 资料，不能据此判断 SIT、UAT 或 STG 的现状。未命中也不能证明功能不存在。
- 业务逻辑和字段拼写核对目标分支源码。需要查库时先读 `ZSXN知识库/数据库与Schema映射.md`，按项目规则通过 DBX MCP 只读查询。目标明确时可直接按项目规则查库，其他工作区服从各自的数据库访问规则。
- `lis-ui` 直接使用当前账号的实时菜单。离线知识仅提供线索，不影响浏览器启动和操作。
- 按保全业务名称找测试数据时，可用 `kb.py code BQoption 银行` 查候选编码。变更银行账号有 PC、YH 两个候选，结合渠道和源码确认适用编码、状态限制及在途规则，再通过目标环境的 DBX 查询最少必要字段。

## 知识库位置

根目录：`本技能目录（lis-kb）`

- `knowledge.db` — SQLite：配置数据表 + 元数据登记（表清单/字段中文说明/文档索引/图谱三表）
- `业务知识/` — MD 业务文档（带 frontmatter 元数据）
- `表结构/` — 关键表卡片（每表一篇：关键字段+表关联+码表证据，图谱的唯一源）
- `项目/` — 多项目资料（每项目独立目录：PROJECT.md 索引 + _规则.md + 任意资料，与主库完全隔离）
- `scripts/kb.py` — 唯一查询与维护 CLI（下述所有命令）

## 系统术语速查（判断业务域/找源码必读）

<!-- AUTO:SYSPATH -->
| 系统 | 常见别名/代号 | 源码路径 | schema 前缀 | 菜单模块码 |
|---|---|---|---|---|
| 出单 | **核心系统**、核心、ICIS、CIIS、NBS | `config/sources.json → 出单` | `ICIS_PRD.` | NBS |
| 保全 | POSA、POS | `config/sources.json → 保全` | `POS.` | POS |
| 理赔 | NCM、CLM | `config/sources.json → 理赔` | `CLM.` | NCM |

> 表归属按项目映射和目标环境核实。离线登记的源表仅供定位。
<!-- /AUTO:SYSPATH -->

> 源码根见 `config/sources.json`。出单和保全页面位于仓库的 `ui/`，理赔页面位于 `ncm-main/NCM/ui/`。其他项目使用前核实源码路径。

## 使用流程（渐进式，不要一次读全部）

**第 1 步：判断业务域，只读对应的参考文件**（不要把 references 全读一遍）：

<!-- AUTO:DOMAINS -->
| 业务域 | 参考文件（相对本技能目录） | 说明 |
|---|---|---|
| 通用 | references\通用.md | 跨域系统架构、表结构、开发规范 |
| 出单 | references\出单.md | 核保/团单/报表等出单配置与知识 |
| 保全 | references\保全.md | 保全项/批处理/接口等保全配置与知识 |
| 理赔 | references\理赔.md | 理赔配置与知识 |
<!-- /AUTO:DOMAINS -->

维护知识库（导入数据/加文档/加表卡片/新域）→ 只读 `references\维护.md`。

**第 2 步：按参考文件的指引用 kb.py 窄查询**（命令都从知识库根目录运行，也可在任务目录使用脚本的绝对路径）：

```bash
python scripts/kb.py info                 # 概览：有哪些表/文档/图谱
python scripts/kb.py tables [域]           # 配置表清单（含关键列说明）
python scripts/kb.py schema LDMENU        # 已导入配置数据表的列结构 + 每列中文含义
python scripts/kb.py struct LCCont        # 关键表卡片：关键字段+双向关联+关联文档（表结构/ 图谱）
python scripts/kb.py struct --list        # 图谱已收录哪些表（覆盖面）
python scripts/kb.py field ContNo         # 字段反查：该字段出现在哪些表、含义（图谱+配置表）
python scripts/kb.py rel LCCont --depth 2 # 表关联邻域：顺着外键边跳 N 跳
python scripts/kb.py menu <关键字>         # 查菜单（编号/名称/JSP路径；归属模块看 SOURCEMODULE → 对应系统源码）
python scripts/kb.py menu-tree <编号>     # 菜单树展开
python scripts/kb.py task <关键字>         # 查批处理作业（跨出单/保全两表）
python scripts/kb.py iface <关键字>        # 查接口路由（交易码→处理类）
python scripts/kb.py edor <编码>           # 查保全项（如 edor BM）
python scripts/kb.py code BQoption <关键字> # 查码表
python scripts/kb.py docs [域] [类型] [关键字] # 查业务文档索引（标题/摘要/路径）
python scripts/kb.py find <关键字>          # 全库检索（配置表+图谱+文档标题+文档正文）
python scripts/kb.py sql "SELECT ..."      # 任意只读查询（仅 SELECT/WITH）
```

**查表结构时 struct 与 schema 的分工**：`struct <表名>` = 业务关键表卡片（图谱节点，含码表证据与值域）；`schema <表名>` = 已导入配置数据表的列清单（LDMENU/LDTASK 等）。需要实际列定义时按项目规则使用 DBX 的表结构查询。

**第 3 步：需要深读文档时**，先用 `docs` 拿到路径，再只读那一篇 MD（不要整目录读）。

## 项目资料（提到具体项目名时走这里）

知识库 `项目/` 目录管理多个**互相独立**的项目（需求/设计/纪要等任意资料），与主库完全隔离：项目资料不进 knowledge.db、不进主库索引，主库命令（find/docs/reindex）也不搜项目目录。**维护项目资料的一切写操作限定在 `项目/<项目名>/` 内，永远不碰知识库其他文件。** MD 是项目资料唯一维护格式；源文件（docx/xlsx/pdf）只是原始材料，维护前按项目规则用 req-doc2md 技能转成同目录同名 `.md`。

本分发包不含项目资料。按获授权的知识库运行 `python scripts/kb.py projects` 获取实际清单。

**渐进式**：

1. 用户提到项目名/别名 → 查询授权知识库的项目清单
2. `python scripts/kb.py project <名称或别名>` → 项目索引：概览 + 资料地图 + MD 文件树（一次拿到项目全貌）
3. 需要写/改/转资料 → 先读 `项目/<项目名>/_规则.md`（本项目专属维护规则）
4. 按文件树/资料地图的绝对路径只读需要的那几篇；项目内检索：`python scripts/kb.py project <名> find <关键字>`

新建项目、资料沉淀与 req-doc2md 转换的完整流程 → 读 `references\项目.md`。
