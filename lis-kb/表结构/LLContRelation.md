---
title: LLContRelation 赔案保单关联表
type: 表结构
table: LLContRelation
cn_name: 赔案保单关联表
schema: CLM
domains: [理赔]
pk: [RgtNo, ContNo]
summary: 赔案号↔保单号的关联表（抄单入口），AppFlag 冻结抄单时点的保单状态。理赔不改核心保单表，保单快照落在 LCClmPol/LCCLMInsured/LCCLMDuty/LCCLMGet 等同库快照表。
tags: [表结构, 理赔, 抄单, 保单关联]
related_docs: [理赔全流程简述]
updated: 2026-09-29
---
# LLContRelation 赔案保单关联表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RgtNo | 赔案号(联合主键) |  |  |  |
| ContNo | 保单号(联合主键) |  |  | 核心侧个单合同号 |
| AppFlag | 保单标志(抄单时点状态快照) | appflag | 实数据 GROUP BY（dbq.py 2026-09-29）+ 出单域 LCCont 卡片已四层核验 appflag 码表 13 值 | 值域与出单 appflag 一致：实数据 1-有效(108247)为主，4-终止(11722),b-自始无效(3089),3-失效(1811),0/a/2/5/6/7/9/c/d 零星——排查保单为何不能赔先看这里的状态 |
| CValidate | 保单生效日期 |  |  | 抄单时点快照 |
| PayToDate | 交至日期 |  |  | 抄单时点快照 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RgtNo | LLRegister.RgtNo | N:1 |  |
| ContNo | LCCont.ContNo | N:1 | 跨库（ICIS_PRD 核心保单主表，实时状态查那边） |

## 业务说明

赔案与保单的关联入口，抄单（`webservice\client\WebGetContInfoFromICIS` 调核心）时写入。理赔侧保单数据两层：本表只存关联+状态快照；完整快照在 CLM 库的 LCClmPol/LCCLMInsured/LCCLMDuty/LCCLMGet/LJACLMPayPerson（rgtno 关联）。**理赔不改核心保单表**——核心侧保单实时状态以 ICIS_PRD.LCCont 为准，本表 AppFlag 只是抄单时点的冻结值。查"这个赔案涉及哪些保单"：`SELECT ContNo, AppFlag FROM LLContRelation WHERE RgtNo=?`。
