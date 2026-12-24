---
title: LMDutyGetRela 险种责任代码给付代码关系关联表
type: 表结构
table: LMDutyGetRela
cn_name: 险种责任代码给付代码关系关联表
schema: ICIS_PRD
domains: [出单]
pk: [DutyCode, GetDutyCode]
summary: 责任与给付责任的挂接关系（多对多桥表）：哪个责任有哪些给付，承保给付试算与理赔责任匹配都经此路径。
tags: [表结构, 产品定义, 给付, 桥表]
updated: 2026-09-29
---
# LMDutyGetRela 险种责任代码给付代码关系关联表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| DutyCode | 责任代码 | | | 主键之一 |
| GetDutyCode | 给付代码 | | | 主键之一 |
| GetDutyName | 给付名称 | | | 冗余 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义 |
| GetDutyCode | LMDutyGet.GetDutyCode | N:1 | 给付责任定义 |

## 业务说明

责任↔给付桥表。**发布清理的枢纽**：PD_TABLEMAP 里 LMDutyGet/LMDutyGetAlive/LMDutyGetClm/LMDutyGetClmCal/LMDutyGetFeeRela 的清理 SQL 都是「经本表反查 GetDutyCode → 经 LMRiskDuty 反查 DutyCode → 险种」两级子查询，本表自身顺序号 15。理赔匹配责任时：出险原因 → LMDutyGetClm.GetDutyKind → 本表反查责任 → LMRiskDuty 定险种。
