---
title: LLClaimDutyFee 责任费用明细表
type: 表结构
table: LLClaimDutyFee
cn_name: 责任费用明细表
schema: CLM
domains: [理赔]
pk: [ClmNo, CaseNo, PolNo, DutyCode, GetDutyType, GetDutyCode, DutyFeeType, DutyFeeCode, DutyFeeStaNo, CustomerNo]
summary: 赔案责任项下的费用/医疗明细层（10 字段联合主键）：每笔费用（费用代码×医院×天数×原始/调整/理算金额×免赔三件套）的理算落点，理算前整案 delete 重算重写。
tags: [表结构, 理赔, 理算, 费用明细, 医疗]
related_docs: [理赔全流程简述]
updated: 2026-09-30
---
# LLClaimDutyFee 责任费用明细表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ClmNo | 赔案号(联合主键) |  | Schema getter javadoc | 等于总赔案号 RgtNo |
| CaseNo | 总赔案号2(联合主键) |  | Schema getter javadoc | 等于总赔案号 RgtNo（与 ClmNo 同值冗余） |
| PolNo | 保单险种号(联合主键) |  | Schema 字段注释 |  |
| DutyCode | 责任编码(联合主键) |  | Schema 字段注释 |  |
| GetDutyType | 给付责任类型(联合主键) |  | Schema 字段注释 |  |
| GetDutyCode | 给付责任编码(联合主键) |  | Schema 字段注释 |  |
| DutyFeeType | 费用类型(联合主键) |  | Schema 字段注释 |  |
| DutyFeeCode | 费用代码(联合主键) |  | Schema 字段注释 |  |
| DutyFeeStaNo | 序号(联合主键) |  | Schema 字段注释 |  |
| CustomerNo | 出险人客户号(联合主键) |  | Schema 字段注释 | →LDPerson（跨库） |
| DutyFeeName | 费用名称 |  | Schema 字段注释 |  |
| KindCode/RiskCode/RiskVer | 险类/险种/版本 |  | Schema 字段注释 |  |
| HosID/HosName/HosGrade | 医院编号/名称/等级 |  | Schema 字段注释 |  |
| StartDate/EndDate/DayCount | 费用开始/结束/天数 |  | Schema 字段注释 | 住院天数计算（LLClaimDetailBL） |
| DefoType/DefoCode/DefoeName | 伤残类型/代码/名称 |  | Schema 字段注释 |  |
| DefoRate | 残疾给付比例 |  | Schema 字段注释 |  |
| RealRate/RealRateB | 实际给付比例 |  | Schema 字段注释 |  |
| OriSum | 原始金额 |  | Schema 字段注释 | 账单原始 |
| AdjSum | 调整金额 |  | Schema 字段注释 |  |
| CalSum | 理算金额 |  | Schema 字段注释 |  |
| AdjReason/AdjRemark | 调整原因/备注 |  | Schema 字段注释 |  |
| OutDutyAmnt | 免赔额 |  | Schema 字段注释 |  |
| OutDutyRate | 免赔比例 |  | Schema 字段注释 |  |
| OutDutyType | 免赔类型 |  | Schema 字段注释 |  |
| SubOutDutyAmnt | 次免赔额 |  | Schema 字段注释 |  |
| CutApartAmnt | 分割单受益金额 |  | Schema 字段注释 |  |
| FeeItemType | 费用项目类型 |  | Schema 字段注释 |  |
| SocPay | 社保给付金额 |  | Schema 字段注释 |  |
| OthPay | 第三方给付金额 |  | Schema 字段注释 |  |
| DeductionMoney | 扣减金额 |  | Schema 字段注释 |  |
| Currency | 币别 |  | Schema 字段注释 |  |
| BalanceNo | 结算号 |  | Schema 字段注释 |  |
| feeOrder | 医疗账单排序序号 |  | Schema 字段注释 |  |
| LimitHavePay | 限额 |  | Schema 字段注释 |  |
| GrpContNo/GrpPolNo/ContNo/NBPolNo | 合同号四件套 |  | Schema 字段注释 |  |
| PolMngCom/MngCom | 保单管理机构/管理机构 |  | Schema 字段注释 |  |

> 字段含义取自 LLClaimDutyFeeSchema.java（ncm-main-new，FIELDNUM=55，2026-09-30 核验）；审计字段（Operator/MakeDate/MakeTime/ModifyDate/ModifyTime）不收。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ClmNo | LLRegister.RgtNo | N:1 | 赔案根（ClmNo 值=RgtNo） |
| ClmNo | LLClaimDuty.RgtNo | N:1 | 责任×费用明细（费用分摊层） |
| ContNo | LCCont.ContNo | N:1 | 跨库（ICIS_PRD） |
| PolNo | LCPol.PolNo | N:1 | 跨库（ICIS_PRD，险种层级） |
| CustomerNo | LDPerson.CustomerNo | N:1 | 跨库：出险人客户主档在核心库（ICIS_PRD） |

## 业务说明

理算门户的费用分摊层：LLClaimDuty（责任勾选）→ 本表（费用明细）→ LLClaimDutyKind（给付类型汇总）。写入模式是"理算前整案清空重建"——`LLClaimCalAutoBL`（218 处引用，自动理算核心）理算前 `delete from LLClaimDutyFee where ClmNo=...` 随后重算重写（含 IPMI2 过滤逻辑）。免赔三件套（OutDutyAmnt/OutDutyRate/OutDutyType）+次免赔额（SubOutDutyAmnt）由免赔计算步（`LLClaimCalFranchiseBL`）写入。新版理赔计算器引擎（`java_other\com\sinosoft\claimcalculator\` 包，按费用代码维度 DimensionofFeeCode）也读写本表。读侧：`LLClaimPubFunBL`（getSocRate/getSplitFeeMap）、`LLClaimDetailBL`（住院天数/保单年度天数）、申诉处理 `LLAppealDealBL`（复制重算）。
