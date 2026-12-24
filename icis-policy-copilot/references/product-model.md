# 产品配置模型（速查）

## 五层

| 层 | 表 | 作用 |
|---|---|---|
| 产品 | `LMRisk` + `LMRiskApp` | 名称、类型、销售区间、投保年龄、主/附险 |
| 责任 | `LMRiskDuty` + `LMDuty` | 责任、保额/保费算法、期限、单位保额 |
| 缴费/领取 | `LMDutyPay` / `LMDutyGet` + Rela | 缴费计划、领取计划、费率算法 |
| 计划 | `LDPlan` + `LDPlanRisk` + `LDPlanDutyParam` | 计划代码、计划险种、计划要素 |
| 关系/控制 | `LMRiskRela` / `LMRiskComCtrl` / `LMRiskParamsDef` | 附加险、限额、参数白名单 |

## 保额/保费方向（关键标记）

看 `LMDuty.CalMode`：

| CalMode | 含义 | 报文里填 |
|---|---|---|
| `G` | 保额算保费 | `Amnt`，`Prem` 留空 |
| `P` | 保费算保额 | `Prem`，`Amnt` 留空 |
| `O` | 份数算保费 | `Mult`/份数 |
| `I` | 录入保费保额 | 按界面录入 |
| `A` | 自动 | 有 `Amnt` 走 G，有 `Prem` 走 P |

`LMDutyPay.CalCode` 对应 G；`CnterCalCode` 对应 P；`LMDuty.AmntFlag`（1/2/4/NULL）只是辅助标记，不作为唯一判据。

## 销售模式

- `InputMode=1` 按险种：`ProductDetails/Risks/Risk`，每条 Risk 带 `InsuredSeqNo`。
- `InputMode=0` 按计划：`ProductDetails/Plans/PlanCount/Plan/ContPlanCode/ContArea/Risks`，计划内 Risk 不带 `InsuredSeqNo`。

计划选择：
1. 用户指定计划 → 用指定计划；
2. `CalMode=P` → 通常按计划；
3. 计划要素含 `ContPlanType` → 必须按计划（如 PNSR049 AMR1）；
4. 责任默认期限不在 `LMRiskParamsDef` 白名单 → 选一个计划要素合法的计划（如 PNLD021 自动选 64V）；
5. 否则按险种。

## ProductSpec 关键字段

`product`、`mode`、`plan`、`plan_risks`、`plan_params`、`main_risk`、`main_duty`、`cal_mode`、`driver`、`defaults`、`limits`、`allowed`、`riders`。

`driver`：
- `amount`：输入保额；
- `premium`：输入保费；
- `both`：两者都可。

## 本地只存结构与知识

产品数据一律按当前环境（UAT/SIT）实时查 DBX，本地不落快照。本地只有三类文件（均按环境隔离）：

- `data/schema_<env>.db`：核心表的字段结构（`schema_columns`）+ 同步元数据（`meta`），由 `python scripts/policy.py sync` 重建；
- `config/codes_<env>.json`：`LDCode` 码值（`pd_risktype`/`pd_risktype1`/`pd_riskperiod`/`pd_subriskflag`/`pd_calmode`）；
- `config/domains.json`：业务口径 → 表/列/码值（含别名），例如「重疾」= `RiskType=H` + `RiskType1=H1`（疾病保险）。

单产品实时查询会在内存 SQLite 里建 `products`、`plans`、`plan_params`、`duties`、`pay_plans`、`get_plans`、`riders`、`limits`、`params` 九张表（结构见 `scripts/runtime_schema.py`），用完即销毁。
