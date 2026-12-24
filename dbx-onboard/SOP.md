# DBX Onboard SOP

> 目标：让一个新项目在 ZCode / Claude Code / Codex 三端安全接入本机 DBX，只读、按环境隔离，并能复现验证。
> 本 SOP 是 `dbx-onboard` skill 的详细依据；`SKILL.md` 是入口摘要。

## 0. 输入模板（无信息时输出）

```markdown
缺少 DBX 初始化信息，先不生成任何配置。请按下面模板补充（密码不用填，留在 DBX 即可）：

## 1. 项目
- 项目名：
- 项目根目录：

## 2. 系统 / 代码目录
| 系统/模块 | 代码目录（相对项目根） | 说明 |
|---|---|---|
|  |  |  |

## 3. 环境 / 分支 / DBX 连接 / schema
| 系统 | 环境 | 代码分支 | DBX 连接名或连接 ID | schema / 库 |
|---|---|---|---|---|
| 示例：出单 | SIT | master | 招商信诺-个险-出单-SIT | ICIS_PRD |
| 示例：出单 | UAT | UAT | 招商信诺-个险-出单-UAT | ICIS_PRD |
| 示例：出单 | STG | PRD | 招商信诺-个险-出单-STG | ICIS_PRD |

> 连接名或连接 ID 至少给一个；如果连接还没在 DBX 创建，先填计划创建的环境/schema，我输出 DBX 创建清单，不生成配置。
> 各环境目标分支请填清楚；当前 checkout 分支我可以只读检查，但不会替用户猜目标分支。
> schema 可以多个，用逗号分隔。

## 4. 本次初始化范围
- 客户端：ZCode / Claude Code / Codex（默认全部）
- 本次要接入的环境：
- 只读：是（固定）
- 是否生成知识库骨架：是 / 否

## 5. 补充约束（可选）
- 哪些 DBX 连接不要加入：
- 哪些连接还没创建：
- 当前是否允许切换分支：
```

## 1. Phase 0：前置门禁

### 1.1 确认项目需要什么数据库

来源优先级：

1. 用户明确提供（系统 / 环境 / 分支 / 连接名或 ID / schema）；
2. 项目已有文件：
   - `README.md`、`AGENTS.md`、`CLAUDE.md`；
   - `application*.yml`、`bootstrap*.yml`、`datasource*.yml`；
   - `JdbcUrl.java`、`DataSource` 枚举、分库配置；
   - 已有 `知识库/数据库与Schema映射.md`。
3. 以上都没有：直接询问用户，**不得根据项目名或 DBX 里全部连接猜测**。

必须形成“项目档案”：

| 项 | 必填 | 说明 |
|---|---|---|
| 项目名 / 根目录 | 是 | 决定配置写在哪 |
| 系统/模块 + 代码目录 | 是 | 多系统项目要逐个列 |
| 环境列表 | 是 | SIT/UAT/STG 等，按项目实际 |
| 每个系统×环境的代码分支 | 是 | 多仓库分别列；不自动切分支 |
| DBX 连接名或 ID | 是 | 至少一个；可多个 |
| schema/库 | 是 | Oracle schema / MySQL database，可多个 |
| 是否生成知识库 | 否 | 默认不生成，用户可选 |
| 只读 | 固定 | 始终只读 |

### 1.2 只读检查代码分支

对每个 git 仓库执行：

```bash
git -C "<repo>" branch --show-current
git -C "<repo>" status --short
git -C "<repo>" branch -a
```

记录：

- 目标分支是否存在；
- 当前 checkout 是否与目标分支一致；
- 是否有未提交修改（dirty）。

**不要自动切换分支**；如果目标分支缺失、当前不一致，在匹配表中标出，让用户决定。无 git 的项目标“不适用”。

### 1.3 只读检查 DBX 连接与策略

脚本：

```bash
python "D:\AI\skills\dbx-onboard\scripts\dbx_onboard.py" discover
```

读取 `C:\Users\zengx\AppData\Roaming\com.dbx.app\dbx.db`（只读，不读 `connection_secrets`）：

- 连接名、ID、类型、host/port、database、username；
- `readOnly`、`allowedDatabases`、访问级别；
- 不存在/无策略/`readOnly=false`/`allowedDatabases` 为空/不覆盖目标 schema/访问级别非 Read → 判失败。

输出匹配表：

```text
| 系统 | 环境 | 目标分支 | DBX 连接 | 连接 ID | schema | 策略 | 结果 |
|---|---|---|---|---|---|---|---|
| 出单 | SIT | master | 招商信诺-个险-出单-SIT | f0de... | ICIS_PRD | 只读/ICIS_PRD | ✅ |
| 出单 | UAT | UAT | 未创建 | — | ICIS_PRD | — | ❌ 需先在 DBX UI 创建 |
```

出现 ❌ 时：

- 停止，不生成/不修改任何配置；
- 输出 DBX UI 待办：连接名建议、环境、库/SID、schema、只读/数据库范围/访问级别；
- 用户处理完再重新执行 Phase 0。

### 1.4 用户确认 scope

将通过校验的连接 ID 用英文逗号拼成 `DBX_MCP_SCOPE_CONNECTION_IDS`，展示给用户确认：

- 包含的连接数量/名称；
- 不含其他项目连接；
- 将写入的三个文件路径；
- 是否加 Codex trust / Claude server approval / git exclude。

确认后才进入 Phase 1。

## 2. Phase 1：生成三端配置

### 2.1 配置文件

`<root>/.mcp.json`（Claude Code）：

```json
{
  "mcpServers": {
    "dbx": {
      "command": "C:\\Users\\zengx\\.dbx\\bin\\dbx-mcp.exe",
      "args": [],
      "env": {
        "DBX_MCP_SCOPE_CONNECTION_IDS": "<ID1>,<ID2>",
        "DBX_MCP_ALLOW_WRITES": "0"
      }
    }
  }
}
```

`<root>/.zcode/config.json`（ZCode）：

```json
{
  "mcp": {
    "servers": {
      "dbx": {
        "type": "stdio",
        "command": "C:\\Users\\zengx\\.dbx\\bin\\dbx-mcp.exe",
        "args": [],
        "env": {
          "DBX_MCP_SCOPE_CONNECTION_IDS": "<ID1>,<ID2>",
          "DBX_MCP_ALLOW_WRITES": "0"
        }
      }
    }
  }
}
```

`<root>/.codex/config.toml`（Codex）：

```toml
[mcp_servers.dbx]
command = 'C:\Users\zengx\.dbx\bin\dbx-mcp.exe'
args = []
startup_timeout_sec = 60

[mcp_servers.dbx.env]
DBX_MCP_SCOPE_CONNECTION_IDS = "<ID1>,<ID2>"
DBX_MCP_ALLOW_WRITES = "0"
```

脚本生成：

```bash
python "D:\AI\skills\dbx-onboard\scripts\dbx_onboard.py" render \
  --project-root "F:\Projects_new" \
  --connections "招商信诺-个险-出单-SIT,招商信诺-个险-出单-UAT,招商信诺-个险-出单-STG"
```

可选参数：

- `--dry-run`：只打印不写；
- `--trust-codex`：向 `~/.codex/config.toml` 加 `[projects.'<路径>'] trust_level = "trusted"`；
- `--claude-server-approval`：写 `.claude/settings.local.json` 的 `enabledMcpjsonServers: ["dbx"]`（只预授权 server，不放行工具）；
- `--git-exclude`：项目是 git 仓库时写 `.git/info/exclude`。

### 2.2 配置文件注意

- 三处 ID 集合必须完全一致；不要空值。
- 不要写用户级 dbx；不要在 `~/.codex/config.toml` 里加 `mcp_servers.dbx`。
- 不要用 `codex mcp add`（写用户级）。
- DBX Codex 页签只生成 `command`，不含 scope，不能直接应用。
- 原有 `.mcp.json` 可能有别的 server，`render` 只更新 `dbx` 项，不覆盖其他项。

## 3. Phase 2：规则与知识库

### 3.1 `AGENTS.md` 必写内容

- 项目结构、系统/目录。
- 环境 / 分支 / schema / DBX 连接矩阵（每个系统 × 环境）。
- 按「系统 + 环境」选连接；环境 schema 同名时只能靠连接区分。
- 连接隔离：三处 `DBX_MCP_SCOPE_CONNECTION_IDS` 一致；越界 `CONNECTION_OUT_OF_SCOPE`。
- 只读：`DBX_MCP_ALLOW_WRITES=0`；DBX per-connection `readOnly`；需要改数据只出 SQL。
- 不定义用户级 dbx；不用 `DBX_DATA_DIR` 绕过；不抄密码。
- 数据结论标注「环境 + 系统 + schema + 时间」；未实测标「未实测」。
- 调用 `dbx_execute_query` 时附「dbx 执行清单」。

### 3.2 `CLAUDE.md`

```markdown
# <项目名>

@AGENTS.md
```

### 3.3 知识库（可选）

最低限度：

- `XXX知识库/README.md`；
- `XXX知识库/数据库与Schema映射.md`（环境→分支→连接→schema→系统）。

参考现有模板：

- 多服务：`CGIS服务知识库/`；
- 多系统单工作区：`ZSXN知识库/`；
- 单仓多模块：`LIS知识库/`。

知识库若仅本地使用，写入 `.git/info/exclude`，不要提交。

## 4. Phase 3：验证

### 4.1 自动检查

```bash
python "D:\AI\skills\dbx-onboard\scripts\dbx_onboard.py" verify --project-root "<项目根>"
```

检查：

- 三份配置 JSON/TOML 可解析；
- scope ID 集合一致、无重复、无空值；
- `DBX_MCP_ALLOW_WRITES=0`；
- 用配置里的 env 启动 `dbx-mcp.exe`，`dbx_list_connections` 返回的连接 ID 集合等于 scope 集合。

### 4.2 客户端加载

```bash
codex mcp get dbx
claude mcp get dbx
```

- Codex 需要项目 trust，且新开会话加载；
- Claude Code 可能需要批准项目 server；
- ZCode 在项目根目录新开会话验证。

### 4.3 正反向 SQL

通过客户端或直接调 dbx-mcp 验证：

- 每个连接正确 schema `SELECT 1` 成功；
- 错误 schema 返回 `DATABASE_OUT_OF_SCOPE`；
- 其他项目连接 ID 返回 `CONNECTION_OUT_OF_SCOPE`；
- 不要在验证时执行写 SQL。

## 5. 维护

### 新增连接

1. DBX UI 建连接并设置 Read / 只读 / allowedDatabases；
2. 验证正确/错误 schema；
3. 更新三个配置文件 scope（`render`）和 AGENTS/知识库映射；
4. 重载/新开客户端会话。

### 连接删建导致 ID 变化

- 旧 ID 会 `CONNECTION_OUT_OF_SCOPE`（fail-closed，不会误查）；
- 重新 `discover` → `plan` → `render` → `verify`。

### 不要做

- 不修改 `dbx.db`；
- 不自动改 DBX 策略；
- 不复制密码；
- 不自动切换分支；
- 不自动 commit/push；
- 不用 `DBX_DATA_DIR` 绕过隔离。

## 6. 已落地项目参考

| 项目 | scope 数 | 说明 |
|---|---:|---|
| `F:\Projects_zsxn_cgis` | 3 | SIT/UAT/STG 团险；`CGIS服务知识库/` 25 篇 |
| `F:\Projects_zsxn` | 9 | 出单/保全/理赔 × SIT/UAT/STG；`ZSXN知识库/` 10 篇 |
| `F:\Projects_other\LIS` | 27 | 27 个 MySQL 分库；`LIS知识库/` 17 篇，仅本地 |

详细交接见 `F:\Projects_zsxn_cgis\DBX_MCP多项目接入交接.md`。
