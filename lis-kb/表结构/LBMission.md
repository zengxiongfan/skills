---
title: LBMission 工作流历史任务（归档）表
type: 表结构
table: LBMission
cn_name: 工作流历史任务（归档）表
schema: ICIS_PRD
domains: [出单]
pk: [SerialNo]
summary: 出单工作流任务归档表：任务处理完（ActivityStatus=3）从 LWMission 复制迁入并加 SerialNo 主键。查"任务去哪了/谁处理的/什么时候处理完"（LastOperator/OutDate）查这张表。
tags: [表结构, 出单, 工作流, 归档]
related_docs: [工作流引擎控制机制（LWActivity-LWMission）, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LBMission 工作流历史任务（归档）表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| SerialNo | 流水号（PK） |  | Oracle 主键约束（dbq.py 2026-09-29） | 归档时生成；在途表是 MissionId+SubMissionId+ActivityId 三键 |
| MissionId / SubmissionId / ProcessId / ActivityId | 同 LWMission |  |  | 归档保留原任务键；ActivityId 对照 LWActivity |
| ActivityStatus | 任务状态 |  | 引擎归档机制（架构文档：Delete 环节置 3） | 3=完成归档；出现其他状态值时需核实写入来源（引擎正常归档固定置 3） |
| MissionProp1 / MissionProp2 | 保单号/投保单号 |  | 同 LWMission（LWFieldMap 映射） | 按保单号查历史轨迹 |
| LastOperator | 最后处理人 |  |  | 归档任务的"谁处理的" |
| OutDate / OutTime | 离开（完成/转出）时间 |  |  | 归档任务的"什么时候处理完" |
| DefaultOperator / CreateOperator / InDate | 同在途表 |  |  | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ActivityId | LWActivity.ActivityId | N:1 | 节点配置 |
| ProcessId | LWProcess.ProcessId | N:1 | 过程/边配置 |
| MissionProp1 | LCCont.ContNo | N:1 | 软关联：承保链 MissionProp1=ContNo |
| MissionProp2 | LCCont.PrtNo | N:1 | 软关联：承保链 MissionProp2=PrtNo |

## 业务说明

出单工作流的**历史任务归档表**（W/B 分工的 B）：引擎 Delete 环节把 LWMission 行复制进本表、补 SerialNo/OutDate/OutTime/LastOperator、ActivityStatus 置 3，然后删在途行。SubMissionId 保留"同一单同一环节第几次进入"的序号——照会回流、问题件修改后再进同一环节时序号递增，历史轨迹按 MissionId+SubMissionId 排序即完整流转链。

保全/理赔的归档表分别是 POS.LBEdorMission、CLM.LBClmMission。
