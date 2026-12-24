---
title: LCInsured 被保人信息表
type: 表结构
table: LCInsured
cn_name: 被保人信息表
schema: ICIS_PRD
domains: [出单]
pk: [ContNo, InsuredNo]
summary: 存储被保人在该保单下的详细信息。与 LCCont 通过 ContNo 关联，与 LDPerson 通过 InsuredNo 关联。支持一个保单多个被保人。
tags: [表结构, 承保, 核心表]
related_docs: [保单信息数据结构, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LCInsured 被保人信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ContNo | 合同号码 |  |  |  |
| InsuredNo | 被保人客户号 |  |  |  |
| GrpContNo | 集体合同号码 |  |  |  |
| PrtNo | 印刷号码 |  |  |  |
| AppntNo | 投保人客户号码 |  |  |  |
| FamilyID | 家庭保障号 |  |  |  |
| RelationToAppnt | 与投保人关系 | relationtoappnt | 源码未见 codetype='relationtoappnt' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 7 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 relationtoappnt |
| AddressNo | 客户地址号码 |  |  |  |
| SequenceNo | 客户内部号码 |  |  |  |
| Sex | 被保人性别 | sex | 源码 codetype='sex' 引用 1203 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 sex |
| IDType | 证件类型 | idtype | 源码 codetype='idtype' 引用 1189 处 + Oracle 列注释 + UAT3 LDCODE 实存 22 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idtype |
| NativePlace | 国籍 | nativeplace | 源码 codetype='nativeplace' 引用 266 处 + Oracle 列注释 + UAT3 LDCODE 实存 243 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 nativeplace |
| Marriage | 婚姻状况 | marriage | 源码 codetype='marriage' 引用 74 处 + Oracle 列注释 + UAT3 LDCODE 实存 7 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 marriage |
| MarriageDate | 结婚日期 |  |  |  |
| BankCode | 银行编码 |  |  |  |
| BankAccNo | 银行帐号 |  |  |  |
| JoinCompanyDate | 入司日期 |  |  |  |
| StartWorkDate | 参加工作日期 |  |  |  |
| Salary | 工资 |  |  |  |
| ContPlanCode | 保险计划编码 |  |  |  |
| UWFlag | 核保状态 | uwflag | 四层核验：源码值分布 grep + 源码 codetype='uwflag' 引用 305 处 + UAT3 LDCODE 实存 + UAT3 实数据 GROUP BY（dbq.py 2026-09-29，实数据核对基于 LCCont） | 码表9值:0-待核保,1-拒保,2-延期,4-次标准体,5-自核不通过,9-标准体,e-临界标准体,f-无结论,z-核保订正；f 为实数据高频值(1.8万行)；3-条件承保/a-撤单仅源码字面出现(码表与实数据均未见) |
| UWDate | 核保完成日期 |  |  |  |
| InsuredPeoples | 被保人数目 |  |  |  |
| CustomerSeqNo | 团体客户序号 |  |  |  |
| SocialInsuNo | 社保登记号 |  |  |  |
| JoinContDate | 加入保单日期 |  |  |  |
| WorkNo | 工作证号码 |  |  |  |
| CertifyCode | 卡单编码 |  |  |  |
| SocialInsuFlag | 是否有社保标志 | socialinsuflag | 源码 codetype='socialinsuflag' 引用 77 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 socialinsuflag |
| IDExpDate | 证件有效期 |  |  |  |
| GrpNo | 子公司号码 |  |  |  |
| Language | 语言 | language | 源码未见 codetype='language' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 5 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 language |
| IDCopyFlag | 被保人证件留存标记 | idcopyflag | 源码 codetype='idcopyflag' 引用 126 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idcopyflag |
| DiseaseCode | 疾病代码 |  |  |  |
| HomeIncome | 被保人家庭年收入 |  |  |  |
| PersonalIncome | 被保人个人年收入 |  |  |  |
| DrinkFlag | 被保人饮酒标记 | drinkflag | 源码未见 codetype='drinkflag' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 drinkflag |
| AddressType | 户口类型 | addresstype | 源码 codetype='addresstype' 引用 113 处 + Oracle 列注释 + UAT3 LDCODE 实存 5 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 addresstype |
| USAFlag | 美国身份信息表提供标识 | usaflag | 源码未见 codetype='usaflag' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 usaflag |
| ReinsuranceConclusion | 再保结论 | reinsurconclusion | 源码 codetype='reinsurconclusion' 引用 4 处 + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 reinsurconclusion |
| IDStartDate | 证件有效起期 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | N:1 | 1:N 被保人 |
| InsuredNo | LDPerson.CustomerNo | N:1 | 1:N 被保人 |

## 业务说明

存储被保人在该保单下的详细信息。与 LCCont 通过 ContNo 关联，与 LDPerson 通过 InsuredNo 关联。支持一个保单多个被保人。
