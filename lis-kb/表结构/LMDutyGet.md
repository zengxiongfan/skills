---
title: LMDutyGet 险种给付责任定义表
type: 表结构
table: LMDutyGet
cn_name: 险种给付责任定义表
schema: ICIS_PRD
domains: [出单]
pk: [GetDutyCode]
summary: 给付责任定义根表（一个 GetDutyCode 一行）：给付类型/间隔/起止领时间/算法/限额/各类控制标记，生存给付与理赔给付的公共父表。
tags: [表结构, 产品定义, 给付, 根表]
updated: 2026-09-29
---
# LMDutyGet 险种给付责任定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| GetDutyCode | 给付代码 | | | 主键 |
| GetDutyName | 给付名称 | | | |
| Type | 给付类型 | | | |
| GetIntv | 给付间隔 | | | |
| DefaultVal | 默认值 | | | |
| CalCode | 算法编码 | | | 指向 LMCalMode |
| CnterCalCode | 反算算法 | | | |
| OthCalCode | 其他算法 | | | |
| GetYear | 起领时间 | | | |
| GetYearFlag | 起领期间单位 | getyearflag | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 5 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 getyearflag |
| StartDateCalRef | 起领日期计算参照 | startdatecalref | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 startdatecalref |
| StartDateCalMode | 起领日期计算方式 | startdatecalmode | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 startdatecalmode |
| MinGetStartPeriod | 起领时间上限 | | | |
| GetEndPeriod | 止领时间 | | | |
| GetEndUnit | 止领时间单位 | | | |
| EndDateCalRef | 止领日期计算参照 | | | |
| EndDateCalMode | 止领日期计算方式 | | | |
| MaxGetEndPeriod | 止领时间下限 | | | |
| AddFlag | 递增标记 | | | |
| SexRelaFlag | 性别关联标记 | | | |
| UnitAppRelaFlag | 单位投保关联标记 | | | |
| AddAmntFlag | 算入保额标记 | | | |
| DiscntFlag | 现金领取标记 | | | |
| InterestFlag | 利率标记 | | | |
| ShareFlag | 多被保人分享标记 | | | |
| InpFlag | 录入标记 | | | |
| BnfFlag | 受益人标记 | | | |
| UrgeGetFlag | 催付标记 | | | |
| DeadValiFlag | 被保人死亡后有效标记 | | | |
| GetInitFlag | 给付初始化标记 | | | |
| GetLimit | 起付限 | | | |
| MaxGet | 赔付限额 | | | |
| GetRate | 赔付比例 | | | |
| NeedAcc | 是否和账户相关 | | | |
| CanGet | 默认申请标志 | | | |
| NeedCancelAcc | 账户结清后才能申请 | | | |
| GetType1 | 给付分类1 | | | |
| ZeroFlag | 是否允许零值标记 | | | |
| GetType2 | 给付分类2 | | | |
| GetDutyType | 给付责任分类 | | | VARCHAR2(40) |
| DutyCode | 责任代码 | | | 冗余/直连责任（可空） |
| GroupFlag | 分组责任标志 | | | |
| GroupNum | 分组数量 | | | |
| IllnessNum | 疾病数量 | | | |
| Exemptions | 豁免对象 | | | |
| MultipleGetDutyFlag | 多倍给付责任标志 | | | |
| GetMultiple | 给付倍数 | | | |
| ExtraGetDutyFlag | 额外给付责任标志 | | | |
| FrequencyGetDutyFlag | 多次给付责任标志 | | | |
| MaxGetTimes | 最大给付次数 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义（本表冗余直连，正式关系走 LMDutyGetRela） |
| CalCode | LMCalMode.CalCode | N:1 | 给付算法 |
| CnterCalCode | LMCalMode.CalCode | N:1 | 反算算法 |
| OthCalCode | LMCalMode.CalCode | N:1 | 其他算法 |

## 业务说明

给付责任定义根表（草稿 PD_LMDutyGet）。给付体系分三支：生存给付（LMDutyGetAlive，按 GetDutyCode+GetDutyKind 细分）、理赔给付（LMDutyGetClm）、理赔给付算法（LMDutyGetClmCal），都以本表 GetDutyCode 为父。责任↔给付的正式多对多关系在 LMDutyGetRela。发布清理链：删 LMDutyGet 前先按 LMDutyGetRela 反查 GetDutyCode（顺序号 7）。
