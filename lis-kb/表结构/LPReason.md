---
title: LPReason 保全原因表
type: 表结构
table: LPReason
cn_name: 保全原因表
schema: POS
domains: [保全]
pk: [EdorNo, EdorType, ContNo, CustomerNo, BnfKind, Busstype]
summary: 保全原因记录表，按批单+保全项+客户维度存变更原因（Reason 文本 + ReasonRemark 备注），EdorDetailBL 保存明细时随主表一起写入。
tags: [表结构, 保全]
related_docs: [线下常规保全业务流程简述]
updated: 2026-09-29
---
# LPReason 保全原因表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| EdorNo | 批单号（→LPEdorMain.EdorNo） | | | |
| EdorType | 批改类型 | | | 保全项编码，值域查 LDCODE1 码型 BQoption |
| ContNo | 合同号码 | | | |
| CustomerNo | 客户号码 | | | |
| BnfKind | 受益人类别 | | | |
| Busstype | 业务类型 | | | |
| Reason | 原因（编码/文本） | | | |
| ReasonRemark | 原因备注 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EdorNo | LPEdorMain.EdorNo | N:1 | 挂批单 |
| ContNo | LPEdorMain.ContNo | N:1 | 同批单同保单 |

## 业务说明

保全原因记录：EdorDetailBL 处理明细保存时，LPReasonSchema 随 LPEdorItem/LPEdorMain 一起构建提交（EdorDetailBL 引用 7 处）。表无列注释，字段语义以 Schema 类（LPReasonSchema）和写入代码为准。UAT3 约 2.8 万行。
