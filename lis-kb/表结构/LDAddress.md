---
title: LDAddress 地址信息主档
type: 表结构
table: LDAddress
cn_name: 地址信息主档
schema: ICIS_PRD
domains: [出单, 保全, 理赔]
pk: [CustomerNo, AddressNo]
summary: 客户地址主档表，一个客户可有多条地址。通过 LCContToAddress 关联表与保单关联。
tags: [表结构, 承保]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LDAddress 地址信息主档

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| CustomerNo | 客户号码 |  |  |  |
| AddressNo | 地址指针 |  |  |  |
| AddressType | 地址类型 | addresstype | 源码 codetype='addresstype' 引用 113 处 + Oracle 列注释 + UAT3 LDCODE 实存 5 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 addresstype |
| ValiFlag | 状态标志 | valiflag | 源码 codetype='valiflag' 引用 28 处 + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 valiflag |
| IsDeliveryAddress | 是否投递地址 | isdeliveryaddress | 源码 codetype='isdeliveryaddress' 引用 4 处 + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 isdeliveryaddress |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| CustomerNo | LDPerson.CustomerNo | N:1 | 地址主档 |

## 业务说明

客户地址主档表，一个客户可有多条地址。通过 LCContToAddress 关联表与保单关联。
