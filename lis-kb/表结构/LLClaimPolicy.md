---
title: LLClaimPolicy 赔案保单表
type: 表结构
table: LLClaimPolicy
cn_name: 赔案保单表
schema: CLM
domains: [理赔]
pk: [ClmNo, CaseNo, CaseRelaNo, PolNo]
summary: 匹配理算的结果表：一个赔案下每张可赔保单一行，存该保单的核算/核赔金额与赔付结论。ClmNo=CaseNo=RgtNo，CaseRelaNo=事故号。
tags: [表结构, 理赔, 理算, 匹配保单]
related_docs: [理赔全流程简述]
updated: 2026-09-29
---
# LLClaimPolicy 赔案保单表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ClmNo | 赔案号(联合主键) |  |  | =RgtNo（同 LLClaim） |
| CaseNo | 分案号(联合主键) |  |  | 注释明确"等于总赔案号 RGTNO" |
| CaseRelaNo | 事故号(联合主键) |  |  | →LLAccident.AccNo |
| ContNo | 个单合同号 |  |  | 核心侧保单号 |
| PolNo | 保单险种号(联合主键) |  |  |  |
| RiskCode/RiskVer | 险种代码/版本 |  |  |  |
| InsuredNo/InsuredName | 被保人客户号/名称 |  |  |  |
| ClmState | 赔案状态 | rgtclmstate | 源码 codetype='rgtclmstate' 引用 25 处 + UAT3 ICIS_PRD.LDCODE 实存 8 值（dbq.py 2026-09-29） | 与 LLRegister.RgtClmState 同步 |
| StandPay | 核算赔付金额 |  |  |  |
| RealPay | 核赔赔付金额 |  |  |  |
| GiveType | 赔付结论 | payconclusion | 源码 JSP codetype='payconclusion' 引用 31 处 + UAT3 ICIS_PRD.LDCODE 实存 7 值 + 实数据 GROUP BY（dbq.py 2026-09-29） | 1-给付(153583,主流),5-拒付,2-协议,3-通融,4-预付,6-退回；同 LLClaim.GiveType（注释 llpayconclusion 误导） |
| CasePolType | 出险人身份 | casepoltype | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存（dbq.py 2026-09-29） | 00-投保人,01-被保人 |
| PolType | 保单快照类型 |  | Oracle 列注释 | C-C表保单(已承保),B-B表保单,A-未承保保单 |
| ClmUwer | 理赔员 |  |  |  |
| EndCaseDate | 结案日期 |  |  |  |
| GrpContNo/GrpPolNo | 集体合同/保单号 |  |  | 团单场景 |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ClmNo | LLClaim.ClmNo | N:1 |  |
| CaseRelaNo | LLAccident.AccNo | N:1 | 事故号 |
| ContNo | LCCont.ContNo | N:1 | 跨库（ICIS_PRD，核心保单实时状态） |
| PolNo | LCPol.PolNo | N:1 | 跨库（ICIS_PRD，险种层级） |
| InsuredNo | LDPerson.CustomerNo | N:1 | 跨库：被保人客户主档在核心库（ICIS_PRD） |

## 业务说明

匹配理算（`LLClaimCalMatchBL` 匹配 + `LLClaimCalMatchFilterBL` 过滤）的落地表：赔案×保单粒度，"这个赔案用了哪几张保单赔、各赔多少"查这里。金额与结论和 LLClaim（赔案级）、LLClaimDetail（责任明细级）构成三层汇总关系。保单维度的快照信息（被保人/险种/渠道）冗余在本表，不用回核心查。注释标【不用】的字段（PayType/PregiveAmnt 等）是废弃列，排查时跳过。
