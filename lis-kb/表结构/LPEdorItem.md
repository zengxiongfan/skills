---
title: LPEdorItem 保全项目表
type: 表结构
table: LPEdorItem
cn_name: 保全项目表
schema: POS
domains: [保全]
pk: [EdorAcceptNo, EdorNo, PolNo, ContNo, InsuredNo, EdorType]
summary: 保全项明细表，按保全项（EdorType）拆，是明细录入（PEdor{EdorType}DetailBL 反射分派）和逐项确认的对象。EdorState 与 LPEdorMain 同一套 22 值工作流状态机，粒度到单个保全项。
tags: [表结构, 保全, 核心表, 状态机]
related_docs: [线下常规保全业务流程简述, AE-变更投保人, BB-指定红利领取人, PC-银行账户变更]
updated: 2026-09-29
---
# LPEdorItem 保全项目表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| EdorAcceptNo | 保全受理号（→LPEdorApp.EdorAcceptNo） | | | |
| EdorNo | 批单号（→LPEdorMain.EdorNo） | | | |
| EdorAppNo | 批改申请号 | | | |
| EdorType | 批改类型（保全项编码） | | UAT3 LDCODE1 codetype='BQoption' 实存（已固化知识库，kb.py code BQoption） | 反射分派键：Class.forName("...PEdor"+edorType+"DetailBL")；完整值域查 LDCODE1 码型 BQoption |
| DisplayType | 批改类型显示级别 | | | |
| GrpContNo | 集体合同号码 | | | |
| ContNo | 合同号码（→ICIS_PRD.LCCont.ContNo） | | | |
| InsuredNo | 被保人客户号码（→ICIS_PRD.LDPerson.CustomerNo） | | | |
| PolNo | 保单险种号码（→ICIS_PRD.LCPol.PolNo） | | | |
| EdorValidate | 批改生效日期 | | | |
| EdorAppDate | 批改申请日期 | | | |
| EdorState | 批改状态（保全项粒度工作流状态机） | edorstateorder | 四层核验同 LPEdorMain.EdorState（列注释/源码字面/LDCODE edorstate 17 值/LDCODE1 edorstateorder 25 值/实数据 22 值，dbq.py 2026-09-29） | 值域与权威配置见 LPEdorMain 卡片 EdorState 行；实数据分布：0(8.4万),3(1.7万),30(0.9万),1(0.66万),31/32(撤销/拒绝各0.2万) |
| UWFlag | 核保状态 | | | |
| ChgPrem | 变动的保费（保全项粒度） | | | |
| ChgAmnt | 变动的保额 | | | |
| GetMoney | 补/退费金额 | | | |
| GetInterest | 补/退费利息 | | | |
| AppReason | 保全申请原因（文本） | | | |
| EdorReasonCode / EdorReason | 保全变更原因编码/名称 | | | |
| ApproveFlag | 复核状态 | edorapproveidea | Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 1-复核通过,2-退回修改 |
| EdorTypeCal | 批改算法 | | | |
| CheckGrade | 借用字段存新客户号 | | Oracle 列注释 | ⚠ 不是审批级别——AE 变更投保人等场景借它存新客户号 |
| StandbyFlag7 | 备用字段7 | | Oracle 列注释 | 存退保调整后犹豫期内外判断标识 |
| InterestReasonCode / InterestReasonDes / InterestType | 额外支付原因/类型 | | | |
| CancelChargeFlag | 扣款撤销标识 | | | |
| FirstReviewDate | 首次回访日期 | | | |
| Notation / MESS / Letter | 批注/短信/信函 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EdorAcceptNo | LPEdorApp.EdorAcceptNo | N:1 | 受理主表 |
| EdorAcceptNo | LPEdorMain.EdorAcceptNo | N:1 | 同受理同保单的主记录（EdorNo+EdorType+ContNo 联合定位） |
| EdorNo | LPEdorMain.EdorNo | N:1 | 批单 |
| ContNo | LCCont.ContNo | N:1 | 跨库读核心保单 |
| PolNo | LCPol.PolNo | N:1 | 跨库读核心险种 |
| InsuredNo | LDPerson.CustomerNo | N:1 | 跨库读核心客户 |

## 业务说明

保全项明细：AllItem.jsp 勾选保全项时 addEdorItems() 创建（EdorType=BQoption 的 CODE1）；明细保存走 EdorDetailBL（公共层校验→反射加载 PEdor{EdorType}DetailBL→规则引擎→提交），保存后 EdorState='1'；申请确认（EdorAppConfirmBL）反射加载 PEdor{EdorType}AppConfirmBL 后置 '2'；结案（PEdorConfirmBL→PEdor{EdorType}ConfirmBL）置 '0'。

⚠ 排查在途保全进度看这张表的 EdorState（对照 LDCODE1 edorstateorder），比 LPEdorApp 粒度细；单项撤销/拒绝（31/32）只落在本表和 LPEdorMain，App 层不体现。CheckGrade 字段被借用存新客户号，别按字面含义理解。
