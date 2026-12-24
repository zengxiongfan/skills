# 造单业务规则（跨产品，长期有效）

> 这里记的是「所有产品都适用」的规则。单产品的结论在 `product-profiles.md`，
> 单产品的要素配方在 `data/product_recipes.json`。

## 1. 报文要素的层级：责任层 vs 险种层

**这是最容易踩的一条。**

| 要素 | 该放哪 | 放错的表现 |
|---|---|---|
| `InsuYear` / `InsuYearFlag`（保险期间） | **`Risk/Dutys/Duty` 内** | 「必须录入保险期间!」 |
| `PayEndYear` / `PayEndYearFlag`（缴费终止年期） | **`Duty` 内** | 「必须录入缴费终止年期标志!」「必须录入缴费终止年期单位!」 |
| `PayIntv`（缴费方式） | `Duty` 内与 `Risk` 层都要有 | 缴费方式不被采纳 |
| `Amnt` / `Prem` / `Mult` | `Duty` 内 | 责任层算不出金额 |
| `GetYear` / `GetPeriod` / `GetStartType` | `Risk` 层 | 年金给付算不出 |

结论：**一旦报文里带了 `Duty`，期间和缴费就必须在 `Duty` 里再写一遍**，只放 `Risk` 层不生效。

## 2. 责任明细（`Duty`）：带不带与「可选性」无关，只能实测

一开始以为「全可选责任（ChoFlag 全是 C）才需要带 Duty」——**这个判断是错的**。实测三种情况都存在：

| 产品 | 责任配置 | 不带 Duty | 带 Duty | 结论 |
|---|---|---|---|---|
| PNSA044 | 全 C（11 个） | `ResultMsg="null"` | 成功 | **必须带** |
| PNLD028 | 全 C（4 个） | 成功 | 失败 | **不要带** |
| PNSR047 | 有 M（2 个 M + 2 个 C） | 保费计算失败 | 成功，`prem=2736.66` 与历史一致 | **必须带** |

所以：

1. **不能用 `ChoFlag` 推断**，`needDuty` 只能靠实测回填到 `data/product_recipes.json`；
2. 默认 `needDuty=false`（保持既有产品行为不变），只有显式标记的才带 Duty；
3. 「原来能造、加了 Duty 反而失败」和「原来失败、加了 Duty 就成功」两种情况都会出现，**改这块必须全量回归**。

带 Duty 时取第一个责任，字段：`DutyCode`、`Amnt`、`Mult`、`InsuYear`、`InsuYearFlag`、`PayEndYear`、`PayEndYearFlag`、`PayIntv`。
**期间和缴费必须写在 `Duty` 里**（见 §1），只放 `Risk` 层不生效。

## 3. 计划不是必需品

造单本质是**参数组装**，不是「必须先有计划」。

| 场景 | 处理 |
|---|---|
| 核心报「产品须以计划投保」但本地/核心都没有该产品的计划配置 | 改成带责任明细走险种模式，多数能造出来（PNLD022、PRLW020 已验证） |
| 核心报「此产品不可按计划方式投保」 | 配方 `forceRisk=true`，`catalog.build_spec` 忽略一切计划启发式 |
| 有计划且计划要素是本产品的权威来源 | 正常走计划模式 |

`forceRisk` 只解决"模式选错"，不解决"模式对了但字段不全"。

## 4. 要素取值顺序

```text
intent 显式指定  >  配方 elements（LCPOL 最近成功单）  >  计划要素 plan_params  >  spec.defaults
```

`spec.defaults` 由产品配置推导，**对年金/领取类产品经常是错的**
（PPLQ025 推导出 `InsuYear=150/A`，历史成功单是 `10/Y`）。配方是纠偏手段。

配方的 `elements` 取**最近一张成功单**而不是各列众数——按列取众数会拼出不存在的组合
（例如把趸交的 `PayIntv=0` 和期交的 `PayEndYear=3` 拼在一起）。

## 5. 失败分层：先定位在哪一层，再决定怎么修

核心的失败有四个层次，**误判层会白折腾**：

| 层 | 判据 | 典型错误 | 处置 |
|---|---|---|---|
| L0 报文/环境 | SOAP 异常、连接失败 | 超时、5xx | 退避重试，不算产品问题 |
| L1 报文解析/字段校验 | `WEBJSONTRANSLOG` **零记录**、`LCRULEVERIFYRESULT` 零记录、`LCPOL` 无记录 | `ResultMsg="null"`、`必须录入…` | 补要素/责任明细 |
| L2 规则引擎 | `WEBJSONTRANSLOG` 有 `ruleEngineTB/HB` 且 `RESULTCODE=N`；`LCRULEVERIFYRESULT` 有 `TYPE='R'` | 手机号重复、在途保单、影像未传 | 按 `CALCODE` 走 `repair_index` 换杠杆 |
| L3 核保 | `LCCUWMASTER` 有结论 | 核保规则拦截 | 查核保结论 |

**判断口诀**：三张表（`WEBJSONTRANSLOG`、`LCRULEVERIFYRESULT`、`LCCUWMASTER`）全空 → 问题在 L1，别去查规则。

## 6. `ResultMsg="null"` 怎么读

核心内部抛异常时，Java 会把 `null` 序列化成字符串 `"null"`，所以报文里是 `<ResultMsg>null</ResultMsg>`。
这**不是**规则拦截，是字段/对象组装阶段就崩了，且不会告诉你哪个字段错。

排查顺序：

1. 先看有没有带 `Duty`（全可选责任产品必查）
2. 再看 `Duty` 里有没有 `InsuYear`/`InsuYearFlag`
3. 最后才是其他要素

## 7. 参数权威来自核心，本地快照只是缓存

`data/catalog.db` 是加速用的本地快照，缺数据时**不能用默认值硬拼**：

| 缺什么 | 硬拼的后果 |
|---|---|
| `limits` 无记录 | 送默认保额撞限额（PNSR050 核心也没有限额配置，属环境缺失） |
| `plans` 为 0 | 误参保单模式，核心报「须以计划投保」 |
| `plan_params` 缺失 | 期间/缴费推导错，算费失败 |

已知的产品级数据缺口要记在经验库里，而不是靠运行时瞎猜。

## 8. 参数完整性：年龄、性别、金额缺一不可

费率表按 `InsuYear`/`PayEndYear`/`PayIntv`/`Age`/`Sex`/`ContPlanType` 等因子过滤。
**少给一个维度就等于查不到费率行**，核心只会回一句笼统的「保费计算失败」或「给付金额计算失败」。

实测教训（PPLP011，315 张成功单却造不出）：

| 参数组合 | 结果 |
|---|---|
| `prem=50000, age=27`（配方中位数） | 给付金额计算失败 |
| `prem=10000, age=40, sex=0`（缺性别） | 给付金额计算失败 |
| `prem=10000, age=40, sex=1`（对齐最近成功单） | **成功，保额 2228.15 与历史一致** |

结论：

1. **配方参数取「最近一张成功单」**，不取各列中位数——中位数会落在不可用的组合上。
2. **性别必须一起带上**，批量/sweep 里 `sex` 硬编码默认值会静默制造失败。
3. 报「算费失败」时，先核对 `Age/Sex/期间/金额` 四件套是否与某张历史成功单对齐，再怀疑报文结构。

## 9. 试算（quote）与承保（create）的校验不同——别用试算验证批量能力

`TryOrDeal=0`（quote）/ `TryOrDeal=1`（create）走的校验**不是同一套**。

2026-11-16 踩的实例：为了让投连险账户金额能对上，把报文改成"没有保费就清空 `TempFee/PayMoney`"。

| 场景 | 结果 |
|---|---|
| 全量 75 产品 sweep（**quote**） | 71/75 正常，零回归 ✅ |
| 20 单批量（**create**） | 探路单直接失败：`收款金额不能为空！` ❌ |

**quote 不校验 `TempFee/PayMoney`，create 校验。** 这类字段级的必填差异只会在真实承保时暴露。

规则：

1. **批量能力的验收必须用 `create` 跑真实批次**，不能只看 `sweep`（quote）的通过率；
2. `PayMoney` 的处理：按保费驱动用实际保费，按保额驱动**保留模板值不要清空**；
3. 修改任何"字段级"逻辑后，至少补一次小批量 create（3~5 单）再宣布完成。

### 2026-11-16 的 20 单实测基线

| 指标 | 值 |
|---|---|
| 产品 | PNSR049/AMR1（保额 10 万/20 万，年龄 28~48，性别 0/1） |
| 任务数 | 20 |
| 成功率 | **20 / 20** |
| 平均尝试 | 1.0 次 |
| 单均耗时 | **5.2 秒** |
| 总耗时 | 约 100 秒 |
| 续跑 | 再跑一次 `pending=0`，不重复造单 |

## 10. 报文取证：想看上送的真实报文，去哪里找
**核心不记投保报文。** `WEBJSONTRANSLOG` 里 `TRANSCODE='010001'` 的记录数是 **0**
（全库 948 万条里有 930 万条带 `REQJSON`，但都是 `000016`/`000006` 等其它交易）。
所以「查核心日志拿投保报文」这条路走不通。

可用的三个取证来源：

| 来源 | 有什么 | 局限 |
|---|---|---|
| `poc/out/*-request.xml` | 历史 PoC 生成的**完整报文**（含 `FinanceAccounts`、`UintLinkValiFlag` 等全套节点），`20261105-*` 三份的响应都是 `Y` | 只覆盖 PMLP004（万能/投连类）等少数产品 |
| `data/successes/*.json` 的 `xml` 字段 | **我们自己造成功的完整报文**，可直接当模板 | 只有造成功过的产品 |
| `evidence/*.xml` | 早期的样例报文 | 结构较旧，不含账户类节点 |

用它们做过的一次关键排除：

- 拿 `poc/out` 的 PMLP004（万能型，响应 `Y`）对比我们生成的 PVLE013 报文，
  **节点差异只有 `FloatRate` 一个**，`LCCont`/`LCAppnt` 层完全相同，`FinanceAccounts` 都是 `Count=0`。
- 说明投连/万能类**不需要账户明细也能承保**，PVLE013 报「必须传入账户信息」不是模板缺口，而是产品级差异。

### 补空标签解决不了 null

曾经假设「核心按位置解析，缺标签导致错位」，于是把模板里 9 个空标签
（`RnewFlag`/`AutoPayFlag`/`BasePrem`/`SubFlag`/`BonusGetMode`/`LiveGetMode`/`ContArea`/`FloatRate`/`UintLinkValiFlag`）
全部补齐——**PMLD024、PNSA047、PVLE013 三个一个都没解决**，71 个已通过产品无一回归。

结论：**核心按标签名解析，不是按位置**。遇到 `null` / 算费失败，不要往「标签缺失/错位」方向猜，
直接查具体产品缺哪个语义字段（参照同系列成功产品 + 历史成功单的字段值）。

## 11. 各表的权威来源速查

| 要什么 | 查哪 |
|---|---|
| 产品能否按计划投保 | `LDPlanRisk` 是否有记录（不是 `LDPlan`） |
| 历史成功要素（最可信） | `LCPOL where APPFLAG='1'` 最近一张 |
| 责任可选性 | `LMRiskDuty.CHOFLAG`（M 主险 / C 可选） |
| 保额/保费区间 | `LMRiskComCtrl`（本地 `limits` 表，可能缺） |
| 规则拦截原因 | `LCRULEVERIFYRESULT.CALCODE` + `.REMARK` |
| 规则引擎是否被调用 | `WEBJSONTRANSLOG` 的 `ruleEngineTB/HB` |
