---
title: LDAccount 银行账户主档
type: 表结构
table: LDAccount
cn_name: 银行账户主档
schema: ICIS_PRD
domains: [出单, 保全, 理赔]
pk: [CustomerNo, AccountNo]
summary: 客户银行账户主档表，存储账户详细信息。一个客户可绑定多个银行账户。
tags: [表结构, 承保]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LDAccount 银行账户主档

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| CustomerNo | 客户号码 |  |  |  |
| AccountNo | 账号指针 |  |  |  |
| CardType | 卡别 | cardtype | 源码 codetype='cardtype' 引用 155 处 + Oracle 列注释 + UAT3 LDCODE 实存 6 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 cardtype |
| BankCode | 银行编码 |  |  |  |
| AccNo | 账号(实际银行卡号) |  |  |  |
| AccIDType | 账户开户人证件类型 | idtype | 源码 codetype='idtype' 引用 1189 处 + Oracle 列注释 + UAT3 LDCODE 实存 22 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idtype |
| ExpiredDate | 有效期 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| CustomerNo | LDPerson.CustomerNo | N:1 | 账户主档 |

## 业务说明

客户银行账户主档表，存储账户详细信息。一个客户可绑定多个银行账户。
