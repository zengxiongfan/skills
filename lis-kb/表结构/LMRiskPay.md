---
title: LMRiskPay 险种缴费相关属性配置表
type: 表结构
table: LMRiskPay
cn_name: 险种缴费相关属性配置表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode, RiskVer]
summary: 险种级缴费控制属性：催缴/免交/宽限期/逾期处理/理赔宽限期等，续期收费与保全复效的缴费规则来源。
tags: [表结构, 产品定义, 缴费]
updated: 2026-09-29
---
# LMRiskPay 险种缴费相关属性配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键之一 |
| RiskVer | 险种版本 | | | 主键之一 |
| RiskName | 险种名称 | | | |
| UrgePayFlag | 催缴标记 | | | |
| ChargeType | 手续费类型 | | | |
| CutPayIntv | 分解缴费间隔 | | | |
| PayAvoidType | 免交涉及加费 | idtype | Oracle 列注释提示 codetype=idtype + UAT3 LDCODE 实存 22 值（dbq.py 2026-09-29） | 注释提示的码型可疑（idtype 是证件类型），使用前先实数据核对 |
| ChargeAndPrem | 手续费与保费关系 | | | |
| BalaDateType | 结算日类型 | | | |
| PayAvoidFlag | 免交标记 | | | |
| PayAndRevEfffe | 缴费与复效关系 | | | |
| GracePeriod | 缴费宽限期 | | | |
| GracePeriodUnit | 宽限期单位 | | | |
| GraceDateCalMode | 宽限日期计算方式 | | | |
| GraceCalCode | 宽限期算法 | | | 指向 LMCalMode |
| OverdueDeal | 逾期处理方式 | | | |
| ClmGracePeriod | 理赔宽限期 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |
| GraceCalCode | LMCalMode.CalCode | N:1 | 宽限期算法 |

## 业务说明

险种级（非责任级）缴费属性，与 LMDutyPay（责任缴费定义）分工：这张管催缴/宽限/免交/逾期这些「收钱规则」，LMDutyPay 管「缴费计划怎么算」。续期收费批处理（LDTASK 续期类）和保全复效读这张。草稿 PD_LMRiskPay 发布而来。
