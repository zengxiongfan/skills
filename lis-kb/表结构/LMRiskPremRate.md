---
title: LMRiskPremRate 险种保费折扣率配置表
type: 表结构
table: LMRiskPremRate
cn_name: 险种保费折扣率配置表
schema: ICIS_PRD
domains: [出单]
pk: []
summary: 险种按参数区间（如保额/年龄档）的保费折扣率配置，支持算法计算折扣。库无主键约束、Oracle 无列注释，字段含义取自 PD_LMRiskPremRateSchema 源码注释。
tags: [表结构, 产品定义, 费率]
updated: 2026-09-29
---
# LMRiskPremRate 险种保费折扣率配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | |
| RiskVer | 险种版本 | | | |
| RateType | 折扣类型 | | | |
| ParamsType | 险种参数代码 | | | |
| ParamsName | 险种参数名称 | | | |
| MaxParamsValue | 参数值上限 | | | |
| MinParamsValue | 参数值下限 | | | |
| ParamsFlag | 参数单位 | | | |
| PremRate | 保费折扣率 | | | NUMBER(6,3) |
| CalCode | 保费折扣率算法 | | | 指向 LMCalMode 算法 |
| PremRateRale | 与其他算法的关系 | | | |
| StartDate | 起始日期 | | | |
| EndDate | 终止日期 | | | |

> 本表 Oracle 列注释全部为 NULL，以上字段含义取自 PD_LMRiskPremRateSchema.java 源码注释（dbq.py desc 核对列名一致，2026-09-29）。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |
| CalCode | LMCalMode.CalCode | N:1 | 保费折扣率算法 |

## 业务说明

按参数区间（Min/MaxParamsValue）配折扣率，承保费计算时取档。**注意**：本表在 PD_TABLEMAP 有映射（PD_LMRiskPremRate → LMRiskPremRate）但 ciis-code 源码里没有 LMRiskPremRateSchema 类（只有 PD_ 草稿版），且库中无主键约束——排查时用目标环境 DBX 核对表结构。发布清理按 riskcode 整险种删除。
