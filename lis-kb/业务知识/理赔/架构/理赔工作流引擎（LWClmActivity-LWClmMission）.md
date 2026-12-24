---
title: 理赔工作流引擎（LWClmActivity/LWClmMission）
domain: 理赔
type: 架构
tags: [工作流, 引擎, LWClmActivity, LWClmMission, LBClmMission, claim活动, 任务池, 路由条件, 理赔]
related_codes: ["9999", "claim00001", "claim00003", "claim00011"]
related_tables: [LWClmActivity, LWClmMission, LBClmMission, LWClmProcess, LWClmProcessTrans, LWClmCorresponding, LWClmFieldMap, LWClmLock, LWClmPriority, LWClmNotePad, LWClmTransTime]
related_menus: ["10102", "10103", "10402"]
summary: 理赔 NCM 自带的工作流引擎点拨：与出单引擎同源但表全套改名（LWClm*/LBClm*，配置在理赔自己库不自读出单库）、BusiType=9999 主流程（ProcessID=LL00000001）、claim 系活动链（报案登记→受理登记→初审→复核→支付系列）、MissionProp 映射（1=报案号/2=辅助立案号/3=总赔案号）、流转自动加理赔限标钩子。共性机制（创建/执行/条件路由/聚合/归档）见出单域《工作流引擎控制机制》，本文只写差异
updated: 2026-09-29
---

# 理赔工作流引擎（LWClmActivity/LWClmMission）

> 引擎源码在**理赔源码根**的 `NCM\java_other\com\sinosoft\workflowengine\`（WorkFlowBL/ActivityOperatorNode/WorkFlowUI，与出单版同源拷贝），业务侧服务在 `NCM\java_other\com\sinosoft\workflow\claimmanage\`。**控制机制与出单引擎完全同源**（创建→执行→条件路由→归档、ActivityFlag/ActivityStatus/Together/TransitionCondT 码值、五挂载点反射调用）——共性直接读出单域《工作流引擎控制机制（LWActivity/LWMission）》，本文只写理赔的差异与专属配置。

## 一、与出单引擎的差异（先看这个）

| 差异点 | 出单引擎 | 理赔引擎 |
|---|---|---|
| 表名前缀 | LW*/LB*（LWActivity/LWMission/LBMISSION） | **LWClm*/LBClm***（LWClmActivity/LWClmMission/LBClmMission） |
| 配置表所在库 | ICIS_PRD（自己库） | **CLM（理赔自己库）**，不跨库读出单 |
| 活动号格式 | 数字串 0000001001 | **claim 前缀**：claim00001~claim10005 |
| BusiType | 1001 新契约等多业务线 | **9999 理赔主流程**（唯一在用，24 个活动；LWClmCorresponding 里 1001/1002/1003 等指针是历史遗留，无对应活动） |
| 流程指针 | LWCORRESPONDING | LWClmCorresponding：9999→ProcessID **LL00000001**（v99） |
| 引擎特有钩子 | 照会邮件/签单 VIP 重算 | **流转自动加理赔限标**（addContRestrict） |

## 二、表清单（全在 CLM 库）

| 表 | 对应出单版 | 用途 |
|---|---|---|
| LWClmActivity | LWACTIVITY | 节点配置（24 个活动，全 BusiType=9999；服务挂载/聚合/ActivityFlag 同出单版语义） |
| LWClmProcess / LWClmProcessTrans | LWPROCESS / LWPROCESSTRANS | 过程 / 边（转移+条件，TransitionCondT 码值同出单版：空=永真/F=永假/0=SQL/1=类/2=规则引擎） |
| LWClmCorresponding | LWCORRESPONDING | BusiType→ProcessID+Version 指针（在用：9999→LL00000001） |
| **LWClmMission** | LWMission | **在途任务**（工作池查它） |
| **LBClmMission** | LBMISSION | **历史归档**（处理完的任务，LastOperator/OutDate） |
| LWClmFieldMap | LWFIELDMAP | TransferData→MissionPropN 字段映射 |
| LWClmLock | LWLOCK | 并发锁（locktype=8 建后续节点） |
| LWClmPriority/PrioritySQL/PriorityColor/PriorityType | LWPRIORITY 系 | 任务紧急度 |
| LWClmNotePad | LWNOTEPAD | 工作流记事本 |
| LWClmTransTime | —（理赔特有） | 流转时限 |

## 三、claim 活动链（BusiType=9999）

```
claim00001 报案登记(起点) ──→ claim00003 受理登记 ──→ claim00004 案件初审 ──→ claim00010 案件复核 ──→ 结案
claim00005 报案管理(起点) ─┘        │ 条件: ProcessReRsultCode=1 → claim00002 辅助立案
claim00002 辅助立案 ────────────────┘
claim00099 报案关闭（终点方向）
claim00011 支付-待支付处理(起点) / claim00012 支付-退票处理(起点) / claim00013 退票初审(起点) / claim00014 退票复审(起点) / claim00015 案件申诉(起点)
claim10001 调查(起点) / claim10002 协谈(起点) / claim10003 呈报(起点) / claim10004 合议(起点) / claim10005 重核(起点)
```

支付/调查/协谈/呈报/合议/重核是**独立起点**（ActivityFlag=1）——各自成链，不挂在主链上；主链与这些支线通过转移条件按需跳转。

**转移条件实例**（LWClmProcessTrans，`?变量?` 由调用方 TransferData 传入）：
- claim00003→claim00002：`?ProcessReRsultCode?='1'`（受理登记转辅助立案）
- claim00003→claim00004：`(?ProcessReRsultCode?='2' and ?RgtState?<>'1') or (?IsNonAutomaticClaims?='1' and ?ProcessReRsultCode?='2')`（正常进初审；RgtState=1 自动理赔案件不落初审任务）

## 四、MissionProp 映射（LWClmFieldMap）

| 节点 | 映射 |
|---|---|
| claim00001 报案登记 / claim00003 受理登记 | **MissionProp1=RptNo 报案号、MissionProp2=AssistNo 辅助立案号、MissionProp3=RgtNo 总赔案号**（贯穿定位键，与《理赔全流程简述》一致） |
| claim00003 受理登记 | MissionProp11=TaskSource、MissionProp12=RgtDate |

查任务带没带业务号直接看 LWClmMission 这几列；按报案号找在途任务：`MissionProp1=RptNo`；按赔案号：`MissionProp3=RgtNo`。

## 五、业务服务与引擎钩子

- **服务挂载**：机制同出单版（LWClmActivity 五挂载列，TYPE=1 反射调 Java 类）。理赔实际挂在 `NCM\java_other\com\sinosoft\workflow\claimmanage\`：`ClaimReportAfterInitService`（报案后置）、`ClaimRegisterAfterInitService`（立案后置）、`ClaimAssistAfterInitService`（辅助立案后置）、`ActivityCreateActionService`（创建动作）——**从活动号查 LWClmActivity 挂载列跳类名**
- **引擎特有钩子** `WorkFlowBL.addContRestrict`(:414)：工作流流转到 claim00002/claim00003/claim00005 时，自动按出险人（LLReportCustomer/LLRegister 查 CUSTOMERNO）调 `LLInsuranceBL` 给被保人指定保单**加理赔限标**——限标不是页面动作，是流转钩子自动做的
- **UI 入口**：报案 10102 / 辅助立案 10103 / 初审等理赔工作池页面，查 LWClmMission 按 ActivityID+DefaultOperator

## 六、排查点拨

1. **任务"消失"查 LBClmMission**：与出单版同——处理完从 LWClmMission 删除归档进 LBClmMission（ActivityStatus=3，含 LastOperator/OutDate）。
2. **别去出单库找理赔工作流配置**：LWClm* 全套在 CLM 库；出单库 ICIS_PRD.LWACTIVITY 里 BusiType=1003 的 30 个活动是**出单侧**的理赔相关任务（如理赔收费入账），不是 NCM 报案立案链——两边活动号体系完全不同（数字串 vs claim 前缀）。
3. **LWClmCorresponding 里的多 BusiType 指针是遗留**：1001/1002/1003/1005/1006/3003 指针存在但 LWClmActivity 里只有 9999 的活动——排查流程配置只认 9999→LL00000001。
4. **自动理赔案件没有初审任务**：claim00003→claim00004 的条件里 `RgtState<>'1'`——RgtState=1（自动理赔）直接自动结案不落初审任务池（与《理赔全流程简述》快赔逻辑呼应），"查不到初审任务"先看案件 RgtState。
5. **限标是流转钩子加的**：案件进受理登记/辅助立案/报案管理环节自动加理赔限标（LLInsuranceBL）——排查"保单为什么被限标"看案件工作流是否流转到这三个节点，不是人工操作。
6. **引擎在 NCM\java_other 不在 java**：`workflowengine`（引擎）和 `workflow\claimmanage`（业务服务）都在 java_other 下。
