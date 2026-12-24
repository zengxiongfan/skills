---
title: LMRiskApp 险种属性配置表
type: 表结构
table: LMRiskApp
cn_name: 险种属性配置表
schema: ICIS_PRD
domains: [出单]
pk: [RiskCode]
summary: 险种投保规则总控（产品定义「基础信息定义」维护）：险种性质/期间/分类体系（RiskType1-9）、投保年龄上下限、分红/名单/主附险标记、签单生效规则等，承保录入校验的主要依据。
tags: [表结构, 产品定义, 投保规则]
updated: 2026-09-29
---
# LMRiskApp 险种属性配置表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RiskCode | 险种编码 | | | 主键 |
| RiskVer | 险种版本 | | | |
| RiskName | 险种名称 | | | |
| KindCode | 人为分类 | | | DX-短险 DB-确定给付型 DC-确定缴费型 |
| RiskType | 险种大类 | | | L-寿险 A-意外险 H-健康险 |
| RiskType1 | 险种分类1 | | | 1-帐户类年金 2-传统一年期 3-传统年金险 4-利差返还年金 5-综合意外伤害… |
| RiskProp | 险种性质 | | | G-团体险 I-个人险 Y-银代险 B-G+Y C-I+Y D-G+I+Y A-两者都是；契约信息定义入口页用它判断是否显示「保障计划要素」区 |
| RiskPeriod | 险种期限 | | | L-长险 M-一年期险 S-极短期险 |
| RiskTypeDetail | 险种细分 | | | 定期寿险/两全/终身/年金/意外/住院医疗… |
| RiskFlag | 定额单/基金类标记 | | | 4-定额单 0-基金类险种 null-其他 |
| PolType | 保单类型 | | | P-保单 C-卡单 |
| InvestFlag | 投连标记 | | | Y/N |
| BonusFlag | 分红标记 | | | Y/N |
| BonusMode | 红利领取方式 | | | 1-领取现金 2-抵缴保费 3-购买缴清增额保险 4-累积生息 9-其他 |
| ListFlag | 名单标记 | | | A-都可 Y-有名单 N-无名单 |
| SubRiskFlag | 主附险标记 | | | M-主险 S-附险 A-两者都可以 |
| CalDigital | 等待期 | | | |
| CalChoMode | 计算舍入方式 | | | 1-四舍五入 2-截断 3-直接进位 |
| RiskAmntMult | 风险保额倍数 | | | |
| InsuPeriodFlag | 固定保险期限标记 | | | 1-有固定保险期限 0-终身 |
| MaxEndPeriod | 保险期间上限 | | | |
| Agelmt | 犹豫期 | | | |
| SignDateCalMode | 签单到生效天数 | | | 0-签单当天生效 1-次日 2-首期交费次日 999-可选择录入 |
| ProtocolFlag | 增额轨迹保存标记 | | | Y-保存 N/空-不保存 |
| GetChgFlag | 协议险给付金可改 | | | Y/N |
| ProtocolPayFlag | 协议交费方式 | | | N-都不能 C-只能协议交费 S-只能正常交费 A-都可以 |
| EnsuPlanFlag | 固定档次标记 | | | N-非固定档次 Y-固定档次 |
| EnsuPlanAdjFlag | 保障计划变动方式 | | | N-不需要 R-比率变动 V-数值变动 |
| StartDate | 开办日期 | | | |
| EndDate | 停办日期 | | | |
| MinAppntAge | 最小投保人年龄 | | | |
| MaxAppntAge | 最大投保人年龄 | | | |
| MinInsuredAge | 最小被保人年龄 | | | |
| MaxInsuredAge | 最大被保人年龄 | | | |
| AppInterest | 投保使用利率 | | | |
| AppPremRate | 投保使用费率 | | | |
| InsuredFlag | 被保人为 | | | M-多被保人 S-单一被保人 |
| ShareFlag | 可共保标记 | | | Y/N |
| BnfFlag | 受益人限制 | | | I-被保险人 A-投保人 N-无限制 |
| TempPayFlag | 暂收据标记 | | | Y-需要 N-不需要 |
| InpPayPlan | 要求录入缴费项 | | | Y/N |
| ImpartFlag | 告知标记 | | | Y/N |
| LoanFlag | 借款标记 | | | Y/N |
| RinsRate | 分保率 | | | |
| SaleFlag | 销售方式 | | | 1-直销长险 2-营销 3-直销短险 4-长短险共有 0-直营销全有 |
| MngCom | 归属部门 | | | G-团险部 H-健康险部 B-银行保险部 |
| AutoPayFlag | 自动垫交标记 | | | 0-正常 1-垫交 |
| RiskType3 | 险种分类3（分红属性） | | | 1-传统 2-分红 3-投连 4-万能 5-其他（对应险种编码第3位） |
| RiskType4 | 险种分类4（责任形态） | | | 1-终身 2-两全及生存 3-定期 4-年金 5-重大疾病 6-意外 7-健康 8-短期综合 9-其他 |
| RiskType5 | 险种分类5（期间） | | | 1-一年期及以内 2-一年期以上 |
| RiskType6 | 险种分类6 | | | 0-其他 1-医疗短期帐户类 2-类113 3-类162 4-类188,189 5-类805 6-IC不需重算 |
| RiskType7 | 豁免险分类 | | | 0-否 1-投保人豁免险 2-被保人豁免险 3-投保人豁免责任 4-被保人豁免责任 |
| RiskTypeAcc | TK财务险种类型 | | | L-寿险 A-意外险 H-健康险 |
| RiskPeriodAcc | TK财务险种期限 | | | L-长险 S-短险 |
| HealthType | 健康委托产品 | | | 0-非康福类 1-康福类 |
| SpecFlag | 特殊险种标记 | | | 0-普通 1-特殊（销售时需授权） |
| InterestDifFlag | 利差返还标记 | | | 0-没有 1-有；可选项在 LMRiskParamsDef 定义 |
| NotPrintPol | 签单后不打印 | | | 0-需要打印 1-不需要 |
| RiskLevel | 产品分级 | | | 1-Ⅰ级 2-Ⅱ级 3-Ⅲ级 |
| RiskGrade | 产品分类等级 | | | P1-P5 |
| NaturalRateFlag | 自然费率产品 | | | Y/N |
| OccupationChangeFlag | 含职业变更条款 | | | Y/N |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RiskCode | LMRisk.RiskCode | N:1 | 险种根表 |

## 业务说明

险种投保规则总控，产品定义「产品基础信息定义」（菜单 2074，PDRequRisk 链路）维护，草稿在 PD_LMRiskApp。RiskType1-9 是多套并行的险种分类体系（报送/财务/销售各用一套），排查分类问题先确认用的是哪套。承保录入时的年龄/期间/名单/主附险校验都读这张表。
