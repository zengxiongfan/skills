---
title: LPJSGetEndorse 保全应付批单表
type: 表结构
table: LPJSGetEndorse
cn_name: 保全应付批单表
schema: POS
domains: [保全]
pk: [GetNoticeNo, EndorsementNo, FeeOperationType, FeeFinatype, PolNo, OtherNo, DutyCode, PayPlanCode, SubFeeOperationType, SerialNo]
summary: 保全结案时生成的应付记录（该给客户的钱，按批单 EndorsementNo=EdorNo + 责任维度拆）。财务确认（LJFinaConfirm 核销转储）读取本表后转储到核心 LJ 表族并删除本表记录。
tags: [表结构, 保全, 财务]
related_docs: [线下常规保全业务流程简述, 财务收付费流程简述]
updated: 2026-09-29
---
# LPJSGetEndorse 保全应付批单表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| GetNoticeNo | 给付通知书号（PK） | | | 与核心 LJSPay 族同语义（应付挂通知书号） |
| EndorsementNo | 批单号（=EdorNo，→LPEdorMain.EdorNo） | | LJFinaConfirm.java:605 SQL（EndorsementNo IN (SELECT EdorNo ...)） | |
| FeeOperationType | 补退费业务类型 | feeoperationtype | UAT3 LDCODE 实存 66 值含本码型（dbq.py 2026-09-29） | C01-结算退还保费,C04-结算生存金养老金,C05-结算红利,C09-退未满期保费,C30-二核加费补费等；完整值查 LDCODE 码型 feeoperationtype |
| FeeFinatype | 费用财务类型 | | | |
| ContNo / PolNo | 合同/险种号码 | | | |
| OtherNo / OtherNoType | 其它号码/类型 | | | |
| DutyCode / PayPlanCode | 责任编码/交费计划编码 | | | 责任维度拆行 |
| AppntNo / InsuredNo | 投保人/被保人客户号 | | | |
| GetDate | 应付日期 | | | |
| GetMoney | 应付金额 | | | |
| GetFlag | 给付标志 | | | |
| SerialNo | 流水号（PK 成分） | | | |
| SubFeeOperationType | 子业务类型 | | | |
| RiskCode / RiskVersion | 险种编码/版本 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EndorsementNo | LPEdorMain.EdorNo | N:1 | 一张批单按责任拆多条应付 |
| ContNo | LCCont.ContNo | N:1 | 跨库 |
| PolNo | LCPol.PolNo | N:1 | 跨库 |

## 业务说明

保全应付批单表（约 7.2 万行）：结案确认时按批单+责任维度生成应付记录（退保金/生存金/红利等）。财务确认链路：LJFinaConfirm（"财务业务核销转储"类）按 EndorsementNo 读本表汇总币别金额（:605/:647），核销后转储写核心 LJAGet/LJAGetDraw/LJAGetClaim/LJAGetTempFee 等（同库跨 schema 直写），并 DELETE 本表对应记录（:576/:2084）。⚠ 排查"保全退费没到账"：本表有记录=还没核销转储；本表没有=已转储，去核心 LJAGet 按 OtherNo=EdorNo 查。表无列注释。
