---
title: LCAppnt 投保人信息表
type: 表结构
table: LCAppnt
cn_name: 投保人信息表
schema: ICIS_PRD
domains: [出单]
pk: [ContNo]
summary: 存储投保人在该保单下的详细信息。是保单层面的投保人快照，与 LDPerson 通过 AppntNo 关联。
tags: [表结构, 承保]
related_docs: [保单信息数据结构, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LCAppnt 投保人信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ContNo | 合同号码 |  |  |  |
| GrpContNo | 集体合同号码 |  |  |  |
| PrtNo | 印刷号码 |  |  |  |
| AppntNo | 投保人客户号码(→LDPerson.CustomerNo) |  |  |  |
| AppntSex | 投保人性别 | sex | 源码 codetype='sex' 引用 1203 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 sex |
| AddressNo | 客户地址号码 |  |  |  |
| IDType | 证件类型(0身份证,1护照,2军官证等) | idtype | 源码 codetype='idtype' 引用 1189 处 + Oracle 列注释 + UAT3 LDCODE 实存 22 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idtype |
| NativePlace | 国籍 | nativeplace | 源码 codetype='nativeplace' 引用 266 处 + Oracle 列注释 + UAT3 LDCODE 实存 243 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 nativeplace |
| Marriage | 婚姻状况 | marriage | 源码 codetype='marriage' 引用 74 处 + Oracle 列注释 + UAT3 LDCODE 实存 7 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 marriage |
| MarriageDate | 结婚日期 |  |  |  |
| Degree | 学历 | degree | 源码未见 codetype='degree' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 8 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 degree |
| BankCode | 银行编码 |  |  |  |
| BankAccNo | 银行帐号 |  |  |  |
| JoinCompanyDate | 入司日期 |  |  |  |
| StartWorkDate | 参加工作日期 |  |  |  |
| Salary | 工资 |  |  |  |
| SmokeFlag | 是否吸烟标志 | smokeflag | 源码未见 codetype='smokeflag' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 smokeflag |
| RelationToInsured | 与被保人关系 | relationtoinsured | 源码 codetype='relationtoinsured' 引用 1 处 + Oracle 列注释 + UAT3 LDCODE 实存 14 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 relationtoinsured |
| SocialInsuFlag | 是否有社保标志 | socialinsuflag | 源码 codetype='socialinsuflag' 引用 77 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 socialinsuflag |
| IDExpDate | 证件有效期 |  |  |  |
| Language | 语言 | language | 源码未见 codetype='language' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 5 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 language |
| IDCopyFlag | 投保人证件留存标记 | idcopyflag | 源码 codetype='idcopyflag' 引用 126 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idcopyflag |
| AppRisk | 投保人风险代码 | apprisk | 源码未见 codetype='apprisk' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 apprisk |
| DiseaseCode | 疾病代码 |  |  |  |
| HomeIncome | 投保人家庭年收入 |  |  |  |
| PersonalIncome | 投保人个人年收入 |  |  |  |
| DrinkFlag | 投保人饮酒标记 | drinkflag | 源码未见 codetype='drinkflag' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 drinkflag |
| AddressType | 户口类型 | addresstype | 源码 codetype='addresstype' 引用 113 处 + Oracle 列注释 + UAT3 LDCODE 实存 5 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 addresstype |
| USAFlag | 美国身份信息表提供标识 | usaflag | 源码未见 codetype='usaflag' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 usaflag |
| IDStartDate | 证件有效期起期 |  |  |  |
| PositionHoldingDate | 投保人现职位任职时间 |  |  |  |
| IsPrivateCustFlag | 私行客户标志(Y是,N否) |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | 1:1 | 1:1 投保人 |

## 业务说明

存储投保人在该保单下的详细信息。是保单层面的投保人快照，与 LDPerson 通过 AppntNo 关联。
