---
name: dbx-onboard
description: 为新项目初始化 DBX MCP 接入：确认项目需要连接的系统、环境、代码分支、schema 与 DBX 连接，校验只读策略，生成 ZCode / Claude Code / Codex 三端配置、AGENTS/CLAUDE 规则，并做正反向验证。TRIGGER when 用户要求 初始化 DBX、接入 dbx、新项目接 DBX、配置 dbx MCP、DBX 多项目隔离。
metadata:
  short-description: 新项目 DBX MCP 三端接入初始化
---

# DBX Onboard（新项目 DBX 接入初始化）

本技能用于把一个**新项目**安全接入本机 DBX MCP，同时生成 ZCode、Claude Code、Codex 三端项目级配置。

技能目录：`D:\AI\skills\dbx-onboard`

## 第一原则：没有信息就停止

用户没有提供任何初始化信息时，**立即终止**，不调用 `apply`、不写文件、不查库、不猜连接；只输出下面的模板，等用户补充。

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

部分信息时的处理：

| 用户给的信息 | 行为 |
|---|---|
| 什么都没给 | 输出模板并终止 |
| 只给项目根目录 | 只读看项目结构、git 分支、datasource 配置，输出“已识别/待确认”清单；缺的字段继续问 |
| 给了项目根目录 + 环境/连接 | 只读核对 DBX 策略和 schema；输出匹配表待确认 |
| 信息完整 | Phase 0 校验 → 用户确认 → 生成 → 验证 |

## Phase 0 前置门禁（不通过不生成配置）

1. **项目需要连什么库**：来自用户明确说明，或项目已有 `README` / `application*.yml` / `datasource*.yml` / `JdbcUrl.java` / `AGENTS.md` / 已有知识库；没有就询问，不能猜。
2. **环境/分支/schema 对齐**：每个系统、每个环境都要有代码分支、DBX 连接、schema；多环境 schema 名可能相同，环境只能靠连接区分。
3. **DBX 连接已人工创建**：本技能不创建连接、不修改 DBX sqlite、不改策略；只读检查。
4. **策略校验**：每个连接必须 `readOnly=true`、`allowedDatabases` 含目标 schema、访问级别 Read。
5. **分支校验**：只读 `git branch --show-current` / `git status`；目标分支不存在或当前 checkout 不一致要标出，**不要自动切换分支**。

任一条件不满足，停止并输出缺口清单，例如：

```markdown
以下前置条件未满足，暂不生成配置：
| 需求 | DBX 连接 | 策略 | 结果 |
|---|---|---|---|
| 出单-UAT | 未创建 | — | ❌ 请先在 DBX UI 创建 |
| 保全-SIT | 招商信诺-个险-保全-SIT | allowed=CLM | ❌ 需要改为 POS |
```

## Phase 1 生成三端配置

确认 scope 后，生成/更新：

- `<项目根目录>/.mcp.json`（Claude Code）
- `<项目根目录>/.zcode/config.json`（ZCode）
- `<项目根目录>/.codex/config.toml`（Codex）

三处统一写：

```text
DBX_MCP_SCOPE_CONNECTION_IDS = "<本项目连接 ID，英文逗号分隔>"
DBX_MCP_ALLOW_WRITES = "0"
```

优先使用脚本：

```bash
python "D:\AI\skills\dbx-onboard\scripts\dbx_onboard.py" discover
python "D:\AI\skills\dbx-onboard\scripts\dbx_onboard.py" plan --connections "<连接名或ID,...>"
python "D:\AI\skills\dbx-onboard\scripts\dbx_onboard.py" render --project-root "<项目根>" --connections "<连接名或ID,...>"
python "D:\AI\skills\dbx-onboard\scripts\dbx_onboard.py" verify --project-root "<项目根>"
```

`render` 支持：`--trust-codex`（写 `~/.codex/config.toml` 的 projects trust）、`--claude-server-approval`（只预授权 server）、`--git-exclude`、`--dry-run`。

## Phase 2 规则与知识库

- 更新 `AGENTS.md`：写入项目系统/环境/分支/schema 矩阵、DBX 连接表、只读、三处 scope 一致、禁止用户级 dbx、禁止 `DBX_DATA_DIR`、禁止密码、执行清单。
- `CLAUDE.md`：`@AGENTS.md`（或同步内容）。
- 如需要：生成 `XXX知识库/README.md`、`XXX知识库/数据库与Schema映射.md`；其余按项目模板补，不要一次性生成空壳。
- Git 仓库：把 `.mcp.json`、`.zcode/`、`.codex/`、`.claude/settings.local.json`（以及仅本地的知识库）写入 `.git/info/exclude`；不要自动 commit/push。

## Phase 3 验证

- 三份配置解析通过，scope ID 集合完全一致、无重复、无空值；
- `DBX_MCP_ALLOW_WRITES=0`；
- `dbx_list_connections` 只返回本项目连接；
- 每个连接正确 schema `SELECT 1` 成功；错误 schema 返回 `DATABASE_OUT_OF_SCOPE`；
- 用其他项目连接 ID 查询返回 `CONNECTION_OUT_OF_SCOPE`；
- `codex mcp get dbx` / `claude mcp get dbx` 可加载（ZCode 新开会话验证）；
- 配置变更不会热加载，必须新会话/重启客户端。

## 硬规则

1. `DBX_MCP_SCOPE_CONNECTION_IDS` 空值等于不限制，绝对不能空。
2. 多连接只能 ID 列表；`DBX_MCP_SCOPE_CONNECTION_NAME` 只支持单个连接名。
3. 三处 scope 必须完全一致。
4. 只读双重保证：MCP 环境 `DBX_MCP_ALLOW_WRITES=0` + DBX per-connection `readOnly=true` / `allowedDatabases`。
5. 不定义用户级 `dbx`；不用 `codex mcp add`；不直接应用 DBX Codex 页签裸配置。
6. Codex 项目级 `.codex/config.toml` 只在项目被信任后加载。
7. 不复制 `JdbcUrl.java` 等文件里的密码；脚本只输出 id/name/host/port/user/schema。
8. 不修改 DBX sqlite / 不自动改 DBX 策略；策略只走 DBX UI。
9. 环境 schema 同名时，靠连接 ID 区分环境；不能只按 schema 选连接。
10. 不自动切换分支、不自动提交/推送。

## 详细文档

- 目标准则、配置模板、验证步骤、维护流程见 `SOP.md`。
- 配置模板见 `templates/`。
