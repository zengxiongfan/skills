---
title: LWProcess 工作流过程定义表
type: 表结构
table: LWProcess
cn_name: 工作流过程定义表
schema: ICIS_PRD
domains: [出单, 保全]
pk: [ProcessId, Version]
summary: 工作流过程（流程）定义表：ProcessId+Version 唯一定位一个流程版本，BusiType 标业务线。当前在用指针见 LWCorresponding（1001→6100100024 个险契约 v17、1002→6100200032 保全整体流程 v10）。改版发新版本、切指针即切换。
tags: [表结构, 出单, 保全, 工作流, 流程配置]
related_docs: [工作流引擎控制机制（LWActivity-LWMission）, 保全工作流引擎（LWEdorMission）]
updated: 2026-09-29
---
# LWProcess 工作流过程定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ProcessId | 过程号（PK） |  |  | 6 系编码（6100100024 个险契约/6100200032 保全整体流程/6100300004 个险理赔工作流/6100500001 个险理赔呈报/6100600004 个险理赔调查/6100100025 个险预审）；0000000003 是承保历史版本（仅存 v0） |
| Version | 版本号（PK） |  | Oracle 主键约束 (PROCESSID,VERSION)（dbq.py 2026-09-29） | 同一 ProcessId 多版本并存，历史任务按旧版本继续跑 |
| ProcessName | 过程名 |  | UAT3 实查（dbq.py 2026-09-29） |  |
| BusiType | 业务类型 | busitype | LDCODE 码表（dbq.py 2026-09-29） | 1001 个险新契约/1002 个险保全/1003 个险理赔/1005 理赔呈报/1006 理赔调查/1007 预审/3003 Demo |
| ValuedFlag | 状态 |  | UAT3 观察：指针指向的版本=1、历史版本=0（dbq.py 2026-09-29） | 版本启用标记 |
| SysFlag | 系统标志 |  |  |  |
| TimeId | 时效 id |  |  |  |
| WatingTime / WorkingTime | 平均等待/执行时间 |  |  |  |

## 表关联

（父表：本表不持有外键；LWCorresponding.ProcessId、LWMission.ProcessId、LWProcessTrans.ProcessId、LWPrioritySQL.ProcessId 指向本表，抽取器自动生成入边）

## 业务说明

工作流三层模型的**过程层**：一个 ProcessId+Version 聚合一组节点（LWActivity）和边（LWProcessTrans）。流程改版=复制出新 Version 的节点/边配置，LWCorresponding 切指针即切换，历史在途任务按旧版本继续跑完——排查"流程为什么这么走"先查 LWCorresponding 当前指针，再按 ProcessId+Version 查 LWProcessTrans 的边。

UAT3 配置（dbq.py 2026-09-29，生产以实查为准）：个险契约 6100100024 存 v12/v16/v17 多版（v17 为指针指向的当前版）；保全整体流程 6100200032 仅 v10。⚠ 架构文档《工作流引擎控制机制》第四节原写承保 ProcessID=0000000003 为历史版本，UAT3 指针是 6100100024 v17——各环境以 LWCorresponding 实查为准。
