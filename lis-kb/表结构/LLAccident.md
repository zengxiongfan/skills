---
title: LLAccident 事故表
type: 表结构
table: LLAccident
cn_name: 事故表
schema: CLM
domains: [理赔]
pk: [AccNo]
summary: 一次出险事故一行，记录出险原因与各险种出险日期（意外发生/疾病初发/死亡/重疾确诊等）及出险地点。以事件号 AccNo 被报案/立案引用，一次事故可挂多个报案。
tags: [表结构, 理赔, 报案, 事故]
related_docs: [理赔全流程简述]
updated: 2026-12-14
---
# LLAccident 事故表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| AccNo | 事件号(主键) |  |  | S+流水（PubFunSerialNo），一次事故可挂多报案 |
| AccReason | 出险原因 | lloccurreason | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存 3 值（dbq.py 2026-09-29） | 1-意外,2-疾病,3-其他 |
| AccDate | 意外发生日期 |  |  | 意外类出险日期 |
| DiseaseFirstOccurDate | 疾病初次发生日期 |  |  | 疾病类出险日期；出险日期类型按理赔类型映射（LDCLAIMRELAACCDATE 配置表） |
| DeathDate | 死亡日期 |  |  |  |
| MedicalAccDate | 医疗出险日期 |  | NCM PRD LLAccidentSchema.java getMedicalAccDate()，2026-12-14 |  |
| SeriousDiseaseConfirmDate | 重疾确诊日期 |  |  |  |
| SpecialDiseaseConfirmDate | 特定疾病确诊日期 |  |  |  |
| AccNationCode | 出险国家编码 |  |  | 对应 LDCountry.CountryCode |
| AccProvinceCode/AccCityCode/AccDistrictCode | 出险省/市/区县编码 |  |  | 对应 LDArea（areatype=0/1/2） |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| AccNo | LLReport.AccNo | 1:N | 一个事故多个报案 |
| AccNo | LLRegister.AccNo | 1:N | 立案也挂事件号 |
| AccNo | LLAccidentToCustomer.AccNo | 1:N | 事故↔出险人关联（一次事故多人出险） |

## 业务说明

事故维表：报案/立案都只存 AccNo 指过来，出险的"时间维度"（意外发生日、疾病初发日、死亡日、重疾确诊日等）全部落在本表——排查"出险日期取的哪个"先看本表再对照 LDCLAIMRELAACCDATE（理赔类型→出险日期类型映射配置）。出险人明细在 LLAccidentToCustomer（AccNo+CustomerNo），不在本表。
