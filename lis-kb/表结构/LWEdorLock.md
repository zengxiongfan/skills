---
title: LWEdorLock 保全工作流并发锁表
type: 表结构
table: LWEdorLock
cn_name: 保全工作流并发锁表
schema: POS
domains: [保全]
pk: [MissionId, SubmissionId, LockActivityId, LockType]
summary: 保全工作流并发锁（POS 库，与出单 LWLock 同构）：locktype 8=建后续节点锁（防并发重复建任务）、9=业务类锁（LockStatus=2 处理中）。跨库架构：锁数据在 POS 库，活动配置在出单库。
tags: [表结构, 保全, 工作流, 锁]
related_docs: [保全工作流引擎（LWEdorMission）, 线下常规保全业务流程简述]
updated: 2026-09-29
---
# LWEdorLock 保全工作流并发锁表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| MissionId / SubmissionId | 任务号/子任务号（PK） |  | Oracle 主键约束四键（dbq.py 2026-09-29） | 对照 LWEdorMission（POS 库） |
| LockActivityId | 锁的活动号（PK） |  | 同上 | 保全活动号（0000000001 初核等），配置在出单库 LWActivity |
| LockType | 锁类型（PK） |  | 同构出单版源码语义（ActivityOperatorNode setLockType 8/9/1） | 8=建后续节点锁（防并发重复建任务）/9=业务类锁/1=认领锁 |
| LockStatus | 锁状态 |  | 出单版源码注释（值域同任务状态：0 产生中/1 待处理/2 处理中/3 完成/4 暂停） |  |
| Operator / MakeDate / Timeout | 操作人/加锁时间/超时时间 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| MissionId | LWEdorMission.MissionID | N:1 | 锁住的保全任务实例（任务归档后对端实际在 LBEdorMission；锁行清理机制未核实） |
| SubmissionId | LWEdorMission.SubMissionID | N:1 | 联合定位 |
| LockActivityId | LWActivity.ActivityID | N:1 | 跨库：活动配置在出单库 ICIS_PRD |

## 业务说明

保全工作流并发锁（POS 库，与出单 LWLock/理赔 LWClmLock 三兄弟同构）。⚠ 跨库架构同保全引擎整体：任务/锁数据在 POS 库，活动配置在出单库 ICIS_PRD.LWActivity（BusiType=1002）。锁行的清理机制未从代码核实（UAT3 观察到大量残留行，是否残留属测试环境现象，不代表生产）——排查"保全任务建不出来/流转卡死"按 MissionId 查本表看未释放锁（对照 MakeDate/Timeout 判断是否该过期）。
