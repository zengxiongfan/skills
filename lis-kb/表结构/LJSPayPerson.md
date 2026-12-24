---
title: LJSPayPerson 个人交费人员表
type: 表结构
table: LJSPayPerson
cn_name: 个人交费人员表
schema: ICIS_PRD
domains: [出单, 保全]
pk: [PolNo, PayCount, PayAimClass, DutyCode, PayPlanCode, PayType]
summary: 交费通知书的明细表，按险种-责任-缴费计划维度拆分每期应交/实交金额。
tags: [表结构, 承保, 财务收付费]
related_docs: [保单信息数据结构, 财务收付费流程简述]
updated: 2026-09-29
---
# LJSPayPerson 个人交费人员表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| PolNo | 保单号码 |  |  |  |
| PayCount | 第几次交费 |  |  |  |
| PayAimClass | 交费目的分类 |  |  |  |
| DutyCode | 责任编码 |  |  |  |
| PayPlanCode | 交费计划编码 |  |  |  |
| PayType | 交费类型 |  |  |  |
| GrpContNo | 集体合同号码 |  |  |  |
| GrpPolNo | 集体保单号码 |  |  |  |
| ContNo | 合同号码 |  |  |  |
| RiskCode | 险种编码 |  |  |  |
| PayTypeFlag | 续保收费标记 |  |  |  |
| AppntNo | 投保人客户号码 |  |  |  |
| GetNoticeNo | 通知书号码(→LJSPay.GetNoticeNo) |  |  |  |
| SumDuePayMoney | 总应交金额 |  |  |  |
| SumActuPayMoney | 总实交金额 |  |  |  |
| PayDate | 交费日期 |  |  |  |
| LastPayToDate | 原交至日期 |  |  |  |
| CurPayToDate | 现交至日期 |  |  |  |
| BankCode | 银行编码 |  |  |  |
| BankAccNo | 银行帐号 |  |  |  |
| ApproveDate | 复核日期 |  |  |  |
| SerialNo | 流水号 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| PolNo | LCPol.PolNo | N:1 | 交费明细 |
| GetNoticeNo | LJSPay.GetNoticeNo | N:1 | 交费明细 |

## 业务说明

交费通知书的明细表，按险种-责任-缴费计划维度拆分每期应交/实交金额。
