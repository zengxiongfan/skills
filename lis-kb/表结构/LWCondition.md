---
title: LWCondition 工作流跳转条件表（查询用副本）
type: 表结构
table: LWCondition
cn_name: 工作流跳转条件表（查询用副本）
schema: ICIS_PRD
domains: [出单, 保全]
pk: [BusiType, TransitionStart, TransitionEnd, ProcessId, Version]
summary: 工作流跳转条件的"设计/查询用副本"：结构与 LWProcessTrans 的转移条件相同（含 CondDesc 条件描述列），但引擎代码零引用——引擎路由只认 LWProcessTrans。看条件顺手，两边不一致时以 LWProcessTrans 为准。
tags: [表结构, 出单, 保全, 工作流, 路由条件]
related_docs: [工作流引擎控制机制（LWActivity-LWMission）]
updated: 2026-09-29
---
# LWCondition 工作流跳转条件表（查询用副本）

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| BusiType | 业务类型（PK） | busitype | LDCODE 码表 + Oracle 主键约束（dbq.py 2026-09-29） |  |
| TransitionStart | 转移起点（PK） |  | 同上 | 对照 LWActivity.ActivityId |
| TransitionEnd | 转移终点（PK） |  | 同上 |  |
| ProcessId / Version | 过程号/版本（PK） |  | 同上 |  |
| TransitionCond | 可能转向条件 |  |  | 同 LWProcessTrans.TransitionCond 语义（SQL/类名/CalCode） |
| TransitionCondT | 转移条件类型 | transitioncondt | 引擎源码语义（同 LWProcessTrans，架构文档） | 空=永真/F=永假/0=SQL/1=Java 类/2=规则引擎 |
| CondDesc | 条件描述 |  | Oracle 列注释 | **本表独有**：中文条件描述，LWProcessTrans 没有——人工看条件语义用它最方便 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ProcessId | LWProcess.ProcessId | N:1 | 条件属于哪个过程版本 |
| TransitionStart | LWActivity.ActivityId | N:1 | 起点节点 |
| TransitionEnd | LWActivity.ActivityId | N:1 | 终点节点 |

## 业务说明

⚠ **引擎读 LWProcessTrans，不读本表**：引擎代码对本表零引用（架构文档核实）——它是设计/查询用副本。实用姿势：人工理解条件语义查本表（有 CondDesc 中文描述），引擎实际判定以 LWProcessTrans 为准，两边不一致时信后者；本表查不到边时回 LWProcessTrans。
