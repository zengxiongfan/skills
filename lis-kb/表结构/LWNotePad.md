---
title: LWNotePad 工作流照会记事本表
type: 表结构
table: LWNotePad
cn_name: 工作流照会记事本表
schema: ICIS_PRD
domains: [出单]
pk: [SerailNo]
summary: 工作流任务的照会/记事本：Notetype 区分照会种类（核保/新单/相似客户…），Notestate 走未发出→已发出→已回复→已解决状态机。核保服务（UWConfirmBeforeEndService 等）与 WorkFlowNotePadBL 读写。注意主键列名是 SerailNo（Oracle 拼写如此）。
tags: [表结构, 出单, 工作流, 照会, 记事本]
related_docs: [工作流引擎控制机制（LWActivity-LWMission）, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LWNotePad 工作流照会记事本表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| SerailNo | 流水号（PK） |  | Oracle 主键约束（dbq.py 2026-09-29） | ⚠ 列名就是 SerailNo（SERAIL 拼写，非 SERIAL），SQL 里写错查不到 |
| MissionId / SubmissionId | 任务号/子任务号 |  |  | 对照 LWMission（任务归档后记事本行保留） |
| ActivityId | 活动号 |  |  | 对照 LWActivity |
| OtherNoType / OtherNo | 其他号码类型/号码 |  |  | 业务单号（如投保单号） |
| Notetype | 记事本类型 | notetype | LDCODE 码表（dbq.py 2026-09-29） | 1=核保照会/2=新单照会/3=相似客户处理照会/4=IPMI续保保单付款非本人照会/6=电销照会 |
| Notestate | 记事本状态 | notestate | LDCODE 码表（UAT3） | 1=未发出/2=已发出/3=已回复未解决/4=已解决/5=作废 |
| NoteContent | 记事内容 |  | Oracle 列注释 | CLOB |
| ManageCom | 管理机构 |  |  |  |
| CancelDate / CancelTime | 作废日期/时间 |  |  |  |
| RiskTolAnswerFlag | 保险需求评估是否修改标记 |  | Oracle 列注释 |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| MissionId | LWMission.MissionId | N:1 | 记事本挂在哪个任务实例上（软关联，任务归档后行保留） |
| ActivityId | LWActivity.ActivityId | N:1 | 挂在哪个环节 |

## 业务说明

工作流的**照会/记事本**：核保结论、照会内容按任务+活动挂在这里。写入方（源码 grep 2026-09-29）：`workflow\tb\WorkFlowNotePadBL/UI`（通用入口）、`UWConfirmBeforeEndService`/`RnewUWConfirmBeforeEndService`（人工核保结束前写核保照会）、`cbcheck\DelPrtBL/PrtReplaceBL`（单证补打）、`bq\SameMobileCheck`、`claim\LLInqNotePadBL`（理赔调查）。照会状态机（Notestate）与承保链照会环节（0000001004 新契约照会处理）配合：回复后任务回流。理赔侧同构表 CLM.LWClmNotePad（493 行，结构精简版：NotepadCont 文本列）。
