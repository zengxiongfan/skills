---
title: LDPersonSensitive 客户敏感信息表
type: 表结构
table: LDPersonSensitive
cn_name: 客户敏感信息表
schema: ICIS_PRD
domains: [出单, 保全, 理赔]
pk: [Serialno]
summary: 存储客户的敏感标记信息，如反洗钱标记等。
tags: [表结构, 承保]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LDPersonSensitive 客户敏感信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| Serialno | 序列号 |  |  |  |
| CustomerNo | 客户号码 |  |  |  |
| SensitiveCode | 敏感代码 |  |  |  |
| SensitiveStartDate | 敏感有效期开始日期 |  |  |  |
| SensitiveEndDate | 敏感有效期终止日期 |  |  |  |
| ContNo | 保单号 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| CustomerNo | LDPerson.CustomerNo | N:1 | 1:N 敏感 |
| ContNo | LCCont.ContNo | N:1 | 1:N 敏感 |

## 业务说明

存储客户的敏感标记信息，如反洗钱标记等。
