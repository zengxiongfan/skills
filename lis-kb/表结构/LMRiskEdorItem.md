---
title: LMRiskEdorItem 险种对应能做保全项配置表
type: 表结构
table: LMRiskEdorItem
cn_name: 险种对应能做保全项配置表
schema: ICIS_PRD
domains: [出单, 保全]
pk: [RiskCode, EdorCode]
summary: 险种可办理的保全项目清单：一个险种+保全项一行，保全受理时校验「这个险种能不能做这个保全项目」的依据。
tags: [表结构, 产品定义, 保全项]
updated: 2026-09-29
---
# LMRiskEdorItem 险种对应能做保全项配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| RiskName | 险种名称 | | | 冗余 |
| EdorCode | 保全项目编码 | | | 主键之一；保全项编码可用 kb.py edor 查（如 BM-退保） |
| FinType | 财务处理类型 | | | |
| EdorProperty | 保全项目属性 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |

## 业务说明

险种×保全项白名单（草稿 PD_LMRiskEdorItem）：保全（POSA）受理时校验险种可做的保全项目。EdorCode 即保全项编码体系（kb.py edor 可查编码含义），本表在出单库维护、保全侧跨库读。发布清理按 riskcode 整险种删除（顺序号 44）。
