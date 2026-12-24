---
title: LMDutyGetClmCal 险种理赔给付责任算法定义表
type: 表结构
table: LMDutyGetClmCal
cn_name: 险种理赔给付责任算法定义表
schema: ICIS_PRD
domains: [出单, 理赔]
pk: [GetDutyCode, GetDutyKind]
summary: 理赔给付责任的算法编排：一个给付责任挂 10 个算法槽位（CalCode1-10），理赔理算按序执行的多步计算配置。
tags: [表结构, 产品定义, 给付, 理赔, 算法]
updated: 2026-09-29
---
# LMDutyGetClmCal 险种理赔给付责任算法定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| GetDutyCode | 给付代码 | | | 主键之一 |
| GetDutyName | 给付名称 | | | |
| GetDutyKind | 给付责任类型 | getdutykind | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 14 值（dbq.py 2026-09-29） | 值域同 LMDutyGetClm.GetDutyKind（000-医疗…400-重疾） |
| CalCode1 | 算法1 | | | 指向 LMCalMode |
| CalCode2 | 算法2 | | | |
| CalCode3 | 算法3 | | | |
| CalCode4 | 算法4 | | | |
| CalCode5 | 算法5 | | | |
| CalCode6 | 算法6 | | | |
| CalCode7 | 算法7 | | | |
| CalCode8 | 算法8 | | | |
| CalCode9 | 算法9 | | | |
| CalCode10 | 算法10 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| GetDutyCode | LMDutyGet.GetDutyCode | N:1 | 给付责任定义父表 |
| CalCode1 | LMCalMode.CalCode | N:1 | 算法槽位1 |
| CalCode2 | LMCalMode.CalCode | N:1 | 算法槽位2 |
| CalCode3 | LMCalMode.CalCode | N:1 | 算法槽位3 |
| CalCode4 | LMCalMode.CalCode | N:1 | 算法槽位4 |
| CalCode5 | LMCalMode.CalCode | N:1 | 算法槽位5 |

## 业务说明

理赔给付的多步算法编排（草稿 PD_LMDutyGetClmCal）：CalCode1-10 是有序槽位，理赔理算四步编排里按槽位依次执行 LMCalMode 里的公式。与 LMDutyGetClm 同主键（GetDutyCode+GetDutyKind），一个是控制参数一个是算法链。发布清理顺序号 4（最先清的给付类表）。
