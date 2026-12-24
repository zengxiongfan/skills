---
title: LWPrioritySQL 工作流节点优先级 SQL 表
type: 表结构
table: LWPrioritySQL
cn_name: 工作流节点优先级 SQL 表
schema: ICIS_PRD
domains: [出单]
pk: [ProcessId, Version, ActivityId]
summary: 按过程+活动粒度配置的优先级计算 SQL：引擎 ActivityOperatorNode 读它执行 PrioritySql 算出任务的 SQL 优先级（写 LWMission.SqlPriorityId）。查"任务为什么被标成紧急件"看它。
tags: [表结构, 出单, 工作流, 优先级]
related_docs: [工作流引擎控制机制（LWActivity-LWMission）]
updated: 2026-09-29
---
# LWPrioritySQL 工作流节点优先级 SQL 表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ProcessId | 流程号（PK） |  | Oracle 主键约束 (PROCESSID,VERSION,ACTIVITYID)（dbq.py 2026-09-29） |  |
| Version | 流程版本号（PK） |  | 同上 |  |
| ActivityId | 活动号（PK） |  | 同上 | 优先级按节点粒度配 |
| PriorityId | 优先级别 id |  |  | 对照 LWPriority（1 超期/2 紧急/3 加快/4 标准） |
| PrioritySql | 优先级别 SQL |  | 引擎源码 ActivityOperatorNode 引用（grep 命中，2026-09-29） | 引擎执行该 SQL 判定任务紧急度 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ProcessId | LWProcess.ProcessId | N:1 | 配置属于哪个过程版本 |
| ActivityId | LWActivity.ActivityId | N:1 | 配置挂在哪个节点 |
| PriorityId | LWPriority.PriorityId | N:1 | 判定结果对照的优先级字典 |

## 业务说明

任务紧急度的**节点级计算规则**：引擎（ActivityOperatorNode）建任务/查池时按 ProcessId+Version+ActivityId 取 PrioritySql 执行，结果写 LWMission.SqlPriorityId。与 LWPriority（字典）+ LWMission.StandEndDate（标准时限）配合构成工作池的排序/显色/超期提醒。理赔侧同构表在 CLM 库（LWClmPriority 系）。
