---
title: LPPol 保全险种变更副本表
type: 表结构
table: LPPol
cn_name: 保全险种变更副本表
schema: POS
domains: [保全]
pk: [EdorNo, EdorType, PolNo]
summary: 险种级保全变更的副本表：减保/退保/协议解约等险种维度保全项，明细保存时把变更后的险种新值写入本表（结构=ICIS_PRD.LCPol + EdorNo/EdorType），结案生效。保全代码引用最频繁的副本表（123 个文件）。
tags: [表结构, 保全, 变更副本]
related_docs: [线下常规保全业务流程简述]
updated: 2026-09-29
---
# LPPol 保全险种变更副本表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| EdorNo | 批单号（→LPEdorMain.EdorNo） | | | |
| EdorType | 批改类型 | | | 保全项编码，值域查 LDCODE1 码型 BQoption |
| PolNo | 保单险种号码（→ICIS_PRD.LCPol.PolNo） | | | |
| ContNo | 合同号码 | | | |
| RiskCode / RiskVersion | 险种编码/版本 | | | |
| Prem / Amnt / Mult | 变更后总保费/保额/份数 | | | 新值 |
| PaytoDate / EndDate | 变更后交至/责任终止日期 | | | 减保/退保场景的关键新值 |
| 其余字段 | 同 ICIS_PRD.LCPol（136 列 vs 137 列，结构镜像） | | | 字段含义与码表见 LCPol 卡片（appflag/payintv/paymode 等核验结论通用） |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EdorNo | LPEdorMain.EdorNo | N:1 | 批单 |
| PolNo | LCPol.PolNo | N:1 | 跨库：变更前当前值在核心库 |
| ContNo | LCCont.ContNo | N:1 | 跨库 |

## 业务说明

险种级保全变更副本（约 4.5 万行）：减保（AM）、退保（CT）等险种维度保全项，明细保存时把变更后的险种数据写入本表，结案时生效回核心。结构=核心 LCPol+EdorNo/EdorType（UAT3 all_tab_columns 比对：仅 EDORNO/EDORTYPE 两列差异），字段语义/码表直接参考 LCPol 卡片。查"退保后保额变多少"：ICIS_PRD.LCPol 是旧值、本表是新值。表无列注释。
