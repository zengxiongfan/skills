---
title: LMCalMode 计算模式（算法）定义表
type: 表结构
table: LMCalMode
cn_name: 计算模式（算法）定义表
schema: ICIS_PRD
domains: [出单, 理赔]
pk: [CalCode]
summary: 全系统计算引擎的算法仓库（一个 CalCode 一条 SQL/规则）：保费/给付/赔付/核保/佣金等所有 CalCode 系字段的指向根表，被 LMDutyGet/LMDutyPay 等 9 张产品定义表引用，启动时全量缓存。
tags: [表结构, 产品定义, 算法, 计算引擎, 根表]
related_docs: []
updated: 2026-09-30
---
# LMCalMode 计算模式（算法）定义表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| CalCode | 算法编码(主键) |  | Schema 字段注释 | 9 张 LM 表的 CalCode 系字段指向本表 |
| RiskCode | 险种编码 |  | Schema getter javadoc | →LMRiskApp |
| Type | 算法类型 |  | Schema getter javadoc | A-计算责任给付(Amount)/P-计算缴费(Premium)/C-计算赔付(Claim)/G-计算领取(Get)/X-描述现金价值/Z-单证描述/H-计算体检额度/M-查询投保单交费状态/S-查询保单状态/T-代理人佣金/U-个险核保规则/V-承保时CheckField描述/W-佣金计算的编码 |
| CalSQL | 算法内容 |  | Schema 字段注释 | SQL 文本，计算引擎取来执行 |
| NewCalSql | 新的规则 SQL |  | Schema 字段注释 |  |
| SubType | 算法子类型 |  | Schema getter javadoc | v1-保单级 v2-被保人级 v3-险种级 v4-受益人级 |
| Status | 规则状态 |  | Schema getter javadoc | 1-启用、0-不启用 |
| CalByJava | 是否使用表达式引擎 |  | Schema getter javadoc | y-是、n-否 |
| Remark | 算法描述 |  | Schema 字段注释 |  |
| DemandNo | 需求号 |  | Schema 字段注释 |  |
| Update_Time | 更新时间 |  | Schema 字段注释 | yyyy-MM-dd HH:mm:ss |

> 字段含义取自 LMCalModeSchema.java（ciis-code，FIELDNUM=11，2026-09-30 核验）。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRiskApp.RiskCode | N:1 | 险种属性 |

## 业务说明

所有"算钱/校验"的算法都存这里（CalSQL 是可执行 SQL 串）。计算引擎读法：`Calculator`（保费计算，取 CalSQL 执行构建保费/领取信息）、`PubFun`/`PubFun1`（"必须将校验的 SQL 字串已经存入 LMCalMode 表里"）、`CalCodeCacheService`（启动全量加载进内存 Map）、`CachedRiskInfo.findCalModeByCalCode()`（险种信息缓存）。维护入口两处：系统管理 `LMCalModeUI/BL/BLS`（sys 包，INSERT/UPDATE/DELETE||MAIN，联动维护 LMCalFactor 算法因子表）+ 产品工厂 `PDAlgoDefiBL`（算法定义界面，java_other\productdef）。引用方（CalCode 系字段 → 本表）：LMDutyGet.CalCode/CnterCalCode/OthCalCode、LMDutyGetAlive.CalCode、LMDutyGetClm.CalCode/FilterCalCode、LMDutyGetClmCal.CalCode1~5（算法槽位）、LMDutyGetFeeRela.ClmFeeCalCode、LMDutyPay.CalCode/CnterCalCode/OthCalCode、LMDutyPayAddFee.AddFeeCalCode、LMRiskPay.GraceCalCode、LMRiskPremRate.CalCode，以及 LMClaimCtrl.CalCode/FeeCalCode（理赔控制计算）。
