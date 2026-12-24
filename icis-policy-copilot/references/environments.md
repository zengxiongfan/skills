# ICIS 测试环境与访问方式

> 面向 ZSXN 项目：本技能只允许 **出单 ICIS 的 UAT / SIT** 造单与排查。
> **禁止生产环境 / STG**；其他环境（UAT1-8、各验收、预生产等）仅作历史参考，不要发承保请求。
> 原技能里的 `UAT3` / `SIT3` 已对齐为项目名 `UAT` / `SIT`（`ICIS_ENV=UAT3` 仍兼容为 `UAT`）。

## 一、环境 → SOAP / DBX / 页面

| 项目环境 | 原技能名 | SOAP 造单地址 | DBX 连接 | database (schema) | Web 入口 |
|---|---|---|---|---|---|
| **UAT** | UAT3 | `http://10.142.124.246:9080/iCIS/services/WebServiceServer` | `招商信诺-个险-出单-UAT`（`41d05f14-ce7f-47ca-b47f-8819da7c74d5`） | `ICIS_PRD` | `https://icis-uat.test-cignacmb.com/indexlis.jsp` |
| **SIT** | SIT3 | `http://10.142.124.240:9080/iCIS/services/WebServiceServer` | `招商信诺-个险-出单-SIT`（`f0de7bfd-7d9f-450a-bf90-5fed6bd9b564`） | `ICIS_PRD` | `https://icis-sit.test-cignacmb.com/indexlis.jsp` |

- UAT 的库 `icisuat3@10.142.141.165` 与 UAT3 SOAP 配套；SIT 库为 `szcisdb@10.142.141.40`，已由项目 DBX `出单-SIT` 连接纳管，**产品配置读真实 SIT 库**（不再借用 UAT3 数据源）。
- 三个环境 schema 名相同（出单均为 `ICIS_PRD`）；**环境靠 DBX 连接区分，不靠 schema 名**。
- BRMS：UAT 为 `LDSYSVAR.rule_engine_url`（`http://brms-runner-uat.test-cignacmb.com/brms/fireRule`）；SIT 未配置，规则引擎结果通过 DB 查询 `LCRULEVERIFYRESULT` / `WEBJSONTRANSLOG` 获取，**不直接调 BRMS**。

## 二、数据库访问（DBX MCP）

技能不保存数据库密码，也不使用 `dbq.py` / 独立账号：

1. `config/env.json` 每个环境记录 `connection_id`、`connection_name`、`database` 和 `soap_url`；
2. `scripts/db.py` → `scripts/dbx_client.py` 读取项目 `F:\Projects_zsxn\.mcp.json` 的 `mcpServers.dbx`（命令、`DBX_MCP_SCOPE_CONNECTION_IDS`、`DBX_MCP_ALLOW_WRITES=0`），启动 `dbx-mcp.exe` 调只读工具 `dbx_query`；
3. 不在技能里另建连接、不设置 `DBX_DATA_DIR`、不绕过只读策略；`.zcode/config.json`、`.codex/config.toml` 与 `.mcp.json` 的 scope 必须一致。

DBX 连接清单（出单相关 2 个；其余 7 个属于保全/理赔/STG，本技能不使用）：

| 系统 | 环境 | 连接名 | 连接 ID | 只读 |
|---|---|---|---|---|
| 出单 | UAT | `招商信诺-个险-出单-UAT` | `41d05f14-ce7f-47ca-b47f-8819da7c74d5` | 是 |
| 出单 | SIT | `招商信诺-个险-出单-SIT` | `f0de7bfd-7d9f-450a-bf90-5fed6bd9b564` | 是 |

> 项目环境实际还有 STG（出单连接 `455e558d-5bdb-496c-a354-ab1a23198ba2`，分支 `PRD`）；本技能硬边界不纳入，造单/排查只用 UAT/SIT。需要查 STG 时用项目 DBX 规则单独查，不要切本技能环境。

## 三、切换方式

```powershell
# 方式一：改 config/env.json 的顶层 "env"（"UAT" | "SIT"）
# 方式二：不改文件，运行时指定（旧值 UAT3 会自动映射为 UAT）
$env:ICIS_ENV='SIT'; python scripts\policy.py products --category 意外 --limit 3
```

页面「造单提示词工作台」顶部「环境」卡里选 UAT/SIT，会把目标环境写进提示词
（`- 目标环境：UAT（Web 入口 …）`）；导出的 `env.json` 合并进 `config/env.json` 时保留 `dbx`、`data_dir` 等顶层键。

## 四、历史参考：官方造单工具地址下拉（2026-11-18 抓取）

以下仅用于理解地址来源，**不要往这些环境发承保请求**：

| 名称 | SOAP 地址 |
|---|---|
| SIT1 | `http://10.142.142.10:9080/iCIS/services/WebServiceServer` |
| SIT2 | `http://10.142.124.202:9080/iCIS/services/WebServiceServer` |
| SIT3（本技能 SIT） | `http://10.142.124.240:9080/iCIS/services/WebServiceServer` |
| UAT1 | `http://10.142.142.29:9080/iCIS/services/WebServiceServer` |
| UAT2 | `http://10.142.124.248:9080/iCIS/services/WebServiceServer` |
| UAT3（本技能 UAT） | `http://10.142.124.246:9080/iCIS/services/WebServiceServer` |
| UAT4 | `http://10.142.124.249:9080/iCIS/services/WebServiceServer` |
| 预生产 | `http://10.142.124.210:9080/iCIS/services/WebServiceServer`（**不要用**） |

人工造单工具：`http://10.142.152.228:8080/cc-admin/index.html#modules/makepolicy/icisInterface.html`（需账号，账号密码不入库）。
