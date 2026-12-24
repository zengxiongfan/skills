# AGENTS.md — icis-policy-copilot 开发规范

本文件约束后续所有对 icis-policy-copilot 的修改。先读 `references/architecture.md`，再动代码。

## 1. 目标与边界

目标：在招商信诺 ICIS UAT/SIT 做**测试造单**：按产品配置生成 010001 报文，自动重试，直到 `AppFlag=1`；失败可排查规则/核保原因。

硬边界：

- 只碰 UAT/SIT，禁止生产。
- 不修改 BRMS 规则，不伪造影像、健康告知、签名、回访。
- 不直接写核心数据库；SQL 只读。
- 不替代人工核保；流程类失败必须转人工。
- 测试系统允许留下失败单/测试客户，不要求清理。

**页面（`prompt-studio/`）只做「锁定项」的可视化，不是能力清单。**
页面上没有的输入框，不等于技能不支持该字段（例：v1.1 移除计划、v1.8 移除份数，
但 `build_spec` 自动选计划、`policy.py --mult` 造份数单一律照旧）。
增删页面控件属于交互取舍，**不得顺带削减 `scripts/` 的能力**；
判断某项能不能做，看 `SKILL.md` 与 `scripts/`，不看页面。用户也可以不打开页面，
只用一句自然语言（"造个 PNSR049 的单""份数 3 造一张"）让技能全部自行决定。

## 2. 分层与命名

```text
policy.py            CLI 入口
auto_retry.py        造单主循环
preflight.py         发送前预检
people.py            投保人/被保人构造、资产匹配

live_catalog.py      实时产品加载
catalog.py           ProductSpec 编译
coverage.py          产品覆盖 runner（L1 只跑 spec；L2 --create 每类造一张）
runtime_schema.py    内存表 DDL
config/model_schema.json  内存表结构唯一来源
config/queries.json  product/search/rules/metadata SQL

xml_builder.py       010001 XML
core_client.py       SOAP
rule_triage.py       规则/核保排查
asset_store.py       成功资产/诊断
diag.py              warn/fail

# 批量造单（v0.7）
batch.py             批量调度：计划展开/预检/探路单/熔断/四分类报告/续跑
product_notes.py     产品经验库：渐进式读写 data/products/<env>/（get/put/rebuild/verify/reindex）
product_recipes.py   要素配方：从 LCPOL 历史成功单学习；elements() 供 xml_builder 取用
product_sweep.py     全量产品扫描 runner（每产品一单试算，出通过率）
product_audit.py     产品静态体检（只标特征，不下结论）
product_templates.py 生成 references/product-templates.md
```

> **产品配置一律走 `live_catalog`**（按当前环境 UAT/SIT 实时查 DBX，见 v0.4.0 决策）。批量与扫描同样如此，
> 不要为了快而落地产品快照——快照过期会造出看似通过、实际配置已变的假结果。
> `xml_builder` 里读 `product_recipes.get(code)` 拿的是**产品档案**（经验库），不是产品配置，两者别混。

命名规则：

- 用“业务对象_角色”，例如 `product_loader.py`、`product_spec.py`、`table_dictionary.py`。
- 禁止再用 `catalog / runtime / model / domain / store` 这类泛词命名新模块。
- 旧名 `catalog.py`、`live_catalog.py`、`runtime_schema.py`、`model_schema.json` 是历史债；改名前保留兼容 shim，不要一次改炸。
- 业务语言只用“投保人 / 被保人 / 投保人=被保人 / 投保人≠被保人”；禁止“本人单 / 双人单 / 单人口径”。

## 3. SQL 与配置

- **Oracle 业务 SQL 一律放 `config/queries.json`**，按 `product / search / rules / metadata` 分段。
- Python 只做：取 SQL、绑参数、执行、判断、重试、生成 XML、调 SOAP。
- 动态 SQL 只允许拼“白名单 WHERE/limit”，基础 SQL 必须在配置里。
- 本地 SQLite 内部查询（`catalog.py`、`asset_store.py`、`policy.py schema`）可以留在 Python。
- 造完单要核验“这单是什么”（险种/红利/期限/状态），用 `policy show`；**不要现场手写 SQL**。
- 直查 SQL 前先 `policy.py schema <表>` 核列名；`db.query()` 会先跑 `check_sql()`，单表 SQL 引用未知列直接抛 `SqlColumnError`（带“该列属于哪张表”），不会发到 Oracle。
- 新增表/字段前：先 `lis-kb` 查表结构；查不到再 `ALL_TAB_COLUMNS`；**禁止凭通用命名猜 `NAME/SEX/BIRTHDAY`**。
- 产品数据一律按当前环境（UAT/SIT）实时查 DBX，禁止新增 `catalog.db` 快照。
- 数据库访问只走 `scripts/db.py` → `scripts/dbx_client.py`（DBX MCP，读取 `F:\Projects_zsxn\.mcp.json`）；不要引入 `dbq.py`/独立数据库账号/`DBX_DATA_DIR`。

## 4. 结构单一来源

- 内存表结构只改 `config/model_schema.json`；`runtime_schema.py` 只生成 DDL。
- `live_catalog` 写入前必须校验实时查询列与 `model_schema` 一致；漂移直接报错。
- 表结构字典只由 `sync` 生成 `data/schema_<env>.db`；不手工编辑。
- 新表加入 `config/queries.json` 的 `metadata.tables`；新码值类型加入 `metadata.code_types`。
- 运行资产按环境隔离：`data/products/<env>/`、`data/verified/<env>/`、`config/codes_<env>.json`、`data/schema_<env>.db`、`data/successes` 与 `data/diagnostics` 记录带 `env`；禁止跨环境复用经验。

## 5. 锁定字段与重试

- 用户明确给的字段进 `intent["locked"]`：姓名、年龄、性别、保费、保额、产品、计划、日期等。
- 锁定字段绝不自动改；未锁定字段可自动生成/调整。
- 每次重试必须是独立新请求：新 `PrtNo`、新 `TransSeq`、新 XML。
- 同错连续 2 次且无实际进展才熔断；换产品/计划属于进展，应清空同错计数。
- 产品/计划未锁时，遇到“年龄上限/费率缺行/期交年龄限制”应继续换候选，而不是让用户确认年龄。
- 失败输出必须带 `attempt_log`（product、contno、lever、action、error_code）和 `timings`。

## 6. 异常与日志

- 禁止 `except: pass`、静默返回默认值、静默回退旧数据。
- 要么带上下文抛出，要么 `diag.warn()` 后继续。
- 告警写 stderr，不污染 stdout 的 JSON/表格。
- 不把密码写进技能；数据库连接走项目 DBX MCP（只读，scope 与项目三端配置一致），禁止复制 `JdbcUrl.java` 里的账号密码。

## 7. 测试规范

每次改动至少跑：

```powershell
python -m py_compile scripts\*.py
python tests\test_units.py
```

涉及产品查询/造单时再跑：

```powershell
python scripts\policy.py products --category 意外 --limit 3
python scripts\policy.py spec PPLQ025
```

真实 `create` 只允许显式 `--commit`，且一次测试只造一张目标单。

测试会话规则：

- 测试会话禁止修改技能、禁止 git add/commit/tag。
- 发现缺陷只报告：现象、复现步骤、错误码/日志、疑似文件/函数、修复建议。
- 修复在另一个开发会话做；修完再回归。

## 8. 扩展清单

| 要加什么 | 改哪里 | 必须补什么 |
|---|---|---|
| 新产品分类/别名 | `config/domains.json` | `products --category` 验证 |
| 新业务 SQL | `config/queries.json` | 对应 `runtime_schema` 列校验 |
| 新内存表/字段 | `config/model_schema.json` | `runtime_schema` 单测 + live spec |
| 新表结构同步 | `metadata.tables` | `sync` + `schema <表>` |
| 新码值类型 | `metadata.code_types` | `sync` + `codes` |
| 新重试杠杆 | `auto_retry._adjust` + `classify` | 单测 + 至少一个真实失败样本 |
| 新产品覆盖参数规则 | `coverage.py`（`pick_age`/`pick_money`/`choose_plan`） | 单测 + `coverage --dry-run --limit 3` |
| 覆盖矩阵字段/状态 | `config/verified_schema.json` + `coverage.make_entry` | `validate_entry` 单测 + 全量 `coverage` |
| 新环境 | `config/env.json` | 只读连通性 + 一张 create |
| 新 CLI 命令 | `policy.py` | `--help` + README/SKILL |

## 9. 版本与提交

- 每次改动更新 `VERSION`、`CHANGELOG.md`；必要时更新 `SKILL.md`。
- 提交信息用 `fix:` / `feat:` / `refactor:` / `docs:`，版本 tag 与 VERSION 一致。
- 提交前 `git status` 必须干净；运行期资产/诊断/`schema_<env>.db`/`index.db` 不入库。
- 不在真实测试会话中提交；先记录缺陷，再修复、回归、提交。

## 10. 完成定义（Definition of Done）

一个改动算完成，必须同时满足：

1. 代码可编译，单测通过；
2. 相关实时查询/`spec` 通过，无 model/queries 漂移；
3. 涉及 create 的，至少一张真实保单 `AppFlag=1`；
4. 用户锁定字段未被修改；
5. `attempt_log`/`timings` 可审计；
6. `git status` 干净，版本/CHANGELOG/tag 已更新。

## 11. 经验沉淀

技能允许沉淀“已验证经验”，但必须区分四类东西：

| 类型 | 放哪里 | 是否 tracked | 说明 |
|---|---|---|---|
| 产品覆盖矩阵 | `data/verified/<env>/index.jsonl` | 是 | 一行一个 product/plan，含 env/system/schema，机器可读 |
| 产品覆盖 schema | `config/verified_schema.json` | 是 | 字段/状态/原因枚举（`env` 必填） |
| 产品经验库 | `data/products/<env>/<code>.json` + `index.json` | 是 | 按环境隔离：结论/坑/要素配方/人工标记 |
| 成功原始证据 | `data/successes/*.json` | 否 | 完整 XML/响应，运行期资产，带 `env` 过滤复用 |
| 人工经验/坑 | `references/` 或 `notes` 字段 | 是 | 只做说明，不作为硬事实 |

沉淀规则：

1. **只有最终成功才写 `verified`**；失败过程不写成经验。
2. 失败记忆必须走“失败 → 修复 → 最终成功”，记录 `error_code → lever`，不记录未闭环的失败。
3. 不复制完整产品配置；只存最小可复现输入、期望结果、证据路径。
4. 不放真实客户 PII、密码、证件影像。
5. 优先级固定为：**实时产品数据 > 已验证经验 > 失败记忆 > 人工笔记**。冲突以实时数据为准。
6. `index.jsonl` 由 coverage 工具生成，不手工编辑；人工只补 `notes` 或 `references/`。
7. 产品下架、配置变化、技能版本升级后，旧记录标 `stale`，不直接删除。
8. 每条记录必须带 `schema_version`、`env`、`verified_at`、`skill_version`，否则视为无效。

当前 schema 见 `config/verified_schema.json`，字段说明见 `data/verified/README.md`。

## 12. 产品经验库的索引一致性（铁律）

`data/products/<env>/` 是**索引 + 一产品一文件**的渐进式结构（每个环境独立）：

```
data/products/UAT/    或 data/products/SIT/
├── index.json        索引：code → {name, riskType, status, successCount, file}
├── PNSR049.json      单产品档案（结论 / 计划记录 / 坑 / 要素配方 / needDuty / insuAccounts）
└── ...               每个在售产品一个文件，1~3 KB
```

**`index.json` 必须与磁盘上的产品文件始终一致。** 约束：

| 关系 | 要求 |
|---|---|
| 索引里的每个 code | 必须有同名 `<code>.json` |
| 目录里的每个 `<code>.json`（除 index） | 索引里必须有该 code 的条目 |
| 文件内容 | `"product"` 字段必须等于文件名（不含 `.json`） |
| 索引条目 | `name` / `status` / `successCount` 必须与文件内容一致 |

### 哪些操作会破坏索引

**任何**下列操作之后都必须维护索引：新增产品文件、删除产品文件、重命名、修改
文件里的 `status` / `name` / `successCount` / `riskType`。

### 正确做法

| 场景 | 做法 |
|---|---|
| 程序内改产品档案 | 只用 `product_notes.put(code, data)`，它内部同步索引 |
| 手工编辑了某个产品 JSON | `python scripts/product_notes.py verify --fix` |
| 一批产品重新生成 | `rebuild`（内部走 `put`） |
| 新增/删除/重命名文件 | `python scripts/product_notes.py reindex` |

**禁止**：直接读写 `index.json` 却不同步产品文件；绕过 `put()` 手写产品文件后不 reindex。

### 改完必须自查

```bash
python scripts/product_notes.py verify      # 必须输出「[OK] 一致」，退出码 0
```

`rebuild` 结束时会自动跑一次这个自检。

### 为什么不能用 `load()` 全量读

`product_notes.load()` 会读全部 75 个文件（仅供渲染/重建）。热路径一律用
`product_notes.get(code)` / `product_recipes.elements(code)`——只读那一个 1~3 KB 文件（进程内缓存）。
