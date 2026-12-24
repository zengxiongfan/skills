---
title: LWLock 工作流并发锁表
type: 表结构
table: LWLock
cn_name: 工作流并发锁表
schema: ICIS_PRD
domains: [出单]
pk: [MissionId, SubmissionId, LockActivityId, LockType]
summary: 工作流引擎并发锁：locktype 8=建后续节点锁（防并发重复建任务）、9=业务类锁（LockStatus=2 处理中）、1=认领/分配锁。CreateNext 失败走 UnusualUnlockMission 兜底解锁。排查"任务建不出来/流转卡死"按 MissionId 查未释放锁。
tags: [表结构, 出单, 工作流, 锁]
related_docs: [工作流引擎控制机制（LWActivity-LWMission）]
updated: 2026-09-29
---
# LWLock 工作流并发锁表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| MissionId | 任务号（PK） |  | Oracle 主键约束四键（dbq.py 2026-09-29） |  |
| SubmissionId | 子任务号（PK） |  | 同上 |  |
| LockActivityId | 锁的活动号（PK） |  | 同上 |  |
| LockType | 锁类型（PK） |  | 源码 setLockType 字面值 + 注释：ActivityOperatorNode:253/458/1287/1534=8、:1186/1200/1524=9、ActivityOperator:3168=1（源码 grep 2026-09-29） | **8=建后续节点锁**（CreateNext 防并发重复建任务）/ **9=业务类锁**（源码注释"区别业务类 and 创建时加的锁"）/ 1=认领/分配锁 |
| LockStatus | 锁状态 |  | 源码注释（ActivityOperatorNode:1193-1195，与任务状态值域一致） | 0=任务产生中/1=产生完毕待处理/2=处理中/3=处理完成/4=暂停；locktype=9 建锁时固定置 2 |
| Operator / MakeDate / Timeout | 操作人/加锁时间/超时时间 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| MissionId | LWMission.MissionId | N:1 | 锁住的任务实例（任务归档后对端实际在 LBMission；锁行清理机制未核实） |
| SubmissionId | LWMission.SubmissionId | N:1 | 同上（联合定位） |
| LockActivityId | LWActivity.ActivityId | N:1 | 锁的环节 |

## 业务说明

引擎建后续节点时加 locktype=8 锁防并发重复建任务，CreateNext 失败自动 UnusualUnlockMission(:240) 兜底解锁；业务处理类加 locktype=9 锁（LockStatus=2）。锁行的清理机制未从代码核实（UAT3 观察到大量 locktype=8 行，是否残留属测试环境现象，不代表生产）——排查"任务建不出来/流转卡死"时按 MissionId 查本表看有没有未释放的锁（对照 MakeDate/Timeout 判断是否该过期）。保全/理赔的锁表分别是 POS.LWEdorLock、CLM.LWClmLock，结构相同。
