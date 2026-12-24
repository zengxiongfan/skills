---
title: 保全工作流引擎（LWEdorMission）
domain: 保全
type: 架构
tags: [工作流, 引擎, LWEdorMission, LBEdorMission, LWACTIVITY, 保全活动链, 任务池, 跨库, 路由条件]
related_codes: ["1002", "0000000001", "0000000005", "0000000009"]
related_tables: [LWEdorMission, LBEdorMission, LWEdorLock, LWACTIVITY, LWPROCESSTRANS, LWCORRESPONDING, LWFIELDMAP, LPSysVar]
related_menus: ["2001", "2002"]
summary: 保全 POSA 工作流引擎点拨：与出单引擎同源但关键差异是跨库——任务实例在 POS 库（LWEdorMission/LBEdorMission），活动配置经 LPSysVar.CIISUserSchema 前缀读出单库 ICIS_PRD.LWACTIVITY（BusiType=1002，16 个活动）；保全活动链（初核→复核→核保→审核→结案）、MissionProp 映射（1=EdorAcceptNo/2=OtherNo）、被授权人公共池逻辑。共性机制见出单域《工作流引擎控制机制》，本文只写差异
updated: 2026-09-29
---

# 保全工作流引擎（LWEdorMission）

> 引擎源码在**保全源码根**的 `java_other\com\sinosoft\workflowengine\`（WorkFlowBL/ActivityOperatorNode/WorkFlowUI，与出单版同源拷贝），业务侧服务在 `java_other\com\sinosoft\workflow\bq\`（另有 circ/plan/proddef/tb/xb 子包）。**控制机制与出单引擎同源**（创建→执行→条件路由→归档、码值、五挂载点）——共性读出单域《工作流引擎控制机制（LWActivity/LWMission）》，本文只写保全的差异与专属配置。

## 一、与出单引擎的差异（先看这个——跨库架构）

| 差异点 | 出单引擎 | 保全引擎 |
|---|---|---|
| 任务实例表 | LWMission/LBMISSION（ICIS_PRD） | **LWEdorMission（在途）/LBEdorMission（历史），在 POS 库** |
| 活动配置表 | LWACTIVITY（自己库） | **仍读出单库 ICIS_PRD.LWACTIVITY**（BusiType=1002） |
| 配置寻址方式 | 直接表名 | `PubFun.getUser()+"lwactivity"`——getUser() 读 **POS.LPSysVar 的 CIISUserSchema='ICIS_PRD.'**（:9310，拼 schema 前缀） |
| 流程指针 | LWCORRESPONDING | ICIS_PRD.LWCORRESPONDING：1002→ProcessID **6100200032**（v10） |
| 锁表 | LWLOCK | LWEdorLock（POS 库） |
| 字段映射 | LWFIELDMAP | ICIS_PRD.LWFIELDMAP（BusiType=1002 的行） |

⚠ **跨库依赖是最大陷阱**：保全流程的节点/路由/服务挂载配置全在**出单库**——出单侧改 ICIS_PRD.LWACTIVITY 的 1002 活动会直接影响保全流程；反之排查保全流程配置别在 POS 库找 LWEDORACTIVITY（不存在）。任务数据才在 POS 库。

## 二、保全活动链（ICIS_PRD.LWACTIVITY，BusiType=1002，16 个活动）

```
0000000001 保全初核(起点) ──→ 0000000033 保全复核 ──→ 0000000005 保全核保 ──→ 0000000007 保全审核(Together=1 聚合) ──→ 0000000009 保全结案(终点)
        │                        │
        ├─→ 0000000010 保全照会 ──┤ 回流
        ├─→ 0000000034 保全等待价格 / 0000000035 保全扣款
        └─→ 0000000008 保全撤销(独立起点, PEdorCancelAfterEndService)
0000000013 保全确认保费(独立起点) / 0000000023 扫描个单保全申请确认
0000000011 保全回访 / 0000000012 保全特批 / 0000000044 人脸识别 / 0000000045 重核保 / 0000000332 机构问题件回复
```

ActivityFlag 语义同出单版：1=起点（0000000001 初核、0000000008 撤销、0000000013 确认保费）、3=终点（0000000009 结案）、2=处理节点。0000000007 保全审核 Together=1（聚合，等前驱全完成）。

## 三、MissionProp 映射（ICIS_PRD.LWFIELDMAP，BusiType=1002）

| 节点 | 映射 |
|---|---|
| 0000000001 保全初核 | **MissionProp1=EdorAcceptNo 保全受理号、MissionProp2=OtherNo（保单号）**、MissionProp3=ScanOperator、MissionProp4=InputDate、MissionProp5=AppType、MissionProp7=ManageCom、MissionProp11=AppntName、MissionProp12=ScanCom |
| 0000000005 保全核保 | MissionProp1=EdorAcceptNo、MissionProp2=OtherNo、MissionProp3=OtherNoType |

查在途任务按受理号：`LWEdorMission WHERE MissionProp1=EdorAcceptNo`；按保单号：`MissionProp2`。

## 四、业务服务与引擎特有逻辑

- **服务挂载**：机制同出单版（LWACTIVITY 五挂载列反射调用）。保全服务在 `java_other\com\sinosoft\workflow\bq\`：照会族 `BQSendNoticeAfterInitService`/`BQPrintSendNoticeAfterInitService`/`BQTakeBackSendNotice*`（发送/打印/收回）、核保族 `BQUWConfirmAfterInitService`/`BQPrintUWNotice*`/`BQTakeBackUWNotice*`、体检报告族 `BQInputRReportResultAfter*`/`BQPrintRReport*`、撤销 `PEdorCancelAfterEndService`（0000000008 挂 AFTEREND）、问题件回复 `BQInputHealthReportResultAfterEndService`（0000000332）
- **引擎特有：被授权人公共池逻辑**（ActivityOperatorNode :428）：任务创建时若被授权人（tperson）之前处理过该单（查 **LWEdorMission 或 LBEdorMission** 里 MissionProp1 相同且 activityid in ('0000000001','0000000033') 的 lastoperator 记录）或本人就是"公共池"，则 DefaultOperator 置空进公共池；否则直接分给被授权人。⚠ 打回初核的查法分两处：**从复核(复合)打回初核查 LWEdorMission（在途），从审批等其他节点打回查 LBEdorMission（历史）**
- **任务相关 BL**（`java\com\sinosoft\lis\bq\`）：`MissionChangeBL`（任务移交）、`PCSEdorApplyMissionBL`、`PEdorAppManuUWDelMissionBL`（人工核保删任务）、`PEdorChargeCancelMissionBL`、`PEdorFailCreateMissionSendEmail`（任务创建失败邮件）、`AutoFailCreateMissionReport`（批处理，taskservice 包）
- **FunctionID→页面**：`LWACTIVITY.FUNCTIONID`（10020001 初核/10020002 复核/10020003 核保/10020006 审核…）经 `LDCODE codetype='functionid'` 映射功能名（ActivityOperatorNode :1335）

## 五、排查点拨

1. **配置在出单库、任务在保全库**：查"流程为什么这么走/节点挂了什么服务"→ ICIS_PRD.LWACTIVITY（BusiType=1002）+ LWPROCESSTRANS；查"任务卡在哪/谁处理的"→ POS.LWEdorMission / LBEdorMission。两边库都要能查。
2. **任务"消失"查 LBEdorMission**：同出单版归档机制（ActivityStatus=3，LastOperator/OutDate）。
3. **改出单库 LWACTIVITY 会波及保全**：1002 的 16 个活动是保全流程的定义——出单侧做流程调整时必须评估保全影响（反之亦然，保全排障改配置要出到单库改）。
4. **CIISUserSchema 是寻址开关**：`POS.LPSysVar` 的 CIISUserSchema 决定引擎读哪个库的活动配置（当前='ICIS_PRD.'）——环境迁移/换库后保全工作流不工作，先查这个配置。
5. **公共池 vs 直派**：任务没分到人（DefaultOperator 空）不一定是异常——被授权人历史处理过该单会主动进公共池（:428 逻辑）；查"为什么没分给某某"先看 LBEdorMission 里他是否处理过该受理号的初核/复核。
6. **引擎在 java_other 不在 java**：`workflowengine`（引擎）与 `workflow\bq`（保全业务服务）都在 java_other 下；任务管理 BL 在 `java\com\sinosoft\lis\bq\`。
