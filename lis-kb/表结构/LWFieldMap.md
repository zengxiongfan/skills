---
title: LWFieldMap 工作流字段映射表
type: 表结构
table: LWFieldMap
cn_name: 工作流字段映射表（TransferData→MissionPropN）
schema: ICIS_PRD
domains: [出单, 保全]
pk: [ActivityId, FieldOrder]
summary: 任务创建时 TransferData 业务变量→MissionPropN 的映射配置：承保链 0000001001 配 MissionProp1←ContNo/2←PrtNo/3←AppntNo…，保全 1002 配 MissionProp1←EdorAcceptNo。查"任务属性列装的是什么业务号"看它。
tags: [表结构, 出单, 保全, 工作流, 字段映射]
related_docs: [工作流引擎控制机制（LWActivity-LWMission）, 保全工作流引擎（LWEdorMission）]
updated: 2026-09-29
---
# LWFieldMap 工作流字段映射表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ActivityId | 活动号（PK） |  | Oracle 主键约束 (ACTIVITYID,FIELDORDER)（dbq.py 2026-09-29） | 对照 LWActivity；映射按活动粒度配（同 BusiType 不同活动可不同） |
| FieldOrder | 顺序号（PK） |  | 同上 |  |
| SourTableName / SourFieldName / SourFieldCName | 源表/源字段/中文名 |  |  | 源=调用方 TransferData 里的业务变量（如 ContNo），非物理表读取 |
| DestTableName / DestFieldName / DestFieldCName | 目标表/目标字段/中文名 |  |  | 目标=LWMISSION 的 MissionPropN |
| GetValue | 取数规则 |  |  | 源到目标的取数表达式 |
| GetValueType | 取数规则类型 |  | Oracle 列注释 |  |
| CanShow | 是否显示 |  | Oracle 列注释 | 工作池列表展示控制 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ActivityId | LWActivity.ActivityId | N:1 | 映射挂在哪个活动节点下 |

## 业务说明

引擎 Create 建任务时按本表把 TransferData 变量映射进 MissionProp1~20（ActivityOperatorNode :493-585）。**MissionProp 列的含义因 BusiType/活动而异**——查任务表里某列装的是什么，来这张表按 ActivityId 查映射，不要凭列名猜。

配置样例（UAT3，dbq.py 2026-09-29，生产以实查为准）：承保 0000001001 新契约复核配 MissionProp1←ContNo、2←PrtNo、3←AppntNo、4←AppntName、5←Operator、6←MakeDate、7←AgentCode、8←ManageCom。保全 BusiType=1002：0000000001 初核配 MissionProp1←EdorAcceptNo、2←OtherNo（保单号）等。理赔用 CLM.LWClmFieldMap，机制相同。
