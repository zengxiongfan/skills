---
title: LWClmNotePad 理赔工作流记事本表
type: 表结构
table: LWClmNotePad
cn_name: 理赔工作流记事本表
schema: CLM
domains: [理赔]
pk: [SerialNo]
summary: 理赔工作流记事本（出单 LWNotePad 的精简同构版）：NotepadCont 存文本，按任务+活动挂理赔环节备注。无 Notetype/Notestate 状态机（出单版有）。
tags: [表结构, 理赔, 工作流, 记事本]
related_docs: [理赔工作流引擎（LWClmActivity-LWClmMission）]
updated: 2026-09-29
---
# LWClmNotePad 理赔工作流记事本表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| SerialNo | 流水号（PK） |  | Oracle 主键约束（dbq.py 2026-09-29） |  |
| MissionId / SubmissionId | 任务号/子任务号 |  |  | 对照 LWClmMission |
| ActivityId | 活动号 |  |  | 对照 LWClmActivity（claim 前缀） |
| OtherNoType / OtherNo | 其他号码类型/号码 |  |  | 业务单号（报案号/赔案号） |
| NotepadCont | 记事内容 |  | Oracle 列注释 | VARCHAR2(3000)（出单版是 CLOB NoteContent，列名不同） |
| Operator / ManageCom | 操作人/管理机构 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| MissionId | LWClmMission.MissionId | N:1 | 记事本挂在哪个任务实例上（软关联） |
| ActivityId | LWClmActivity.ActivityId | N:1 | 挂在哪个环节 |

## 业务说明

理赔工作流记事本：结构与出单 LWNotePad 同源但精简（13 列 vs 19 列，无 Notetype/Notestate 状态机，文本列改名 NotepadCont）。排查理赔任务备注时查本表；理赔业务侧的照会/调查内容另有 LL 系业务表承载。
