---
title: LJSGetClaim 理赔应付台账（核心侧）
type: 表结构
table: LJSGetClaim
cn_name: 理赔应付台账（核心侧）
schema: ICIS_PRD
domains: [出单, 理赔]
pk: [GetNoticeNo, FeeOperationType, SubFeeOperationType, FeeFinaType, PolNo, DutyCode, GetDutyKind, GetDutyCode]
summary: 核心库的理赔应付明细台账（LJ 系 Claim 族 4 表之一）：给付通知书（=赔案号）维度的应付金额，理算步骤八产生、确认后核销转储进 LJAGetClaim 实付台账；与 CLM 侧 LLBalance 是跨系统业务对应（非外键）。
tags: [表结构, 财务, 理赔, 应付, 收付费]
related_docs: [财务收付费流程简述, 理赔全流程简述]
updated: 2026-09-30
---
# LJSGetClaim 理赔应付台账（核心侧）

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| GetNoticeNo | 给付通知书号码(联合主键) |  | Schema getter javadoc | 对应赔付明细表的赔案号 |
| FeeOperationType | 业务类型(联合主键) |  | Schema getter javadoc | A-来自赔付明细表的数据；B-来自预付的数据 |
| SubFeeOperationType | 子业务类型(联合主键) |  | Schema getter javadoc | 区分一个保全项目中多个业务类型对应同种财务类型（如退保退费含退保费和应领未领），对应 LDCODE1 保全财务业务类型对应关系 |
| FeeFinaType | 财务类型(联合主键) |  | Schema getter javadoc | 对应以前的 tf_je_type |
| PolNo | 保单号码(联合主键) |  | Schema 字段注释 |  |
| DutyCode | 责任编码(联合主键) |  | Schema 字段注释 |  |
| GetDutyKind | 给付责任类型(联合主键) |  | Schema getter javadoc | ⚠️ 对应 kind_pay_li 中一种领取方式（如十年固定年金）——与理赔侧 LLClaimDuty.GetDutyKind（getdutykind 码型）不是同一值域，易混 |
| GetDutyCode | 给付责任编码(联合主键) |  | Schema 字段注释 |  |
| OtherNo | 其它号码 |  | Schema 字段注释 | 与 OtherNoType 配合定位来源单证 |
| OtherNoType | 其它号码类型 |  | Schema getter javadoc | 0-生存领取合同号/1-生存领取集体保单号/2-生存领取个人保单号/3-批改号/4-暂交费退费给付通知书号/5-赔付应收表中的给付通知书号（就是赔案号） |
| SaleChnl | 销售渠道 |  | Schema getter javadoc | 01-团险直销,02-个人营销,03-银行代理,04-兼业代理,05-专业代理,06-经纪公司,07-不计业绩销售渠道,99-其他 |
| GrpContNo/ContNo/GrpPolNo | 集体合同/合同/集体保单号 |  | Schema 字段注释 |  |
| KindCode/RiskCode/RiskVersion | 险类/险种/版本 |  | Schema 字段注释 |  |
| AgentCode/AgentGroup | 代理人编码/组别 |  | Schema 字段注释 |  |
| AgentCom/AgentType | 代理机构/内部分类 |  | Schema getter javadoc | AgentCom 对应银行专有属性表 |
| GetDate | 给付日期 |  | Schema 字段注释 |  |
| Pay | 赔付金额 |  | Schema 字段注释 |  |
| SerialNo | 流水号 |  | Schema 字段注释 |  |
| Currency | 币别 |  | Schema 字段注释 | 多币种改造新增字段（同族表中本表独有） |

> 字段含义取自 LJSGetClaimSchema.java（ciis-code，FIELDNUM=31，@Database: 多币种改造业务表，2026-09-30 核验）；审计字段（Operator/MakeDate/MakeTime/ModifyDate/ModifyTime）不收。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | N:1 |  |
| PolNo | LCPol.PolNo | N:1 | 险种层级 |
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义 |
| GetDutyCode | LMDutyGetClm.GetDutyCode | N:1 | 理赔给付责任定义 |

## 业务说明

LJ 系 Claim 族（理赔专用 4 表）的应付台账：`LLClaimCalShouldPayBL`（理算步骤八，产生赔付应付数据）先 `delete from LJSGetClaim where OtherNo=赔案号` 再重建；受益人赔款汇总 `LLBnfGatherBL.dealLJSGetClaim()` 逐受益人生成应付明细。核销转储：预付确认 `LClaimPrepayConfirmBL`（"赔付应付表转入赔付实付表 LJAGetClaim"）、申诉确认 `LLAppealConfirmBL`（应付转 LJAGet 实付总表）、财务核销 `LJFinaConfirm`。读侧：立案结论校验 `LLClaimConfirmPassBL`、延迟利息 `LLClaimYZLXBL`、理赔金转年金 `LLClmToPensionBL`（按 OtherNoType=5 查）。**与 CLM 侧 LLBalance 的关系**：NCM 结案调核心接口（交易码 040025 理赔身故保险金入账）后核心侧生成应付，两表通过赔案号业务对应，**无直接外键**（本表无 BalanceNo 字段）——查"钱到哪了"要跨系统两边对。
