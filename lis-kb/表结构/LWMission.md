---
title: LWMission 工作流在途任务表
type: 表结构
table: LWMission
cn_name: 工作流在途任务表
schema: ICIS_PRD
domains: [出单]
pk: [MissionId, SubmissionId, ActivityId]
summary: 出单工作流引擎的在途任务表（工作池查它）：承保链 MissionProp1=保单号/MissionProp2=投保单号（LWFieldMap 映射）。处理完归档进 LBMission。查"任务卡在哪"从这张表入手。
tags: [表结构, 出单, 工作流, 任务池]
related_docs: [工作流引擎控制机制（LWActivity-LWMission）, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LWMission 工作流在途任务表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| MissionId | 任务号（PK） |  | 引擎源码 PubFun1.CreateMaxNo("MissionID",20)（架构文档） | 多起点并行时事后统一 MissionID |
| SubmissionId | 子任务号（PK） |  | 引擎源码（架构文档） | 同一单同一环节第几次进入的序号，路由建后续时=已有数+1；聚合节点取 LBMission 最大值+1 |
| ProcessId | 过程号 |  |  | 承保当前指针=6100100024 v17（LWCorresponding） |
| ActivityId | 活动号（PK） |  |  | 对照 LWActivity；承保链 0000001001 新契约复核→0000001150 待签单等 |
| ActivityStatus | 任务状态 |  | 代码注释 ActivityOperatorNode(:345-347)（架构文档） | 0=产生中(长事务)/1=待处理/2=处理中/3=完成(归档进 LBMission)/4=暂停/9=聚合等待 |
| MissionProp1 | 保单号 ContNo |  | LWFieldMap 映射（0000001001 行 MissionProp1←ContNo，UAT3 dbq.py 2026-09-29） | 承保链定位键；按保单号查在途任务用这列 |
| MissionProp2 | 投保单号 PrtNo |  | LWFieldMap 映射（dbq.py 2026-09-29） | 承保链第二定位键 |
| MissionProp3~25 | 其余挂载属性 |  | LWFieldMap 配置 | 承保链 3=AppntNo/4=AppntName/5=Operator/6=MakeDate/7=AgentCode/8=ManageCom；不同 BusiType 映射不同，查 LWFieldMap |
| DefaultOperator | 默认处理人 |  |  | 空=公共池；认领(apply)后写当前操作员 |
| LastOperator | 最后操作人 |  |  | |
| InDate / OutDate | 进/出任务池时间 |  |  | |
| StandEndDate / StandEndTime | 标准完成时限 |  |  | 逾期检测用（时效配置驱动） |
| PriorityId / SqlPriorityId | 时效优先级/SQL 优先级 |  |  | 对照 LWPriority；SQL 优先级按 LWPrioritySQL 节点级配置计算 |
| TimeId | 时效配置 id |  |  | |
| MainMissionId | 主任务号 |  |  | 多起点并行时归拢用 |
| OperateCom | 操作机构 |  |  | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ActivityId | LWActivity.ActivityId | N:1 | 节点配置（服务挂载/聚合/起止类型） |
| ProcessId | LWProcess.ProcessId | N:1 | 过程/边配置 |
| MissionProp1 | LCCont.ContNo | N:1 | 软关联（字段映射非外键）：承保链 MissionProp1=ContNo（LWFieldMap 配置） |
| MissionProp2 | LCCont.PrtNo | N:1 | 软关联：承保链 MissionProp2=PrtNo（投保单号） |
| PriorityId | LWPriority.PriorityId | N:1 | 任务紧急度（超期/紧急/加快/标准件） |

## 业务说明

出单工作流引擎的**在途任务实例表**（W/B 分工的 W）：工作池页面查它（按 ActivityId+DefaultOperator）。任务处理完从本表删除、归档进 LBMission——查"任务消失/历史轨迹"去 LBMission。ActivityStatus=9 卡住=聚合等待（Together=1 节点在等前驱分支，查 LWProcessTrans 前驱）。建后续节点时引擎在 LWLock 加锁（locktype=8）防并发重复建任务。

MissionId+SubMissionId+ActivityId 三键（Oracle 主键约束核实，UAT3 dbq.py 2026-09-29）。保全/理赔的在途任务分别在 POS.LWEdorMission、CLM.LWClmMission，不混用本表。
