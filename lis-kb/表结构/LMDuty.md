---
title: LMDuty 险种责任定义表
type: 表结构
table: LMDuty
cn_name: 险种责任定义表
schema: ICIS_PRD
domains: [出单]
pk: [DutyCode]
summary: 责任定义根表（一个 DutyCode 一行）：责任期间/缴费终止期间/起领期间及其关系、计算方法、基本保额与风险保额算法，产品定义责任层级的根。
tags: [表结构, 产品定义, 责任, 根表]
updated: 2026-09-29
---
# LMDuty 险种责任定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| DutyCode | 责任代码 | | | 主键 |
| DutyName | 责任名称 | | | |
| PayEndYear | 缴费终止期间 | payendyear | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 8 值（dbq.py 2026-09-29） | 0-趸交 3/5/10/15/20/25/30-年限 |
| PayEndYearFlag | 交费期间单位 | payendyearflag | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | A-岁 D-日 M-月 Y-年 |
| PayEndDateCalRef | 缴费终止日期计算参照 | | | |
| PayEndDateCalMode | 缴费终止日期计算方式 | | | |
| GetYear | 起领期间 | | | |
| GetYearFlag | 起领期间单位 | getyearflag | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 5 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 getyearflag |
| InsuYear | 保险期间 | | | |
| InsuYearFlag | 保险期间单位 | insuyearflag | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 insuyearflag |
| AcciYear | 意外责任期间 | | | |
| AcciYearFlag | 意外责任期间单位 | | | |
| CalMode | 计算方法 | | | |
| PayEndYearRela | 缴费终止期间关系 | payendyearrela | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 payendyearrela |
| GetYearRela | 起领期间关系 | getyearrela | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 getyearrela |
| InsuYearRela | 保险期间关系 | insuyearrela | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 8 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 insuyearrela |
| BasicCalCode | 基本保额算法 | | | 指向 LMCalMode |
| RiskCalCode | 风险保额算法 | | | 指向 LMCalMode |
| AmntFlag | 保额标记 | | | |
| VPU | 单位保额 |  |  |  |
| AddFeeFlag | 加费类型 | | | |
| EndDateCalMode | 保险终止日期计算方式 | | | |
| AddAmntFlag | 算入保额标记 | | | |

## 表关联

（本表不持有外键，是被关联的父表：LMRiskDuty/LMDutyPayRela/LMDutyGetRela/LMDutyCtrl/LMRiskParamsDef 等的 DutyCode 都指向本表；承保实例侧 LCDuty.DutyCode 也指向本表——保单责任实例回链责任定义）

## 业务说明

责任定义根表，产品定义「基础信息定义」维护（草稿 PD_LMDuty）。责任与险种是多对多（经 LMRiskDuty），责任与缴费计划多对多（经 LMDutyPayRela），责任与给付多对多（经 LMDutyGetRela）——同一责任可被多险种复用，这是 LIS 产品模型「责任库」的核心设计。BasicCalCode/RiskCalCode 是核保风险保额计算的入口。
