---
title: LMDutyPayRela 险种责任代码缴费代码关系关联表
type: 表结构
table: LMDutyPayRela
cn_name: 险种责任代码缴费代码关系关联表
schema: ICIS_PRD
domains: [出单]
pk: [DutyCode, PayPlanCode]
summary: 责任与缴费计划的挂接关系（多对多桥表）：哪个责任用哪些缴费计划，承保费计算按责任找缴费算法的路径。
tags: [表结构, 产品定义, 缴费, 桥表]
updated: 2026-09-29
---
# LMDutyPayRela 险种责任代码缴费代码关系关联表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| DutyCode | 责任代码 | | | 主键之一 |
| PayPlanCode | 缴费编码 | | | 主键之一 |
| PayPlanName | 缴费名称 | | | 冗余 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义 |
| PayPlanCode | LMDutyPay.PayPlanCode | N:1 | 缴费计划定义 |

## 业务说明

责任↔缴费计划桥表。发布清理顺序：本表（16）先于 LMDutyPay（3）——注意 PD_TABLEMAP 的 STANDBYFLAG2 顺序号与清理依赖方向，删正式表时按险种反查 dutycode→payplancode 级联。契约信息定义入口列表联查 pd_lmdutypay 就是经本表关联。
