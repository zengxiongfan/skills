---
title: LPCont1 保单扩展信息变更副本表
type: 表结构
table: LPCont1
cn_name: 保单扩展信息变更副本表
schema: POS
domains: [保全]
pk: [EdorNo, EdorType, ContNo]
summary: 保单扩展信息的保全变更副本：明细保存时从 LCCont1 DELETE&INSERT 复制并写入新值（如 BM 写新红利处理方式），结案确认后生效回核心。结构=LCCont1+EdorNo/EdorType。
tags: [表结构, 保全, 变更副本]
related_docs: [线下常规保全业务流程简述]
updated: 2026-09-29
---
# LPCont1 保单扩展信息变更副本表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| EdorNo | 批单号（→LPEdorMain.EdorNo） | | | |
| EdorType | 批改类型 | | | 保全项编码，值域查 LDCODE1 码型 BQoption |
| ContNo | 合同号码（→LCCont1.ContNo / ICIS_PRD.LCCont.ContNo） | | | |
| BonusDealMethod | 红利处理方式（新值） | | | BM 保全项的目标字段 |
| 其余字段 | 同 LCCont1（PledgeState/VsmsState/RestrictType 等） | | | 字段含义见 LCCont1 卡片 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EdorNo | LPEdorMain.EdorNo | N:1 | 批单 |
| ContNo | LCCont1.ContNo | N:1 | 变更前当前值 |
| ContNo | LCCont.ContNo | N:1 | 跨库：保单主表在核心库 |

## 业务说明

保单扩展信息变更副本（约 1.9 万行）：保全明细保存（PEdor{EdorType}DetailBL）时从 LCCont1 复制整行到本表并改目标字段为新值；结案确认后经核心系统接口（如 GetBonusTypeInfo）真正生效。查"变更前 vs 变更后"：LCCont1 是旧值、本表是新值。表无列注释。
