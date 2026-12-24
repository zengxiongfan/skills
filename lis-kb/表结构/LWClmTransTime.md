---
title: LWClmTransTime 理赔工作流流转时限配置表
type: 表结构
table: LWClmTransTime
cn_name: 理赔工作流流转时限配置表
schema: CLM
domains: [理赔]
pk: [TimeId, ProcessId, ActivityId]
summary: 理赔特有的流转时限配置：引擎 ActivityOperatorNode 按 TimeId+ProcessId+ActivityId 取 TimeFlag+TransitionTime，经 WorkCalendarService 算出任务的标准结束时间（写 LWClmMission.StandEndDate）。⚠ UAT3 配置观察：配的全是出单系过程号（0000000003 等），无 LL00000001 行——生产以实查为准。
tags: [表结构, 理赔, 工作流, 时效]
related_docs: [理赔工作流引擎（LWClmActivity-LWClmMission）]
updated: 2026-09-29
---
# LWClmTransTime 理赔工作流流转时限配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| TimeId | 时效 id（PK） |  | Oracle 主键约束 (TIMEID,PROCESSID,ACTIVITYID)（dbq.py 2026-09-29） |  |
| ProcessId | 过程号（PK） |  | 同上 | UAT3 配置观察：11 个过程号全为出单系（0000000003/6100100008/6100100026/6300400002 等），无 LL00000001（生产以实查为准） |
| ActivityId | 活动号（PK） |  | 同上 | UAT3 配置观察：为出单数字串活动（0000001149 核保订正/0000001150 待签单等） |
| BusiType | 业务类型 |  |  |  |
| TimeFlag | 时效类型 |  | NCM 引擎源码 ActivityOperatorNode:387 注释"时效类型"（2026-09-29） | 传给 WorkCalendarService.getStandEndTimes |
| TransitionTime | 时效 |  | NCM 引擎源码 :388 注释"时效"（UAT3 样例 '24-00'/'02-00'/'01-00'，具体格式单位未从代码核实） | 传给 WorkCalendarService.getStandEndTimes 计算标准结束时间 |
| ManageCom | 管理机构 |  |  | 时限可按机构差异化配置 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ProcessId | LWClmProcess.ProcessId | N:1 | 时限挂在哪个过程下（UAT3 配置的过程号未在 LWClmProcess 登记，边为配置语义） |
| ActivityId | LWClmActivity.ActivityId | N:1 | 时限挂在哪个节点下（同上，UAT3 配置为出单系活动号） |

## 业务说明

**理赔特有表**（出单库无对应表，出单侧时效走 LWActivity.Timeout 等列）：NCM 引擎建任务时按 TimeId+ProcessId+ActivityId 查本表，取 TimeFlag+TransitionTime 调 WorkCalendarService.getStandEndTimes 计算标准结束时间，写 LWClmMission.StandEndDate/StandEndTime——工作池的超期提醒（LWClmPriority 超期件判定）依赖它。

⚠ UAT3 配置观察（测试环境，生产以实查为准）：全表过程号/活动号均为**出单系编码**（0000000003 承保过程、0000001150 待签单等），理赔主流程 LL00000001 的 claim 活动没有时限配置行。若目标环境同样缺失，claim 任务的 StandEndDate 将无从计算——排查"理赔任务不显示超期"时先实查本表有没有 claim 系配置行。
