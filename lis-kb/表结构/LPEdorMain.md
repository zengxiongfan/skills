---
title: LPEdorMain 保全变更主表
type: 表结构
table: LPEdorMain
cn_name: 保全变更主表
schema: POS
domains: [保全]
pk: [EdorAcceptNo, EdorNo, EdorType, ContNo]
summary: 保全主记录，按保单拆（一个受理号多保单时每保单一条，EdorNo 批单号在确认时生成）。EdorState 承载保全工作流详细状态机（22 值，权威配置在 LDCODE1 edorstateorder），费用变动汇总（ChgPrem/ChgAmnt/GetMoney/GetInterest）在此表汇总。
tags: [表结构, 保全, 核心表, 状态机]
related_docs: [线下常规保全业务流程简述, 保全工作流引擎（LWEdorMission）]
updated: 2026-09-29
---
# LPEdorMain 保全变更主表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| EdorAcceptNo | 保全受理号（→LPEdorApp.EdorAcceptNo） | | | |
| EdorNo | 批单号 | | | 确认时生成；LPEdorItem/LPEdorPrint/LPReason/LP 副本表/LPJ*Endorse.EndorsementNo 都挂它 |
| EdorType | 批改类型（保全项编码，如 BM/AE/PC） | | UAT3 LDCODE1 codetype='BQoption' 实存（已固化知识库，kb.py code BQoption） | 完整值域查 LDCODE1 码型 BQoption（CODE1 列存编码） |
| ContNo | 合同号码（→ICIS_PRD.LCCont.ContNo） | | | 个单一个批单号对应一个合同；团单可能对应多个 |
| EdorAppNo | 批改申请号 | | | |
| ChgPrem | 变动的保费 | | | 主记录级汇总（明细级在 LPEdorItem） |
| ChgAmnt | 变动的保额 | | | |
| GetMoney | 补/退费金额 | | | |
| GetInterest | 补/退费利息 | | | |
| EdorAppDate | 批改申请日期 | | | |
| EdorValidate | 批改生效日期 | | | |
| EdorState | 批改状态（详细工作流状态机） | edorstateorder | 四层核验：Oracle 列注释（LPEdorApp 同族字段 12 值，提示 edorstate）+ 源码（setEdorState 字面 1(234处)/0(65)/30(43)/3(13)/b(3)/6(3)/2(3)/7(2)；SQL 字面 31=撤销 PEdorAppCancelBL:202、32=项目拒绝 PEdorAppItemBL:528、01=待结案、3a-3f=各节点打回 PEdorModifyEdorStateBL:238-271、6A=结案待计价 GetContPrice:478）+ LDCODE edorstate 17 值 + LDCODE1 edorstateorder 25 值 + UAT3 实数据 GROUP BY 22 值（dbq.py 2026-09-29） | 权威值域以 LDCODE1 edorstateorder 为准（工作流状态更新实际读它，PEdorModifyEdorStateBL:219，othersign=工作流活动ID）：3/3a-3f-待资料审核(初核),30-待录入,1-录入完成,2-复核中,4-核保中,5-照会中,6-等待价格,7-审批中,8-扣款中,0-结案生效,01-待结案,31-项目撤销,32-项目拒绝,6A-结案待计价,9-扣款失败,b-回退,d-强制结案,10-人脸识别中,11-重核保中。⚠冲突：LDCODE edorstate 与列注释对 4/5/6/7/8/9 语义完全不同（说 4-逾期终止/5-复核修改/6-确认未生效/7-保全撤销/8-核保终止），两套并存，以 edorstateorder 为准 |
| UWState | 核保状态 | edorcontuwstate | Oracle 列注释（提示 edorcontuwstate）+ UAT3 LDCODE 实存 6 值（dbq.py 2026-09-29） | 0-未核保,1-拒保,2-延期,4-次标准,5-自核未通过,9-标准 |
| ApproveFlag | 复核状态 | edorapproveidea | Oracle 列注释（提示 edorapproveidea）+ UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 1-复核通过,2-退回修改（列注释另有 3-复核终止，码表未见） |
| PrintFlag | 打印标志 | | Oracle 列注释 | 1-不能打印,2-可打印未打印,3-已打印 |
| Notation / Mess / Letter | 批注/信函/短信标志 | | Oracle 列注释 | 0-无,1-有 |
| RequestNo | 申请请求编号 | | | |
| RtbillingFlag | 实时还款标识 | | Oracle 列注释 | 1-是 |
| ApplicantType | 申请人类型 | applicanttype | Oracle 列注释（提示 APPLICANTTYPE）+ UAT3 LDCODE 实存 7 值（dbq.py 2026-09-29） | 01-投保人,02-被保人,03-受益人,04-受托代理人,05-执法机构,06-保险人,07-其他 |
| ApplicantName / ApplicantIdType / ApplicantIdNo / ApplicantCustomerNo | 申请人四件套 | | | |
| EmergenceFlag | 加急付费标志 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EdorAcceptNo | LPEdorApp.EdorAcceptNo | N:1 | 受理主表 |
| EdorNo | LPEdorItem.EdorNo | 1:N | 批单下按保全项拆 |
| EdorNo | LPEdorPrint.EdorNo | 1:1 | 批单打印数据 |
| EdorNo | LPReason.EdorNo | 1:N | 保全原因 |
| EdorNo | LPCont1.EdorNo | 1:N | 保单扩展信息变更副本 |
| EdorNo | LPPol.EdorNo | 1:N | 险种变更副本 |
| EdorNo | LPInsured.EdorNo | 1:N | 被保人变更副本 |
| EdorNo | LPAppnt.EdorNo | 1:N | 投保人变更副本 |
| EdorNo | LPBnf.EdorNo | 1:N | 受益人变更 |
| EdorNo | LPJSGetEndorse.EndorsementNo | 1:N | 应付批单 |
| EdorNo | LPJAGetEndorse.EndorsementNo | 1:N | 实付批单 |
| ContNo | LCCont.ContNo | N:1 | 跨库读核心保单（POSA 经 LPSysVar.CIISUserSchema 前缀直读） |

## 业务说明

保全主记录：受理创建 LPEdorApp 后按保单生成 LPEdorMain，明细保存（EdorDetailBL）更新它和 LPEdorItem；申请确认（EdorAppConfirmBL）把 EdorState 置 2 并汇总费用变动；结案（PEdorConfirmBL）置 0/01 并生成 EdorNo 批单号。

⚠ EdorState 状态机是保全排查的核心：工作流节点流转时 PEdorModifyEdorStateBL 按 LDCODE1 edorstateorder 的顺序号批量推进（把顺序号小于当前节点的保全项全部更新为该节点状态）；打回初核时按来源节点写 3a(复核打回)/3b(审批打回)/3c(核保打回)/3d(计价失败打回)/3e(扣款失败打回)/3f(照会回复打回)。查"单子卡在哪个环节"直接看 LPEdorItem.EdorState 对照 edorstateorder。
