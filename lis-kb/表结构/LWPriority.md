---
title: LWPriority 工作流任务优先级字典表
type: 表结构
table: LWPriority
cn_name: 工作流任务优先级字典表
schema: ICIS_PRD
domains: [出单]
pk: [PriorityId]
summary: 任务紧急度字典（4 行）：1 超期件/2 紧急件/3 加快件/4 标准件，Range 为时效范围阈值、ColorId 控工作池显色。LWMission.PriorityId 对照它。
tags: [表结构, 出单, 工作流, 优先级]
related_docs: [工作流引擎控制机制（LWActivity-LWMission）]
updated: 2026-09-29
---
# LWPriority 工作流任务优先级字典表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| PriorityId | 优先级 id（PK） |  | Oracle 主键约束（dbq.py 2026-09-29） |  |
| PriorityName | 优先级名称 |  | UAT3 全量（dbq.py 2026-09-29，生产以实查为准） | 1=超期件/2=紧急件/3=加快件/4=标准件 |
| ColorId | 优先级显色 id |  | 同上 | 工作池列表按紧急度显色：1/5/2/3 |
| Range | 时效范围 |  | 同上 | 200/90/75/50（超期件 200 为最宽阈值） |

## 表关联

（字典表，不持有外键；LWMission.PriorityId、LWPrioritySQL.PriorityId 指向本表，抽取器自动生成入边）

## 业务说明

任务紧急度字典（UAT3 全量 4 行，生产以实查为准）。LWMission 的 PriorityId（时效优先级）/SqlPriorityId（SQL 优先级）对照本表；节点级优先级计算规则在 LWPrioritySQL。理赔侧同构表 CLM.LWClmPriority（UAT3 值相同：超期/紧急/加快/标准件）。
