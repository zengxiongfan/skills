---
title: LMRiskRela 主附险关联配置表
type: 表结构
table: LMRiskRela
cn_name: 主附险关联配置表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode, RelaRiskCode, RelaCode, ManageComGrp]
summary: 险种之间的关联关系（主附险搭配/互斥等），按管理机构分组控制，承保录入时校验可搭配的险种组合。
tags: [表结构, 产品定义, 主附险]
updated: 2026-09-29
---
# LMRiskRela 主附险关联配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| RelaRiskCode | 关联险种编码 | | | 主键之一 |
| RelaCode | 险种之间的关系 | | | 关系编码（约定值） |
| ManageComGrp | 管理机构 | | | 主键之一；VARCHAR2(450) 可存机构组 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 本险种 |
| RelaRiskCode | LMRisk.RiskCode | N:1 | 被关联险种（同表自关联） |

## 业务说明

草稿在 PD_LMRiskRela，产品定义发布而来。承保录入选附险时按主险 RiskCode + 机构组查可搭配关系；发布清理 SQL 里它按 riskcode 整险种删除重建。
