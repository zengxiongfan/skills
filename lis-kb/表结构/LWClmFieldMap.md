---
title: LWClmFieldMap 理赔工作流字段映射表
type: 表结构
table: LWClmFieldMap
cn_name: 理赔工作流字段映射表
schema: CLM
domains: [理赔]
pk: [ActivityId, FieldOrder]
summary: 理赔工作流 TransferData→MissionPropN 映射：claim00001/00003 配 MissionProp1←RptNo 报案号、2←AssistNo 辅助立案号、3←RgtNo 总赔案号（贯穿定位键）。查 LWClmMission/LBClmMission 任务属性列含义看它。
tags: [表结构, 理赔, 工作流, 字段映射]
related_docs: [理赔工作流引擎（LWClmActivity-LWClmMission）, 理赔全流程简述]
updated: 2026-09-29
---
# LWClmFieldMap 理赔工作流字段映射表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ActivityId | 活动号（PK） |  | Oracle 主键约束 (ACTIVITYID,FIELDORDER)（dbq.py 2026-09-29） | claim 前缀活动 |
| FieldOrder | 顺序号（PK） |  | 同上 |  |
| SourTableName / SourFieldName / SourFieldCName | 源表/源字段/中文名 |  |  | 源=调用方 TransferData 业务变量 |
| DestTableName / DestFieldName / DestFieldCName | 目标表/目标字段/中文名 |  |  | 目标=LWCLMMISSION 的 MissionPropN |
| GetValue / GetValueType | 取数规则/类型 |  |  |  |
| CanShow | 是否显示 |  |  | 工作池列表展示控制 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ActivityId | LWClmActivity.ActivityId | N:1 | 映射挂在哪个活动节点下 |

## 业务说明

与出单 LWFieldMap 同构（11 列），机制相同（引擎建任务时按本表把 TransferData 变量映射进 MissionProp1~20）。**理赔定位键映射**（架构文档）：claim00001 报案登记/claim00003 受理登记配 MissionProp1←RptNo（报案号）、MissionProp2←AssistNo（辅助立案号）、MissionProp3←RgtNo（总赔案号）；claim00003 另配 MissionProp11←TaskSource、MissionProp12←RgtDate。
