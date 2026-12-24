---
title: LPEdorApp 保全申请信息表
type: 表结构
table: LPEdorApp
cn_name: 保全申请信息表
schema: POS
domains: [保全]
pk: [EdorAcceptNo]
summary: 保全受理主表，EdorAcceptNo 受理号是保全全链路的锚点（LPEdorMain/LPEdorItem/LWEdorMission 都挂它）。App 层 EdorState 只存粗粒度状态（实数据仅 0/3/6A/d），详细工作流状态机在 LPEdorMain/LPEdorItem.EdorState。
tags: [表结构, 保全, 核心表, 状态机]
related_docs: [线下常规保全业务流程简述, 保全工作流引擎（LWEdorMission）]
updated: 2026-09-29
---
# LPEdorApp 保全申请信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| EdorAcceptNo | 保全受理号（PK） | | | 全链路锚点：LPEdorMain/LPEdorItem/LPEdorAdditionalInfo 外键、LWEdorMission.MissionProp1 |
| OtherNo | 申请号码（多态：客户号或保单号，由 OtherNoType 决定） | | | |
| OtherNoType | 申请号码类型 | | Oracle 列注释 | 1-个人客户号,2-团体客户号,3-个险保单号,4-团险保单号 |
| EdorAppName | 申请人名称（一般为投保人） | | | |
| AppType | 申请类型/受理渠道 | edorapptype | Oracle 列注释（提示 edorapptype）+ UAT3 LDCODE 实存 44 值（dbq.py 2026-09-29） | 列注释只写 1-6（客户上门/业务员代办等）已过时；实数据高频：15-后台批处理(1.1万),10-BANCA,11-ESALES,13-批处理,17-核心；完整值查 LDCODE 码型 edorapptype |
| ManageCom | 管理机构 | | | |
| ChgPrem | 变动的保费 | | | 受理级汇总（明细级在 LPEdorItem） |
| ChgAmnt | 变动的保额 | | | |
| ChgGetAmnt | 变动的领取保额 | | | |
| GetMoney | 补/退费金额 | | | |
| GetInterest | 补/退费利息 | | | |
| EdorAppDate | 批改申请日期 | | | |
| EdorState | 保全状态（App 层粗粒度） | edorstateorder | 四层核验：Oracle 列注释（12 值，提示 edorstate）+ 源码（GetContPrice:478 结案写 0）+ LDCODE edorstate 17 值 + LDCODE1 edorstateorder 25 值 + UAT3 实数据 GROUP BY 仅 4 值（dbq.py 2026-09-29） | App 层实数据仅：0-结案生效(7.4万),3-等待录入/自动保全(3.4万),6A-结案待计价,d-强制终止；详细 22 值状态机在 LPEdorMain/LPEdorItem.EdorState（值域冲突说明见 LPEdorMain 卡片） |
| UWState | 核保状态 | | Oracle 列注释 | 0-未核保,1-核保不通过,5-自动核保未通过,9-核保通过 |
| UWType | 是否核保 | | Oracle 列注释 | 0-不核保,1-核保 |
| ApproveFlag | 复核状态 | edorapproveidea | Oracle 列注释（提示 edorapproveidea）+ UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 1-复核通过,2-退回修改（列注释另有 3-复核终止，码表未见） |
| PrintFlag | 打印标志 | | Oracle 列注释 | 1-不能打印,2-可打印未打印,3-已打印 |
| PayForm | 付款方式 | edorgetpayform | Oracle 列注释（提示 edorgetpayform）+ UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 1-现金,4-银行转账,9-网银代付（列注释的 3-支票码表未见） |
| GetForm | 领款方式 | edorgetpayform | 同上 | 同上 |
| EdorConfNo | 保全操作归档号（确认时生成，项目操作连续归档用） | | | |
| BehalfName / BehalfIdType / BehalfIdNo / BehalfPhone / BehalfCode | 代办人五件套（姓名/证件/电话/代理人编码） | | | |
| ApplicantType→见 LPEdorMain | （申请人信息在 LPEdorMain 表） | | | |
| AppSrc | 来源 | | | |
| SendType | 寄送类型 | | Oracle 列注释 | 1-平信,2-快递,3-挂号信 |
| QuickFlag | 加急标志 | | Oracle 列注释 | 1-加急 |
| SpecialFlag | 特殊业务标识 | | Oracle 列注释 | 1-特殊，其他-不特殊 |
| BankCode / BankAccNo / AccName | 退费收款银行三件套 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EdorAcceptNo | LPEdorMain.EdorAcceptNo | 1:N | 一个受理按保单拆多条主记录 |
| EdorAcceptNo | LPEdorItem.EdorAcceptNo | 1:N | 一个受理按保全项拆多条明细 |
| EdorAcceptNo | LPEdorAdditionalInfo.EdorAcceptNo | 1:N | KV 附加信息 |

## 业务说明

保全受理主表：操作员在 PEdorAppInput.jsp 录入申请时创建，生成 EdorAcceptNo 并同步创建工作流任务（LWEdorMission）。后续所有环节（明细录入/申请确认/复核/结案）都通过 EdorAcceptNo 回到这张表。

⚠ App 层与明细层状态粒度不同：LPEdorApp.EdorState 实数据只有 0/3/6A/d 四个值（受理时 3，结案时 0），工作流详细状态机（22 值）在 LPEdorMain/LPEdorItem.EdorState——查在途单进度用 LPEdorItem，别只看 App。撤销走 PEdorAppCancelBL（更新 LPEdorMain/LPEdorItem 为 31，不改 App 状态）。
