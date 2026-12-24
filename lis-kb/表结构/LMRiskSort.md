---
title: LMRiskSort 险种对象类型定义表
type: 表结构
table: LMRiskSort
cn_name: 险种对象类型定义表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode, RiskSortType, RiskSortValue]
summary: 险种多维度分类值配置：按 RiskSortType（3-风险保额/4-终了红利/29-产品费率表/30,31-豁免理赔后处理）挂分类值，契约信息定义「险种分类定义」「风险保额类型配置」维护。
tags: [表结构, 产品定义, 险种分类]
updated: 2026-09-29
---
# LMRiskSort 险种对象类型定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| RiskSortType | 分类类型 | | | 值域为约定编码（Oracle 注释）：4-终了红利 3-风险保额 29-产品费率表 30-豁免/理赔后不分红不给付生存金 31-豁免/理赔后保单退保为0 |
| RiskSortValue | 险种分类值 | | | 主键之一；VARCHAR2(150)，可存多个值 |
| Remark | 备注 | | | |
| SubPType | 风险保额大类 | | | 目前只有 CC 和 MA，CC 和 MA 的风险保额取较大值 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |

## 业务说明

契约信息定义节点两个按钮落这里：「险种分类定义」（button82 → PDRiskSortDefiMain，草稿 PD_LMRiskSort）和「风险保额类型配置」（button112 → PDRiskSortMain Type=TB）。页面提示「一般配 29 的费率表即可，同时关注 27 和 28」——27/28 是历史分类号。风险保额计算（核保/再保）按 SubPType 取 CC/MA 较大值。
