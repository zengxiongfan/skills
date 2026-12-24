---
title: LCContHospital 就诊医院信息表
type: 表结构
table: LCContHospital
cn_name: 就诊医院信息表
schema: ICIS_PRD
domains: [出单, 理赔]
pk: [SerialNo]
summary: 存储被保人就诊医院信息，用于核保评估。
tags: [表结构, 承保]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LCContHospital 就诊医院信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| SerialNo | 序列号 |  |  |  |
| HospitalCode | 医院编码 |  |  |  |
| ContNo | 保单号 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | N:1 | 1:N 医院 |

## 业务说明

存储被保人就诊医院信息，用于核保评估。
