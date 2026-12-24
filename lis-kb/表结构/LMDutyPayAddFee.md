---
title: LMDutyPayAddFee 险种责任加费定义表
type: 表结构
table: LMDutyPayAddFee
cn_name: 险种责任加费定义表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode, DutyCode, AddFeeType, AddFeeObject]
summary: 险种责任的加费配置：加费类型（健康/职业/居住地/爱好）×加费对象×加费算法，契约信息定义「险种责任加费定义」维护，承保加费计算的来源。
tags: [表结构, 产品定义, 加费]
updated: 2026-09-29
---
# LMDutyPayAddFee 险种责任加费定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| DutyCode | 责任代码 | | | 主键之一 |
| AddFeeType | 加费类型 | addfeetype | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 01-健康加费 02-职业加费 03-居住地加费 04-爱好加费 |
| AddFeeObject | 加费对象 | | | 主键之一 |
| AddFeeCalCode | 加费算法 | | | 指向 LMCalMode |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义 |
| AddFeeCalCode | LMCalMode.CalCode | N:1 | 加费算法 |

## 业务说明

契约信息定义「险种责任加费定义」（button104 → PDDutyPayAddFeeMain，草稿 PD_LMDutyPayAddFee）维护，页面提示「如果险种有加费属性，则要配置」。核保加费（次标准体）与职业加费计算时按险种+责任+加费类型找 AddFeeCalCode 算法。发布清理按 riskcode 整险种删除，顺序号 25。
