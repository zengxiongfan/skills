---
title: LMDutyCtrl 险种责任录入控制信息表
type: 表结构
table: LMDutyCtrl
cn_name: 险种责任录入控制信息表
schema: ICIS_PRD
domains: [出单]
pk: [DutyCode, OtherCode, FieldName]
summary: 责任录入字段级控制：按责任+其他编码+字段名控制录入标志与控制类型，承保录入界面责任字段显隐/必录的配置。
tags: [表结构, 产品定义, 录入控制]
updated: 2026-09-29
---
# LMDutyCtrl 险种责任录入控制信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| DutyCode | 责任代码 | | | 主键之一 |
| OtherCode | 其他编码 | | | 主键之一；与 LMRiskParamsDef.OtherCode 呼应 |
| FieldName | 字段名称 | | | 主键之一；控制的录入字段名 |
| InpFlag | 录入标志 | | | |
| CtrlType | 控制类型 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义 |

## 业务说明

契约信息定义「缴费字段控制定义/给付字段控制定义」（PDRiskParamsDefMain type=1/2）实际落的草稿表是 PD_LMDutyCtrl（页面隐藏域 tableName=PD_LMDutyCtrl）——注意页面名（RiskParamsDef）与表名（DutyCtrl）不一致，别找错表。发布清理按 LMRiskDuty 反查 dutycode 级联（顺序号 8）。
