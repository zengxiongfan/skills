---
title: LWClmProcess 理赔工作流过程定义表
type: 表结构
table: LWClmProcess
cn_name: 理赔工作流过程定义表
schema: CLM
domains: [理赔]
pk: [ProcessId, Version]
summary: 理赔工作流过程定义表（与出单 LWProcess 同构）：UAT3 仅 1 行——LL00000001 新理赔工作流 v99（BusiType=9999），是理赔在用的流程版本。
tags: [表结构, 理赔, 工作流, 流程配置]
related_docs: [理赔工作流引擎（LWClmActivity-LWClmMission）]
updated: 2026-09-29
---
# LWClmProcess 理赔工作流过程定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ProcessId | 过程号（PK） |  | Oracle 主键约束 (PROCESSID,VERSION)（UAT3 dbq.py 2026-09-29） | LL00000001（LL 前缀区别于出单 6 系/0 系过程号） |
| Version | 版本号（PK） |  | 同上 | 99 |
| ProcessName | 过程名 |  | UAT3 实查：新理赔工作流（dbq.py 2026-09-29） |  |
| BusiType | 业务类型 |  | UAT3 实查：9999（dbq.py 2026-09-29） | 理赔主流程 |
| ValuedFlag / SysFlag / TimeId | 状态/系统标志/时效 id |  |  |  |

## 表关联

（父表：本表不持有外键；LWClmCorresponding.ProcessId、LWClmMission/LBClmMission.ProcessId、LWClmProcessTrans.ProcessId 指向本表，抽取器自动生成入边）

## 业务说明

理赔工作流**过程层**（CLM 库自有）。UAT3 仅 1 行：LL00000001 新理赔工作流 v99（测试环境配置，生产以实查为准）。LWClmCorresponding 里 9999→LL00000001 v99 是唯一有效指针，其余 BusiType 指针（1001/1002/1003/1005/1006/3003）是历史遗留、无对应活动。
