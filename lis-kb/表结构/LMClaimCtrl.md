---
title: LMClaimCtrl 理赔控制定义表
type: 表结构
table: LMClaimCtrl
cn_name: 理赔控制定义表
schema: ICIS_PRD
domains: [出单, 理赔]
pk: [ClaimCtrlCode]
summary: 理赔控制规则本体（累加器/免赔额/给付比例/限额/天数控制）：控制类型+期间口径+计算方式，经 LMDutyClmCtrlRela 挂到险种/责任/给付/费用粒度，NCM 免赔计算步 dblink 直查。
tags: [表结构, 产品定义, 理赔, 理赔控制, 免赔]
related_docs: [理赔全流程简述]
updated: 2026-09-30
---
# LMClaimCtrl 理赔控制定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ClaimCtrlCode | 理赔控制编号(主键) |  | Schema 字段注释 | 被 LMDutyClmCtrlRela.ClaimCtrlCode 引用 |
| ClaimCtrlName | 理赔控制名称 |  | Schema 字段注释 |  |
| ClaimCtrlType | 类型 |  | Schema getter javadoc | 1-扣减(免赔额) 2-给付比例(投保人,被保险人共付或者赔付比例) 3-金额险种(保额上限) 4-服务限制(天数等) 5-补贴金额 |
| ClaimEngineDesc | 理赔控制描述 |  | Schema 字段注释 |  |
| PeriodFlag | 有效期间 |  | Schema getter javadoc | 1-保单年度 2-日历年度 3-保险期间 4-每月 5-每天 6-每次赔案 7-每次事故 |
| DefPeriodFlag | 自定义期间标记 |  | Schema getter javadoc | 定义一定期间内按时间段赔付值不同，决定 ClmDefPeriod 表记录是否生效 |
| FamilyFlag | 个人家庭标记 |  | Schema getter javadoc | 是否共用保额 |
| InsPeriodFlag | 保单有效期内外 |  | Schema getter javadoc | 1-保险期间内 2-包括期外 |
| ClmPeriodMAX | 赔付期间控制上限 |  | Schema 字段注释 | int |
| ClmPeriodMAXFlag | 赔付期间上限单位 |  | Schema getter javadoc | Y-年 M-月 D-日 A-年龄 |
| ClmPeriodMAXCtrl | 赔付期间上限计算参考 |  | Schema getter javadoc | S-起保日期对应日 B-出生日期对应日 C-出险日期 |
| ClmPeriodMIN | 赔付期间下限控制 |  | Schema 字段注释 | int |
| ClmPeriodMINFlag | 赔付期间下限控制单位 |  | Schema getter javadoc | Y/M/D/A 同上限单位 |
| ClmPeriodMINCtrl | 赔付期间下限控制计算参考 |  | Schema getter javadoc | S/B/C 同上限参考 |
| CalCode | 理赔控制计算 SQL |  | Schema getter javadoc | 实例化累加器时计算公式，→LMCalMode |
| CalResultType | 理赔控制处理值类型 |  | Schema getter javadoc | 1-比例 2-金额 |
| DefaultValue | 理赔控制默认值 |  | Schema 字段注释 | double |
| CalCtrlFlag | 理赔控制计算方式 |  | Schema getter javadoc | 1-取描述默认值 2-实例化时取默认计算要素计算 3-实例化时取约定计算要素计算 |
| FeeCalCode | 理赔费用控制计算 SQL |  | Schema 字段注释 | →LMCalMode |

> 字段含义取自 LMClaimCtrlSchema.java（ciis-code，FIELDNUM=19，@Database: 新险种定义，2026-09-30 核验）。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| CalCode | LMCalMode.CalCode | N:1 | 理赔控制计算公式 |
| FeeCalCode | LMCalMode.CalCode | N:1 | 理赔费用控制计算公式 |

## 业务说明

理赔控制（累加器）规则本体：控制什么（ClaimCtrlType：免赔/比例/限额/天数/补贴）+ 按什么期间累计（PeriodFlag：保单年度/日历年度/每次事故…）+ 怎么算（CalCtrlFlag：默认值 or CalCode 算法）。挂接靠 `LMDutyClmCtrlRela`（险种/责任/给付/费用四级粒度），NCM 理算步骤四免赔计算 `LLClaimCalFranchiseBL` 是唯一直读方（`LMClaimCtrlDB.setClaimCtrlCode(...)` 查出定义，按 ClaimCtrlType/CalCtrlFlag 取 DefaultValue 或执行 CalCode，结合 PeriodFlag 做免赔/累加器计算）——即 LLClaimDuty.SubOutDutyAmnt（次免赔额）的规则源头。同族子表：LMClaimCtrlFee（理赔费用控制）、LMClaimCtrlPeriod（理赔控制期间），同属"新险种定义"库。产品定义侧无维护界面，数据随险种定义脚本导入。
