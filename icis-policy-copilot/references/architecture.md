# 技能结构

## 分层

```text
CLI 入口
  scripts/policy.py
    sync / domains / schema / codes / products / plans / spec / quote / create / trace / diagnose / rule / coverage

造单编排
  scripts/auto_retry.py    主循环、重试、熔断、结果输出
  scripts/preflight.py     发送前年龄/销售期/限额预检
  scripts/people.py        投保人/被保人构造、成功资产年龄匹配
  scripts/policy_params.py 计划/责任要素解析校验（免赔/自负/社保/责任限额/多被保人）

产品覆盖
  scripts/coverage.py      枚举在售主险 + 生成最小合法参数 + 只跑 spec（L1）
                           --create 时按大类各造一张（L2）
  config/verified_schema.json  覆盖矩阵字段/状态/原因枚举
  data/verified/<env>/index.jsonl    覆盖矩阵（由 coverage 生成，tracked）
  data/verified/<env>/l2_summary.json 每类 create 结果（L2）

产品模型
  scripts/live_catalog.py  实时查当前环境（UAT/SIT，经 DBX），装进内存 SQLite
  scripts/catalog.py       从内存表编译 ProductSpec
  scripts/runtime_schema.py 读取 config/model_schema.json，生成内存表 DDL
  config/model_schema.json  内存表结构的唯一来源
  config/queries.json       product/search/rules/metadata 四类 SQL

报文/核心
  scripts/xml_builder.py   010001 XML
  scripts/core_client.py   SOAP
  scripts/rule_triage.py   规则/核保排查（SQL 来自 config/queries.json）

本地数据
  config/env.json          环境、DBX 连接（connection_id/database）与 SOAP 地址
  config/domains.json      业务口径
  config/codes_<env>.json  码值（按环境）
  data/schema_<env>.db     表结构快照（按环境 sync 生成，不入 git）
  data/base_shell.xml      报文壳
  data/index.db            成功资产索引（不入 git）
  data/successes/          成功报文/响应（不入 git）
  data/diagnostics/        失败诊断（不入 git）

公共设施
  scripts/db.py            数据库访问（DBX MCP，只读）
  scripts/dbx_client.py    dbx-mcp.exe stdio 客户端 + 结果解析
  scripts/diag.py          warn/fail，禁止静默回退
  scripts/sql_store.py     统一读取 SQL 配置
  scripts/asset_store.py   成功资产/诊断/repair_index
```

## 边界规则

1. **SQL 不进 Python**：`config/queries.json` 是业务 SQL 唯一来源；Python 只取 SQL、绑参、执行。
2. **内存表结构不进 Python**：`config/model_schema.json` 是唯一来源；`runtime_schema.py` 只生成 DDL，并在写入前校验列。
3. **产品数据不落本地**：每次 `products/plans/spec` 按当前环境实时查 DBX；本地只有结构、码值、口径（均按环境隔离）。
4. **异常不静默**：要么带上下文抛出，要么 `diag.warn()` 后继续；禁止 `except: pass`。
5. **用户锁定字段不改**：姓名、年龄、保费、保额、产品、计划等由 `intent["locked"]` 控制；生成字段可自动调整。
6. **每次尝试独立**：新 `PrtNo`、新 `TransSeq`、新 XML；锁定字段保持不变。
7. **L1 不发 create**：`coverage` 只编译 spec + 本地预检；只有 L2/L3 才发 create，且只有 `AppFlag=1` 才写 `verified`。

## 新增东西改哪里

| 要加什么 | 改哪里 |
|---|---|
| 新产品分类/别名 | `config/domains.json` |
| 新业务 SQL | `config/queries.json` 对应段 |
| 新内存表/字段 | `config/model_schema.json` |
| 新表结构同步 | `config/queries.json` 的 `metadata.tables` |
| 新码值类型 | `config/queries.json` 的 `metadata.code_types` |
| 新重试杠杆 | `auto_retry._adjust` + `classify` |
| 新产品覆盖参数规则 | `coverage.py`（`pick_age`/`pick_money`/`choose_plan`） |
| 覆盖矩阵字段/状态 | `config/verified_schema.json` + `coverage.make_entry` |
| 新环境 | `config/env.json` |
| 新测试 | `tests/` + `tests/test_units.py` |
