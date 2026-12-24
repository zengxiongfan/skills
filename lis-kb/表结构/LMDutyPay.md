---
title: LMDutyPay 险种责任缴费定义表
type: 表结构
table: LMDutyPay
cn_name: 险种责任缴费定义表
schema: ICIS_PRD
domains: [出单]
pk: [PayPlanCode]
summary: 缴费计划定义（一个 PayPlanCode 一行）：缴费类型/间隔/起止期间/算法/分配比例/宽限期等，契约信息定义「定义责任缴费算法」维护，保费计算的核心配置。
tags: [表结构, 产品定义, 缴费, 根表]
updated: 2026-09-29
---
# LMDutyPay 险种责任缴费定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| PayPlanCode | 缴费编码 | | | 主键 |
| PayPlanName | 缴费名称 | | | |
| Type | 缴费类型 | | | |
| PayIntv | 缴费间隔 | payintv | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 6 值（dbq.py 2026-09-29） | -1-不定期交 0-趸交 1-月交 3-季交 6-半年交 12-年交 |
| PayEndYear | 缴费终止期间 | payendyear | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 8 值（dbq.py 2026-09-29） | 0-趸交 3/5/10/15/20/25/30-年限 |
| PayEndYearFlag | 交费期间单位 | payendyearflag | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | A-岁 D-日 M-月 Y-年 |
| PayEndDateCalRef | 缴费终止日期计算参照 | | | |
| PayEndDateCalMode | 缴费终止日期计算方式 | | | |
| DefaultVal | 默认值 | | | |
| CalCode | 算法编码 | | | 保费算法，指向 LMCalMode |
| CnterCalCode | 反算算法 | | | 由保额反算保费等 |
| OthCalCode | 其他算法 | | | |
| Rate | 保费分配比例 | | | NUMBER(5,3) |
| MinPay | 最低限额 | | | |
| AssuYield | 保证收益率 | | | |
| FeeRate | 提取管理费比例 | | | |
| PayToDateCalMode | 缴至日期计算方法 | | | |
| UrgePayFlag | 催缴标记 | | | |
| PayLackFlag | 部分缴费标记 | | | |
| PayOverFlag | 挂帐标记 | | | |
| PayOverDeal | 挂帐处理 | | | |
| AvoidPayFlag | 免交标记 | | | |
| GracePeriod | 缴费宽限期 | | | |
| PubFlag | 公用标记 | | | |
| ZeroFlag | 是否允许零值标记 | | | |
| NeedAcc | 是否和账户相关 | | | |
| PayAimClass | 交费目的分类 | | | |
| PayStartYear | 交费起始期间 | | | |
| PayStartYearFlag | 交费起始期间单位 | | | |
| PayStartDateCalRef | 交费起始日期计算参照 | | | |
| PayStartDateCalMode | 交费起始日期计算方式 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| CalCode | LMCalMode.CalCode | N:1 | 保费算法 |
| CnterCalCode | LMCalMode.CalCode | N:1 | 反算算法 |
| OthCalCode | LMCalMode.CalCode | N:1 | 其他算法 |

## 业务说明

契约信息定义「定义责任缴费算法」（PDDutyPayMain，草稿 PD_LMDutyPay）维护。契约信息定义入口页的「险种缴费责任」列表 = pd_lmrisk × pd_lmriskduty × pd_lmdutypay 三表联查，选中某缴费责任后各子定义页都带 payplancode 参数。承保保费试算按 CalCode 算费、CnterCalCode 反算。本表同时是被关联的父表：LMDutyPayRela.PayPlanCode → 本表（责任-缴费关系）。发布清理链：先删 LMDutyPay（按 LMRiskDuty→LMDutyPayRela 反查 PayPlanCode），顺序号 3。
