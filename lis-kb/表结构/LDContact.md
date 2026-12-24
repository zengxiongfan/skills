---
title: LDContact 联系方式表
type: 表结构
table: LDContact
cn_name: 联系方式表
schema: ICIS_PRD
domains: [出单, 保全, 理赔]
pk: [CustomerNo, ContactNo]
summary: 客户联系方式主档，一个客户可有多条联系方式（手机、邮箱、座机等）。
tags: [表结构, 承保]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LDContact 联系方式表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| CustomerNo | 客户号码 |  |  |  |
| ContactNo | 联系方式指针 |  |  |  |
| ContactKind | 联系方式种类(1手机,2座机,3邮箱等) |  |  |  |
| ContactType | 联系方式类型 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| CustomerNo | LDPerson.CustomerNo | N:1 | 联系方式 |

## 业务说明

客户联系方式主档，一个客户可有多条联系方式（手机、邮箱、座机等）。
