---
title: LMRiskRole 险种角色年龄配置表
type: 表结构
table: LMRiskRole
cn_name: 险种角色年龄配置表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode, RiskRole, RiskRoleSex, RiskRoleNo]
summary: 险种各角色（投保人/被保人等）按性别、级别的投保年龄与续保年龄上下限，契约信息定义「险种各角色定义」维护，承保录入年龄校验的依据。
tags: [表结构, 产品定义, 投保规则]
updated: 2026-09-29
---
# LMRiskRole 险种角色年龄配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| RiskVer | 险种版本 | | | |
| RiskRole | 角色 | | | 页面提示「只需要配置被保人的」 |
| RiskRoleSex | 性别 | | | 主键之一 |
| RiskRoleNo | 序号（级别） | | | 主键之一 |
| MinAppAgeFlag | 最小年龄单位 | | | |
| MinAppAge | 最小年龄 | | | |
| MaxAppAgeFlag | 最大年龄单位 | | | |
| MaxAppAge | 最大年龄 | | | |
| MinRNewAgeFlag | 续保最小年龄单位 | | | |
| MinRNewAge | 续保最小年龄 | | | |
| MaxRNewAgeFlag | 续保最大年龄单位 | | | |
| MaxRNewAge | 续保最大年龄 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |

## 业务说明

契约信息定义「险种各角色定义」（button106 → PDRiskRoleMain，草稿 PD_LMRiskRole）维护。页面是元数据驱动（PD_BASEFIELD 定义显示字段，tableName 隐藏域指定草稿表）。与 LMRiskApp 的 Min/MaxInsuredAge 是两套年龄控制：本表按角色+性别+级别更细粒度。
