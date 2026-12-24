---
title: LJAPay 应交表
type: 表结构
table: LJAPay
cn_name: 应交表
schema: ICIS_PRD
domains: [出单, 保全]
pk: [PayNo, Currency]
summary: 存储实收交费记录，是交费确认后的落地表。与 LJSPay 通过 GetNoticeNo 关联。
tags: [表结构, 承保, 财务收付费]
related_docs: [保单信息数据结构, 财务收付费流程简述]
updated: 2026-09-29
---
# LJAPay 应交表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| PayNo | 交费收据号码 |  |  |  |
| Currency | 币别 |  |  |  |
| AppntNo | 投保人客户号码 |  |  |  |
| SumActuPayMoney | 总实交金额 |  |  |  |
| PayDate | 交费日期 |  |  |  |
| EnterAccDate | 到帐日期 |  |  |  |
| ConfDate | 确认日期 |  |  |  |
| ApproveDate | 复核日期 |  |  |  |
| SerialNo | 流水号 |  |  |  |
| GetNoticeNo | 通知书号码(→LJSPay.GetNoticeNo) |  |  |  |
| BankCode | 银行编码 |  |  |  |
| BankAccNo | 银行帐号 |  |  |  |
| RiskCode | 险种编码 |  |  |  |
| StartPayDate | 最早收费日期 |  |  |  |
| PayTypeFlag | 续保收费标记 |  |  |  |
| OtherNo | 其它号码 |  |  |  |
| OtherNoType | 其它号码类型 | othernotype | 源码 codetype='othernotype' 引用 4 处 + Oracle 列注释 + UAT3 LDCODE 实存 9 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 othernotype |
| IDType | 证件类型 | idtype | 源码 codetype='idtype' 引用 1189 处 + Oracle 列注释 + UAT3 LDCODE 实存 22 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 idtype |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| GetNoticeNo | LJSPay.GetNoticeNo | N:1 | 实收 |

## 业务说明

存储实收交费记录，是交费确认后的落地表。与 LJSPay 通过 GetNoticeNo 关联。
