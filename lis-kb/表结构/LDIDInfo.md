---
title: LDIDInfo 证件信息表
type: 表结构
table: LDIDInfo
cn_name: 证件信息表
schema: ICIS_PRD
domains: [出单, 保全, 理赔]
pk: [CustomerNo, IDType, IDNo]
summary: 存储客户的证件信息，一个客户可以有多条证件记录（如身份证+护照）。与 LDPerson 通过 CustomerNo 关联。
tags: [表结构, 承保]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LDIDInfo 证件信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| CustomerNo | 客户号码 |  |  |  |
| IDType | 证件类型(Y是,N否) | idtype | 源码 codetype='idtype' 引用 1189 处 + Oracle 列注释 + UAT3 LDCODE 实存 22 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idtype |
| IDNo | 证件号 |  |  |  |
| IDExpdate | 证件有效期止期 |  |  |  |
| IDStartDate | 证件有效起期 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| CustomerNo | LDPerson.CustomerNo | N:1 | 1:N 证件 |

## 业务说明

存储客户的证件信息，一个客户可以有多条证件记录（如身份证+护照）。与 LDPerson 通过 CustomerNo 关联。
