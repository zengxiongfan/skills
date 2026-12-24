---
title: LCCustomerImpart 客户告知信息表
type: 表结构
table: LCCustomerImpart
cn_name: 客户告知信息表
schema: ICIS_PRD
domains: [出单]
pk: [GrpContNo, ContNo, ProposalContNo, ImpartCode, ImpartVer, CustomerNo, CustomerNoType, PatchNo]
summary: 存储投保人和被保人的健康告知/财务告知等信息。通过 CustomerNoType 区分投保人(1)或被保人(2)。
tags: [表结构, 承保]
related_docs: [保单信息数据结构, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LCCustomerImpart 客户告知信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| GrpContNo | 集体合同号码 |  |  |  |
| ContNo | 合同号码 |  |  |  |
| ProposalContNo | 总单投保单号码 |  |  |  |
| ImpartCode | 告知编码 |  |  |  |
| ImpartVer | 告知版别 |  |  |  |
| CustomerNo | 客户号码 |  |  |  |
| CustomerNoType | 客户号码类型(1投保人,2被保人) |  |  |  |
| PatchNo | 批次号 |  |  |  |
| PrtNo | 保单号码 |  |  |  |
| impartResult | 告知结论(0勾否,1勾是,2没有勾选) |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | N:1 | 1:N 告知 |

## 业务说明

存储投保人和被保人的健康告知/财务告知等信息。通过 CustomerNoType 区分投保人(1)或被保人(2)。
