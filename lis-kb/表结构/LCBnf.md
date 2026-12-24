---
title: LCBnf 受益人表
type: 表结构
table: LCBnf
cn_name: 受益人表
schema: ICIS_PRD
domains: [出单]
pk: [ContNo, PolNo, InsuredNo, BnfType, BnfNo, BnfGrade]
summary: 存储保单的受益人信息。复合主键体现了一个保单-险种-被保人-受益人类别-序号-级别的多维组合。
tags: [表结构, 承保]
related_docs: [保单信息数据结构, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LCBnf 受益人表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ContNo | 合同号码 |  |  |  |
| PolNo | 保单号码 |  |  |  |
| InsuredNo | 被保人客户号码 |  |  |  |
| BnfType | 受益人类别 | bnftype | 源码 codetype='bnftype' 引用 25 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 bnftype |
| BnfNo | 受益人序号 |  |  |  |
| BnfGrade | 受益人级别 |  |  |  |
| BnfLot | 受益份额 |  |  |  |
| CustomerNo | 客户号码 |  |  |  |
| Sex | 客户性别 | sex | 源码 codetype='sex' 引用 1203 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 sex |
| IDType | 证件类型 | idtype | 源码 codetype='idtype' 引用 1189 处 + Oracle 列注释 + UAT3 LDCODE 实存 22 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idtype |
| IDExpDate | 证件有效期止期 |  |  |  |
| BankCode | 银行编码 |  |  |  |
| BankAccNo | 银行帐号 |  |  |  |
| DeadGetMode | 身故保险金领取 | deadgetmode | 源码 codetype='deadgetmode' 引用 18 处 + Oracle 列注释 + UAT3 LDCODE 实存 7 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 deadgetmode |
| LastChangeDate | 最近一次修改日期 |  |  |  |
| IDStartDate | 证件有效期起期 |  |  |  |
| YearInCome | 受益人个人年收入 |  |  |  |
| HomeIncome | 受益人家庭年收入 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| PolNo | LCPol.PolNo | N:1 | 1:N 受益人 |
| InsuredNo | LCInsured.InsuredNo | N:1 | 1:N 受益人 |

## 业务说明

存储保单的受益人信息。复合主键体现了一个保单-险种-被保人-受益人类别-序号-级别的多维组合。
