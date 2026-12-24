---
title: LACommision 业务员佣金表
type: 表结构
table: LACommision
cn_name: 业务员佣金表
schema: ICIS_PRD
domains: [出单]
pk: [CommisionSN]
summary: 存储保单的佣金计算信息，包含业务员提佣、手续费等详细字段。106个字段的大表。
tags: [表结构, 承保]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LACommision 业务员佣金表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| CommisionSN | 系列号 |  |  |  |
| WageNo | 佣金计算年月代码 |  |  |  |
| ContNo | 总单/合同号码 |  |  |  |
| GrpPolNo | 集体保单号码 |  |  |  |
| MainPolNo | 主险保单号码 |  |  |  |
| PolNo | 保单号码 |  |  |  |
| AppntNo | 投保人客户号码 |  |  |  |
| RiskCode | 险种编码 |  |  |  |
| RiskVersion | 险种版本 |  |  |  |
| DutyCode | 责任编码 |  |  |  |
| PayPlanCode | 交费计划编码 |  |  |  |
| CValiDate | 保单生效日期 |  |  |  |
| TPayDate | 交易交费日期 |  |  |  |
| TEnterAccDate | 交易到帐日期 |  |  |  |
| TConfDate | 交易确认日期 |  |  |  |
| TMakeDate | 交易入机日期 |  |  |  |
| CalcDate | 复效日期/还垫日期 |  |  |  |
| CommDate | 生成扎账信息日期 |  |  |  |
| TransMoney | 交易金额 |  |  |  |
| TransStandMoney | 交易标准金额 |  |  |  |
| LastPayToDate | 原交至日期 |  |  |  |
| CurPayToDate | 现交至日期 |  |  |  |
| PayCount | 第几次交费 |  |  |  |
| SignDate | 签单日期 |  |  |  |
| GetPolDate | 保单送达日期 |  |  |  |
| CalDate | 统计日期 |  |  |  |
| CalCount | 统计件数 |  |  |  |
| StandPrem | 折算标保 |  |  |  |
| MakePolDate | 交单日期 |  |  |  |
| CustomGetPolDate | 保单回执客户签收日期 |  |  |  |
| scanDate | 扫描日期 |  |  |  |
| GrpContNo | 团单合同号 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | N:1 | 1:N 佣金 |
| PolNo | LCPol.PolNo | N:1 | 1:N 佣金 |

## 业务说明

存储保单的佣金计算信息，包含业务员提佣、手续费等详细字段。106个字段的大表。
