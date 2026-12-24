---
title: LJSPay 个人交费计划表
type: 表结构
table: LJSPay
cn_name: 个人交费计划表
schema: ICIS_PRD
domains: [出单, 保全]
pk: [GetNoticeNo, Currency]
summary: 存储保单的交费通知书信息，一张保单对应一个交费通知书。收费阶段核心表。
tags: [表结构, 承保, 财务收付费, 核心表]
related_docs: [保单信息数据结构, 财务收付费流程简述]
updated: 2026-09-29
---
# LJSPay 个人交费计划表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| GetNoticeNo | 通知书号码 |  |  |  |
| Currency | 币别 |  |  |  |
| OtherNo | 其它号码(保单号) |  |  |  |
| OtherNoType | 其它号码类型 |  |  |  |
| AppntNo | 投保人客户号码 |  |  |  |
| SumDuePayMoney | 总应收金额 |  |  |  |
| PayDate | 交费日期 |  |  |  |
| SendBankCount | 送银行次数 |  |  |  |
| ApproveDate | 复核日期 |  |  |  |
| SerialNo | 流水号 |  |  |  |
| BankCode | 银行编码 |  |  |  |
| BankAccNo | 银行帐号 |  |  |  |
| RiskCode | 险种编码 |  |  |  |
| StartPayDate | 最早收费日期 |  |  |  |
| PayTypeFlag | 续保收费标记 |  |  |  |
| PayForm | 续期特殊标志 |  |  |  |
| PayChnl | 支付通道 |  |  |  |
| BillingCount | 最大发盘次数 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| OtherNo | LCCont.ContNo | N:1 | 收费通知书 |

## 业务说明

存储保单的交费通知书信息，一张保单对应一个交费通知书。收费阶段核心表。
