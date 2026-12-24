---
title: LCCont 保单合同主表
type: 表结构
table: LCCont
cn_name: 保单合同主表
schema: ICIS_PRD
domains: [出单]
pk: [ContNo]
summary: 保单核心主表，存储一张保单的基本信息，包括投保人/被保人概要信息、保费保额、缴费方式、核保状态、签单状态等。所有业务流程围绕此表展开。
tags: [表结构, 承保, 核心表, 根表]
related_docs: [保单信息数据结构, 承保流程简述（录入到生效）]
updated: 2026-09-30
---
# LCCont 保单合同主表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ContNo | 合同号码 |  |  |  |
| GrpContNo | 集体合同号码 |  |  |  |
| ProposalContNo | 总单投保单号码 |  |  |  |
| PrtNo | 印刷号码(投保单号) |  |  |  |
| ContType | 总单类型 | conttype | 三层核验：源码值分布 grep（ciis-code）+ 源码 codetype='conttype' 引用 4 处 + UAT3 LDCODE 实存（dbq.py 2026-09-29） | 1-个单,2-团单（源码与码表一致） |
| FamilyType | 家庭单类型(0-个人,1-家庭单) |  |  |  |
| FamilyID | 家庭保障号 |  |  |  |
| PolType | 保单类型标记(0-个人单,1-无名单,2-团单公共帐户) |  |  |  |
| CardFlag | 卡单标志(0-正常,1-定额单,3-卡单) |  |  |  |
| SaleChnl | 销售渠道 | salechnl | 三层核验：源码值分布 grep（ciis-code）+ 源码 codetype='salechnl' 引用 855 处 + UAT3 LDCODE 实存（dbq.py 2026-09-29） | 01-银保,02-网电,03-健康险-个险,05-直销,06-健康险-团险,07-经代（源码用两位码，旧文档 1/2/3 单码已过时） |
| AppntNo | 投保人客户号码 |  |  |  |
| AppntSex | 投保人性别(冗余) | sex | 源码 codetype='sex' 引用 1203 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 sex |
| AppntIDType | 投保人证件类型 | idtype | 源码 codetype='idtype' 引用 1189 处 + Oracle 列注释 + UAT3 LDCODE 实存 22 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idtype |
| InsuredNo | 被保人客户号 |  |  |  |
| InsuredSex | 被保人性别(冗余) | sex | 源码 codetype='sex' 引用 1203 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 sex |
| InsuredIDType | 证件类型 | idtype | 源码 codetype='idtype' 引用 1189 处 + Oracle 列注释 + UAT3 LDCODE 实存 22 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idtype |
| PayIntv | 交费间隔 | payintv | 三层核验：源码值分布 grep（ciis-code）+ 源码 codetype='payintv' 引用 413 处 + UAT3 LDCODE 实存（dbq.py 2026-09-29） | -1-不定期,0-趸交,1-月交,3-季交,6-半年交,12-年交（源码/码表/文档三方一致） |
| PayMode | 交费方式 | paymode | 三层核验：源码值分布 grep（ciis-code）+ 源码 codetype='paymode' 引用 350 处 + UAT3 LDCODE 实存（dbq.py 2026-09-29） | 源码常用:3-银行代收,4-银行转账(Billing/Refund),7-客户主动缴款,9-第三方在线支付,b-合作伙伴代收,g-GCIS收费,j-GCIS收费-个人支付,o-对公转账,s-实时支付,w-微信支付,y-医保支付；完整25值查 LDCODE 码型 paymode |
| PayLocation | 交费位置(0银行转帐,1自行缴纳,2上门缴费) |  |  |  |
| OutPayFlag | 溢交处理方式 | outpayflag | 源码未见 codetype='outpayflag' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 outpayflag |
| SignDate | 合同成立日期 |  |  |  |
| BankCode | 银行编码 |  |  |  |
| BankAccNo | 银行帐号 |  |  |  |
| PrintCount | 保单打印次数 |  |  |  |
| LostTimes | 遗失补发次数 |  |  |  |
| Peoples | 人数 |  |  |  |
| Mult | 份数 |  |  |  |
| Prem | 保费 |  |  |  |
| Amnt | 保额 |  |  |  |
| SumPrem | 累计保费 |  |  |  |
| Dif | 余额 |  |  |  |
| PaytoDate | 交至日期 |  |  |  |
| FirstPayDate | 首期交费日期 |  |  |  |
| CValiDate | 保单生效日期 |  |  |  |
| InputDate | 录单完成日期 |  |  |  |
| ApproveFlag | 复核状态 |  | 三层核验：源码值分布 grep（ciis-code）（无码型，值域为源文档代码分析结论） | 0-未复核,1-不通过,9-通过（无码型；源文档代码分析，源码比较 1/9） |
| ApproveDate | 复核日期 |  |  |  |
| UWFlag | 核保状态 | uwflag | 四层核验：源码值分布 grep + 源码 codetype='uwflag' 引用 305 处 + UAT3 LDCODE 实存 + UAT3 实数据 GROUP BY（dbq.py 2026-09-29） | 码表9值:0-待核保,1-拒保,2-延期,4-次标准体,5-自核不通过,9-标准体,e-临界标准体,f-无结论,z-核保订正；LCCont实数据:9(920万)>0>5>1>f(1.8万)>4>z>2>e——f 实为高频值；3-条件承保/a-撤单仅源码字面出现(码表与实数据均未见)；7 实存2行但码表未定义 |
| UWDate | 核保完成日期 |  |  |  |
| AppFlag | 投保单/保单标志 | appflag | 四层核验：源码值分布 grep + 源码 codetype='appflag' 引用 1310 处 + UAT3 LDCODE 实存 + UAT3 实数据 GROUP BY（dbq.py 2026-09-29） | 码表13值:0-投保中,1-有效,2-增人/新增险种中,3-失效,4-终止,5-待保费匹配,6-预定未来生效,7-永久失效,9-续保中,a-已撤单,b-自始无效(超期未交费),c-续保失败,d-核保未通过；实数据13值全存在(4终止682万/1有效181万/b 40万/0 15万/a 11万/3 5万/d 1.2万/5 266/2 81/9 55/6 53/7 30/c 16)；5/7 源码无字面赋值(疑历史迁移或外部系统写入,勿轻易当垃圾值) |
| PolApplyDate | 投保单申请日期 |  |  |  |
| GetPolDate | 保单回执核销日期 |  |  |  |
| CustomGetPolDate | 保单回执客户签收日期 |  |  |  |
| FirstTrialDate | 初审日期 |  |  |  |
| ReceiveDate | 保险公司收单日期 |  |  |  |
| TempFeeNo | 暂收据号 |  |  |  |
| SellType | 销售方式 | selltype | 源码未见 codetype='selltype' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 12 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 selltype |
| ForceUWFlag | 强制人工核保标志(1-为强制) |  |  |  |
| NewPayMode | 首期交费方式 | newpaymode | 源码未见 codetype='newpaymode' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 15 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 newpaymode |
| AutoPayFlag | 自动垫交标志(0-正常,1-垫交) |  |  |  |
| RnewFlag | 续保标志(-2非续保,-1自动续保,0人工续保) | rnewflag | 源码未见 codetype='rnewflag' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 rnewflag |
| FamilyContNo | 家庭保单号码 |  |  |  |
| BussFlag | 商业因素标准体承保标志(Y-有) |  |  |  |
| OrganizeDate | 核保通过日期 |  |  |  |
| XQremindflag | 续期缴费提示(0否,1是) |  |  |  |
| ContPlanCode | 保险计划编码 |  |  |  |
| RiskAmnt | 当前保额 |  |  |  |
| SignBillDate | 承保日期(保费核销日期和合同成立日期的较晚者) |  |  |  |

## 表关联

（本表不持有外键，是被关联的父表）

## 业务说明

保单核心主表，存储一张保单的基本信息，包括投保人/被保人概要信息、保费保额、缴费方式、核保状态、签单状态等。所有业务流程围绕此表展开。
