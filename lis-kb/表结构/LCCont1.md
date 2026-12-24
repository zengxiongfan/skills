---
title: LCCont1 保单扩展信息表（POSA 当前值）
type: 表结构
table: LCCont1
cn_name: 保单扩展信息表（POSA 当前值）
schema: POS
domains: [保全]
pk: [ContNo]
summary: POSA 库的保单扩展信息当前值表（从核心同步），存红利处理方式/质押状态/短信状态等扩展属性。注意：不是保单主表——POSA 的保单主数据是跨 schema 直读 ICIS_PRD.LCCont（LPSysVar.CIISUserSchema 前缀）。
tags: [表结构, 保全, 同步副本]
related_docs: [线下常规保全业务流程简述]
updated: 2026-09-29
---
# LCCont1 保单扩展信息表（POSA 当前值）

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ContNo | 合同号码（PK，→ICIS_PRD.LCCont.ContNo） | | | |
| GrpContNo | 集体合同号码 | | | |
| ContType | 总单类型 | conttype | 同名核心表码型（见 LCPol 卡片 conttype 行核验） | 1-个单,2-团单 |
| BonusDealMethod | 红利处理方式 | | | BM 变更红利处理方式改的就是这个字段（明细保存时 LCCont1→LPCont1） |
| PledgeState / PledgeStartDate / PledgeEndDate | 质押状态/起止日期 | | | |
| VsmsState / VsmsFrequency | 短信状态/频率 | | | |
| RestrictType / RestrictStratDate / RestrictEndDate | 限制类型/起止 | | | |
| ContSubState | 保单子状态 | | | |
| PayCustomerNo | 交费客户号 | | | |
| VipFlag | VIP 标志 | | | |
| RenewalAccount | 续期账户 | | | |
| PolicyType / EndDate | 保单类型/终止日期 | | | |
| OverdueUnpaidsSelection | 逾期未交选择 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | N:1 | 跨库：保单主表在核心库 |
| ContNo | LPCont1.ContNo | 1:N | 变更副本按批单拆 |

## 业务说明

POSA 的保单扩展信息当前值表（约 9.7 万行，从核心同步）。⚠ 命名陷阱：Cont1 不是保单主表，是扩展属性表；保单主数据（投保人/险种/保费等）POSA 跨 schema 直读 ICIS_PRD.LCCont/LCPol。保全明细页初始化（如 PEdorTypeBMInit.jsp 查 LCCont1DB）读它取当前值，明细保存时 DELETE&INSERT 复制到 LPCont1 写新值。表无列注释，字段语义以 Schema 类（LCCont1Schema）为准。
