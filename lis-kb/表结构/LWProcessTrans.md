---
title: LWProcessTrans 工作流转移（边）配置表
type: 表结构
table: LWProcessTrans
cn_name: 工作流转移（边）配置表
schema: ICIS_PRD
domains: [出单, 保全]
pk: [TransitionId]
summary: 工作流的"边"：TransitionStart→TransitionEnd 两活动间的转移+条件（TransitionCondT：空=永真/F=永假/0=SQL/1=Java类/2=规则引擎）。引擎路由只认这张表（LWCondition 是查询用副本）。查"流程为什么这么走/条件是什么"看它。
tags: [表结构, 出单, 保全, 工作流, 路由条件, 流程配置]
related_docs: [工作流引擎控制机制（LWActivity-LWMission）, 保全工作流引擎（LWEdorMission）]
updated: 2026-09-29
---
# LWProcessTrans 工作流转移（边）配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| TransitionId | 转移 id（PK） |  | Oracle 主键约束（dbq.py 2026-09-29） |  |
| ProcessId | 过程号 |  |  | 与 LWProcess.Version 配对 |
| Version | 版本号 |  |  |  |
| TransitionStart | 转移起点活动号 |  |  | 对照 LWActivity.ActivityId |
| TransitionEnd | 转移终点活动号 |  |  | 同上；ActivityOperatorNode 构造器按当前节点查本表得前驱/后继列表(:145-169) |
| TransitionCond | 转移条件 |  |  | TransitionCondT=0 时为 SQL（`?变量?` 占位符由 TransferData 代入，分号分隔多条须每条返回非空）；=1 时为 Java 类名；=2 时为 CalCode |
| TransitionCondT | 转移条件类型 | transitioncondt | 引擎源码 CheckTransitionCondition(:923)（架构文档）+ LDCODE 码表（UAT3） | 空=永真/F=永假(聚合控制占位)/0=SQL/1=Java 类/2=规则引擎；**LDCODE（UAT3）只配了 0-默认(SQL)/1-服务类，F/2/空 是代码语义，码表不全** |
| TransitionModel | 转移时方式 |  | Oracle 列注释 |  |
| StartType | 起点类型 |  | Oracle 列注释 |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ProcessId | LWProcess.ProcessId | N:1 | 边属于哪个过程版本 |
| TransitionStart | LWActivity.ActivityId | N:1 | 起点节点 |
| TransitionEnd | LWActivity.ActivityId | N:1 | 终点节点 |

## 业务说明

工作流三层模型的**边层**：节点间怎么跳、什么条件下跳全在这张表。引擎 CreateNext(:808) 对每个后继节点查本表该边 → CheckTransitionCondition 判定 → 满足才建下一节点任务。条件 SQL 样例（承保链）：`select distinct 1 from dual where '?UWFlag?' in ('9','4','1','2','a') and '?UWUpReport?'='0'`——`?变量?` 是调用方 TransferData 里的业务变量名，不是表字段。

**引擎读本表不读 LWCondition**：LWCONDITION 结构相同但是设计/查询用副本（引擎代码零引用）——两边不一致时以本表为准。
