---
title: LDPersonDisease 客户疾病信息表
type: 表结构
table: LDPersonDisease
cn_name: 客户疾病信息表
schema: ICIS_PRD
domains: [出单, 保全, 理赔]
pk: [Serialno]
summary: 存储客户的疾病历史记录，用于核保评估。
tags: [表结构, 承保]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LDPersonDisease 客户疾病信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| Serialno | 序列号 |  |  |  |
| CustomerNo | 客户号码 |  |  |  |
| DiseaseCode | 疾病代码 |  |  |  |
| ContNo | 保单号 |  |  |  |
| OtherNoType | 其他号码类型 |  |  |  |
| OtherNo | 业务号 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| CustomerNo | LDPerson.CustomerNo | N:1 | 1:N 疾病 |
| ContNo | LCCont.ContNo | N:1 | 1:N 疾病 |

## 业务说明

存储客户的疾病历史记录，用于核保评估。
