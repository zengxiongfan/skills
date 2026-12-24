---
title: LDPerson 客户基本信息主档
type: 表结构
table: LDPerson
cn_name: 客户基本信息主档
schema: ICIS_PRD
domains: [出单, 保全, 理赔]
pk: [CustomerNo]
summary: 客户中心主档表，存储客户的基础身份信息。投保人和被保人都会在此表创建或复用记录，通过 CustomerNo 与 LCAppnt.AppntNo / LCInsured.InsuredNo 关联。
tags: [表结构, 承保, 客户主档]
related_docs: [保单信息数据结构]
updated: 2026-09-29
---
# LDPerson 客户基本信息主档

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| CustomerNo | 客户号码 |  |  |  |
| Sex | 客户性别 | sex | 源码 codetype='sex' 引用 1203 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 sex |
| IDType | 证件类型 | idtype | 源码 codetype='idtype' 引用 1189 处 + Oracle 列注释 + UAT3 LDCODE 实存 22 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idtype |
| NativePlace | 国籍 | nativeplace | 源码 codetype='nativeplace' 引用 266 处 + Oracle 列注释 + UAT3 LDCODE 实存 243 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 nativeplace |
| Marriage | 婚姻状况 | marriage | 源码 codetype='marriage' 引用 74 处 + Oracle 列注释 + UAT3 LDCODE 实存 7 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 marriage |
| MarriageDate | 结婚日期 |  |  |  |
| OthIDType | 其它证件类型 | idtype | 源码 codetype='idtype' 引用 1189 处 + Oracle 列注释 + UAT3 LDCODE 实存 22 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idtype |
| GrpNo | 单位编码 |  |  |  |
| JoinCompanyDate | 入司日期 |  |  |  |
| StartWorkDate | 参加工作日期 |  |  |  |
| Salary | 工资 |  |  |  |
| DeathDate | 死亡日期 |  |  |  |
| SmokeFlag | 是否吸烟标志 | smokeflag | 源码未见 codetype='smokeflag' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 smokeflag |
| BlacklistFlag | 黑名单标记(0-正常,1-黑名单) |  |  |  |
| VIPValue | Vip值(0非VIP,1-VIP) |  |  |  |
| SocialInsuNo | 社保登记号 |  |  |  |
| SocialInsuFlag | 是否有社保标志 | socialinsuflag | 源码 codetype='socialinsuflag' 引用 77 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 socialinsuflag |
| IDExpDate | 证件有效期 |  |  |  |
| OsstFlag | 是否开通网上自助交易功能(0否,1是) | osstflag | 源码 codetype='osstflag' 引用 8 处 + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 osstflag |
| IDStartDate | 证件有效起期 |  |  |  |

## 表关联

（本表不持有外键，是被关联的父表）

## 业务说明

客户中心主档表，存储客户的基础身份信息。投保人和被保人都会在此表创建或复用记录，通过 CustomerNo 与 LCAppnt.AppntNo / LCInsured.InsuredNo 关联。
