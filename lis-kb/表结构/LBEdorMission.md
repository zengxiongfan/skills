---
title: LBEdorMission 保全工作流历史任务表
type: 表结构
table: LBEdorMission
cn_name: 保全工作流历史任务表
schema: POS
domains: [保全]
pk: [SerialNo]
summary: 保全工作流任务归档表（POS 库）：任务完成（ActivityStatus=3）后从 LWEdorMission 迁入，结构同在途表加 SerialNo 主键。查"任务为什么消失"、被授权人公共池判断（是否处理过该受理号）都查它。
tags: [表结构, 保全, 工作流]
related_docs: [保全工作流引擎（LWEdorMission）]
updated: 2026-09-29
---
# LBEdorMission 保全工作流历史任务表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| SerialNo | 流水号（PK） | | | 归档后主键（在途表是 MissionID+SubMissionID+ActivityID 三键） |
| MissionID / SubMissionID / ProcessID / ActivityID | 同 LWEdorMission | | | ActivityID 对照 ICIS_PRD.LWACTIVITY BusiType=1002 |
| ActivityStatus | 任务状态 | | UAT3 实数据 GROUP BY：1(498),3(184421)（dbq.py 2026-09-29） | 3=完成归档（主体）；1 少量残留（疑未正常归档，排查时可关注） |
| MissionProp1 | 保全受理号 EdorAcceptNo | | LWFIELDMAP BusiType=1002 映射（架构文档） | |
| MissionProp2 | OtherNo（保单号） | | 同上 | |
| LastOperator / OutDate / OutTime | 最后处理人/离开时间 | | | 归档任务的"谁在什么时候处理完" |
| DefaultOperator / CreateOperator / InDate | 同在途表 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| MissionProp1 | LPEdorApp.EdorAcceptNo | N:1 | 软关联 |
| ActivityID | LWACTIVITY.ActivityID | N:1 | 跨库：活动配置在出单库 |

## 业务说明

保全工作流任务归档表：与 LWEdorMission 同构（加 SerialNo），任务完成（ActivityStatus=3）后迁入。UAT3 12 万行，是保全任务量的主体。两个高频排查场景：①任务从在途表"消失"→ 在本表按 MissionProp1=受理号 查归档记录；②任务没分到人（公共池）→ 引擎判断被授权人是否处理过该受理号时会查本表 MissionProp1 相同且 activityid in ('0000000001','0000000033') 的 lastoperator 记录（ActivityOperatorNode:428）。打回初核的查法分两处：从复核打回查在途表，从审批等其他节点打回查本表。
