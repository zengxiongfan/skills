---
title: LWClmActivity 理赔工作流活动（节点）配置表
type: 表结构
table: LWClmActivity
cn_name: 理赔工作流活动（节点）配置表
schema: CLM
domains: [理赔]
pk: [ActivityId]
summary: 理赔 NCM 工作流的节点定义表（与出单 LWActivity 同构、全在 CLM 库不跨库）：24 个活动全 BusiType=9999，活动号 claim 前缀。UAT3 配置观察：仅起点+处理节点、无终止节点、无聚合配置。服务挂载列指向 workflow\claimmanage 包。
tags: [表结构, 理赔, 工作流, 引擎, 流程配置]
related_docs: [理赔工作流引擎（LWClmActivity-LWClmMission）, 理赔全流程简述]
updated: 2026-09-29
---
# LWClmActivity 理赔工作流活动（节点）配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ActivityId | 活动号（PK） |  | Oracle 主键约束（UAT3 dbq.py 2026-09-29）+ 架构文档活动清单 | **claim 前缀**：claim00001 报案登记/00002 辅助立案/00003 受理登记/00004 案件初审/00005 报案管理/00010 案件复核/00011 支付待处理/00012 退票处理/00099 报案关闭/claim10001~10005 调查协谈呈报合议重核；与出单侧数字串活动号体系完全不同 |
| ActivityName | 活动名 |  |  |  |
| BusiType | 业务类型 |  | 架构文档（24 个活动全 BusiType=9999）+ UAT3 核实（dbq.py 2026-09-29） | 9999=理赔主流程（唯一在用） |
| ActivityFlag | 节点类型 | activityflag | LDCODE 码表（UAT3）+ 引擎源码语义（架构文档） | 1=开始/2=中间/3=结束；UAT3 配置观察：19 起点+5 处理节点、无 3（报案关闭 claim00099 也不是 ActivityFlag=3）——生产以实查为准 |
| Together | 聚合模式 | together | LDCODE 码表（UAT3）+ 引擎源码语义（架构文档） | NULL=普通/1=全部执行/2=部分执行/3=单一执行；UAT3 配置观察：全 NULL（无聚合节点）——生产以实查为准 |
| FunctionId | 功能节点号 |  | 架构文档 | UI 功能/页面入口 |
| CreateAction/BeforeInit/AfterInit/BeforeEnd/AfterEnd + TYPE 列 | 五对服务挂载列 |  | 引擎源码机制同出单版（架构文档） | TYPE：空=不挂/0=SQL/1=Java 类反射；理赔服务在 `NCM\java_other\com\sinosoft\workflow\claimmanage\`（ClaimReportAfterInitService 报案后置、ClaimRegisterAfterInitService 立案后置等）——从活动号查挂载列跳类名 |
| IsNeed / ImpDegree | 活动属性/重要等级 | isneed / impdegree | LDCODE 码表（ICIS_PRD，dbq.py 2026-09-29） | isneed Y/N；impdegree 0 内置/1 必需/2 重要/3 普通 |
| WatingTime / WorkingTime / Timeout | 平均等待/执行/超时时间 |  |  |  |

## 表关联

（定义层根表，本表不持有外键；LWClmMission/LBClmMission/LWClmProcessTrans/LWClmFieldMap/LWClmLock/LWClmNotePad/LWClmTransTime 的 ActivityId 引用本表，抽取器自动生成入边）

## 业务说明

理赔工作流的**节点层**（CLM 库自有，不跨库读出单 LWActivity）。主链：claim00001 报案登记→claim00003 受理登记→claim00004 案件初审→claim00010 案件复核→结案；支付/调查/协谈/呈报/合议/重核是**独立起点**（ActivityFlag=1）各自成链，靠转移条件按需跳转。列结构与出单 LWActivity 完全同构（32 列），仅 Oracle 注释为空——字段含义直接参照出单版卡片。

**UAT3 配置两个观察**（测试环境，生产以实查为准）：①无 ActivityFlag=3 终止节点（出单版有）；②Together 全空（无聚合）。若目标环境同样如此，排查理赔任务卡住时可不考虑聚合等待（出单版的 ActivityStatus=9 场景），优先查转移条件（LWClmProcessTrans）。
