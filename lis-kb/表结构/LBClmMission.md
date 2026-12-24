---
title: LBClmMission 理赔工作流历史任务（归档）表
type: 表结构
table: LBClmMission
cn_name: 理赔工作流历史任务（归档）表
schema: CLM
domains: [理赔]
pk: [SerialNo]
summary: 理赔工作流任务归档表：任务处理完从 LWClmMission 迁入（加 SerialNo）。比出单版多两列 FirstOpenDetailDate/Time（用户首次进入案件详情时间，时效统计用）。查"任务去哪了/谁处理的"（LastOperator/OutDate）查它。
tags: [表结构, 理赔, 工作流, 归档]
related_docs: [理赔工作流引擎（LWClmActivity-LWClmMission）, 理赔全流程简述]
updated: 2026-09-29
---
# LBClmMission 理赔工作流历史任务（归档）表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| SerialNo | 流水号（PK） |  | Oracle 主键约束（dbq.py 2026-09-29） | 归档时生成；在途表是 MissionId+SubMissionId+ActivityId 三键 |
| MissionId / SubmissionId / ProcessId / ActivityId | 同 LWClmMission |  |  | 理赔主流程 ProcessId=LL00000001（LWClmCorresponding 9999 指针） |
| ActivityStatus | 任务状态 |  | 引擎归档机制（架构文档：Delete 环节置 3） | 3=完成归档；出现其他状态值时需核实写入来源（引擎正常归档固定置 3）。UAT3 观察到大量 status=1 行——成因未核实，测试环境现象，不代表生产 |
| MissionProp1 | 报案号 RptNo |  | LWClmFieldMap 映射（架构文档） | 按报案号查历史轨迹 |
| MissionProp2 | 辅助立案号 AssistNo |  | LWClmFieldMap 映射（架构文档） | 辅助立案号在 LLASSIST.AssistNo（图谱未收录） |
| MissionProp3 | 总赔案号 RgtNo |  | LWClmFieldMap 映射（架构文档） | 按赔案号查历史轨迹用这列；部分环节任务可能不带该值 |
| LastOperator | 最后处理人 |  |  | 归档任务的"谁处理的" |
| OutDate / OutTime | 离开（完成/转出）时间 |  |  |  |
| FirstOpenDetailDate / FirstOpenDetailTime | 用户首次进入案件详情日期/时间 |  | Oracle 列注释（dbq.py 2026-09-29） | **理赔特有列**（出单版无）：工作流时效统计起点 |
| DefaultOperator / CreateOperator / InDate / StandEndDate | 同在途表 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ActivityId | LWClmActivity.ActivityId | N:1 | 节点配置（24 个 claim 活动） |
| ProcessId | LWClmProcess.ProcessId | N:1 | 过程/边配置 |
| MissionProp1 | LLReport.RptNo | N:1 | 软关联（字段映射非外键）：报案号 |
| MissionProp3 | LLRegister.RgtNo | N:1 | 软关联：总赔案号（MissionProp2=AssistNo 辅助立案号在 LLASSIST，图谱未收录） |

## 业务说明

理赔工作流的**历史任务归档表**（52 列，比出单版 LBMISSION 多 FirstOpenDetail 两列）。任务处理完从 LWClmMission 删除、归档进本表。查"任务消失/历史轨迹/谁处理的"按 MissionProp1=报案号 或 MissionProp3=赔案号 来查。⚠ UAT3 观察到表内混有出单侧数字串活动任务（与 LWClmMission 同现象，测试环境数据，不代表生产）——统计或检索理赔任务时加 `WHERE ActivityId LIKE 'claim%'` 过滤更稳。

判断"环节是否真正处理完"看 ActivityStatus=3，不要只看"在归档表里"。
