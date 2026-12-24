---
title: LMRiskDutyFactor 险种责任保障计划要素表
type: 表结构
table: LMRiskDutyFactor
cn_name: 险种责任保障计划要素表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode, DutyCode, CalFactor]
summary: 保障计划的约定要素定义（如档位/比例等可约定因子）：要素名/类型/计算SQL/可选性，契约信息定义「保障计划约定要素」维护，承保录入保障计划要素的来源。
tags: [表结构, 产品定义, 保障计划]
updated: 2026-09-29
---
# LMRiskDutyFactor 险种责任保障计划要素表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| DutyCode | 责任代码 | | | 主键之一 |
| CalFactor | 计算要素 | | | 主键之一；要素编码 |
| FactorName | 要素名称 | | | |
| CalFactorType | 计划要素类型 | | | |
| CalSql | 计算sql | | | VARCHAR2(900)，要素取值 SQL |
| ChooseFlag | 可选属性 | | | 承保时是否可挑 |
| FactorNoti | 要素描述 | | | VARCHAR2(1500) |
| FactorOrder | 要素顺序 | | | 页面显示排序 |

> 本表 Oracle 列注释全部为 NULL，字段含义取自 PD_LMRiskDutyFactorSchema.java 源码注释 + 契约信息定义入口页 SQL（PDContDefiEntryInputSql4-6 实际引用本表，dbq.py desc 核对列名一致，2026-09-29）。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义 |

## 业务说明

保障计划约定要素（草稿 PD_LMRiskDutyFactor）：契约信息定义「保障计划约定要素」（button105 → PDRiskDutyFactorMain）维护；入口页按 pd_lmriskapp.RiskProp 判断是否显示「保障计划要素」区。要素可选值在 LMRiskDutyFactorParams。**注意**：PD_TABLEMAP 无本表映射行（草稿/正式表都存在），疑发布代码特殊处理或映射缺失，排查发布问题时留意。
