## 数据库查询（dbx）

- DBX 连接：<项目名> 共有 <N> 个连接（<系统/环境列表>）；按「系统 + 环境」选连接，不按表名猜。
- 环境/分支/schema/连接映射见 `数据库与Schema映射.md`；环境 schema 同名时，只能靠连接区分。
- 查询时显式传 `database: "<schema>"`，SQL 一律 `SCHEMA.TABLE` 全限定；用户名由 DBX 连接自带，MCP 不传 username。
- 只读：MCP 只做查询；需要改数据只出 SQL，不执行。
- 连接隔离：`.zcode/config.json`（ZCode）、`.mcp.json`（Claude Code）、`.codex/config.toml`（Codex）中的 `DBX_MCP_SCOPE_CONNECTION_IDS` 只放本项目连接 ID；三处必须一致，越界会报 `CONNECTION_OUT_OF_SCOPE`。
- 新增连接/连接 ID 变化时：先改 DBX UI 策略，再同步三处配置和 `数据库与Schema映射.md`。
- Codex 项目级配置只在项目被信任后加载；若 `codex mcp get dbx` 找不到，检查 `~/.codex/config.toml` 是否有 `[projects.'<项目路径>'] trust_level = "trusted"`。
- 禁止用 `DBX_DATA_DIR` 指向其他 dbx 数据目录绕过隔离；不要在用户级 ZCode/Claude/Codex 配置里定义同名 `dbx`。
- 数据类结论必须标注「环境 + 系统 + schema + 时间」；未实测标「未实测」。
- 本次回答调用过 `dbx_execute_query` 时，在回答最下方附「dbx 执行清单」：环境/连接、database、SQL、结果（行数/耗时或错误）；未调用则不附。
