---
title: LLAccidentToCustomer 事故出险人关联表
type: 表结构
table: LLAccidentToCustomer
cn_name: 事故出险人关联表
schema: CLM
domains: [理赔]
pk: [AccNo, CustomerNo]
summary: 事故（事件）×出险人的纯关联表（仅 2 字段，双字段联合主键）：一次事故多人出险的落点，报案/立案时 delete+INSERT 重建。
tags: [表结构, 理赔, 报案, 立案, 关联表]
related_docs: [理赔全流程简述]
updated: 2026-09-30
---
# LLAccidentToCustomer 事故出险人关联表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| AccNo | 事件号(联合主键) |  | Schema 字段注释 | =LLAccident.AccNo，出险事件号 |
| CustomerNo | 出险人客户号(联合主键) |  | Schema 字段注释 | →LDPerson.CustomerNo（跨库 ICIS_PRD） |

> 全表仅 2 个业务字段（FIELDNUM=2，Schema 无审计字段）。字段含义取自 LLAccidentToCustomerSchema.java（ncm-main-new，2026-09-30 核验）。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| AccNo | LLAccident.AccNo | N:1 | 一次事故多人出险 |
| CustomerNo | LDPerson.CustomerNo | N:1 | 跨库（ICIS_PRD）：出险人客户主档在核心库 |

## 业务说明

事故与出险人客户的多对多落点表，本身不存业务属性（金额/状态都在 LLAccident / LLRegister 侧）。写入时序：报案登记 `LLReportBL` / 报案管理 `LLReportManageBL` / 立案 `LLRegisterBL` 提交时对事件号 delete 后重插（delete+INSERT 模式）；申诉处理 `LLAppealDealBL` 按旧事件号查出后复制到新事件号；立案复制 `LLRegisterCopyBL`、协查登记 `LLAssistRegisterBL`、自动立案 `LLRegisterAutoClaim`/`AutoPushRegister` 也维护。外部报案入口直接写本表：支付宝/招行/电子服务/蚂蚁的 webservice 转报案服务（`AlipayToNcmClaimApplyServiceBL` 等）。
