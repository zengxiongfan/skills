---
title: LMDutyGetClm 险种理赔给付责任定义表
type: 表结构
table: LMDutyGetClm
cn_name: 险种理赔给付责任定义表
schema: ICIS_PRD
domains: [出单, 理赔]
pk: [GetDutyCode, GetDutyKind]
summary: 理赔给付责任的细分定义：按给付责任类型（医疗/住院/门诊/残疾/重疾等）配限额/免赔/观察期/伤残级别，理赔理算责任匹配的核心配置（NCM 理赔跨库读）。
tags: [表结构, 产品定义, 给付, 理赔]
updated: 2026-09-29
---
# LMDutyGetClm 险种理赔给付责任定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| GetDutyCode | 给付代码 | | | 主键之一 |
| GetDutyName | 给付名称 | | | |
| GetDutyKind | 给付责任类型 | getdutykind | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 14 值（dbq.py 2026-09-29） | 000-医疗 100-住院 101-疾病住院 102-意外伤害住院 103-癌症 104-器官移植 200-门诊 201-疾病门诊 202-意外伤害门诊 300-残疾 301-疾病残废 302-意外残废 303-烧伤 400-重疾 |
| DefaultVal | 默认值 | | | |
| CalCode | 算法编码 | | | 指向 LMCalMode |
| CnterCalCode | 反算算法 | | | |
| OthCalCode | 其他算法 | | | |
| InpFlag | 录入标记 | | | |
| StatType | 统计类别 | | | |
| MinGet | 起付限 | | | |
| AfterGet | 给付后动作 | | | |
| MaxGet | 赔付限额 | | | |
| ClaimRate | 赔付比例 | | | |
| ClmDayLmt | 赔付天数限额 | | | |
| SumClmDayLmt | 累计赔付天数限额 | | | |
| Deductible | 免赔额 | | | |
| DeductDay | 免赔天数 | | | |
| ObsPeriod | 观察期 | | | |
| DeadValiFlag | 被保人死亡后有效标记 | | | |
| DeadTopValueFlag | 死亡给付与现值关系 | | | |
| NeedRecompute | 领取时是否需要重新计算 | | | |
| CasePolType | 给付类型 | | | |
| DeformityGrade | 伤残级别 | | | |
| FilterCalCode | 责任匹配算法 | | | 理赔责任匹配用 |
| EffectOnMainRisk | 赔付影响主险类型 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| GetDutyCode | LMDutyGet.GetDutyCode | N:1 | 给付责任定义父表 |
| CalCode | LMCalMode.CalCode | N:1 | 给付算法 |
| FilterCalCode | LMCalMode.CalCode | N:1 | 责任匹配算法 |

## 业务说明

理赔给付细分（草稿 PD_LMDutyGetClm）：出险后按 GetDutyKind 匹配责任，限额/免赔/观察期/天数限额都在这控制。**理赔系统（NCM）运行时跨库（dblink）读 ICIS_PRD 的这张表**——NCM 源码里 LMDutyGetClmSchema 是副本类，实际数据在出单库。发布清理按 LMDutyGetRela 反查 GetDutyCode 级联（顺序号 5）。
