---
title: LMDutyRejectRela 责任间关系互斥表
type: 表结构
table: LMDutyRejectRela
cn_name: 责任间关系互斥表
schema: ICIS_PRD
domains: [出单]
pk: [SerialNo]
summary: 险种/条款/给付责任维度的互斥责任配置：某给付责任与哪些责任互斥（赔了 A 不赔 B），承保录入与理赔理算的责任互斥校验来源。
tags: [表结构, 产品定义, 责任互斥]
updated: 2026-09-29
---
# LMDutyRejectRela 责任间关系互斥表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| SerialNo | 流水号 | | | 主键 |
| RiskCode | 险种号 | | | |
| RiskName | 险种名称 | | | 冗余 |
| PervisonCode | 条款编码 | | | |
| GetDutyKind | 给付责任类型 | | | 本表自有值域（Oracle 注释）：1-意外 2-疾病（与 getdutykind 码表不同体系） |
| GetDutyCode | 给付责任编码 | | | |
| GetDutyName | 给付责任名称 | | | 冗余 |
| RejectDutyCode | 互斥责任编码 | | | 被互斥的给付责任 |
| CalCode | 算法编码 | | | |
| IsEnable | 是否启用 | | | 1-启用 0-不启用 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |
| GetDutyCode | LMDutyGet.GetDutyCode | N:1 | 主给付责任 |
| RejectDutyCode | LMDutyGet.GetDutyCode | N:1 | 被互斥给付责任（同表自关联语义） |

## 业务说明

责任互斥配置（草稿 PD_LMDutyRejectRela）：理赔理算时赔了 GetDutyCode 就不再赔 RejectDutyCode（如赔了重疾不再赔医疗）。注意本表 GetDutyKind 值域（1-意外 2-疾病）与 LMDutyGetClm 的 getdutykind 码表（000/100/400…）是两套体系，别混用。
