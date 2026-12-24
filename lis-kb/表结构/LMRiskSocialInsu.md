---
title: LMRiskSocialInsu 险种社保标记及赔付比例配置表
type: 表结构
table: LMRiskSocialInsu
cn_name: 险种社保标记及赔付比例配置表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode, SocialInsuFlag]
summary: 险种按社保身份（有无社保）的赔付比例差异配置，医疗险理赔理算时区分社保/无社保报销比例用。
tags: [表结构, 产品定义, 社保]
updated: 2026-09-29
---
# LMRiskSocialInsu 险种社保标记及赔付比例配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| SocialInsuFlag | 社保标志 | | | 主键之一 |
| SocialInsuRate | 赔付比例 | | | FLOAT |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |

## 业务说明

一行一个「险种+社保身份」组合，理赔医疗费用理算按被保人社保身份取对应赔付比例。草稿 PD_LMRiskSocialInsu 发布而来。
