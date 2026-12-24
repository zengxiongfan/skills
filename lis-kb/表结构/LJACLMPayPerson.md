---
title: LJACLMPayPerson 理赔应付款人快照表
type: 表结构
table: LJACLMPayPerson
cn_name: 理赔应付款人快照表
schema: CLM
domains: [理赔]
pk: [PayType, PolNo, PayCount, PayNo, DutyCode, PayPlanCode, RgtNo]
summary: 抄单时从核心 LJAPayPerson 整行复制（加 RgtNo）的保单应付款人快照，供理赔确定领款人/赔付账户。NCM 侧只落应付款，LJAGetEndorse 应付/支付在核心（出单）系统生成。
tags: [表结构, 理赔, 抄单, 赔付, 财务]
related_docs: [理赔全流程简述, 财务收付费流程简述]
updated: 2026-09-29
---
# LJACLMPayPerson 理赔应付款人快照表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RgtNo | 总赔案号(联合主键) |  |  | 抄单时追加的关联列（源表 LJAPayPerson 无此列） |
| PolNo | 保单险种号(联合主键) |  |  |  |
| PayNo | 交费收据号码(联合主键) |  |  |  |
| DutyCode | 责任编码(联合主键) |  |  |  |
| PayPlanCode | 交费计划编码(联合主键) |  |  |  |
| PayCount | 第几次交费(联合主键) |  |  |  |
| PayType | 交费类型(联合主键) |  |  |  |
| ContNo/GrpContNo/GrpPolNo | 合同号/集体合同号/集体保单号 |  |  |  |
| AppntNo | 投保人客户号 |  |  |  |
| SumDuePayMoney | 总应交金额 |  |  |  |
| SumActuPayMoney | 总实交金额 |  |  |  |
| PayDate | 交费日期 |  |  |  |
| EnterAccDate/ConfDate | 到帐日期/确认日期 |  |  |  |
| GetNoticeNo | 通知书号码 |  |  | →核心侧 LJSPay/LJAPay 关联 |
| LastPayToDate/CurPayToDate | 原交至/现交至日期 |  |  | 理赔扣欠缴保费时 relevant |
| PayTypeFlag | 续保收费标记 |  |  |  |
| Edorno | 保全批单号 |  |  |  |

> 本表 Oracle 列注释全空；字段含义取自核心侧 ICIS_PRD.LJAPayPerson 同名列注释（dbq.py desc 2026-09-29），写入方式见源码 WebGetContInfoFromICIS.insertLJACLMPayPerson(:494)。

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RgtNo | LLRegister.RgtNo | N:1 |  |
| ContNo | LCCont.ContNo | N:1 | 跨库（ICIS_PRD） |
| PolNo | LCPol.PolNo | N:1 | 跨库（ICIS_PRD，险种层级） |
| AppntNo | LDPerson.CustomerNo | N:1 | 跨库：投保人客户主档在核心库（ICIS_PRD） |
| PayNo | LJAPay.PayNo | N:1 | 跨库（ICIS_PRD，核心应交表） |

## 业务说明

抄单（`WebGetContInfoFromICIS`）时 `insert into LJACLMPayPerson select ...,'RgtNo' from ICIS_PRD.LJAPayPerson where contno in (匹配保单)` 整行复制+RgtNo 落地——保单的应付款人（领款人/账户）快照，重抄单前会按 RgtNo 先 delete 再 insert。与 LCClmPol/LCCLMInsured/LCCLMDuty/LCCLMGet 同属保单快照族（rgtno 关联）。

赔付链路分工：NCM 侧只落应付款人（本表）与快赔领款人（LJSPayPerson，本地已有卡片）；**LJAGetEndorse 应付/支付在核心（出单）系统生成**——结案调核心接口交易码 040025（理赔身故保险金入账，`kb.py iface 040025` 查处理类），跨系统找钱要去 ciis-code 源码。
