---
title: LPAppnt 保全投保人变更副本表
type: 表结构
table: LPAppnt
cn_name: 保全投保人变更副本表
schema: POS
domains: [保全]
pk: [EdorNo, EdorType, ContNo]
summary: 投保人维度保全变更的副本表（结构≈ICIS_PRD.LCAppnt + EdorNo/EdorType）：AE 变更投保人等保全项把变更后新值写入本表，结案生效。
tags: [表结构, 保全, 变更副本]
related_docs: [线下常规保全业务流程简述, AE-变更投保人]
updated: 2026-09-29
---
# LPAppnt 保全投保人变更副本表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| EdorNo | 批单号（→LPEdorMain.EdorNo） | | | |
| EdorType | 批改类型 | | | 保全项编码，值域查 LDCODE1 码型 BQoption（AE=变更投保人） |
| ContNo | 合同号码 | | | |
| AppntNo | 投保人客户号码（新值，→ICIS_PRD.LDPerson.CustomerNo） | | | |
| 其余字段 | ≈ICIS_PRD.LCAppnt（74 列 vs 75 列，结构镜像） | | | 字段含义与码表见 LCAppnt 卡片 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EdorNo | LPEdorMain.EdorNo | N:1 | 批单 |
| AppntNo | LDPerson.CustomerNo | N:1 | 跨库：客户主档在核心库 |
| ContNo | LCCont.ContNo | N:1 | 跨库 |

## 业务说明

投保人变更副本（约 16.7 万行，副本表里数据量最大）：AE 变更投保人的新值落表，结案生效回核心。结构≈核心 LCAppnt+edor 键（UAT3 列数 74 vs 75）。字段语义参考 LCAppnt 卡片。表无列注释。
