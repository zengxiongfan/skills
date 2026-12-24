---
title: LCContToAccount 保单账户关联表
type: 表结构
table: LCContToAccount
cn_name: 保单账户关联表
schema: ICIS_PRD
domains: [出单]
pk: [ContNo, BussType, CustomerNo, AccountNo]
summary: 保单与银行账户的关联表，通过 AccountNo 指向 LDAccount 主档。
tags: [表结构, 承保]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LCContToAccount 保单账户关联表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ContNo | 保单号 |  |  |  |
| BussType | 类型 |  |  |  |
| CustomerNo | 客户号 |  |  |  |
| AccountNo | 账号指针(→LDAccount.AccountNo) |  |  |  |
| CardType | 卡片类别 | cardtype | 源码 codetype='cardtype' 引用 155 处 + Oracle 列注释 + UAT3 LDCODE 实存 6 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 cardtype |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | N:1 | 关联表 |
| AccountNo | LDAccount.AccountNo | N:1 | 关联表 |

## 业务说明

保单与银行账户的关联表，通过 AccountNo 指向 LDAccount 主档。
