---
title: LMRiskDuty 险种编码责任编码关系配置表
type: 表结构
table: LMRiskDuty
cn_name: 险种编码责任编码关系配置表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode, DutyCode]
summary: 险种与责任的挂接关系（多对多桥表，产品定义的枢纽）：一个险种含哪些责任、可否选择/个案，几乎所有按险种找责任的查询都经此表。
tags: [表结构, 产品定义, 桥表, 枢纽]
updated: 2026-09-29
---
# LMRiskDuty 险种编码责任编码关系配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| RiskVer | 险种版本 | | | |
| DutyCode | 责任代码 | | | 主键之一 |
| ChoFlag | 选择标记 | | | 承保录入时责任是否可选 |
| SpecFlag | 个案标记 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义 |

## 业务说明

产品定义的枢纽桥表（草稿 PD_LMRiskDuty）：险种→责任→缴费/给付的所有下游配置都以「本表的两列组合」为锚点。**发布清理的中心**：PD_TABLEMAP 里给付/缴费族的清理 SQL 全部是「经本表 riskcode→dutycode 反查」的两级子查询模式；本表自身顺序号 42。契约信息定义入口页列表联查 pd_lmriskduty 就是本表草稿。
