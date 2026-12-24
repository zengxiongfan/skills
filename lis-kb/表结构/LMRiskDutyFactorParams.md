---
title: LMRiskDutyFactorParams 险种责任要素参数值表
type: 表结构
table: LMRiskDutyFactorParams
cn_name: 险种责任要素参数值表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode, DutyCode, CalFactor, CalValue]
summary: 保障计划约定要素的可选参数值（要素×值一行），承保录入保障计划时要素下拉值域的来源。Oracle 无列注释，字段含义取自 PD_LMRiskDutyFactorParamsSchema 源码注释。
tags: [表结构, 产品定义, 保障计划]
updated: 2026-09-29
---
# LMRiskDutyFactorParams 险种责任要素参数值表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| DutyCode | 责任编码 | | | 主键之一 |
| CalFactor | 字段编码 | | | 主键之一；对应 LMRiskDutyFactor.CalFactor |
| FactorName | 字段名称 | | | 冗余 |
| CalValue | 字段值 | | | 主键之一；要素可选值 |

> 本表 Oracle 列注释全部为 NULL，字段含义取自 PD_LMRiskDutyFactorParamsSchema.java 源码注释（dbq.py desc 核对列名一致，2026-09-29）。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义 |
| CalFactor | LMRiskDutyFactor.CalFactor | N:1 | 要素定义（同 RiskCode+DutyCode 下） |

## 业务说明

要素参数值（草稿 PD_LMRiskDutyFactorParams）：契约信息定义入口页 SQL（PDContDefiEntryInputSql5/6）用「码表 pd_calfactor 减去已配要素」算可选要素、再从本表取已配值。与 LMRiskDutyFactor 一样**PD_TABLEMAP 无映射行**，发布链路存疑，排查时留意。
