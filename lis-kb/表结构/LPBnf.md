---
title: LPBnf 保全受益人表
type: 表结构
table: LPBnf
cn_name: 保全受益人表
schema: POS
domains: [保全]
pk: [EdorNo, EdorType, ContNo, PolNo, InsuredNo, BnfType, BnfNo, BnfGrade]
summary: 受益人维度保全变更的落表（结构≈ICIS_PRD.LCBnf + EdorNo/EdorType）：BB 变更红利指定领取人、BC 变更身故受益人等保全项把变更后受益人整组写入本表，结案生效。
tags: [表结构, 保全, 变更副本]
related_docs: [线下常规保全业务流程简述, BB-指定红利领取人]
updated: 2026-09-29
---
# LPBnf 保全受益人表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| EdorNo | 批单号（→LPEdorMain.EdorNo） | | | |
| EdorType | 批改类型 | | | 保全项编码，值域查 LDCODE1 码型 BQoption（BB=指定红利领取人） |
| ContNo | 合同号码 | | | |
| PolNo | 保单险种号码 | | | |
| InsuredNo | 被保人客户号码 | | | |
| BnfType | 受益人类型 | bnftype | 核心同名码型（见 LCBnf 卡片） | 值域查 LDCODE 码型 bnftype |
| BnfNo / BnfGrade | 受益人序号/级别 | | | 复合主键成分 |
| CustomerNo / Name / Sex / Birthday / IdType / IdNo | 受益人客户信息（新值） | | | |
| BnfLot | 受益份额 | | | |
| 其余字段 | ≈ICIS_PRD.LCBnf（70 列 vs 62 列，本表多 edor 键等） | | | 字段含义见 LCBnf 卡片 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EdorNo | LPEdorMain.EdorNo | N:1 | 批单 |
| CustomerNo | LDPerson.CustomerNo | N:1 | 跨库：客户主档在核心库 |
| InsuredNo | LDPerson.CustomerNo | N:1 | 跨库 |
| ContNo | LCCont.ContNo | N:1 | 跨库 |

## 业务说明

受益人保全变更落表（约 0.6 万行）：受益人变更类保全项（BB/BC 等）把变更后的受益人整组写入，LJFinaConfirm 核销转储时也按 EdorNo 关联本表取受益人信息（LJFinaConfirm.java:655）。列注释"保全受益人表"。字段语义参考 LCBnf 卡片。
