---
title: LWClmProcessTrans 理赔工作流转移（边）配置表
type: 表结构
table: LWClmProcessTrans
cn_name: 理赔工作流转移（边）配置表
schema: CLM
domains: [理赔]
pk: [TransitionId]
summary: 理赔工作流的"边"：claim 活动间转移+条件（TransitionCondT 码值同出单版）。典型条件：claim00003→claim00004 要求 RgtState<>'1'（自动理赔案件不落初审任务）。
tags: [表结构, 理赔, 工作流, 路由条件, 流程配置]
related_docs: [理赔工作流引擎（LWClmActivity-LWClmMission）, 理赔全流程简述]
updated: 2026-09-29
---
# LWClmProcessTrans 理赔工作流转移（边）配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| TransitionId | 转移 id（PK） |  | Oracle 主键约束（dbq.py 2026-09-29） |  |
| ProcessId | 过程号 |  |  | 理赔=LL00000001 |
| Version | 版本号 |  |  | 99 |
| TransitionStart | 转移起点活动号 |  |  | 对照 LWClmActivity（claim 前缀） |
| TransitionEnd | 转移终点活动号 |  |  | 同上 |
| TransitionCond | 转移条件 |  | 架构文档实例（dbq 核实） | `?变量?` 由调用方 TransferData 传入；样例：claim00003→claim00002 为 `?ProcessReRsultCode?='1'`；claim00003→claim00004 为 `(?ProcessReRsultCode?='2' and ?RgtState?<>'1') or (?IsNonAutomaticClaims?='1' and ?ProcessReRsultCode?='2')` |
| TransitionCondT | 转移条件类型 | transitioncondt | 引擎源码语义（同出单版，架构文档）+ LDCODE 码表（UAT3） | 空=永真/F=永假/0=SQL/1=Java 类/2=规则引擎（同出单版语义） |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ProcessId | LWClmProcess.ProcessId | N:1 | 边属于理赔主流程 |
| TransitionStart | LWClmActivity.ActivityId | N:1 | 起点节点 |
| TransitionEnd | LWClmActivity.ActivityId | N:1 | 终点节点 |

## 业务说明

理赔工作流**边层**：结构与出单 LWProcessTrans 完全同构（9 列），引擎路由判定逻辑同源。理赔侧无 LWCondition 副本表——查条件直接读本表。**自动理赔案件没有初审任务**的关键就在 claim00003→claim00004 边的条件含 `RgtState<>'1'`（RgtState=1 自动理赔直接自动结案），"查不到初审任务"先看案件 RgtState。
