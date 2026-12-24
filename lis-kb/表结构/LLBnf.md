---
title: LLBnf 理赔受益人表
type: 表结构
table: LLBnf
cn_name: 理赔受益人表
schema: CLM
domains: [理赔]
pk: [RgtNo, PayeeNo, BalanceNo]
summary: 赔案受益金分配结果表（受益人+领款人双套信息+银行账户）：LLBalance 的赔付金额按受益比例分配到领款人的落点，待付款与推送核心支付的数据源。
tags: [表结构, 理赔, 受益人, 领款, 赔付, 财务]
related_docs: [理赔全流程简述, 财务收付费流程简述]
updated: 2026-09-30
---
# LLBnf 理赔受益人表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RgtNo | 总赔案号(联合主键) |  | Schema 字段注释 | =ClmNo=CaseNo（三个赔案号字段冗余同值） |
| PayeeNo | 领款人号码(联合主键) |  | Schema 字段注释 | 领款人客户号，→LDPerson |
| BalanceNo | 结算号(联合主键) |  | Schema 字段注释 | →LLBalance.BalanceNo，分配挂在哪笔理算余额下 |
| BatNo | 批次号 |  | Schema getter javadoc | 非预付业务为 0，预付业务为预付批次号 |
| ClmNo/CaseNo | 总赔案号0/总赔案号2 |  | Schema getter javadoc | 均等于 RgtNo |
| ContNo/GrpContNo/PolNo/GrpPolNo/NbPolNo | 保单定位五件套 |  | Schema 字段注释 | 个单/团单/承保时保单号 |
| InsuredNo | 被保人客户号 |  | Schema 字段注释 | →LDPerson（跨库） |
| BnfNo | 受益人序号 |  | Schema 字段注释 |  |
| BnfKind | 受益性质 |  | Schema 字段注释 |  |
| BnfType | 受益人类别 |  | Schema 字段注释 |  |
| BnfGrade | 受益人级别 |  | Schema 字段注释 |  |
| BnfSerialNo | 受益人内部流水号 |  | Schema 字段注释 | 分配重写的删除键（LLBnfAssignBL 按它 delete 后重插） |
| TheBnfKind | 受益人类型 |  | Schema 字段注释 |  |
| RelationToInsured | 受益人与被保人关系 |  | Schema 字段注释 |  |
| Name/Sex/Birthday/IdType/IdNo | 受益人信息 |  | Schema 字段注释 |  |
| RelationToPayee | 领款人与被保人关系 |  | Schema 字段注释 |  |
| PayeeName/PayeeSex/PayeeBirthday/PayeeIdType/PayeeIdNo/PayeeCardType | 领款人信息 |  | Schema 字段注释 | 领款人快照（与受益人可不同人） |
| BnfLot | 受益比例 |  | Schema 字段注释 |  |
| GetMoney | 受益金额 |  | Schema 字段注释 | 分配结果 |
| EndCaseInterest | 结案利息 |  | Schema 字段注释 | 结案时算利息 |
| CaseGetMode | 保险金领取方式 |  | Schema 字段注释 |  |
| CasePayMode | 保险金支付方式 |  | Schema 字段注释 |  |
| CasePayFlag | 保险金支付标志 |  | Schema 字段注释 |  |
| BankCode/BankAccNo/AccName | 收款银行账户 |  | Schema 字段注释 |  |
| ModiReasonCode/ModiReasonDesc | 账户修改原因代码/描述 |  | Schema 字段注释 | 改账户时留痕 |
| OBankCode/OBankAccNo/OAccName | 原银行账户三件套 |  | Schema 字段注释 | 改账户前的原值 |
| OtherNo/OtherNoType | 其它号码/类型 |  | Schema 字段注释 |  |
| FeeOperationType | 分配项目 |  | Schema 字段注释 |  |
| Currency | 币别 |  | Schema 字段注释 |  |

> 字段含义取自 LLBnfSchema.java（ncm-main-new，FIELDNUM=54，2026-09-30 核验）；审计字段（Operator/MakeDate/MakeTime/ModifyDate/ModifyTime）不收。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RgtNo | LLRegister.RgtNo | N:1 | 赔案根 |
| BalanceNo | LLBalance.BalanceNo | N:1 | 受益人分配（领款人层级） |
| ContNo | LCCont.ContNo | N:1 | 跨库（ICIS_PRD） |
| PolNo | LCPol.PolNo | N:1 | 跨库（ICIS_PRD，险种层级） |
| InsuredNo | LDPerson.CustomerNo | N:1 | 跨库：被保人客户主档在核心库（ICIS_PRD） |
| PayeeNo | LDPerson.CustomerNo | N:1 | 跨库：领款人客户主档在核心库（ICIS_PRD） |

## 业务说明

受益金分配链路的核心表：`LLBnfAssignBL`（313 处引用，最核心写类）按 BnfSerialNo delete 后重写分配结果 → `LLCreateWaitPayBL`/`LLCreateWaitPayAutoBL` 生成待付款（LLBnfSet DELETEINSERT）→ `SendPayInfotoIcisPathBL`/`RePushClaimPayToIcisBL` 推送支付信息给核心。受益人（Bnf 系字段）与领款人（Payee 系字段）是两套快照，可不同人；收款账户带"原账户"三件套做修改留痕。周边读写：审核/结案（`LLClaimAudtiBL`/`LLClaimConfirmBL`）、待付款支付方式校验（`LLWaitPayWayCheck`）、退费领款人（`LLPayReturnPayeeBL`）、未领取赔款分配（`LLNotDrawMoneyAllotBL`）、小额免审自动赔付（`XiaoEAutoPayBL`）、身故保险金同步 ICIS（`NcmDeathBenefitToICIS`）。注意区分同族另表：LLBnfDraw/LLBnfGather/LLBnfPayReturn 是独立表不是本表视图。
