---
title: LCSpec 特别约定表
type: 表结构
table: LCSpec
cn_name: 特别约定表
schema: ICIS_PRD
domains: [出单]
pk: [ProposalNo, SerialNo]
summary: 存储保单/险种的特别约定内容。一个保单/险种可以有多条特别约定。
tags: [表结构, 承保]
related_docs: [保单信息数据结构, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LCSpec 特别约定表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ProposalNo | 投保单号码 |  |  |  |
| SerialNo | 流水号 |  |  |  |
| GrpContNo | 集体合同号码 |  |  |  |
| ContNo | 合同号码 |  |  |  |
| PolNo | 保单号码 |  |  |  |
| PrtSeq | 打印流水号 |  |  |  |
| EndorsementNo | 批单号码 |  |  |  |
| SpecType | 特约类型 |  |  |  |
| SpecCode | 特约编码 |  |  |  |
| SpecAmnt | 特约金额 |  |  |  |
| PrintFlag | 特约通知书版本 | specprintflag | 源码未见 codetype='specprintflag' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 specprintflag |
| StartDate | 开始日期 |  |  |  |
| EndDate | 结束日期 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| PolNo | LCPol.PolNo | N:1 | 1:N 特约 |
| ContNo | LCCont.ContNo | N:1 | 1:N 特约 |

## 业务说明

存储保单/险种的特别约定内容。一个保单/险种可以有多条特别约定。
