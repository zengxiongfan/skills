---
name: icis-policy-copilot
description: 招商信诺个险出单 ICIS（UAT/SIT，不含保全 POSA / 理赔 NCM）承保造单与规则排查。按产品配置生成 010001 报文，自动重试（每次独立新投保单）直到 AppFlag=1；失败时查 LCRULEVERIFYRESULT / WEBJSONTRANSLOG / LCCUWMASTER，把失败分成数据可修复、配置可修复、流程人工、系统异常四类，自动调整 AI 生成字段，只有用户锁定字段才确认。触发词：造单、试算、承保、保单失败、规则拦截、核保不通过、LCRULEVERIFYRESULT、BRMS、010001。
metadata:
  version: 0.8.1
---

# ICIS 承保造单与规则排查

> 后续开发/扩展规范见 [AGENTS.md](AGENTS.md)；模块分层见 [references/architecture.md](references/architecture.md)。

## 1. 这个 Skill 解决什么

**核心不是“生成一次报文”，而是“自动闯关”**：用户只锁少量关键字段，其余（姓名/证件/手机/地址/职业/银行卡/单号等）全部由程序生成；失败后按“字段来源”自动调整，直到承保成功。用户填的字段才需要确认，AI 自己生成的字段随便改。

两条主线，共用一个“产品配置 + 承保”底座：

```text
A. 造单
   产品/计划 + 被保人(性别/年龄) + 保额或保费 + 可选责任
   → ProductSpec（从产品配置表编译）
   → 010001 XML（按险种 / 按计划）
   → 直接承保（TryOrDeal=1 / DealType=3）
   → 失败分类/修复
   → AppFlag=1
   （试算只用于“问保费”，不是造单前置）

B. 排查
   contNo / prtNo
   → LCRULEVERIFYRESULT（不通过规则）
   → WEBJSONTRANSLOG（规则引擎调用台账）
   → LCCUWMASTER（核保结论）
   → LCCont/LCPol（保单状态）
   → 时间线 + 规则清单 + 失败分类 + 修复建议
```

## 2. 不做什么（硬边界）

- **不定义、不修改、不上线 BRMS 规则**。规则本体在 BRMS 管理端，出单侧只消费结果。
- **不伪造**影像资料、健康告知、签名、回访记录。
- **不静默回退**。异常本身就是缺陷：要么带上下文向上抛（`diag.fail`），要么降级并 `diag.warn` 到 stderr；禁止 `except: pass`、禁止悄悄拿默认值/旧快照顶上。实时查询失败、资产损坏、日期非法，都必须让人看见。
- **不碰生产**。只允许 UAT/SIT 地址。
- **不替代人工核保**。流程类失败必须转人工。
- 不直接写核心数据库；只读查询 + 010001 接口。

## 3. 必须记住的 8 个事实

1. **产品不是模板，是配置。**
   `LMRiskApp`（属性/年龄/销售区间）+ `LMRiskDuty`/`LMDuty`（责任/期限）+ `LMDutyPay`/`LMDutyGet`（缴费/领取）+ `LDPlan*`（计划）+ `LMRiskRela`（附加险）+ `LMRiskComCtrl`/`LMRiskParamsDef`（限额/白名单）+ `LMCheckField`/`LMUW`（规则）。
2. **两种销售模式。**
   `InputMode=1` 按险种：`ProductDetails/Risks`；`InputMode=0` 按计划：`ProductDetails/Plans/PlanCount/Plan/ContPlanCode/ContArea/Risks`。
   有计划数据 ≠ 必须按计划；PNSR049 因费率依赖 `ContPlanType` 必须按计划，PNGA001 按险种也能过。
3. **算费和规则是两条链路。**
   算费：`LMDutyPay.CalCode → LMCalMode(Type='P') → RATE_*`。
   规则：UAT `LDSYSVAR.rule_switch=01` → 外部 BRMS（`rule_engine_url`）。
   **不要把“规则引擎接管核保”误解成“LMCalMode 全废了”。**
4. **`LCRULEVERIFYRESULT` 只存不通过规则。**
   表注释是“投核保规则校验不通过结果表”。没记录 ≠ 没调规则；要结合 `WEBJSONTRANSLOG`。
5. **`WEBJSONTRANSLOG` 是调用台账，不是完整报文库。**
   规则引擎链路只写 `SerialNo/TransCode/ContNo/PrtNo/Operator/时间`；完整 JSON 在应用日志里。
6. **核心承保是最终 oracle。**
   试算只算费、不跑核保，不能替代 `TryOrDeal=1`。费率表年龄区间、计划要素、销售日期、BRMS 规则，最终都以 `create` 为准。测试系统里失败单不用清理，直接留痕。
7. **保额算保费 / 保费算保额看 `LMDuty.CalMode`。**
   `G`=保额算保费（用 `LMDutyPay.CalCode`）；`P`=保费算保额（用 `CnterCalCode`）；`O`=份数算保费；`I`=录入保费保额；`A`=自动。`LMDuty.AmntFlag`（1/2/4/NULL）只是辅助标记，不要拿它当唯一判据。
8. **保单只有一张；投保人/被保人是角色，不是保单类型。**
   同一人时 `RelationToAppnt=00`；不同人时按 01/02/03… 填关系。不要用“本人单/双人单”描述业务，只有“投保人=被保人”或“投保人≠被保人”的角色关系。

> 详细产品模型见 [references/product-model.md](references/product-model.md)；规则排查 SQL/分诊见 [references/rule-triage.md](references/rule-triage.md)。

## 4. 环境与数据源

环境配置在 `config/env.json`（多环境结构：`environments` 段每环境一条，顶层 `env` 键指名当前；
`ICIS_ENV` 可运行时覆盖；兼容旧别名 `UAT3`→`UAT`）。本技能只用于 **ZSXN 项目出单 ICIS，UAT/SIT 两套环境**，
**不包含保全 POSA / 理赔 NCM，禁止生产/STG**。

数据库访问统一走项目 **DBX MCP**（读取 `F:\Projects_zsxn\.mcp.json` 的 `dbx` 配置，只读、scope 与项目一致），
不再依赖 `dbq.py`；查询前按环境取 `connection_id`/`database`（schema 均为 `ICIS_PRD`）。完整环境表见
[references/environments.md](references/environments.md)。

| 环境 | DBX 连接 | schema | SOAP 地址 | Web 入口 |
|---|---|---|---|---|
| UAT（原 UAT3） | `招商信诺-个险-出单-UAT`（`41d05f14-…`） | `ICIS_PRD` | `http://10.142.124.246:9080/iCIS/services/WebServiceServer` | `https://icis-uat.test-cignacmb.com/indexlis.jsp` |
| SIT | `招商信诺-个险-出单-SIT`（`f0de7bfd-…`） | `ICIS_PRD` | `http://10.142.124.240:9080/iCIS/services/WebServiceServer` | `https://icis-sit.test-cignacmb.com/indexlis.jsp` |

| 用途 | 地址/表 |
|---|---|
| 人工造单工具 | `http://10.142.152.228:8080/cc-admin/index.html#modules/makepolicy/icisInterface.html`（「地址」下拉即上表） |
| BRMS | `LDSYSVAR.rule_engine_url`（UAT：`http://brms-runner-uat.test-cignacmb.com/brms/fireRule`；SIT 未配置）；**只读结果，不直接调** |
| 产品配置 | `LMRisk`、`LMRiskApp`、`LMRiskDuty`、`LMDuty`、`LMDutyPay`、`LMDutyGet`、`LDPlan*`、`LMRiskRela`、`LMRiskComCtrl`、`LMRiskParamsDef` |
| 规则结果 | `LCRULEVERIFYRESULT`（TYPE=R 规则引擎 / I 核心） |
| 调用台账 | `WEBJSONTRANSLOG`（TransCode=ruleEngineTB/ruleEngineHB） |
| 核保结论 | `LCCUWMASTER`（PassFlag/State/AutoUWFlag）、`LCCUWERROR` |
| 保单状态 | `LCCont`（AppFlag/UWFlag）、`LCPol` |

> 造单提示词工作台（`prompt-studio/index.html`）有「环境」卡：切 UAT/SIT、编辑地址、
> 「复制 env.json」导出多环境配置；提示词带 `- 目标环境：…` 行。执行造单时按提示词里的
> 环境核对 `config/env.json`，未配置 SOAP/连接的环境直接说明缺什么，不猜地址。

## 5. 命令契约（已实现）

> 唯一运行目录：`D:\AI\skills\icis-policy-copilot`（`~/.claude/skills` 整体是该项目录的目录链接）。
> **产品数据只走实时**：`products`/`plans`/`spec`/`create` 每次都按 `config/queries.json` 从当前环境
> （UAT/SIT）DBX 连接实时查，本地不再存产品/计划快照；本地只固化了「表结构 + 码值 + 业务口径映射」
> （`data/schema_<env>.db`、`config/codes_<env>.json`、`config/domains.json`）。实时查询失败会直接报错，
> 不会静默退回旧数据。造单/排查输出带 `source`（env/system/schema/连接/时间）与 `db_audit`。

### 5.0 知识固化在哪

```text
config/domains.json        业务口径（重疾/医疗/年金…）→ 表/列/码值；含别名，是唯一分类来源
config/codes_<env>.json    关键字段码值（pd_risktype / pd_risktype1 / pd_riskperiod / …），按环境由 LDCode 同步
data/schema_<env>.db       22 张核心表 / 794 列的字段结构，按环境生成，不含产品数据
data/products/<env>/       产品经验库（UAT/SIT 隔离）
data/verified/<env>/       产品覆盖矩阵（UAT/SIT 隔离）
```


### 5.1 造单

```bash
# 同步结构知识（表结构 + 码值；不落产品数据，约 4 秒）
python scripts/policy.py sync

# 产品/计划检索（实时；默认只查今天在售，--all 查全部历史）
python scripts/policy.py products --category 重疾
python scripts/policy.py products --category 医疗 --all --limit 500
python scripts/policy.py plans --product PNSR049

# 口径/结构/码值自查（不需要连库）
python scripts/policy.py domains            # 全部业务口径 → 表/列/码值
python scripts/policy.py domains 重疾        # 单个口径
python scripts/policy.py schema LMRiskApp   # 表结构
python scripts/policy.py codes pd_risktype1 # 码值

# 产品配方（不发送）
python scripts/policy.py spec PNSR049 --plan AMR1

# 试算：只用于“问保费”，不是造单前置
python scripts/policy.py quote --product PNSR049 --plan AMR1 --sex 0 --age 39 --amount 100000

# 承保（真实写入；自动闯关到 AppFlag=1）
python scripts/policy.py create --product PNSR049 --plan AMR1 --sex 0 --age 39 --amount 100000 --commit

# 什么都不指定 = 随机造一单（产品/计划/性别/年龄/金额都可随机）
python scripts/policy.py quote --category 医疗
```

### 5.1.2 计费要素、可选责任限额与多人同单（v0.8）

`quote`（TryOrDeal=0 / DealType=0）与 `create`（TryOrDeal=1 / DealType=3）共用同一套 010001
计划/责任报文。命令行显式传入的计费要素进入 `intent["locked"]`，自动重试不得改动；未传入的
保持原有默认行为。所有要素先对照实时 `LDPlanDutyParam` 校验：计划固定值（SureFlag=Y）不能改，
可选值（SureFlag=N）必须在允许列表内，未知责任/要素/非法值直接报错，不静默忽略。

```bash
# 单被保人：核心医疗 046 + 免赔/自负/社保
python scripts/policy.py quote --product PNSR043 --plan CZ2 --sex 0 --age 35 --amount 100000 \
  --date 2026-12-16 --duty PNSR043046 --deductible 10000 --spcopay 1 --social-insu-flag 2

# 可选责任限额：047 疫苗及体检、048 综合牙科（CODE:LIMIT 映射到实时计划限额要素，当前为 AnnuPayLimitMoney）
python scripts/policy.py quote --product PNSR044 --plan CZTX2 --sex 0 --age 35 --amount 100000 \
  --date 2026-12-16 --duty PNSR044046 --duty PNSR044047:2000 --duty PNSR044048:5000 \
  --deductible 0 --spcopay 1 --social-insu-flag 2

# 通用写法：要素用 FACTOR=VALUE（不要与 CODE:LIMIT 混用；spcopay 支持 100%）
python scripts/policy.py quote --product PNSR044 --plan CZTX2 --sex 0 --age 35 --amount 100000 \
  --duty 'PNSR044046:Deductible=0,Spcopay=100%' --social-insu-flag 2

# 同一投保单多被保人：--insured JSON 可重复；每人独立年龄/关系/社保/免赔/责任/限额
python scripts/policy.py quote --product PNSR044 --plan CZTX2 --amount 100000 --date 2026-12-16 \
  --insured '{"sex":0,"age":35,"deductible":0,"spcopay":1,"social_insu_flag":"2","duties":["PNSR044046"]}' \
  --insured '{"sex":0,"age":9,"relation":"03","deductible":10000,"spcopay":1,"social_insu_flag":"1","duties":[{"code":"PNSR044046"},{"code":"PNSR044047","limit":2000}]}'

# 或 JSON 文件：数组，或 {"appnt": {...}, "insureds": [...]}
python scripts/policy.py quote --product PNSR043 --plan CZ2 --amount 100000 --date 2026-12-16 \
  --insureds-file people.json

# 成年投保人不参保（显式投保人），以及精确日龄/年龄边界
python scripts/policy.py quote --product PNSR044 --plan CZTX2 --amount 100000 --date 2026-12-16 \
  --appnt '{"sex":0,"age":40,"name":"成年投保人"}' \
  --insured '{"sex":0,"age":15,"relation":"03","duties":["PNSR044046"]}' \
  --insured '{"sex":0,"age":10,"relation":"03","duties":["PNSR044046"]}'
python scripts/policy.py quote --product PNSR044 --plan CZTX2 --sex 0 --age-days 30 --amount 100000 \
  --date 2026-12-16 --duty PNSR044045 --deductible 0 --spcopay 1 --social-insu-flag 2
```

参数约定：

- `--deductible` → Duty `Deductible`；`--spcopay`（别名 `--scopay`/`--spopay`）→ Duty `Spcopay`
  （小数，或 `100%` 自动转 1）；`--social-insu-flag`（别名 `--social-insu`）→
  `LCInsured/SocialInsuFlag`：`0` 无社保，`1` 有社保按非社保身份投保，`2` 有社保按社保身份投保。
- `--plan-param NAME=VALUE` 可重复，按计划配置作用到支持该要素的已选责任；`ContArea` 走计划级
  `Plan/ContArea`。`--duty CODE` 不写限额；`--duty CODE:LIMIT` 自动取该责任唯一的非固定限额要素；
  `--duty CODE:FACTOR=VALUE[,...]` 显式指定。
- `--insured`/`--insureds-file` 内每人可写：`name/sex/age/age_days/birthday/id_type/id_no/relation`、
  `social_insu_flag`、`deductible`、`spcopay`、`plan_params`、`duties`、`duty_params`、`cont_area`。
  未知字段、空责任、重复责任、非法金额/百分比/社保码直接报错。多人模式下顶层
  `--deductible/--spcopay/--social-insu-flag/--duty/--plan-param` 作为每人默认值（可在 JSON 内覆盖）；
  `--appnt`/`--appnt-file` 或旧 `--appnt-*` 定义另一名投保人。单人的旧参数（`--sex/--age/--birthday` 等）
  与 `--insured/--insureds-file` 互斥。
- 年龄：核心按 `CValiDate`（申请日次日）计算周岁。`--age N` 按 `CValiDate` 反推生日；
  `--age-days N` 精确取 `CValiDate - N 天` 的生日（如 29/30 天）；`--birthday` 与 JSON `birthday`
  直接传日期。产品年龄范围仍由本地预检先拦截/要求确认（如 66 周岁超过 65 上限会返回 `need_confirm`）。
- 责任编码与限额选项来自实时 `LMRiskDuty`/`LDPlanDutyParam`；责任互斥（如 PNSR043/PNSR044
  核心医疗 045/046 二选一）从产品经验库 `dutyRules` 读取，由 `scripts/policy_params.py` 通用校验。

### 5.1.1 产品覆盖 runner（L1 只跑 spec / L2 每类造一张）

```bash
# 预演：列出全部在售主险及生成参数，不写文件
python scripts/policy.py coverage --dry-run
python scripts/policy.py coverage --dry-run --limit 3

# L1 全量：只编译 spec + 本地预检，不发 create、不产生保单
python scripts/policy.py coverage

# 单个产品/大类；中断后重跑会跳过已记录的产品，--force 才重跑
python scripts/policy.py coverage --product PPLQ025 --force
python scripts/policy.py coverage --category 重疾

# L2：每个大类（意外/重疾/医疗/护理/寿险/两全/年金）各 create 一张，AppFlag=1 才写 verified
python scripts/policy.py coverage --create --dry-run          # 预览选品与参数
python scripts/policy.py coverage --create --commit --max-attempts 3
```

输出 `data/verified/<env>/index.jsonl`（一行一个 product/plan，写入前按 `config/verified_schema.json` 校验）、`data/verified/<env>/summary.json`（按大类/失败原因/配置告警）与 `data/verified/<env>/l2_summary.json`（每个大类的 create 结果）。L1 只记 `unverified` / `blocked`；`verified` 只在真实 `create` 拿到 `AppFlag=1` 后写入。L2 用 L1 的同一份 generated input，锁定产品/计划/性别/年龄/金额，**不重新随机、不换产品绕过**。

### 5.2 排查

```bash
# 一张单的完整时间线
python scripts/policy.py trace --cont-no P00025097842
python scripts/policy.py trace --prt-no R1395235142

# 失败分诊（原始 JSON）
python scripts/policy.py diagnose --cont-no P00025097842

# 规则反查（历史样本/文案）
python scripts/policy.py rule ZLPD025188
python scripts/policy.py rule TBNA180351

# 一张单的落库字段（含红利/期限/状态，码值自动翻译）
# 按需查：只在用户追问“这单到底是什么/领取怎么算”或排查时用。
# 造单成功后不要顺手补跑；也不要另写 SQL（直接查库仅限排查场景，且必须先 schema 核列名）
python scripts/policy.py show --cont-no P00025099048
python scripts/policy.py show --prt-no R1540988977 --json
```

## 6. 造单工作流（A）

```text
1. 解析输入
   - 产品：类别/名称/代码；计划：可选
   - 被保人：性别 + 年龄（姓名可选；证件/生日/手机由数据工厂生成）
   - 金额：保额或保费（按 `LMDuty.CalMode`：G=保额算保费、P=保费算保额）
   - 日期：可选；默认取销售区间内合法日期
2. 编译 ProductSpec
   - 产品属性/销售区间/年龄上下限
   - 模式：按险种 or 按计划
   - 险种/责任/期限/缴费/领取
   - 附加险/可选责任
   - 限额/白名单
3. 预检
   - LMRiskComCtrl：保额/保费/份数上下限
   - LMRiskParamsDef：PayIntv/InsuYear/PayEndYear 白名单
   - LMCheckField：产品级规则提示
   - 销售日期：产品/计划区间
4. 生成 XML（通用壳 + ProductDetails）
5. **不做试算**：造单直接发 `TryOrDeal=1 / DealType=3`；试算只保留给“问保费”场景，不作为造单前置
6. 自动闯关：每次用新的 `PrtNo`/`TransSeq`/客户身份/XML 发**独立** `TryOrDeal=1 / DealType=3` 请求，直到 `AppFlag=1`；失败分类/换杠杆，默认最多 8 次；只有用户锁定字段需要确认；失败单不清理，测试系统留数据
7. 自动闯关本身就是承保请求（TryOrDeal=1 / DealType=3），不再二次确认；`create` 只在用户明确要求“造单/承保”时使用
8. 输出：保单号/保费/保额/状态/请求响应留档
9. **成功即返回**：`AppFlag=1`（+ `ResultCode=Y` + `SuccFlg=S`）就是终点。立刻按 §9 报结果，
   不再跑 `show`/`trace`/补查库、不再核验领取时间/字段明细；用户追问细节时再查
```

## 7. 排查工作流（B）

```text
1. 调用台账
   SELECT * FROM WEBJSONTRANSLOG
   WHERE (CONTNO=:contNo OR PRTNO=:prtNo)
     AND TRANSCODE IN ('ruleEngineTB','ruleEngineHB')
   → 是否调了规则引擎、什么时候、成功/失败

2. 规则失败
   SELECT TYPE, RULETYPE, SUBRULETYPE, RISKCODE, UWCODE, CALCODE,
          REMARK, REMARK2, CREATE_TIME
   FROM LCRULEVERIFYRESULT
   WHERE (CONTNO=:contNo OR PRTNO=:prtNo) AND TYPE='R'
   ORDER BY CREATE_TIME;
   → 只返回不通过的规则

3. 核保结论
   SELECT CONTNO, UWNO, PASSFLAG, STATE, AUTOUWFLAG, UWGRADE
   FROM LCCUWMASTER WHERE CONTNO=:contNo ORDER BY UWNO;

4. 保单状态
   SELECT CONTNO, PRTNO, APPFLAG, UWFLAG, PREM, AMNT
   FROM LCCont WHERE CONTNO=:contNo;

5. 分诊
   - 有 R 行 → 规则命中，按第 8 节分类
   - 没 R 行 + 有 ruleEngine Y → 规则通过；查算费/产品/支付/客户
   - 没 R 行 + 没 ruleEngine 行 → 没走到规则引擎；查 rule_switch/更早失败
   - ruleEngine N/超时 → 系统异常；先修系统，不改业务数据
```

## 8. 自动重试引擎（核心）

**这是本 Skill 的核心，不是附属功能。**

定位：用户只锁少量关键输入，其余字段由程序生成；失败后按“字段来源”决定改什么、是否问用户，自动重试到承保成功。

### 8.1 字段来源（决定能不能自动改）

| 来源 | 例子 | 失败时 |
|---|---|---|
| **用户明确填写** | 产品、计划、性别、年龄、保额/保费、生效日期、指定姓名、指定附加险 | **先问用户**，确认后改；不静默改 |
| **AI/程序生成** | 证件号、手机号、邮箱、地址、职业、银行卡、投保单号、订单号、渠道/代理人/活动码 | **自由改**，不用问 |
| **派生** | 生日（由年龄/证件派生）、年龄（由生日派生）、投保人=被保人 | 跟随来源字段一起改 |
| **固定/环境** | `TransType`、`TransCode`、`TransSourceSys`、`SysOperator`、`ManageCom`、URL | 只按环境配置改 |

判定规则：

- 用户填了“姓名” → 用户字段；没填、程序生成 → 生成字段。
- 用户填了“保额 100 万” → 硬约束；用户说“100 万左右” → 可在容差内自动调。
- **用户没提到的字段 = 随机生成，可自由改；包括产品。** “随便造一单” = 产品、计划、性别、年龄、金额、日期都可以随机/切换。
- 用户只给“医疗险”类别 → 产品/计划可在类别内自动换；指定 `PNSR049`（产品编码）= 锁定，不能换。
- 用户没填生效日期 → 自动选销售区间内合法日期；填了具体日期 → 改要问。
- **页面（prompt-studio）只是「锁定项」的可视化，不是能力清单。** 页面上没有的字段（计划、份数、
  投被保人关系、领取要素……）照样支持，由技能自己决定；用户也可能根本不打开页面，只用自然语言
  （"造个 PNSR049 的单""份数 3 造一张"）。判断某项能不能做，看本节和 `scripts/`，
  **不要看页面有没有那个输入框**。页面增减控件属于交互取舍，底层能力不进不退。

### 8.2 失败 → 动作

| 失败 | 判断 | 动作 |
|---|---|---|
| 手机号重复/相似客户 | 生成字段 | 换手机号；仍失败 → 换证件号/姓名（生成字段） |
| 在途保单/未核保通过保单 | 生成字段（客户身份） | 换证件号/手机号/姓名，生成新客户；仍失败 → 换产品/计划或问用户 |
| 保额/保费超限 | 用户字段或生成字段 | 生成/默认：夹到区间；用户明确：问“降到 X 是否继续” |
| 年龄/期限/缴费方式不匹配 | 用户字段或生成字段 | 用户明确：问；未指定/只给范围：自动选合法值 |
| 销售日期区间 | 用户字段或生成字段 | 生成/未指定：自动选区间内日期；用户明确：问 |
| 计划不匹配/费率缺行 | 用户字段或生成字段 | 用户指定计划：问是否换计划；未指定：自动换合法计划 |
| 产品停售 | 用户字段 | 问是否换产品；若只给类别，自动换同类可用产品 |
| 影像资料/健康告知/签名 | 流程约束 | **不伪造**；尝试换不要求该资料的产品/计划/渠道；否则停止并说明 |
| BRMS 超时/非 200/SOAP 异常 | 系统 | 停止并保存诊断（核心可能已收到请求，**不自动重发同一单**）；不改数据 |

核保失败优先看 `LCRULEVERIFYRESULT.CALCODE`：先查 `repair_index` 有没有同产品/同 `CALCODE` 走通过的杠杆；没有才退回文案关键词。`document` 类（影像/提示书/声明/证件留存）直接停，不伪造。

### 8.3 循环

```text
intent = 用户输入（记录字段来源）
for attempt in 1..max_attempts:
    draft = seed_from_assets(intent, attempt)   # 优先用成功报文池 warm start
            or generate_fresh(intent, attempt)  # 没有资产才全新生成
    draft = avoid_failure_memory(draft)         # 避开已知失败值/杠杆
    xml = build(draft)                          # 新 PrtNo/TransSeq/OrderNo
    result = create(xml)                        # 造单默认直接承保；quote 仅为可选报价
    if success:
        save_success_case(intent, attempt_log, draft, xml, result)  # 成功才固化路径
        return success(draft, changes)
    error = classify(result)
    attempt_log.append(error, draft)            # 仅本次运行内记录，不落记忆
    action = plan(error, draft, intent)
    if action.need_user_confirm:
        return ask_user(action)                 # 只对用户字段
    if action.stop:
        return fail_with_diagnosis(attempt_log) # 没成功：写 diagnostics/，不复用
    log(attempt, action, diff)

# 跑完预算仍没成功：不写成功路径记忆；写 diagnostics/ 供排查，不复用
return fail_with_diagnosis(attempt_log)
```

**每次 attempt 都是独立承保请求**：

- 新 `PrtNo`、新 `TransSeq`、新 `OrderNo`；
- 新客户身份（证件号/姓名/手机号等生成字段重新生成）；
- 新 XML、新请求；
- 上一单的保单/客户/报文**不继承、不修改、不复用**；
- 只继承两样东西：**用户锁定的 intent** + **这次要换哪个杠杆**。

默认 `max_attempts=8`（可配 3~20）；同一错误连续 2 次无进展 → 停止并给诊断，避免死循环。

**重试预算不是目标，定位原因才是。** 能确定原因且无法修复时，立即停止并解释，不要为了凑次数继续刷。

### 8.4 成功输出

```text
【已承保】P00025123456
产品：PNSR049 计划 AMR1
保费/保额：1,102.9 / 100,000
自动调整：手机号×2、证件号×1、计划 AMR2→AMR1（生成字段）
用户字段：未改
尝试次数：3
```

如果必须改用户字段：

```text
【需要确认】规则要求保额 ≤ 400,000，你填的是 1,000,000
建议：保额改为 400,000 后重试；是否继续？
```

## 8.5 成功报文池与成功路径记忆（资产化）

### 为什么要有

- 第一次成功承保的报文/数据配方，是产品的**已验证资产**；
- 下次造同一产品/计划，从成功资产 warm start，不从零随机；
- 第一次卡住的点（规则/字段），第二次不能再卡；只在最终成功后固化“失败→调整→成功”的路径；
- 失败单本身不用管（测试系统）；**单独失败不写记忆，只有走通的路径才沉淀**。

### 存储位置（技能本体目录）

```text
skill/
├── SKILL.md
├── scripts/
├── data/
│   ├── index.db              # 成功案例索引 + 修复路径索引
│   ├── successes/            # 成功案例（可复用）
│   │   ├── PNSR049_AMR1_<id>.json
│   │   └── ...
│   └── diagnostics/          # 最终失败诊断（只读排查，不复用）
│       ├── 20261106-103000-PNSR049-failed.json
│       └── ...
└── config/env.json
```

- `successes/`：成功案例 + `attemptLog`（全部失败尝试）+ `winningLevers`，是复用资产。
- `diagnostics/`：最终没成功的运行日志，写进技能本体，但**不参与复用/学习**，只供人排查。
- `index.db`：按 `product + plan + errorCode` 建索引，指向成功案例的修复路径。

### 成功资产存什么

| 字段 | 说明 |
|---|---|
| `assetId` | `product + plan + mode + hash` |
| `product/plan/mode` | 产品、计划、按险种/按计划 |
| `xml` | 成功发送的完整 010001 XML |
| `person/intent` | 生成字段 + 用户锁定字段 |
| `attemptLog` | 全部失败尝试 |
| `winningLevers` | 最终走通的杠杆 |
| `response` | `ContNo/PrtNo/Prem/Amnt/AppFlag/SuccFlg` |
| `syncedAt` | 同步时间，仅追溯；产品发布后配置稳定，不做自动失效 |
| `sourceIntent` | 用户锁定字段，便于匹配 |
| `createdAt/lastUsedAt/successCount` | 排序/淘汰 |

### 复用算法

```text
1. 按 product + plan（或 category）找资产
2. 无资产则走 ProductSpec；有资产则按最近成功/匹配度选
3. 用资产的 plan/terms warm start；用户锁定字段覆盖
4. 生成字段（姓名/证件/手机/银行卡）每次重新生成，不复用旧客户
5. 若 age/amount/term 与资产差异大，回退到 ProductSpec 重新生成
6. 发送前查 repair_index，同 errorCode 优先用 winningLevers
```

### 成功路径记忆（失败只在成功后固化）

- **单次失败不写记忆**；失败只存在本次运行的 `attempt_log` 里。
- 只有最终 `AppFlag=1` 时，才把整条路径写进成功资产：
  - 初始 intent（用户锁定字段）；
  - 每次失败的 `errorCode/message/lever/changedFields`；
  - 最终成功的 draft/XML/response；
  - `winningLevers`（哪几个杠杆最终解决了问题）。
- 下次同产品/同 `errorCode`：查成功路径，优先复用 `winningLevers`；没有成功路径就不瞎猜。
- 最终失败（没成功）：不写学习记忆，只输出诊断；避免把噪音当经验。
- 失败单本身不清理（测试系统），但不进入成功资产。

### 生命周期（简化）

- 产品发布后配置一般稳定；记录 `productVersion/syncedAt` **仅用于追溯**，不做自动失效。
- 新增产品：同步新增资产，不影响已有资产。
- 若某个成功资产试算/承保失败：标记 `needs_review`，回退到 `ProductSpec` 重新生成；历史 `repairPath` 仍保留参考。
- 成功资产越多，“随便造”的优先池越可靠。

## 9. 输出格式（给用户）

默认只报“最终结果 + 自动改了什么”；只有失败/需要确认时才展开时间线和规则。

### 成功

成功判定：`ResultCode=Y` + `SuccFlg=S` + **`AppFlag=1`（真正生效）**。只有 `ResultCode=Y` 但 `AppFlag=0` 不算成功。
拿到 `AppFlag=1` 立即输出、立即收工：不补跑 `show`/`trace`、不手写 SQL 核字段、不回头验证领取时间。用户追问再查。

```text
【已承保】P00025123456（AppFlag=1）
产品：PNSR049 计划 AMR1
保费/保额：1,102.9 / 100,000
自动调整：手机号×2、证件号×1、计划 AMR2→AMR1（均为生成字段）
用户字段：未改
尝试次数：3（3 次独立投保单，前 2 次作废）
```

### 需要确认

```text
【需要确认】规则要求保额 ≤ 400,000，你填的是 1,000,000
建议：保额改为 400,000 后重试；是否继续？
```

### 失败（无法自动修复）

```text
【结论】失败：规则拦截（流程/人工）
【时间线】17:50:23 ruleEngineTB Y；17:50:24 ruleEngineHB Y
【命中规则】ZLPD025188 被保险人存在投保过程中的保单，无法线上承保
【已尝试】换手机号×2、换证件号×2、换姓名×1，仍命中
【建议】等前单结束，或换一个不校验在途保单的产品/场景
【未自动执行】没有伪造任何资料，没有改规则
```

## 10. 当前状态与路线图

> 模块分层、目录职责、新增东西改哪里，见 [references/architecture.md](references/architecture.md)。

### 已实现（基线 v0.6.1，当前 v0.8.0）

- **计划要素与多被保人（v0.8）**：`--deductible/--spcopay/--social-insu-flag/--plan-param`、`--duty CODE[:LIMIT|:FACTOR=VALUE]`、`--insured/--insureds-file/--appnt`；按实时 `LDPlanDutyParam` 校验固定/可选值，按 `dutyRules` 校验 045/046 互斥；XML 支持 `LCInsuredCount>1` 与多人 `Plans/Plan` 各自 `Dutys`；`--age-days`/`CValiDate` 生日推导覆盖 29/30 天与 65/66 周岁边界。
- **只有实时**：`config/queries.json` 的 `product` 9 条参数化 SQL，每次请求查当前环境（UAT/SIT）单产品配置，装进内存 SQLite 后编译；本地不再保存产品/计划快照（v0.3.5 之前的 `data/catalog.db` 已删除）。实时查询失败直接报错，不静默降级。
- **SQL 全部配置化**：`config/queries.json` 分 `product/search/rules/metadata`；`scripts/sql_store.py` 统一读取；Python 只做取 SQL、绑参、执行和编排，不再内嵌业务 SQL。
- **分类固化**：`config/domains.json` 把「重疾=RiskType=H + RiskType1=H1（疾病保险）」这类口径、别名、码值写成配置；码值以 `ICIS_PRD.LDCode` 为准，`config/codes_<env>.json` 按环境同步。新增分类只改 JSON，不改代码。`domains.classify()` 用同一份配置把 `(RiskType, RiskType1)` 反查成口径名。
- **结构固化**：`data/schema_<env>.db` 存 22 张核心表 / 794 个字段（名/类型/长度/可空），含 `LCCont/LCPol/LCAppnt/LCInsured` 及规则排查表；`schema <表>` 直接查；未知表直接报错，不再打印 0 列；`sync` 按当前环境重建。
- **输入角色**：只给投保人或只给被保人时，按同一人处理，不再崩溃或随机换人；生日按当天精确到请求年龄。
- **`scripts/policy.py`**：`sync` / `domains` / `schema` / `codes` / `products` / `plans` / `spec` / `quote` / `create` / `trace` / `diagnose` / `rule` / `coverage`。
- **产品覆盖 runner（L1）**：`coverage` 枚举在售主险、按产品配置生成可复现的最小合法参数、只跑 spec + 本地预检，写 `data/verified/<env>/index.jsonl`（schema 校验）与 `summary.json`；不发 create、不产生保单；支持续跑/`--force`/产品下架标 `stale`。
- **产品覆盖 L2（每类一张）**：`coverage --create --commit` 用 L1 同一份 generated input，在 7 个业务大类各 create 一张，`--max-attempts 3`；只有 `AppFlag=1` 写 `verified`，失败写 `blocked` + `reason`；结果落 `data/verified/<env>/l2_summary.json`。

- **ProductSpec 自动编译**：
  - 用 `LMDuty.CalMode` 判 `G/P/O/I/A`，再决定输入保额还是保费；
  - 自动判按险种/按计划；PNSR049 自动选 `AMR1`，PNLD021 自动选 `64V`；
  - **年金领取时间**：从 `LMDutyGet`/`LMDutyGetRela`/计划要素取 `GetYear/GetYearFlag/GetPeriod/GetPeriodFlag/GetIntv`；
  - **参数白名单**：`InsuYear/PayEndYear/PayIntv/GetYear/GetIntv` 自动夹到合法值；
  - **销售日期**：产品/计划取交集，结束日按不含当日回退一天。
- **自动闯关**：每次新 `PrtNo`/`TransSeq`/客户身份/XML；生成字段自动改；只有用户锁定字段才停；成功判定 `AppFlag=1`。
- **失败处理**：`get_terms` 领取时间杠杆、未锁定产品/计划切换、同一错误连续 2 次熔断、appnt 年龄/日期预检。
- **资产化**：成功案例写 `data/successes/` + `data/index.db`；`latest_success(product, None)` 不再漏计划资产，拿到计划后复用上次金额/保费。
- **实测（直接 create）**：
  - `PPLQ025`：`P00025098027`，`AppFlag=1`，保费 10,000，保额 27,896.8。
  - `PPLQ023/13W` 投保人≠被保人：`P00025098026`，`AppFlag=1`，保费 10,000，保额 9,179.8。
  - `PNGA001`：`P00025098028`，`AppFlag=1`，保费 147。
  - `PNSR049/AMR1`：`P00025098029`，`AppFlag=1`，保费 1,102.9。
  - `P00025097842` trace：`ruleEngineTB/HB` 均 Y，`LCCUWMASTER PassFlag=9`。
- **已知边界**：
  - 过期产品（PMLQ017/PNLQ003）历史生效日仍会触发“保费或保额发生变化，不允许生效”；随机造单应过滤非活跃产品。
  - 成功结果已带姓名/关系/生效日和 `spec_ms`/`last_create_ms`/`total_ms`；过期产品边界仍保留。

### 路线图

| 阶段 | 状态 | 内容 |
|---|---|---|
| **v0.1 只读排查** | 已实现 | `trace` / `diagnose` / `rule` |
| **v0.2 造单 + 成功资产** | 已实现 | `products` / `plans` / `spec` / `create` + 本地产品库；`quote` 仅报价 |
| **v0.3 实时查询 + 自动重试** | 已实现（基础） | `LiveCatalog` SQL 配置化；`get_terms`/产品计划切换/熔断/warm start |
| **v0.4 只存结构+口径** | 已实现 | 删产品快照；`domains.json`/`codes.json`/`schema.db`；分类不再写死在代码 |
| **v0.5 承保/批量** | 已实现 | `create` 跑通；`batch` 落地（计划展开 + 预检 + 探路单 + 熔断 + 四分类报告 + 续跑 + 系统故障退避），20 单实测 100% |
| **v0.6 产品覆盖 L1** | 已实现 | `coverage` 枚举在售主险 + 生成最小合法参数 + 只跑 spec，写 `data/verified/` |
| **v0.6.1 产品覆盖 L2** | 已实现 | 7 个业务大类各 create 一张；`AppFlag=1` 才写 `verified` |
| **v0.6.2 产品覆盖 L3** | 部分 | 逐产品实测已跑（`product_sweep`），75 个在售产品 **71 可造**；结果写 `data/products/` |
| **v0.7 产品经验库 + 批量** | 已实现 | 一产品一文件 + 索引的渐进式经验库；要素配方；`Duty`/`InsuAccounts`/`PayMoney` 报文能力 |
| **v0.8 小前端** | 未开始 | 产品/计划 → 性别/年龄 → 金额 → 试算/承保 |

### 产品覆盖现状（2026-11-16）

| 指标 | 值 |
|---|---|
| 在售产品 | 75 |
| 可造 | **71（94.7%）** |
| 不可造 | 4：`PPLQ010`（停售）、`PVLE013`（投连校验顺序）、`PNSA047`（费率覆盖）、`PMLD024`（待查） |

查询与维护：

```bash
python scripts/product_notes.py list           # 全部产品状态（读索引，不读全库）
python scripts/product_notes.py show PPLP011   # 单产品档案（含配方/坑/证据）
python scripts/product_notes.py verify         # 索引一致性（必须 ✅）
python scripts/product_sweep.py --start 0 --count 75 --tag chk   # 全量重跑基线
```

## 11. 示例对话

**用户**：“用 PNSR049 给 39 岁男性造一单，计划 AMR1，保额 10 万，年交。”

用户只给了：产品、计划、性别、年龄、保额、缴费方式。姓名/证件/手机/地址/职业/银行卡都由程序生成。

**Skill**：
1. `spec PNSR049 AMR1` → 按计划模式；主险 + 3 附加险；保额限额 10 万~40 万；`PayIntv=12`。
2. 第 1 次独立承保请求（新 `PrtNo`/新客户）→ 规则拦截：手机号重复。
   - 手机号是生成字段 → 下一次重新生成手机号。
3. 第 2 次独立承保请求（又一个新 `PrtNo`/新客户）→ 规则拦截：存在在途保单。
   - 证件号/姓名是生成字段 → 下一次换一套身份。
4. 第 3 次独立承保请求（新 `PrtNo`/新客户）→ `ResultCode=Y`、`SuccFlg=S`、`AppFlag=1`。
5. 输出：“已承保 P00025123456（AppFlag=1）；自动调整手机号×2、证件号×1；你填的产品/计划/性别/年龄/保额/年交未改；3 次独立投保单，前 2 次作废。”

**用户**：“这张单为什么被拦？”

**Skill**：
1. `trace` → 规则引擎 TB/HB 都调了；`LCRULEVERIFYRESULT` 有 2 条 R/U。
2. 分类：1 条流程人工、1 条配置可修复。
3. 输出时间线/规则/建议；不自动改数据。

## 12. 维护

- 产品新增/变化：不用同步，实时查；**不要**再往本地塞产品快照。
- 责任互斥/组合规则：写产品经验库 `data/products/<env>/<code>.json` 顶层 `dutyRules`（`codes/min/max`），用 `product_notes.put` 维护索引；`policy_params.py` 通用读取校验，不写死产品编码。产品档案保留键同步在 `product_notes.rebuild`/`product_recipes.save`。
- 新增业务口径（分类/别名/码值）：只改 `config/domains.json`；码值变化跑 `sync` 更新当前环境的 `config/codes_<env>.json`。
- 表结构变化（新增字段/新表）：把表名加进 `scripts/sync_schema.py` 的 `TABLES`，跑 `sync`。
- 异常处理规范：统一用 `scripts/diag.py`；`warn()` 写 stderr 且必须说明降级原因，`fail()` 抛出时带操作名和提示。代码评审看到 `except ...: return 默认值` 一律按缺陷处理。
- 规则文案变化：以 `LCRULEVERIFYRESULT.REMARK` 为准，不硬编码。
- 环境切换：改 `config/env.json` 顶层 `env` 键（或运行时设 `ICIS_ENV=UAT|SIT`），连接 ID/database/SOAP 在 `environments` 段里改；数据库统一走项目 DBX MCP（`dbx.mcp_config` 指向 `F:\Projects_zsxn\.mcp.json`），不再使用 `dbq.py`；禁止生产/STG，未配置连接或 SOAP 的环境会显式报错而不是静默回退。
- 直查 SQL：先 `policy.py schema <表>` 核列名；`db.query()` 的 `check_sql()` 会拦未知列并指出归属表（例：`LCCONT` 没有 `BONUSMAN`/`RISKCODE`，红利字段在 `LCPOL`）。
- 成功资产/诊断目录：`data/successes/`、`data/diagnostics/`（资产带 `env`，按当前环境复用）；索引 `data/index.db`。

## 13. 版本与仓库

唯一源码目录：

```text
D:\AI\skills\icis-policy-copilot
```

`C:\Users\zengx\.claude\skills` 整体是指向 `D:\AI\skills` 的目录链接，因此 `~/.claude/skills/icis-policy-copilot` 就是同一份文件，**只改 `D:\AI\skills\icis-policy-copilot`，不要在别处另建副本**。

版本文件：

- `VERSION`：当前版本，`0.8.1`
- `CHANGELOG.md`：新增/修复/已知缺陷
- `tests/`：回归用例（`TC-001` 年金投保人/被保人不同）
- Git：`D:\AI\skills` 父仓库；本技能目录当前未跟踪

发版流程：

```powershell
cd D:\AI\skills\icis-policy-copilot
git status
# 按项目规则等用户明确指令再 git add / commit；不要自动提交/推送
```

规则：

- 先记缺陷，再修，再回归；不在真实造单过程中静默改代码。
- `data/schema_<env>.db`、`data/index.db`、成功案例/诊断 JSON 是运行期数据，已 `.gitignore`；`schema_<env>.db` 用 `sync` 按环境重建，`config/codes_<env>.json` 与 `config/domains.json` 进版本库。
- 每次发版必须更新 `VERSION` 和 `CHANGELOG.md`。
