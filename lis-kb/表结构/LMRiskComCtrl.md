---
title: LMRiskComCtrl 险种销售属性配置表
type: 表结构
table: LMRiskComCtrl
cn_name: 险种销售属性配置表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode, ManageComGrp]
summary: 险种按管理机构（组）的销售控制：开办/停办日期与保额/份数/保费上下限，契约信息定义「险种销售机构控制」维护，承保录入限额校验的依据。
tags: [表结构, 产品定义, 销售控制]
updated: 2026-09-29
---
# LMRiskComCtrl 险种销售属性配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| ManageComGrp | 管理机构 | | | 主键之一 |
| StartDate | 开办日期 | | | |
| EndDate | 停办日期 | | | |
| MaxAmnt | 销售保额上限 | | | NUMBER(16,2) |
| MaxMult | 销售份数上限 | | | |
| MaxPrem | 销售保费上限 | | | |
| MinAmnt | 销售保额下限 | | | |
| MinMult | 销售份数下限 | | | |
| MinPrem | 销售保费下限 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |

## 业务说明

契约信息定义「险种销售机构控制」（button114 → PDSaleControlMain，草稿 PD_LMRiskComCtrl）维护，页面提示「一般都是全机构卖」。发布清理 SQL 特殊：除 riskcode 外还按 CARDSETMEAL（卡套餐）清理。与「产品起停售时间定义」（菜单 5345，riskdefine/RiskTermApply）是两套起停售控制：那张管险种全局起停售，本表管机构维度限额。
