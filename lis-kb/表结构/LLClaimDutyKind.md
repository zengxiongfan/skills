---
title: LLClaimDutyKind 责任给付类型汇总表
type: 表结构
table: LLClaimDutyKind
cn_name: 责任给付类型汇总表
schema: CLM
domains: [理赔]
pk: [ClmNo, GetDutyKind]
summary: 赔案×给付责任类型的金额汇总层（理算步骤七落点）：账单/理算/核算/核赔四个金额口径 + 社保/第三方/拒赔/自费，按 GetDutyKind（意外系/疾病系码值）一行汇总。
tags: [表结构, 理赔, 理算, 给付类型, 金额汇总]
related_docs: [理赔全流程简述]
updated: 2026-09-30
---
# LLClaimDutyKind 责任给付类型汇总表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ClmNo | 总赔案号(联合主键) |  | Schema getter javadoc | 等于 RgtNo |
| GetDutyKind | 给付责任类型(联合主键) | getdutykind | Schema getter javadoc 完整值域 + LLClaimDuty 卡片同码型已核验（Oracle 列注释 + UAT3 ICIS_PRD.LDCODE，dbq.py 2026-09-29） | 101 意外伤残/102 意外身故/103 意外全残/104 意外重大疾病/105 意外特定疾病/109 意外豁免/10A 意外医疗-住院津贴/10B 意外医疗-手术津贴/10C 意外医疗-费用补偿；201~20C 为疾病系对应值 |
| TabFeeMoney | 账单金额 |  | Schema getter javadoc | 医疗账单录入原始金额 |
| ClaimMoney | 理算金额 |  | Schema getter javadoc | =min(账单金额, 核算赔付金额)+医疗类特殊附加险（类似225） |
| StandPay | 核算赔付金额 |  | Schema getter javadoc | 计算出来的金额，各保项的汇总金额 |
| SocPay | 社保给付 |  | Schema 字段注释 |  |
| OthPay | 第三方给付 |  | Schema 字段注释 |  |
| RealPay | 核赔赔付金额 |  | Schema 字段注释 |  |
| DeclinePay | 拒赔金额 |  | Schema 字段注释 |  |
| SelfAmnt | 自费金额 |  | Schema 字段注释 |  |
| Currency | 币别 |  | Schema 字段注释 |  |
| Remark | 备注 |  | Schema 字段注释 |  |

> 字段含义取自 LLClaimDutyKindSchema.java（ncm-main-new，FIELDNUM=20，@Database: 理赔处理-支付管理，2026-09-30 核验）；审计字段（MakeOperator/MakeDate/MakeTime/ModifyOperator/ModifyDate/ModifyTime）不收。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ClmNo | LLRegister.RgtNo | N:1 | 赔案根（ClmNo 值=RgtNo） |
| ClmNo | LLClaimDuty.RgtNo | N:1 | 责任×给付类型明细（金额层） |

## 业务说明

理算步骤七的落点：`LLClaimCalDutyKindBL`（类注释"理算步骤七，计算理赔类型赔付"）理算前 `delete from LLClaimDutyKind where ClmNo=...` 后按 GetDutyKind 汇总写入，由理算门户 `LLClaimCalPortalBL` 调度。金额口径四层易混：TabFeeMoney（账单原始）→ ClaimMoney（理算=min(账单,核算)+特殊附加）→ StandPay（核算=保项汇总）→ RealPay（核赔最终）。层级关系：LLClaimDuty（责任勾选）→ LLClaimDutyFee（费用明细）→ 本表（给付类型汇总）→ LLClaim/LLClaimPolicy（汇总）。读侧：申诉处理 `LLAppealDealBL`（复制重算）、未领取赔款分配 `LLNotDrawMoneyAllotBL`、报案登记 `LLReportBL`（展示校验）、电子服务/支付宝转 NCM 报案服务。
