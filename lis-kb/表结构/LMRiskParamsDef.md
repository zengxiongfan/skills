---
title: LMRiskParamsDef 险种责任参数配置表
type: 表结构
table: LMRiskParamsDef
cn_name: 险种责任参数配置表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode, ParamsType, ParamsCode, DutyCode, OtherCode]
summary: 险种/责任维度的参数名-参数值配置（如利差返还可选项、录入控制参数），契约信息定义「缴费/给付字段控制定义」维护，承保录入动态参数的来源。
tags: [表结构, 产品定义, 参数配置]
updated: 2026-09-29
---
# LMRiskParamsDef 险种责任参数配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| RiskVer | 险种版本 | | | |
| DutyCode | 责任代码 | | | 主键之一 |
| OtherCode | 其他编码 | | | 主键之一；与 LMDutyCtrl.OtherCode 呼应 |
| CtrlType | 控制类型 | | | |
| ParamsType | 险种参数名 | | | 主键之一 |
| ParamsCode | 险种参数值 | | | 主键之一 |
| ParamsName | 险种参数显示 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义 |

## 业务说明

契约信息定义「缴费字段控制定义/给付字段控制定义」（button102/103 → PDRiskParamsDefMain type=1/2，草稿 PD_LMRiskParamsDef）维护，页面提示「配置支持的缴费期/保障期/领取期/缴费方式」。LMRiskApp.InterestDifFlag 注释也指向本表（利差返还可选项在这里定义）。承保录入时按险种+责任取参数决定可选值域。
