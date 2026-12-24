---
title: LPJAGetEndorse 保全实付批单表
type: 表结构
table: LPJAGetEndorse
cn_name: 保全实付批单表
schema: POS
domains: [保全]
pk: [ActuGetNo, EndorsementNo, FeeOperationType, FeeFinatype, PolNo, OtherNo, DutyCode, PayPlanCode, SubFeeOperationType]
summary: 保全实付记录（已付给客户的钱，ActuGetNo 实付号）：LJFinaConfirm 核销转储时从 LPJSGetEndorse 应付转 INSERT 到本表，同时写核心 LJAGet 族。结构≈LPJSGetEndorse 换 GetNoticeNo→ActuGetNo。
tags: [表结构, 保全, 财务]
related_docs: [线下常规保全业务流程简述, 财务收付费流程简述]
updated: 2026-09-29
---
# LPJAGetEndorse 保全实付批单表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ActuGetNo | 实付号（PK） | | | 与核心 LJAGet 族同语义（实付挂实付号） |
| EndorsementNo | 批单号（=EdorNo，→LPEdorMain.EdorNo） | | LJFinaConfirm.java:1323/1834（LPJAGetEndorseDBSet.insert 挂批单） | |
| FeeOperationType | 补退费业务类型 | feeoperationtype | UAT3 LDCODE 实存（dbq.py 2026-09-29） | 值域同 LPJSGetEndorse 卡片该行 |
| FeeFinatype | 费用财务类型 | | | |
| ContNo / PolNo | 合同/险种号码 | | | |
| OtherNo / OtherNoType | 其它号码/类型 | | | |
| DutyCode / PayPlanCode | 责任编码/交费计划编码 | | | |
| AppntNo / InsuredNo | 投保人/被保人客户号 | | | |
| GetNoticeNo | 给付通知书号（保留回溯） | | | |
| GetDate / EnterAccDate / GetConfirmDate | 应付/到账/确认日期 | | | |
| GetMoney | 实付金额 | | | |
| SubFeeOperationType | 子业务类型 | | | |
| RiskCode / RiskVersion | 险种编码/版本 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EndorsementNo | LPEdorMain.EdorNo | N:1 | 一张批单按责任拆多条实付 |
| GetNoticeNo | LPJSGetEndorse.GetNoticeNo | N:1 | 应付→实付回溯 |
| ContNo | LCCont.ContNo | N:1 | 跨库 |
| PolNo | LCPol.PolNo | N:1 | 跨库 |

## 业务说明

保全实付批单表（约 3.5 万行）：LJFinaConfirm 核销转储的落表之一——应付（LPJSGetEndorse）核销后 INSERT 本表（LJFinaConfirm.java:2085 mMap.put(mLPJAGetEndorseSet, "INSERT")），同时写核心 LJAGet/LJAGetDraw 等（同库跨 schema 直写）。⚠ 本表与核心 ICIS_PRD.LJAGetEndorse（297 万行）是两张不同的表：POS 这张是 POSA 核销转储的批单实付明细，核心那张是核心侧的批单应付总账（出单域财务文档覆盖），排查时先分清在哪个系统查。表无列注释。
