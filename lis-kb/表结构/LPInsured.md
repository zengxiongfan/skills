---
title: LPInsured 保全被保人变更副本表
type: 表结构
table: LPInsured
cn_name: 保全被保人变更副本表
schema: POS
domains: [保全]
pk: [EdorNo, EdorType, ContNo, InsuredNo]
summary: 被保人维度保全变更的副本表（结构≈ICIS_PRD.LCInsured + EdorNo/EdorType）：被保人信息变更/增减人等保全项把变更后新值写入本表，结案生效。
tags: [表结构, 保全, 变更副本]
related_docs: [线下常规保全业务流程简述]
updated: 2026-09-29
---
# LPInsured 保全被保人变更副本表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| EdorNo | 批单号（→LPEdorMain.EdorNo） | | | |
| EdorType | 批改类型 | | | 保全项编码，值域查 LDCODE1 码型 BQoption |
| ContNo | 合同号码 | | | |
| InsuredNo | 被保人客户号码（→ICIS_PRD.LDPerson.CustomerNo） | | | |
| 其余字段 | ≈ICIS_PRD.LCInsured（87 列 vs 101 列，主体镜像） | | | 字段含义与码表见 LCInsured 卡片 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EdorNo | LPEdorMain.EdorNo | N:1 | 批单 |
| InsuredNo | LDPerson.CustomerNo | N:1 | 跨库：客户主档在核心库 |
| ContNo | LCCont.ContNo | N:1 | 跨库 |

## 业务说明

被保人变更副本（约 2.2 万行）：被保人信息变更类保全项的变更后新值落表，结案生效回核心。结构≈核心 LCInsured+edor 键（UAT3 列数 87 vs 101，核心表多出的列保全不维护）。字段语义参考 LCInsured 卡片。表无列注释。
