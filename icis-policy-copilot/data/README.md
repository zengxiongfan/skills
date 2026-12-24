# data 目录说明

运行期生成的数据大多不进版本库（见 `.gitignore`）；规则：**所有运行资产按环境隔离**（UAT / SIT）。

| 文件/目录 | 说明 | 是否入库 | 重建方式 |
|---|---|---|---|
| `base_shell.xml` | 010001 报文壳 | 是 | 人工维护 |
| `schema_<env>.db` | 表结构快照（22 表 / 794 列，按环境） | 否 | `python scripts/policy.py sync`（当前环境） |
| `index.db` | 成功案例/修复路径索引（带 `env` 列） | 否 | 首次成功承保时自动创建/迁移 |
| `successes/*.json` | 成功案例资产（带 `env`，只复用当前环境） | 否 | 成功承保时自动写入 |
| `diagnostics/*.json` | 最终失败诊断（带 `env`） | 否 | 最终失败时自动写入 |
| `verified/<env>/index.jsonl` | 产品覆盖矩阵（一行一个 product/plan） | 是 | `python scripts/policy.py coverage` |
| `verified/<env>/summary.json` | 最近一次覆盖运行汇总 | 是 | 同上 |
| `verified/<env>/l2_summary.json` | 每个大类的 create 结果（L2） | 是 | `python scripts/policy.py coverage --create --commit` |
| `products/<env>/` | 产品经验库（每个环境独立） | 是 | `product_notes.py` |
| `config/codes_<env>.json`（在 config 下） | 关键字段码值（按环境） | 是 | `python scripts/policy.py sync` |

当前环境由 `config/env.json` 顶层 `env`（或 `ICIS_ENV`）决定；历史 UAT3 资产已迁移标记为 `UAT`
（`data/products/UAT/`、`data/verified/UAT/`、schema/codes 的 `_uat` 文件、成功/诊断 JSON 的 `env` 字段）。

`catalog.db` 已删除：产品数据一律按当前环境实时查 DBX，本地只保留结构（`schema_<env>.db`）、
码值（`config/codes_<env>.json`）和口径（`config/domains.json`）。

### 产品经验库 `products/<env>/`

| 文件/目录 | 说明 | 是否入库 | 重建方式 |
|---|---|---|---|
| `products/<env>/index.json` | 产品索引（code → 名称/状态/计数/文件名） | 是 | `product_notes.py rebuild` / `reindex` |
| `products/<env>/<code>.json` | 单产品档案：结论/坑/要素配方/`needDuty`/`insuAccounts`，1~3 KB | 是 | `product_notes.py rebuild` |

渐进式加载：取单个产品只读它自己那个文件（进程内缓存），**不要**用 `load()` 全量读。

索引一致性是铁律（见 `AGENTS.md` 第 12 章）：任何增删改产品文件之后，
跑 `python scripts/product_notes.py verify`，必须输出「[OK] 一致」。
