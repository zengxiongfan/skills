---
title: LWClmCorresponding 理赔工作流流程指针表
type: 表结构
table: LWClmCorresponding
cn_name: 理赔工作流流程指针表（BusiType→ProcessId）
schema: CLM
domains: [理赔]
pk: [BusiType]
summary: 理赔工作流 BusiType→ProcessId+Version 指针表（3 列）：唯一有效指针 9999→LL00000001 v99；其余 1001/1002/1003/1005/1006/3003 指针是历史遗留（LWClmActivity 里无对应活动）。
tags: [表结构, 理赔, 工作流, 流程配置]
related_docs: [理赔工作流引擎（LWClmActivity-LWClmMission）]
updated: 2026-09-29
---
# LWClmCorresponding 理赔工作流流程指针表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| BusiType | 业务类型（PK） |  | Oracle 主键约束（UAT3 dbq.py 2026-09-29） |  |
| ProcessId | 流程号 |  | UAT3 全量（dbq.py 2026-09-29，生产以实查为准） | 9999→LL00000001；1001→6100100024/1002→6100200012/1003→6100300004/1005→6100500001/1006→6100600004/3003→6300300009 |
| Version | 流程版本 |  | 同上 | 9999→v99；其余 v0/v1 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ProcessId | LWClmProcess.ProcessId | N:1 | 指向理赔流程版本（仅 LL00000001 实存） |

## 业务说明

理赔工作流版本指针。**排查流程配置只认 9999→LL00000001 v99**：LWClmActivity 里只有 BusiType=9999 的 24 个活动，其余 BusiType 指针（1001/1002/1003/1005/1006/3003）指向的过程在 LWClmProcess/LWClmActivity 里没有对应行——历史遗留，别顺着它们找配置。注意 1002 指针指向 6100200012（与出单库 LWCORRESPONDING 的 1002→6100200032 不同号），均为无效遗留。
