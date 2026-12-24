---
title: LWClmLock 理赔工作流并发锁表
type: 表结构
table: LWClmLock
cn_name: 理赔工作流并发锁表
schema: CLM
domains: [理赔]
pk: [MissionId, SubmissionId, LockActivityId, LockType]
summary: 理赔工作流并发锁（与出单 LWLock 同构）：locktype 8=建后续节点锁（防并发重复建任务）、9=业务类锁（LockStatus=2 处理中）。排查"理赔任务建不出来/流转卡死"按 MissionId 查未释放锁。
tags: [表结构, 理赔, 工作流, 锁]
related_docs: [理赔工作流引擎（LWClmActivity-LWClmMission）]
updated: 2026-09-29
---
# LWClmLock 理赔工作流并发锁表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| MissionId / SubmissionId | 任务号/子任务号（PK） |  | Oracle 主键约束四键（dbq.py 2026-09-29） |  |
| LockActivityId | 锁的活动号（PK） |  | 同上 | claim 前缀 |
| LockType | 锁类型（PK） |  | 同构出单版源码语义（ActivityOperatorNode setLockType 8/9/1，源码 grep 2026-09-29） | 8=建后续节点锁/9=业务类锁（LockStatus=2 处理中）/1=认领锁 |
| LockStatus | 锁状态 |  | 出单版源码注释（值域同任务状态） | 0=产生中/1=待处理/2=处理中/3=完成/4=暂停 |
| Operator / MakeDate / Timeout | 操作人/加锁时间/超时时间 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| MissionId | LWClmMission.MissionId | N:1 | 锁住的任务实例（任务归档后对端实际在 LBClmMission；锁行清理机制未核实） |
| SubmissionId | LWClmMission.SubmissionId | N:1 | 联合定位 |
| LockActivityId | LWClmActivity.ActivityId | N:1 | 锁的环节 |

## 业务说明

理赔工作流并发锁，结构与出单 LWLock 完全同构（10 列）。锁行的清理机制未从代码核实（UAT3 观察到大量残留行，是否残留属测试环境现象，不代表生产）——排查"理赔任务建不出来/流转卡死"按 MissionId 查本表看未释放锁（对照 MakeDate/Timeout 判断是否该过期）。保全侧同构表 POS.LWEdorLock。
