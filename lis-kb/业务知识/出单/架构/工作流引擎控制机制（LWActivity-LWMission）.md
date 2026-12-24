---
title: 工作流引擎控制机制（LWActivity/LWMission）
domain: 出单
type: 架构
tags: [工作流, 引擎, LWActivity, LWMission, LWProcessTrans, 任务池, 路由条件, 聚合, 承保, 状态机]
related_codes: ["1001", "1002", "1003", "1004", "1007", "2001"]
related_tables: [LWActivity, LWMission, LBMission, LWProcess, LWProcessTrans, LWCorresponding, LWFieldMap, LWLock, LWPriority, LWPrioritySQL, LWNotePad, LWCondition]
related_menus: ["3007", "2215", "3008"]
summary: 出单工作流引擎（java_other/workflowengine）的控制机制点拨：三层模型（LWActivity/LWProcessTrans 定义 + LWMission 在途/LBMISSION 历史）、任务创建-执行-条件路由-归档全循环、ActivityFlag/ActivityStatus/Together/TransitionCondT 码值、五挂载点服务反射调用、BusiType 业务线分布与承保主链。查"任务卡在哪/去哪了/为什么不流转"从本文入手
updated: 2026-09-29
---

# 工作流引擎控制机制（LWActivity/LWMission）

> 引擎源码在**出单源码根**的 `java_other\com\sinosoft\workflowengine\`（注意不在 `java\`），业务侧工作流服务在 `java_other\com\sinosoft\workflow\tb\`（新契约，122 类）等包。引擎是全系统共用基础设施：个险新契约(1001)/个险保全(1002)/个险理赔(1003)/个险续期(1004)/理赔呈报(1005)/理赔调查(1006)/预审(1007)/团险(2001-2004)/产品定义(3001)/单证管理(3002) 都走它（LDCODE 码型 `busitype`）。本文是 AI 定位点拨，具体以代码为准。

## 一、三层模型

```
定义层（配置，改这里=改流程）          实例层（运行时数据）           辅助层
LWPROCESS   过程（ProcessID+Version）  LWMission  在途任务          LWCORRESPONDING  BusiType→ProcessID+Version 指针
LWPROCESSTRANS  边（节点间转移+条件）   LBMISSION  历史归档(备份表)   LWFIELDMAP  TransferData→MissionPropN 字段映射
LWACTIVITY  节点（服务挂载/聚合/标志）                                LWLOCK  并发锁(locktype=8)
                                                                    LWPRIORITY/LWPRIORITYSQL  任务紧急度
                                                                    LWNOTEPAD  工作流记事本
```

- **流程图 = 节点 + 边**：节点配置在 `LWACTIVITY`，边在 `LWPROCESSTRANS`（TRANSITIONSTART→TRANSITIONEND，同 PROCESSID+VERSION 下）。`ActivityOperatorNode` 构造器就是按"当前节点"查 LWPROCESSTRANS 得到前驱/后继列表(:145-169)
- **版本控制**：`LWCORRESPONDING`（工作流 processid 定义表）按 BusiType 指向当前启用的 ProcessID+Version——流程改版发新版本，切指针即切换，历史任务按旧版本继续跑
- **W/B 分工**：`LWMission` 在途（工作池查它），`LBMISSION` 处理完的归档（含 OutDate/LastOperator/SerialNo）。**查"任务去哪了"查 LBMISSION**

## 二、核心控制流（WorkFlowBL 主控）

入口统一：业务代码/UI 调 `WorkFlowBL.submitData(VData, operate)`（UI 侧薄壳 `WorkFlowUI` 实现 BusinessService）。TransferData 里传 BusiType/ActivityID/MissionID/SubMissionID + 业务变量（ContNo/PrtNo/UWFlag…）。

**① 创建（operate="create"，MissionID 为空）** `WorkFlowBL.dealData`(:315)：
- ActivityID 为空 → 按 BusiType 查 `LWACTIVITY` 中 **ActivityFlag='1'（起点）** 的节点；查到多个则多起点并行（multStartFlag，事后统一 MissionID）
- `LWCORRESPONDING` 查 ProcessID+Version → `CreateStartMission`(:452)：MissionID=`PubFun1.CreateMaxNo("MissionID",20)`、SubMissionID="1" → `ActivityOperatorNode.Create`(:273)

**② Create（建任务）**：读 LWACTIVITY/LWPROCESS → 按 Together 定 ActivityStatus(:312-339) → 调 **CreateAction 服务**(:340) → 按 `LWFIELDMAP` 把 TransferData 变量映射进 MissionProp1-20(:493-585) → INSERT LWMission

**③ 执行/流转（MissionID 非空）** `ActivityOperatorNode.ExecuteMission`(:189)：
- ActivityFlag **1/2**：Execute（四个挂载服务）→ CreateNext（条件路由建后续）→ Delete（归档删当前）；CreateNext 失败自动 `UnusualUnlockMission` 解锁
- ActivityFlag **3**（终止节点）：Execute → Delete，无后续

**④ 路由（CreateNext :808）**：对每个后继节点，查 LWPROCESSTRANS 该边 → `CheckTransitionCondition`(:923)：

| TransitionCondT | 含义 | 判定方式 |
|---|---|---|
| 空 | 永真（无条件流转） | 直接通过 |
| F | 永假（聚合控制占位，不实际流转） | 直接拒绝 |
| 0 | SQL/Where 条件 | `?变量?` 占位符由 TransferData 代入；分号分隔多条 Select，**每条须返回非空**才算满足 |
| 1 | Java 类条件 | 反射 `Class.forName` 调 `TransCondService` 实现类 |
| 2 | 规则引擎 | `Calculator`+CalCode 计算 |

条件满足 → 建下一节点任务；SubMissionID = LWMission+LBMISSION 该节点已有数+1（同一单同一环节可多次进入，序号递增）；**Together=1 聚合节点**改取 LBMISSION 最大 SubMissionID+1(:876-884)

**⑤ 归档（Delete）**：LWMission 复制进 LBMISSION，ActivityStatus='3'（处理完成），补 OutDate/OutTime/LastOperator/SerialNo(:1310-1331)，删在途任务

**⑥ 认领（operate="apply" → Allot :1054）**：写 DefaultOperator=当前操作员 + InDate/InTime——公共池任务认领到自己名下（对应菜单 2215 核保任务分配）

**⑦ 锁**：CreateNext 建后续节点时 LWLOCK 加锁（locktype='8'）防并发重复建任务；异常走 UnusualUnlockMission(:240) 兜底解锁

**⑧ WorkFlowBL 提交成功后的钩子**(:78-84)：照会下发邮件提醒（sendEmailByNote，LWMission 有 0000001004 且当前节点是复核/问题件/相似客户/人工核保时发）、签单节点(0000001150)后重算客户 VIP（calCustomerVIP）——钩子失败只记日志不回滚事务

## 三、码值速查

**LWACTIVITY.ACTIVITYFLAG（节点类型）**：1=起始节点（BusiType 查起点就用它）/ 2=处理节点（执行+流转+归档）/ 3=终止节点（执行+归档，无后续）

**LWMission.ACTIVITYSTATUS（任务状态，代码注释 :345-347）**：0=任务产生中（长事务如团单导入）/ 1=待处理 / 2=处理中 / 3=处理完成（LBMISSION 里）/ 4=暂停 / 9=聚合等待中（Together=1 且前驱未全部完成）

**LWACTIVITY.TOGETHER（聚合模式）**：NULL=普通 / 1=全部聚合（AND-join，等**所有**前驱分支完成才激活，先置 9，前驱只剩≤1 个时置 1，:315-335）/ 2、3=其他聚合模式（建任务时与普通一致直接待处理；承保链上人工核保=2、自动核保=1、待签单=3）

**LWACTIVITY 服务挂载列 × TYPE 列**（TYPE：空=不挂 / 0=SQL（PubCalculator 执行）/ 1=Java 类（`Class.forName`+`newInstance` 反射调用，须实现 WorkFlowService 接口））：

| 挂载点 | 列 | 时机 |
|---|---|---|
| 创建动作 | CREATEACTION/CREATEACTIONTYPE | Create 建任务时（在字段映射前） |
| 初始化前 | BEFOREINIT/BEFOREINITTYPE | Execute 开始 |
| 初始化后 | AFTERINIT/AFTERINITTYPE | Execute 中段 |
| 结束前 | BEFOREEND/BEFOREENDTYPE | Execute 后段 |
| 结束后 | AFTEREND/AFTERENDTYPE | Execute 末尾——**业务后置主挂载点** |

承保链实际用法：多数节点只挂 AFTEREND（TYPE=1），如 0000001003 自动核保→`workflow\tb\UWAutoChkAfterEndService`、0000001110 人工核保→`UWConfirmAfterEndService`、0000001150 待签单→`ProposalSignAfterEndService`；签单入口在 `ProposalSignAfterInitService`（AFTERINIT）。**从活动号跳业务类：查 LWACTIVITY 五个挂载列的类名**。

**LWACTIVITY.FUNCTIONID**：功能编号（如 0000001110→10010028），关联 UI 功能/页面入口。

## 四、承保主链实例（BusiType=1001，UAT3 指针 ProcessID=6100100024 v17「个险契约」；0000000003 为历史版本——各环境以 LWCORRESPONDING 实查为准）

```
0000001001 新契约复核 ──→ 0000001003 自动核保(Together=1 聚合)
                              │ 条件: 自核结论
              ┌───────────────┼──────────────┐
        自核不通过        需人工             通过
              ↓               ↓                ↓
        0000001110 人工核保(Together=2)   0000001150 新契约待签单(Together=3)
              │ 结论 UWFlag in(9,4,1,2,a)且 UWUpReport=0 → 0000001149 核保订正
              │ 需补充资料 → 0000001004 新契约照会处理 ──回复后回流
              └─ 0000001404 相似客户处理 / 0000001002 新契约问题件修改
```

（边与条件在 LWPROCESSTRANS/LWCONDITION 里，条件 SQL 样例：`select distinct 1 from dual where '?UWFlag?' in ('9','4','1','2','a') and '?UWUpReport?'='0'`——`?UWFlag?` 等变量由调用方 TransferData 传入）

**MissionProp 约定（承保链）**：MissionProp1=ContNo、MissionProp2=PrtNo（LWFIELDMAP 配置映射；查任务带没带业务号直接看这两列）。

## 五、排查点拨（踩过的坑）

1. **任务"消失"先查 LBMISSION**：处理完的任务从 LWMission 删除、归档进 LBMISSION（ActivityStatus=3）。查历史轨迹/谁处理的看 LBMISSION 的 LastOperator/OutDate；SubMissionID 是同一单同一环节第几次进入的序号。
2. **ActivityStatus=9 卡住 = 聚合等待**：Together=1 的节点在等所有前驱分支完成（如照会分支没回、问题件没改完）——查 LWPROCESSTRANS 找该节点前驱，再看 LWMission 里前驱节点是否还有在途任务。
3. **引擎读 LWPROCESSTRANS，不读 LWCONDITION**：LWCONDITION（工作流跳转控制表）结构与转移条件相同但引擎代码零引用——它是设计/查询用副本。**看路由条件用 LWCONDITION 顺手，但以 LWPROCESSTRANS 为准**，两边不一致时信后者。
4. **条件 SQL 的 `?变量?` 不是表字段**：是调用方 TransferData 里的业务变量名（PubCalculator 代入）。条件不满足排查两步：先看变量传没传（调用方 setNameAndValue），再手工代入值跑 SQL。
5. **多条件是 AND 关系且必须返回非空**：TransitionCondT=0 时分号分隔的多条 Select 每条都要返回非空值才算满足；任何一条返回空即不流转。
6. **改流程不改代码**：节点增删/服务挂载/路由条件全在 LWACTIVITY+LWPROCESSTRANS 配置里，换版本走 LWCORRESPONDING 切指针——排查"流程为什么这么走"别翻 Java，先查这三张表。
7. **引擎在 java_other 不在 java**：`workflowengine`（引擎）和 `workflow\tb`（新契约业务服务）都在 `java_other\`，按 `java\com\sinosoft\lis\` 找会找不到。
8. **WorkFlowBL 后置钩子不回滚**：邮件/VIP 重算在 PubSubmit 成功后执行，失败仅记日志——"签单成功但 VIP 没更新"查钩子日志，不是主事务问题。
