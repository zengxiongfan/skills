---
title: LMDutyGetFeeRela 险种费用定义信息表
type: 表结构
table: LMDutyGetFeeRela
cn_name: 险种费用定义信息表
schema: ICIS_PRD
domains: [出单, 理赔]
pk: [GetDutyCode, GetDutyKind, ClmFeeCode]
summary: 理赔给付责任与账单费用项目的挂接：哪个给付责任报销哪些费用项目（药费/床位/手术…）及计算方式，理赔费用理算的匹配配置。
tags: [表结构, 产品定义, 给付, 理赔, 费用]
updated: 2026-09-29
---
# LMDutyGetFeeRela 险种费用定义信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| GetDutyCode | 给付代码 | | | 主键之一 |
| GetDutyName | 给付名称 | | | |
| GetDutyKind | 给付责任类型 | getdutykind | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 14 值（dbq.py 2026-09-29） | 值域同 LMDutyGetClm.GetDutyKind（000-医疗…400-重疾） |
| ClmFeeCode | 账单项目编码 | | | 主键之一 |
| ClmFeeName | 账单项目名称 | | | 冗余 |
| ClmFeeCalType | 费用计算方式 | | | |
| ClmFeeCalCode | 费用明细计算公式 | | | 指向 LMCalMode |
| ClmFeeDefValue | 费用默认值 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| GetDutyCode | LMDutyGet.GetDutyCode | N:1 | 给付责任定义父表 |
| ClmFeeCalCode | LMCalMode.CalCode | N:1 | 费用明细计算公式 |

## 业务说明

理赔费用报销的项目级配置（草稿 PD_LMDutyGetFeeRela）：医疗费用理算时按给付责任+费用项目匹配本表，再走 ClmFeeCalCode 公式。发布清理按 LMDutyGetRela 反查级联（顺序号 9）。
