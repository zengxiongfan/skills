---
title: LMRisk 险种编码配置表
type: 表结构
table: LMRisk
cn_name: 险种编码配置表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode]
summary: 产品定义正式表族的根表，一个险种一行，存险种名称与各业务链路功能开关标记（缴费/给付/保全/核保/续保/分保/账户）。由产品定义流程从 PD_LMRisk 草稿发布而来，承保/核保/续期/理赔全链路读。
tags: [表结构, 产品定义, 根表]
updated: 2026-09-29
---
# LMRisk 险种编码配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键；产品定义全族表的关联根 |
| RiskVer | 险种版本 | | | |
| RiskName | 险种名称 | | | |
| RiskShortName | 险种简称 | | | |
| RiskEnName | 险种英文名称 | | | |
| RiskEnShortName | 险种英文简称 | | | |
| ChoDutyFlag | 选择责任标记 | | | 承保录入时是否允许挑责任 |
| CPayFlag | 续期收费标记 | | | |
| GetFlag | 生存给付标记 | | | |
| EdorFlag | 保全标记 | | | |
| RnewFlag | 续保标记 | | | |
| UWFlag | 核保标记 | | | |
| RinsFlag | 分保标记 | | | |
| InsuAccFlag | 保险帐户标记 | | | 契约信息定义入口页用它判断是否显示「账户型险种定义」 |
| DestRate | 预定利率 | | | FLOAT |
| OrigRiskCode | 原险种编码 | | | |
| SubRiskVer | 子版本号 | | | |
| RiskStatName | 险种统计名称 | | | |
| BJRiskCode | 保监产品编码 | | | 对应保监会信息定义（菜单 2075） |
| WholesaleFlag | 类趸交产品标记 | | | Y-类趸交 N-非类趸交 |

## 表关联

（本表不持有外键，是被全族关联的父表：LM* 配置族以 RiskCode 关联；承保实例侧 LCPol.RiskCode 也指向本表——保单险种实例回链产品定义）

## 业务说明

产品定义（菜单 1015，BusiType=3001 工作流）的根表：编辑态在 PD_LMRisk，审核走 LWMission，发布时 PDDeployNewBL 按 PD_TABLEMAP 映射落到本表。险种维度的所有 LM* 配置表（LMRiskApp/LMRiskDuty/LMRiskPay…）都以 RiskCode 关联到这。承保录入（险种校验）、核保、续期、理赔匹配都先查本表拿功能开关。
