---
title: LWClmMission 理赔工作流在途任务表
type: 表结构
table: LWClmMission
cn_name: 理赔工作流在途任务表
schema: CLM
domains: [理赔]
pk: [MissionId, SubmissionId, ActivityId]
summary: 理赔工作流引擎的在途任务表（工作池查它）：MissionProp1=报案号/2=辅助立案号/3=总赔案号，ActivityId 为 claim 系活动。处理完归档进 LBClmMission。注意表内混有出单侧数字串活动任务。
tags: [表结构, 理赔, 工作流, 任务池]
related_docs: [理赔工作流引擎（LWClmActivity-LWClmMission）, 理赔全流程简述]
updated: 2026-09-29
---
# LWClmMission 理赔工作流在途任务表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| MissionId | 任务号(联合主键) |  |  |  |
| SubmissionId | 提交号(联合主键) |  |  |  |
| ProcessId | 过程号 |  |  | 理赔主流程=LL00000001（BusiType 9999，LWClmCorresponding 指针） |
| ActivityId | 活动号(联合主键) |  | 实数据 GROUP BY（dbq.py 2026-09-29） | claim 系：claim00001 报案登记/00002 辅助立案/00003 受理登记/00004 案件初审/00005 报案管理/00010 案件复核/00011 支付待处理/00012 退票/00099 报案关闭/claim10001~10010 调查协谈呈报合议重核系；**表内混有出单侧数字串活动（0000001001 新契约复核等，约 2 万行）——查理赔任务必须加 ActivityId LIKE 'claim%' 过滤**（claim* 在途共 53927 条） |
| ActivityStatus | 活动状态 |  |  | 同出单引擎语义（3=归档）；处理完删除本表进 LBClmMission |
| MissionProp1 | 报案号 |  | Oracle 列注释 + LWClmFieldMap 映射 | =RptNo |
| MissionProp2 | 辅助立案号 |  | Oracle 列注释 | =AssistNo |
| MissionProp3 | 总赔案号 |  | Oracle 列注释 | =RgtNo（按赔案号找在途任务用这列） |
| MissionProp11 | 工作池任务来源 |  | Oracle 列注释 | claim00002 时 0-报案登记/1-受理登记/2-微信APP报案（assisttasksource）；claim00003 时 0-新增报案/1-辅助立案/2-任务分配/3-沛合推送（rgttasksource） |
| MissionProp21/22 | 工作池状态/返回等待池原因 |  | Oracle 列注释 | 21: 0-工作池,1-等待池 |
| DefaultOperator | 默认处理人 |  |  | 工作池按 ActivityID+DefaultOperator 查任务 |
| InDate/OutDate | 进出池时间 |  |  |  |
| MainMissionId | 主任务号 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ActivityId | LWClmActivity.ActivityId | N:1 | 活动配置（24 个 claim 活动，BusiType=9999，全在 CLM 库） |
| ProcessId | LWClmProcess.ProcessId | N:1 | 过程/边配置（LWClmProcessTrans 转移条件） |
| MissionProp1 | LLReport.RptNo | N:1 | 软关联（字段映射非外键）：报案号，按报案号找在途任务 |
| MissionProp3 | LLRegister.RgtNo | N:1 | 软关联：总赔案号（MissionProp2=AssistNo 辅助立案号在 LLASSIST，图谱未收录） |

## 业务说明

理赔工作流引擎（与出单引擎同源，表全套改名 LWClm*/LBClm*）的在途任务表。排查"任务卡在哪/去哪了"：按 MissionProp3=RgtNo 查本表看 ActivityId；查不到就是已归档，去 LBClmMission（含 LastOperator/OutDate）。自动理赔案件（RgtState=1）不落初审任务（claim00003→claim00004 转移条件含 RgtState<>'1'）。流转到 claim00002/00003/00005 时引擎钩子自动加理赔限标（LLInsuranceBL），不是人工操作。

**实数据陷阱**：本表混有出单侧数字串活动任务（核心库同活动在 ICIS_PRD.LWMission 有 4285 条 vs 本表 25 条，疑核心侧少量混写/测试数据）——统计理赔在途量或找理赔任务时务必 `WHERE ActivityId LIKE 'claim%'`。
