# 模式 B：代码后补设计文档（req-detailed-design reference）

> 适用：代码已经开发完，需要按实际 git 代码补一份「系统设计说明书」。
> 产出：**只有正式 docx**；`formal-content.md`、`git-evidence.md`、`diffs/` 是工作文件，不作为交付物。

## 一、启动门禁

触发技能后先确认模式。选择 B 时，必须拿到：

```text
模式：B
需求文档：<docx/doc/pdf 路径>
服务与代码分支：
- <服务名>：<分支名>
- <服务名>：<分支名>
需求提交注释关键字：<如 RCP-10910，多个用逗号分隔>
输出目录：<路径>
```

缺任何一项 → 停下来问，不开始取证。
分支不存在、关键字匹配不到提交 → 停下来报告，不猜。

## 二、流程

```text
B1 取证 → B2 需求映射 → B3 关键实现核查 → B4 写中间稿 → B5 渲染 → B6 交付
```

### B1 代码取证

```bash
python <skill_dir>/scripts/collect_git_evidence.py \
  --workspace <工作区根目录> \
  --services "cgis-web-claim:feature/RCP-10910,cgis-web-policy:feature/RCP-10910" \
  --keyword "RCP-10910" \
  --out <输出目录>/evidence
```

服务多时可用 `--services-file services.json`：

```json
[
  {"name": "cgis-web-claim", "branch": "feature/RCP-10910"},
  {"name": "cgis-web-policy", "branch": "feature/RCP-10910"}
]
```

脚本会：
- 对每个服务 `git fetch` 指定分支，解析 `origin/<branch>` 或本地分支；
- 在该分支上按关键字找提交（`--fixed-strings --grep`）；
- 以最早匹配提交的父提交为 base、分支 head 为 head，导出改动文件；
- 按匹配提交涉及的文件白名单过滤，避免混入无关改动；
- 为每个文件导出 `diffs/<服务>/<文件>.diff`（`-U5`），并按提交导出 `diffs/<服务>/commits/<sha>.diff`；
- 在 `<workspace>/_design_worktrees/<服务>` 建只读 worktree，指向分支 head；
- 输出 `git-evidence.md` / `git-evidence.json`。

门禁：`git-evidence.json` 的 `totals.commits == 0` → 停止，向用户确认关键字/分支。

### B2 需求映射

1. 独立 Excel（.xlsx/.xls）默认直接读取原件，不要求 Markdown 或转换报告。完整分析时逐表核对数据范围和记录数，包含隐藏工作表及隐藏行列，检查合并区域、批注、样式、公式与缓存值及相关图片。分批分析后核对覆盖范围，以工作表名和单元格地址标注来源。工具无法读取的内容须说明。Word/PDF 用 req-doc2md 转需求文档，读 `outline.md`、正文、附件、批注；
2. 逐条需求章节 → 功能模块 → 实际文件/类/方法/SQL/配置表；
3. 读 `git-evidence.md` 和 `diffs/`，确认每条需求落在哪些提交/文件；
4. 产出两张差异表（写在中间稿对应 3.x 的「待确认/实现补充」）：
   - 需求有、代码没做；
   - 代码做了、需求没写。

### B3 关键实现核查

- 接口路径、入参/出参字段：以 Controller / BO / VO 为准；
- 规则条件、码值、开关：以 Service / Mapper / SQL 为准；
- 新表/新字段：以 DDL 为准；
- 配置数据：以 DML 或代码中的 insert/update 为准；
- 关键代码：先从 diff 找到方法/代码块，再在 worktree 里按「类名+方法名+原文行」用 `extract_context.py` 取**分支 head 的最终代码**，不要直接用 diff 的 `+/-` 行。

```bash
python <skill_dir>/scripts/extract_context.py \
  --file <worktree>/<路径> --anchor "<方法名或原文片段>" --before 3 --after 12
```

`extract_context.py` 输出的代码带行号；写进 `formal-content.md` 前用 `strip_code_linenos.py` 去掉行号列：

```bash
python <skill_dir>/scripts/strip_code_linenos.py 素材.md -o 无行号素材.md
```

### B4 写中间稿

按 `references/formal-template-contract.md` 写 `formal-content.md`：

- 3.x：功能位置/范围、功能简述（按实际实现）、业务规则、前端修改、后端修改、关键代码、数据库变更、待确认；
- 6.1：新增字段 / 新增表，列顺序固定；全量字段用 `build_table_dict.py` 从 DDL 生成；
- 6.2：通用配置表写法，`配置说明` + `表名：` + 实际配置数据；没有写“无。”。

DDL 辅助：

```bash
python <skill_dir>/scripts/build_table_dict.py --ddl <DDL文件或目录> --out <输出目录>/tables --markdown
```

### B5 渲染

```bash
python <skill_dir>/scripts/render_formal_design.py \
  --content <输出目录>/formal-content.md \
  --out "<输出目录>/系统设计文档-<需求号>-<需求名>.docx" \
  --req-no <需求号> --req-name "<需求名>" \
  --version V1.0 --author "<设计人>" --date <YYYY-MM-DD>
```

### B6 交付

只交付 docx。回复用户时给：
- docx 路径；
- 覆盖的服务/分支/提交数；
- 需求与实现的差异条数（重要的已在 3.x 内写明）；
- 未取证到的部分（如手工配置、外部服务）及需确认事项。

## 三、代码片段规则

1. 一段代码只对应一个文件/类/方法；代码前写清来源。
2. 只贴关键实现，单块建议 ≤50 行；不要整文件。
3. 用分支 head 的最终代码，不用 diff 的 `+/-`。
4. 不贴行号；不贴与需求无关的既有代码。
5. 代码块语言：java / xml / javascript / html / sql / properties / json。

## 四、6.1 / 6.2 取证规则

### 6.1

- 新增表：从 DDL `CREATE TABLE` 取全量字段，类型带长度，主键标 `主键 (PK)`；
- 新增字段：已有表全量字段 + 新字段；新字段从 `ALTER TABLE ADD` 或实体/Mapper diff 识别，备注写“本次新增字段”；
- 找不到完整表结构：只列变更字段，备注“完整表结构待补”，并写进 3.x 待确认。

### 6.2

- 在 gis-sql 或代码 diff 中找配置表 insert/update；
- 每个配置项写：业务用途 + 配置说明 + 表名 + 实际数据；
- 表名和列不限定，LDCODE / LDMaxNo / LDDATADICTIONARY 只是常见例子；
- 配置数据不在 git（手工配置）→ 写进 3.x 待确认，不臆造。

## 五、失败处理

| 现象 | 处理 |
|---|---|
| 服务目录不存在 | 停止，向用户确认工作区/服务名 |
| 分支不存在 | 停止，列出本地/远程分支让用户选 |
| 关键字匹配 0 个提交 | 停止，确认关键字是否在提交说明里 |
| worktree 创建失败 | 仍继续，用 `git show <head>:<path>` 读取文件，并在报告注明 |
| DDL/DML 不在 git | 向用户要脚本，或在 6.1/6.2 标“待补” |
| 需求文档缺失 | 停止；3.x 没有需求依据 |
| 代码与需求冲突 | 按实际代码写，同时在 3.x 待确认写明冲突 |

## 六、输出目录建议

```text
<输出目录>/
├── 系统设计文档-<需求号>-<需求名>.docx   # 唯一交付物
├── formal-content.md                     # 工作文件，可重渲染
└── evidence/
    ├── git-evidence.md
    ├── git-evidence.json
    ├── diffs/<服务>/<文件>.diff
    └── tables/<TABLE>.json / .md         # 可选
```
