---
title: LCPrem 保费计划表
type: 表结构
table: LCPrem
cn_name: 保费计划表
schema: ICIS_PRD
domains: [出单]
pk: [PolNo, DutyCode, PayPlanCode]
summary: 存储保单按缴费责任维度的保费计划，每个险种的每个缴费责任对应一条记录。签单阶段落地。
tags: [表结构, 承保]
related_docs: [保单信息数据结构, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LCPrem 保费计划表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| PolNo | 保单险种号码(→LCPol.PolNo) |  |  |  |
| DutyCode | 责任编码 |  |  |  |
| PayPlanCode | 交费计划编码 |  |  |  |
| GrpContNo | 集体合同号码 |  |  |  |
| ContNo | 合同号码 |  |  |  |
| AppntNo | 投保人客户号码 |  |  |  |
| PayTimes | 已交费次数 |  |  |  |
| PayStartDate | 起交日期 |  |  |  |
| PayEndDate | 终交日期 |  |  |  |
| PaytoDate | 交至日期 |  |  |  |
| PayIntv | 交费间隔 | payintv | 三层核验：源码值分布 grep（ciis-code）+ 源码 codetype='payintv' 引用 413 处 + UAT3 LDCODE 实存（dbq.py 2026-09-29） | -1-不定期,0-趸交,1-月交,3-季交,6-半年交,12-年交（源码/码表/文档三方一致） |
| StandPrem | 每期保费 |  |  |  |
| Prem | 实际保费 |  |  |  |
| SumPrem | 累计保费 |  |  |  |
| FreeStartDate | 免交起期 |  |  |  |
| FreeEndDate | 免交止期 |  |  |  |
| Amnt | 缴费责任层保额 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| PolNo | LCPol.PolNo | N:1 | 1:N 缴费计划 |

## 业务说明

存储保单按缴费责任维度的保费计划，每个险种的每个缴费责任对应一条记录。签单阶段落地。
