---
title: LCPol 保单险种表
type: 表结构
table: LCPol
cn_name: 保单险种表
schema: ICIS_PRD
domains: [出单]
pk: [PolNo]
summary: 存储保单下每个险种的详细信息，是保单-险种维度的核心表。一个保单可以有多个险种，主险和附加险通过 MainPolNo 关联。
tags: [表结构, 承保, 核心表]
related_docs: [保单信息数据结构, 承保流程简述（录入到生效）]
updated: 2026-10-20
---
# LCPol 保单险种表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| PolNo | 保单险种号码 |  |  |  |
| GrpContNo | 集体合同号码 |  |  |  |
| GrpPolNo | 集体保单险种号码 |  |  |  |
| ContNo | 合同号码(→LCCont.ContNo) |  |  |  |
| ProposalNo | 投保单险种号码 |  |  |  |
| PrtNo | 印刷号码 |  |  |  |
| ContType | 总单类型 | conttype | 三层核验：源码值分布 grep（ciis-code）+ 源码 codetype='conttype' 引用 4 处 + UAT3 LDCODE 实存（dbq.py 2026-09-29） | 1-个单,2-团单（源码与码表一致） |
| MainPolNo | 主险保单号码(→LCPol.PolNo,附加险指向主险) |  |  |  |
| MasterPolNo | 主被保人保单号码 |  |  |  |
| KindCode | 险类编码 |  |  |  |
| RiskCode | 险种编码 |  |  |  |
| RiskVersion | 险种版本 |  |  |  |
| SaleChnl | 销售渠道 | salechnl | 三层核验：源码值分布 grep（ciis-code）+ 源码 codetype='salechnl' 引用 855 处 + UAT3 LDCODE 实存（dbq.py 2026-09-29） | 01-银保,02-网电,03-健康险-个险,05-直销,06-健康险-团险,07-经代（源码用两位码，旧文档 1/2/3 单码已过时） |
| InsuredNo | 被保人客户号码 |  |  |  |
| InsuredSex | 被保人性别 | sex | 源码 codetype='sex' 引用 1203 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 sex |
| InsuredPeoples | 被保人数目 |  |  |  |
| AppntNo | 投保人客户号码 |  |  |  |
| CValiDate | 险种生效日期 |  |  |  |
| SignDate | 签单日期 |  |  |  |
| FirstPayDate | 首期交费日期 |  |  |  |
| PayEndDate | 终交日期 |  |  |  |
| PaytoDate | 交至日期 |  |  |  |
| GetStartDate | 起领日期 |  |  |  |
| EndDate | 保险责任终止日期 |  |  |  |
| AcciEndDate | 意外责任终止日期 |  |  |  |
| GetYearFlag | 起领时间单位 | getyearflag | 源码 codetype='getyearflag' 引用 85 处 + Oracle 列注释 + UAT3 LDCODE 实存 5 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 getyearflag |
| PayEndYearFlag | 终交年龄年期标志 | payendyearflag | 源码 codetype='payendyearflag' 引用 155 处 + Oracle 列注释 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 payendyearflag |
| PayEndYear | 终交年龄年期 | payendyear | 源码 codetype='payendyear' 引用 10 处 + Oracle 列注释 + UAT3 LDCODE 实存 8 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 payendyear |
| InsuYearFlag | 保险年龄年期标志 | insuyearflag | 源码 codetype='insuyearflag' 引用 241 处 + Oracle 列注释 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 insuyearflag |
| SpecifyValiDate | 是否指定生效日期 | specifyvalidate | 源码未见 codetype='specifyvalidate' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 specifyvalidate |
| PayMode | 交费方式 | paymode | 三层核验：源码值分布 grep（ciis-code）+ 源码 codetype='paymode' 引用 350 处 + UAT3 LDCODE 实存（dbq.py 2026-09-29） | 源码常用:3-银行代收,4-银行转账(Billing/Refund),7-客户主动缴款,9-第三方在线支付,b-合作伙伴代收,g-GCIS收费,j-GCIS收费-个人支付,o-对公转账,s-实时支付,w-微信支付,y-医保支付；完整25值查 LDCODE 码型 paymode |
| PayIntv | 交费间隔 | payintv | 三层核验：源码值分布 grep（ciis-code）+ 源码 codetype='payintv' 引用 413 处 + UAT3 LDCODE 实存（dbq.py 2026-09-29） | -1-不定期,0-趸交,1-月交,3-季交,6-半年交,12-年交（源码/码表/文档三方一致） |
| PremToAmnt | 保费算保额标志 |  |  |  |
| Mult | 总份数 |  |  |  |
| StandPrem | 总标准保费 |  |  |  |
| Prem | 总保费 |  |  |  |
| SumPrem | 总累计保费 |  |  | 实打实的 |
| Amnt | 总基本保额 |  |  |  |
| RiskAmnt | 总风险保额 |  |  |  |
| LeavingMoney | 余额 |  |  |  |
| EndorseTimes | 批改次数 |  |  |  |
| ClaimTimes | 理赔次数 |  |  |  |
| LiveTimes | 生存领取次数 |  |  |  |
| RenewCount | 续保次数 |  |  |  |
| LastGetDate | 最后一次给付日期 |  |  |  |
| LastLoanDate | 最后一次借款日期 |  |  |  |
| LastRegetDate | 最后一次催收日期 |  |  |  |
| LastEdorDate | 最后一次保全日期 |  |  |  |
| LastRevDate | 最近复效日期 |  |  |  |
| LiveGetMode | 生存金领取方式 | livegetmode | 源码 codetype='livegetmode' 引用 25 处 + Oracle 列注释 + UAT3 LDCODE 实存 7 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 livegetmode |
| BonusGetMode | 红利金领取方式 | bonusgetmode | 源码 codetype='bonusgetmode' 引用 16 处 + Oracle 列注释 + UAT3 LDCODE 实存 7 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 bonusgetmode |
| SmokeFlag | 是否吸烟标志 | smokeflag | 源码未见 codetype='smokeflag' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 smokeflag |
| ApproveDate | 复核日期 |  |  |  |
| UWFlag | 核保状态 | uwflag | 四层核验：源码值分布 grep + 源码 codetype='uwflag' 引用 305 处 + UAT3 LDCODE 实存 + UAT3 实数据 GROUP BY（dbq.py 2026-09-29，实数据核对基于 LCCont） | 码表9值:0-待核保,1-拒保,2-延期,4-次标准体,5-自核不通过,9-标准体,e-临界标准体,f-无结论,z-核保订正；f 为实数据高频值(1.8万行)；3-条件承保/a-撤单仅源码字面出现(码表与实数据均未见) |
| UWDate | 核保完成日期 |  |  |  |
| PolApplyDate | 投保单申请日期 |  |  |  |
| AppFlag | 投保单/保单标志 | appflag | 四层核验：源码值分布 grep + 源码 codetype='appflag' 引用 1310 处 + UAT3 LDCODE 实存 + UAT3 实数据 GROUP BY（dbq.py 2026-09-29，实数据核对基于 LCCont） | 码表13值:0-投保中,1-有效,2-增人/新增险种中,3-失效,4-终止,5-待保费匹配,6-预定未来生效,7-永久失效,9-续保中,a-已撤单,b-自始无效(超期未交费),c-续保失败,d-核保未通过；实数据13值全存在，5/7 源码无字面赋值(疑历史迁移或外部系统写入,勿轻易当垃圾值) |
| PCValiDate | 险种最初生效日 |  |  |  |
| TakeDate | 乘坐日期 |  |  |  |
| InputPrem | 填单保费 |  |  |  |
| UintLinkValiFlag | 投连账户生效日标志 | uintlinkvaliflag | 源码未见 codetype='uintlinkvaliflag' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 uintlinkvaliflag |
| ActuPrem | 精算保费 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | N:1 | 1:N 险种 |
| MainPolNo | LCPol.PolNo | N:1 | 1:N 险种 |
| RiskCode | LMRisk.RiskCode | N:1 | 险种定义（产品配置侧，承保校验/算费读 LM* 配置族） |

## 业务说明

存储保单下每个险种的详细信息，是保单-险种维度的核心表。一个保单可以有多个险种，主险和附加险通过 MainPolNo 关联。
