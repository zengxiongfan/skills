---
title: LLRegister 立案主表
type: 表结构
table: LLRegister
cn_name: 立案主表
schema: CLM
domains: [理赔]
pk: [RgtNo]
summary: 理赔状态机主轴所在：RgtClmState 贯穿报案→立案→初审→复审→结案→完成全程，EndCaseFlag 标记结案。总赔案号 RgtNo(86 开头) 是全流程第一定位键，LLClaim.ClmNo 同值。
tags: [表结构, 理赔, 立案, 状态机, 核心表]
related_docs: [理赔全流程简述, 理赔工作流引擎（LWClmActivity-LWClmMission）]
updated: 2026-12-14
---
# LLRegister 立案主表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RgtNo | 总赔案号(主键) |  |  | 86+日期+流水（实数据验证，PubFunSerialNo）；贯穿全程的主定位键，LLClaim.ClmNo 同值 |
| CustomerNo | 出险人客户号 |  |  |  |
| AccNo | 事件号 |  |  | →LLAccident |
| RgtClmState | 赔案状态(状态机主轴) | rgtclmstate | 四层核验：源码值分布 grep（ncm-main-new，写 '50'/'40'/'30'）+ 源码 codetype='rgtclmstate' 引用 25 处 + UAT3 ICIS_PRD.LDCODE 实存 8 值 + 实数据 GROUP BY（dbq.py 2026-09-29） | 码表:10-报案(2279),15-辅助立案(34),20-立案(1114),30-初审(1862),40-复审(85),50-结案(1830),60-完成,70-关闭；**实数据另有 '2' 41 行**（注释"20-立案"实写'2'的历史数据，码表无 2）；注释里的 35-预付码表未配（仅 LLClaim.ClmState 实存 6 行） |
| RegisterState | 立案状态 | registerstate | 源码 codetype='registerstate' 引用 6 处 + UAT3 ICIS_PRD.LDCODE 实存 4 值 + 实数据 GROUP BY（dbq.py 2026-09-29） | 码表:0-立案(727),1-立案完成(3665),2-申请退回(109),3-报案关闭(680)；**注释写 2-不予立案/3-案件撤销，与码表不一致，以码表为准**；NULL 2064 行 |
| RgtState | 案件类型 | rgtstate | 源码 codetype='rgtstate' 引用 5 处 + UAT3 ICIS_PRD.LDCODE 实存 6 值 + 实数据 GROUP BY（dbq.py 2026-09-29） | 同 LLReport.RgtState：码表 1-自动/2-简易/3-标准/4-简易及标准/5-半流程/6-自动受理；实数据 3-标准(3928)与 11-普通(1808,外部渠道写,码表无)为主 |
| EndCaseFlag | 是否结案 | endcaseflag | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存 2 值 + 实数据 GROUP BY（dbq.py 2026-09-29）；源码无 codetype 字面引用 | 0-未结(3440),1-已结(1887)；NULL 1918 行（未走结案环节的在途/历史案件） |
| EndCaseDate/EndCaseTime | 结案日期/时间 |  |  |  |
| RgtConclusion | 立案结论 | rgtconclusion | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存（dbq.py 2026-09-29） | 01-立案通过,02-转辅助立案 |
| IsNonAutomaticClaims | 是否强制人工审核 | isnonautomaticclaims | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存（dbq.py 2026-09-29） | 0-否,1-是；=1 时快赔也不自动结案 |
| RgtTaskSource | 任务来源 | rgttasksource | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存（dbq.py 2026-09-29） | 0-新增报案,1-辅助立案,2-任务分配,3-沛合推送 |
| RgtDate/RgtFinishDate | 立案日期/立案完成日期 |  |  |  |
| KpFlag | 快赔初筛标记 | KPFlag | Oracle 列注释 + 本地知识库 LDCODE（kb.py code） | 1-快赔初筛通过,2-通过自动理赔（注释写 -1/-2 与实写 1/2 不一致） |
| ClaimDutyFlag | 匹配责任标记 |  |  | 0-未点击过匹配责任,1-匹配过（不涉及成败） |
| EstimatedAmount | 估算金额 |  | NCM PRD LLRegisterSchema.java getEstimatedAmount()，2026-12-14 |  |
| RgtReceiveType | 收单类型 | reportreceivetype | 本地知识库 LDCODE 已固化（kb.py code reportreceivetype） | 01-影像材料,02-实物材料 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| AccNo | LLAccident.AccNo | N:1 |  |
| CustomerNo | LDPerson.CustomerNo | N:1 | 跨库：出险人客户主档在核心库（ICIS_PRD） |
| RgtNo | LLReportRelaRegister.RgtNo | 1:N | 报案关联（RealRgtFlag 区分临时/真立案） |
| RgtNo | LLClaim.RgtNo | 1:1 | 赔案计算（ClmNo=RgtNo） |
| RgtNo | LLClaimPolicy.RgtNo | 1:N | 匹配保单 |
| RgtNo | LLClaimDuty.RgtNo | 1:N | 责任理算 |
| RgtNo | LLContRelation.RgtNo | 1:N | 赔案关联保单（抄单） |
| RgtNo | LJACLMPayPerson.RgtNo | 1:N | 应付款人快照 |

## 业务说明

立案主表，理赔状态机主轴。受理登记核心 BL 是 `claimmanage\LLRegisterBL`（线上 AUTOSUBMIT 与线下页面 SUBMIT 汇合点），案件类型判定在 `LLCaseTypeBL`。RgtClmState 是排查案件进度的第一字段：10 报案→20 立案→30 初审→40 复审→50 结案→60 完成；复审驳回会置回 '30'。快赔自动结案条件：RgtState=1 且 IsNonAutomaticClaims≠1 且未命中 KP046 规则。

注意三个值域坑：RgtClmState 历史数据有 '2'（=20 立案的旧写法）；RegisterState 注释与码表不一致（2-申请退回/3-报案关闭，以码表为准）；RgtState 有码表外的 11-普通案件（外部渠道写入）。工作流在途任务查 LWClmMission（MissionProp3=RgtNo），历史查 LBClmMission。
