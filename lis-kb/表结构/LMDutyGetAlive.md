---
title: LMDutyGetAlive 险种生存给付责任定义表
type: 表结构
table: LMDutyGetAlive
cn_name: 险种生存给付责任定义表
schema: ICIS_PRD
domains: [出单]
pk: [GetDutyCode, GetDutyKind]
summary: 生存给付责任的细分定义（年金/生存金领取）：起止领期间、递增规则、领取动作、给付次数等，续期给付批处理与保全领取的配置来源。
tags: [表结构, 产品定义, 给付, 生存金]
updated: 2026-09-29
---
# LMDutyGetAlive 险种生存给付责任定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| GetDutyCode | 给付代码 | | | 主键之一 |
| GetDutyName | 给付名称 | | | |
| GetDutyKind | 给付责任类型 | | | 主键之一；本表为细分类型（与 LMDutyGetClm 的 getdutykind 码表不同体系） |
| GetIntv | 给付间隔 | | | |
| DefaultVal | 默认值 | | | |
| CalCode | 算法编码 | | | 指向 LMCalMode |
| CnterCalCode | 反算算法 | | | |
| OthCalCode | 其他算法 | | | |
| GetStartPeriod | 起领期间 | | | |
| GetStartUnit | 起领期间单位 | | | |
| StartDateCalRef | 起领日期计算参照 | startdatecalref | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 startdatecalref |
| StartDateCalMode | 起领日期计算方式 | startdatecalmode | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 startdatecalmode |
| MinGetStartPeriod | 起领期间上限 | | | |
| GetEndPeriod | 止领期间 | | | |
| GetEndUnit | 止领期间单位 | | | |
| EndDateCalRef | 止领日期计算参照 | | | |
| EndDateCalMode | 止领日期计算方式 | enddatecalmode | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 enddatecalmode |
| MaxGetEndPeriod | 止领期间下限 | | | |
| AddFlag | 递增标记 | | | |
| AddIntv | 递增间隔 | | | |
| AddStartPeriod | 递增开始期间 | | | |
| AddStartUnit | 递增开始期间单位 | | | |
| AddEndPeriod | 递增终止期间 | | | |
| AddEndUnit | 递增终止期间单位 | | | |
| AddType | 递增类型 | | | |
| AddValue | 递增值 | | | |
| MaxGetCount | 给付最大次数 | | | |
| AfterGet | 给付后动作 | afterget | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 9 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 afterget |
| GetActionType | 领取动作类型 | | | |
| UrgeGetFlag | 催付标记 | | | |
| DiscntFlag | 现金领取标记 | | | |
| GetCond | 领取条件 | | | |
| MaxGetCountType | 给付最大次数类型 | | | |
| NeedRecompute | 领取时是否需要重新计算 | | | |
| BonusType | 奖励金类型 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| GetDutyCode | LMDutyGet.GetDutyCode | N:1 | 给付责任定义父表 |
| CalCode | LMCalMode.CalCode | N:1 | 给付算法 |

## 业务说明

生存给付细分（草稿 PD_LMDutyGetAlive）：年金/生存金按 GetDutyKind 分领取类型，递增规则（Add* 字段组）控制年金递增。续期给付批处理与保全年金领取读这张。发布清理按 LMDutyGetRela 反查 GetDutyCode 级联（顺序号 6）。
