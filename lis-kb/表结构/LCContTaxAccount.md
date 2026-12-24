---
title: LCContTaxAccount 保单客户税收信息表
type: 表结构
table: LCContTaxAccount
cn_name: 保单客户税收信息表
schema: ICIS_PRD
domains: [出单]
pk: [SerialNo]
summary: 存储客户的税收居民身份信息，用于CRS合规申报。
tags: [表结构, 承保]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LCContTaxAccount 保单客户税收信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| SerialNo | 流水号 |  |  |  |
| ContNo | 保单号 |  |  |  |
| CustomerNo | 客户号 |  |  |  |
| TaxIdentity | 税收身份识别标识 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | N:1 | 1:N 税收 |
| CustomerNo | LDPerson.CustomerNo | N:1 | 1:N 税收 |

## 业务说明

存储客户的税收居民身份信息，用于CRS合规申报。
