---
title: LWClmPriority 理赔工作流任务优先级字典表
type: 表结构
table: LWClmPriority
cn_name: 理赔工作流任务优先级字典表
schema: CLM
domains: [理赔]
pk: [PriorityId]
summary: 理赔任务紧急度字典（4 行，与出单 LWPriority 值完全相同）：1 超期件/2 紧急件/3 加快件/4 标准件。LWClmMission.PriorityId 对照它。
tags: [表结构, 理赔, 工作流, 优先级]
related_docs: [理赔工作流引擎（LWClmActivity-LWClmMission）]
updated: 2026-09-29
---
# LWClmPriority 理赔工作流任务优先级字典表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| PriorityId | 优先级 id（PK） |  | Oracle 主键约束（dbq.py 2026-09-29） |  |
| PriorityName | 优先级名称 |  | UAT3 全量（dbq.py 2026-09-29，生产以实查为准） | 1=超期件/2=紧急件/3=加快件/4=标准件 |
| ColorId | 优先级显色 id |  | 同上 | 1/5/2/3 |
| Range | 时效范围 |  | 同上 | 200/90/75/50 |

## 表关联

（字典表，不持有外键；LWClmMission.PriorityId 指向本表，抽取器自动生成入边）

## 业务说明

理赔工作池的任务紧急度字典，全量 4 行，与出单 LWPriority 逐值相同（两库各配一份）。理赔侧另有 PrioritySQL/PriorityColor/PriorityType 同族表（架构文档表清单），机制同出单版。
