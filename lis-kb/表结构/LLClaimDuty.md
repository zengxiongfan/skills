---
title: LLClaimDuty 责任理算表
type: 表结构
table: LLClaimDuty
cn_name: 责任理算表
schema: CLM
domains: [理赔]
pk: [RgtNo, AccidentNo, ContNo, PolNo, GetDutyCode]
summary: 赔案×事故×保单×给付责任的匹配粒度表：理算门户"匹责"步骤的勾选结果（CheckFlag），责任级理算金额与免赔额度（SubOutDutyAmnt）在明细层。
tags: [表结构, 理赔, 理算, 匹配责任]
related_docs: [理赔全流程简述]
updated: 2026-09-29
---
# LLClaimDuty 责任理算表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RgtNo | 总赔案号(联合主键) |  |  | →LLRegister |
| AccidentNo | 事故号(联合主键) |  |  | →LLAccident.AccNo |
| ContNo | 保单号(联合主键) |  |  |  |
| PolNo | 保单险种号(联合主键) |  |  |  |
| GetDutyCode | 给付责任代码(联合主键) |  |  | 责任编码（LMDutyGetClm 配置） |
| GetDutyKind | 给付类型 | getdutykind | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE（dbq.py 2026-09-29） | 10A/101~109（意外系）、20A/201~209（疾病系）系列 |
| RiskCode | 险种代码 |  |  |  |
| InsuredNo | 被保人客户号 |  |  |  |
| CheckFlag | 责任勾选标识 |  | Oracle 列注释 | 1-勾选(参与理算),0-未勾选；匹责页面的勾选结果 |
| DiseaseCode/DiseaseName | 病种编码/名称 |  |  | ICD 相关 |
| SubOutDutyAmnt | 次免赔额额度 |  |  | 免赔计算（LLClaimCalFranchiseBL 用累加器）写入 |
| FirstLiabilityDate | 首次责任认定日期 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RgtNo | LLRegister.RgtNo | N:1 |  |
| AccidentNo | LLAccident.AccNo | N:1 |  |
| ContNo | LCCont.ContNo | N:1 | 跨库（ICIS_PRD） |
| PolNo | LCPol.PolNo | N:1 | 跨库（ICIS_PRD，险种层级） |
| InsuredNo | LDPerson.CustomerNo | N:1 | 跨库：被保人客户主档在核心库（ICIS_PRD） |
| RgtNo | LLClaimDutyKind.ClmNo | 1:N | 责任×给付类型明细（金额层；对端字段 ClmNo，值=RgtNo，2026-09-30 源码核验修正） |
| RgtNo | LLClaimDutyFee.ClmNo | 1:N | 责任×费用明细（费用分摊层；对端字段 ClmNo，值=RgtNo） |

## 业务说明

理算门户四步编排（`LLClaimCalPortalBL`）中"匹配保项"（`LLClaimCalMatchBL`）的结果表：赔案下哪些保单的哪些责任参与赔付，CheckFlag 是人工/自动勾选的落点。金额不在本表——责任级金额在 LLClaimDutyKind、费用分摊在 LLClaimDutyFee、汇总在 LLClaim/LLClaimPolicy。`LLRegister.ClaimDutyFlag` 标记案件是否点过匹配责任。免赔相关：SubOutDutyAmnt 存次免赔额额度，匹责场景只取配置不扣减（免赔扣减在理算步）。
