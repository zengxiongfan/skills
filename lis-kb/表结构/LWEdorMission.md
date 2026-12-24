---
title: LWEdorMission 保全工作流在途任务表
type: 表结构
table: LWEdorMission
cn_name: 保全工作流在途任务表
schema: POS
domains: [保全]
pk: [MissionID, SubMissionID, ActivityID]
summary: 保全 POSA 工作流的在途任务实例表（POS 库）。活动配置在出单库 ICIS_PRD.LWACTIVITY（BusiType=1002，跨库架构）。查在途任务：MissionProp1=EdorAcceptNo 受理号、MissionProp2=OtherNo 保单号。ActivityStatus=1 表示在途。
tags: [表结构, 保全, 工作流]
related_docs: [保全工作流引擎（LWEdorMission）, 线下常规保全业务流程简述]
updated: 2026-09-29
---
# LWEdorMission 保全工作流在途任务表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| MissionID | 任务实例号（PK） | | | |
| SubMissionID | 子任务号（PK） | | | |
| ProcessID | 流程号 | | | 保全 1002→ProcessID 6100200032（ICIS_PRD.LWCORRESPONDING） |
| ActivityID | 活动号（PK） | | | 保全活动链 16 个（0000000001 初核→0000000009 结案），配置在 ICIS_PRD.LWACTIVITY BusiType=1002 |
| ActivityStatus | 任务状态 | | UAT3 实数据 GROUP BY 仅 1 一个值（dbq.py 2026-09-29）+ 架构文档（归档机制 ActivityStatus=3） | 在途表实数据全为 1（待处理）；3=完成归档（只见于 LBEdorMission） |
| MissionProp1 | 保全受理号 EdorAcceptNo | | LWFIELDMAP BusiType=1002 映射（架构文档）+ 源码 ActivityOperatorNode | 查在途任务按它 |
| MissionProp2 | OtherNo（保单号） | | 同上 | 按保单号查任务 |
| MissionProp3~25 | 其余挂载属性（ScanOperator/InputDate/AppType/ManageCom/AppntName 等） | | ICIS_PRD.LWFIELDMAP BusiType=1002 | 映射配置查 LWFIELDMAP |
| DefaultOperator | 默认处理人 | | | 空=进公共池（被授权人历史处理过该单会主动置空，引擎 ActivityOperatorNode:428） |
| LastOperator | 最后处理人 | | | |
| CreateOperator | 创建人 | | | |
| InDate / InTime | 进入任务池时间 | | | |
| OutDate / OutTime | 离开（完成/转出）时间 | | | |
| StandEndDate / StandEndTime | 标准完成时限 | | | 逾期检测用 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| MissionProp1 | LPEdorApp.EdorAcceptNo | N:1 | 软关联（字段映射非外键），一个受理多个节点任务 |
| ActivityID | LWACTIVITY.ActivityID | N:1 | 跨库：活动配置在出单库 |

## 业务说明

保全工作流在途任务实例（POS 库）。⚠ 跨库架构：任务数据在 POS 库，但活动/路由/服务挂载配置全在出单库 ICIS_PRD（LWACTIVITY/LWPROCESSTRANS/LWFIELDMAP，BusiType=1002）——查"流程为什么这么走"去出单库，查"任务卡在哪/谁处理"查本表。任务完成归档后从本表删除、进 LBEdorMission（查"任务消失"查历史表）。UAT3 在途 2.1 万行。锁表 LWEdorLock 同库。
