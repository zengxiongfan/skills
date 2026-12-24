---
title: LMDutyClmCtrlRela 责任-理赔控制关联表
type: 表结构
table: LMDutyClmCtrlRela
cn_name: 责任-理赔控制关联表
schema: ICIS_PRD
domains: [出单, 理赔]
pk: []
summary: 理赔控制（LMClaimCtrl）与险种/责任/给付/费用项目的挂接：哪级粒度套哪条理赔控制规则。库无主键约束、Oracle 无列注释，字段含义取自 LMDutyClmCtrlRelaSchema 源码注释。
tags: [表结构, 产品定义, 理赔控制]
updated: 2026-09-29
---
# LMDutyClmCtrlRela 责任-理赔控制关联表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ClaimCtrlCode | 理赔控制编码 | | | 指向 LMClaimCtrl |
| RiskCode | 险种代码 | | | |
| DutyCode | 责任代码 | | | |
| GetDutyCode | 给付代码 | | | |
| GetDutyKind | 给付责任类型 | | | |
| Feecode | 费用项目编码 | | | |
| SerialNo | 序号 | | | NUMBER |
| FeeItemType | 费用项目类型 | | | |

> 本表 Oracle 列注释全部为 NULL，以上字段含义取自 LMDutyClmCtrlRelaSchema.java 源码注释（dbq.py desc 核对列名一致，2026-09-29）；库无主键约束。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ClaimCtrlCode | LMClaimCtrl.ClaimCtrlCode | N:1 | 理赔控制规则 |
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义 |
| GetDutyCode | LMDutyGet.GetDutyCode | N:1 | 给付责任定义 |

## 业务说明

理赔控制的挂接桥（草稿 PD_LMDutyClmCtrlRela）：LMClaimCtrl 存控制规则本体（如赔付天数/次数控制），本表决定规则挂在哪级粒度（险种/责任/给付/费用项目）。NCM 理赔代码里以 ICIS_PRD.LMDUTYCLMCTRLRELA dblink 直查（源码 6 处引用）。发布清理按险种直删。
