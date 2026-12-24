---
title: LLReport 报案主表
type: 表结构
table: LLReport
cn_name: 报案主表
schema: CLM
domains: [理赔]
pk: [RptNo]
summary: 理赔流程起点主表，一次报案一行（出险人+事故+就诊信息）。报案号 RptNo 是流程第一定位键；案件类型 RgtState 决定走自动/简易/标准流程。
tags: [表结构, 理赔, 报案, 状态机]
related_docs: [理赔全流程简述]
updated: 2026-09-29
---
# LLReport 报案主表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RptNo | 报案号(主键) |  |  | 新系统 B+日期+流水（实数据 B 前缀 27251 行）；历史迁移数据 1+日期+流水（89274 行，HistoryFlag=0） |
| CustomerNo | 出险人客户号 |  |  |  |
| AccNo | 事件号 |  |  | S+流水，一次事故可挂多个报案（多报案共赔场景的关联键） |
| AccReason | 出险原因 | lloccurreason | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存 3 值 + 实数据 GROUP BY（dbq.py 2026-09-29） | 1-意外(41872),2-疾病(74633),3-其他；实数据另有 0 共 21 行（码表无，疑脏数据） |
| TreatType | 就诊类型 | treattype | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存 2 值（dbq.py 2026-09-29） | 01-门急诊,02-住院（注释里的 03-综合码表未配） |
| RptAplDate | 报案日期 |  |  |  |
| RptReceiveType | 收单类型 | reportreceivetype | Oracle 列注释 + 本地知识库 LDCODE 已固化（kb.py code reportreceivetype） | 01-影像材料,02-实物材料 |
| ReportState | 报案状态 | reportstate | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存 5 值 + 实数据 GROUP BY（dbq.py 2026-09-29）；源码无 codetype='reportstate' 字面引用 | 0-报案(48),1-报案完成(116052,绝对主流),2-报案撤销(79),3-处理完成(32),99-报案关闭(291)；NULL 24 行 |
| RgtState | 案件类型 | rgtstate | 源码 codetype='rgtstate' 引用 5 处（ncm-main-new）+ UAT3 ICIS_PRD.LDCODE 实存 6 值 + 实数据 GROUP BY（dbq.py 2026-09-29） | 码表:1-自动理赔,2-简易,3-标准,4-简易及标准,5-半流程,6-自动受理；**实数据 11-普通案件占绝对主流(94735)**——11 由外部渠道服务写入（EserviceToNcmApplyReportServiceBL:552、CmbToNcmApplyServiceBL:854 注释"11-普通案件"），不在码表；另有 0 共 9 行 |
| RptDataSource | 报案来源 | rptdatasource | 源码 codetype='rptdatasource' 引用 6 处（ncm-main-new）+ UAT3 ICIS_PRD.LDCODE 实存 11 值（dbq.py 2026-09-29） | 0-报案新增,1-受理新增,2-会员中心,3-沛合,4-案件申诉,5-外包回退,6-蚂蚁保,8-招行手机银行APP,9-招行掌上生活APP,10-会员中心理赔快赔,11-蚂蚁保快赔；注释"10-支付宝"实写 11 |
| DieFlag | 是否死亡 | dieflag | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存 2 值（dbq.py 2026-09-29） | 0-生存,1-死亡 |
| InvoiceAccout | 发票金额 |  |  |  |
| HistoryFlag | 历史迁移标记 |  | 实数据 GROUP BY（dbq.py 2026-09-29） | 注释写 0-历史迁移/1-新系统，**实际只有 0(历史,1前缀报案号) 和 NULL(新系统,B前缀)**，值 1 不存在 |
| IsMajorAccident | 是否重大事故报案 |  |  | 0-否,1-是 |
| UrgentFlag/Complaint | 是否加急/是否投诉 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| AccNo | LLAccident.AccNo | N:1 | 多个报案可指向同一事故 |
| RptNo | LLReportRelaRegister.RptNo | 1:N | 报案↔立案关联（临时立案陷阱见该表卡片） |
| CustomerNo | LDPerson.CustomerNo | N:1 | 跨库：出险人客户主档在核心库（ICIS_PRD） |

## 业务说明

报案主表，理赔流程起点。线下入口菜单 10102（LLReportPool.jsp→LLReportBL），线上入口支付宝快赔/会员中心/E保通/招行等渠道服务直接构造 LLReportSchema 落库。报案 SUBMIT 时会生成 LLRegister 临时数据（经 LLReportRelaRegister.RealRgtFlag=0 标记）用于匹配理算。

RgtState 在报案阶段就定下案件类型，直接决定后续走向：1-自动理赔走快赔自动结案、2-简易初审即结案、3-标准走完整初审复审；11-普通案件是外部渠道写法（码表未收录，排查别当成脏数据）。状态机主轴在 LLRegister.RgtClmState，不在本表。
