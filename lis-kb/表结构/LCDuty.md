---
title: LCDuty 保单险种责任表
type: 表结构
table: LCDuty
cn_name: 保单险种责任表
schema: ICIS_PRD
domains: [出单]
pk: [PolNo, DutyCode]
summary: 保单责任实例表：承保落地时按 LCPol（险种）× LMDuty（责任定义）逐条生成，存每条责任的保费/保额/缴费领取计划与责任级状态，理赔按责任匹配、保全按责任批改的核心取数表。
tags: [表结构, 承保, 核心表, 责任实例]
related_docs: [保单信息数据结构, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LCDuty 保单险种责任表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| PolNo | 保单险种号码 | | | 主键之一；→LCPol.PolNo |
| DutyCode | 责任编码 | | | 主键之一；→LMDuty.DutyCode（责任定义） |
| ContNo | 保单号 | | | 冗余；→LCCont.ContNo |
| Mult | 份数 | | | NUMBER(20,5) |
| StandPrem | 标准保费 | | | |
| Prem | 实际保费 | | | |
| SumPrem | 累计保费 | | | |
| Amnt | 基本保额 | | | |
| RiskAmnt | 风险保额 | | | |
| PayIntv | 缴费间隔 | payintv | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 6 值（dbq.py 2026-09-29） | -1-不定期交 0-趸交 1-月交 3-季交 6-半年交 12-年交 |
| PayYears | 交费年期 | | | |
| Years | 保险年期 | | | |
| FloatRate | 浮动费率 | | | NUMBER(18,10) |
| FirstPayDate | 首期交费日期 | | | |
| FirstMonth | 首期交费月数 | | | |
| PaytoDate | 交至日期 | | | |
| PayEndDate | 终交日期 | | | |
| PayEndYearFlag | 交费期间单位 | payendyearflag | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | A-岁 D-日 M-月 Y-年 |
| PayEndYear | 终交年龄年期 | payendyear | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 8 值（dbq.py 2026-09-29） | 0-趸交 3/5/10/15/20/25/30-年限 |
| GetYearFlag | 起领期间单位 | getyearflag | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 5 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 getyearflag |
| GetYear | 起领时间 | | | |
| InsuYearFlag | 保险期间单位 | insuyearflag | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 完整值查 LDCODE 码型 insuyearflag |
| InsuYear | 保险期间 | | | |
| AcciYearFlag | 意外年龄年期标志 | | | |
| AcciYear | 意外年龄年期 | | | |
| EndDate | 保险责任终止日期 | | | |
| AcciEndDate | 意外责任终止日期 | | | |
| FreeFlag | 免交标志 | | | |
| FreeRate | 免交比率 | | | |
| FreeStartDate | 免交起期 | | | |
| FreeEndDate | 免交止期 | | | |
| GetStartDate | 起领日期 | | | NOT NULL |
| GetStartType | 起领日期计算类型 | | | |
| LiveGetMode | 生存金领取方式 | livegetmode | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 7 值（dbq.py 2026-09-29） | 1-留存公司 2-直接给付 3-抵交保费 4-购买交清增额 5-其他 6-自动给付 X-转入万能账户 |
| DeadGetMode | 身故金领取方式 | deadgetmode | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 7 值（dbq.py 2026-09-29） | 1-累积生息 2-现金领取 3-抵交保费 4-增额交清 5-延期领取 6-一次性领取 7-其他 |
| BonusGetMode | 红利金领取方式 | | | |
| SSFlag | 社保标记 | | | |
| PeakLine | 封顶线 | | | |
| GetLimit | 起付限 | | | |
| GetRate | 赔付比例 | | | NUMBER(18,6) |
| CalRule | 保费计算规则 | | | |
| PremToAmnt | 保费算保额标志 | premtoamnt | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | G-保额算保费 I-录入保费保额 O-份数算保费 P-保费算保额 |
| CValiDate | 险种责任生效日期 | | | |
| GetIntv | 领取间隔 | getintv | Oracle 列注释 codetype 提示 + UAT3 LDCODE 实存 7 值（dbq.py 2026-09-29） | 0-趸领 1-月领 3-季领 6-半年领 12-年领 36-三年领 120-十年领 |
| AscriptionRuleCode | 归属规则 | | | |
| PayRuleCode | 缴费规则 | | | |
| Currency | 币别 | | | →LDCurrency |
| ActuPrem | 精算保费 | | | |
| AppFlag | 投保单/保单标志 | appflag | Oracle 列注释自带值域 + appflag 码型（LCCont 卡片已四层核验，dbq.py 2026-09-29） | 本表注释值域：0-投保 1-承保 2-团体增人后未生效/新增附加险未生效 4-终止 9-附加险自动续保期间（appflag 码表 13 值的子集，责任级状态） |
| NurseGetMode | 护理金领取方式 | | | 1-月领 12-年领（注释自带） |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| PolNo | LCPol.PolNo | N:1 | 保单险种（一险种多责任） |
| DutyCode | LMDuty.DutyCode | N:1 | 责任定义（产品定义侧） |
| ContNo | LCCont.ContNo | N:1 | 保单合同（冗余直连） |

## 业务说明

承保落地链 LCPol（险种实例）→ 本表（责任实例）：录入时按 LMRiskDuty 挑的责任逐条生成，保费/保额按 LMDutyPay/LMDutyGet 的算法试算落值。**定义与实例的对照关系**：LMDuty 是产品定义的责任模板（全险种共享），本表是某张保单买到的责任实例——排查「为什么这个责任赔这么多」先看本表实例值（Amnt/GetRate/PeakLine），再回 LMDutyGetClm 看定义。AppFlag 是责任级状态（与 LCCont.AppFlag 同码型但值域是子集，附加险自动续保 9 是本表特有场景）。理赔责任匹配：出险原因 → LMDutyGetClm.GetDutyKind → LMDutyGetRela 反查 DutyCode → 本表定位保单责任。
