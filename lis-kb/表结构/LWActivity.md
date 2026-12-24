---
title: LWActivity 工作流活动（节点）配置表
type: 表结构
table: LWActivity
cn_name: 工作流活动（节点）配置表
schema: ICIS_PRD
domains: [出单, 保全]
pk: [ActivityId]
summary: 工作流引擎的节点定义表（定义层根表，全系统共用）：ActivityFlag 起止类型、Together 聚合模式、五对服务挂载列（反射调 Java 类）、BusiType 业务线。改流程=改这张表+LWProcessTrans。保全引擎跨库读它（BusiType=1002 的 16 个活动定义在此）。
tags: [表结构, 出单, 保全, 工作流, 引擎, 流程配置]
related_docs: [工作流引擎控制机制（LWActivity-LWMission）, 保全工作流引擎（LWEdorMission）, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LWActivity 工作流活动（节点）配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ActivityId | 活动号（PK） |  |  | 出单系=数字串（0000001001 新契约复核…）；理赔 NCM 用自己的 LWClmActivity（claim 前缀），不在这张表 |
| ActivityName | 活动名 |  |  | 如"新契约复核""保全初核" |
| BusiType | 业务类型 | busitype | ICIS_PRD.LDCODE 码表（UAT3 查询，dbq.py 2026-09-29）+ 架构文档 | 1001 个险新契约/1002 个险保全(16 活动)/1003 个险理赔(30 活动，出单侧理赔任务如理赔收费入账，非 NCM 报案链)/1004 续期/1005 理赔呈报/1006 理赔调查/1007 预审/2001 团险/3001 产品定义/3002 单证管理 |
| ActivityFlag | 节点类型 | activityflag | LDCODE 码表（UAT3）+ 引擎源码语义（架构文档） | 1=开始节点/2=中间节点/3=结束节点 |
| Together | 聚合模式 | together | LDCODE 码表（UAT3）+ 引擎源码（架构文档） | NULL=普通/1=全部执行(AND-join，等所有前驱完成)/2=部分执行/3=单一执行；承保链上自动核保=1、人工核保=2、待签单=3 |
| IsNeed | 是否必需节点 | isneed | LDCODE 码表（dbq.py 2026-09-29） | Y=必需节点/N=非必需节点 |
| ImpDegree | 重要等级 | impdegree | LDCODE 码表（dbq.py 2026-09-29） | 0=内置/1=必需/2=重要/3=普通 |
| FunctionId | 功能节点号 |  | 保全架构文档（经 LDCODE codetype='functionid' 映射功能名，ActivityOperatorNode:1335） | 活动号→UI 功能/页面入口的跳转键（如 0000001110→10010028） |
| CreateAction / CreateActionType | 创建动作/类型 |  | 引擎源码 ActivityOperatorNode(:340)（架构文档） | TYPE：空=不挂/0=SQL/1=Java 类反射调用；建任务时执行（字段映射前） |
| BeforeInit / BeforeInitType | 进入前动作/类型 |  | 引擎源码（架构文档五挂载点表） | Execute 开始时 |
| AfterInit / AfterInitType | 进入后动作/类型 |  | 引擎源码（架构文档） | Execute 中段；承保签单入口挂这里（ProposalSignAfterInitService） |
| BeforeEnd / BeforeEndType | 结束前动作/类型 |  | 引擎源码（架构文档） | Execute 后段 |
| AfterEnd / AfterEndType | 结束后动作/类型 |  | 引擎源码（架构文档） | Execute 末尾——**业务后置主挂载点**；从活动号跳业务类查这两列 |
| ApplyAction / DeleteAction | 分配动作/删除动作 |  | Oracle 列注释 | 认领/归档时可挂服务 |
| WatingTime / WorkingTime / Timeout | 平均等待/执行/超时时间 |  | Oracle 列注释 | 时效统计用 |

## 表关联

（定义层根表，本表不持有外键；被 LWMission/LBMission/LWProcessTrans/LWFieldMap/LWLock/LWNotePad/LWCondition/LWPrioritySQL 的 ActivityId 引用，抽取器自动生成入边）

## 业务说明

工作流三层模型的**节点层**：流程图=节点（本表）+边（LWProcessTrans），同 ProcessId+Version 下构成一个流程版本。引擎创建任务时按 BusiType 找 ActivityFlag='1' 的起点；执行时按五对挂载列反射调用 Java 服务（须实现 WorkFlowService 接口）；路由条件在 LWProcessTrans。

**跨库共用是最大特点**：本表在 ICIS_PRD（出单库），但保全 POSA 引擎经 LPSysVar.CIISUserSchema 前缀跨库读它——BusiType=1002 的 16 个活动就是保全流程定义（初核 0000000001→结案 0000000009）。出单侧改 1002 活动会直接波及保全流程；反之排查保全流程配置别去 POS 库找（不存在 LWEDORACTIVITY）。

活动规模（UAT3 配置，dbq.py 2026-09-29，生产以实查为准）：1001 共 75 个活动、1002 共 16 个、1003 共 30 个，另有 124 行 BusiType 为空（用途不明，按 BusiType 查活动时注意过滤）。
