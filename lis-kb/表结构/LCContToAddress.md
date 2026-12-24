---
title: LCContToAddress 保单地址关联表
type: 表结构
table: LCContToAddress
cn_name: 保单地址关联表
schema: ICIS_PRD
domains: [出单]
pk: [ContNo, CustomerNo, AddressNo]
summary: 保单与客户地址的关联表。同一客户在不同保单下可使用不同地址。
tags: [表结构, 承保]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LCContToAddress 保单地址关联表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ContNo | 保单号 |  |  |  |
| CustomerNo | 客户号码 |  |  |  |
| AddressNo | 客户地址指针(→LDAddress.AddressNo) |  |  |  |
| AddressType | 地址类型 | addresstype | 源码 codetype='addresstype' 引用 113 处 + Oracle 列注释 + UAT3 LDCODE 实存 5 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 addresstype |
| IsDeliveryAddress | 是否投递地址 | isdeliveryaddress | 源码 codetype='isdeliveryaddress' 引用 4 处 + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 isdeliveryaddress |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | N:1 | 关联表 |
| AddressNo | LDAddress.AddressNo | N:1 | 关联表 |

## 业务说明

保单与客户地址的关联表。同一客户在不同保单下可使用不同地址。
