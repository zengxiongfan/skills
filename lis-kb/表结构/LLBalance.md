---
title: LLBalance 理算余额表
type: 表结构
table: LLBalance
cn_name: 理算余额表
schema: CLM
domains: [理赔]
pk: [BalanceNo]
summary: 赔付金额分配与支付状态表（分案层级，与 LLClaimDetail 一一对应）：Pay 赔付金额、PayFlag 支付状态、State 有效标志（拒付置无效）。BalanceNo 结算号关联受益人分配（LLBnf）与核心侧收付费。
tags: [表结构, 理赔, 理算, 赔付, 财务]
related_docs: [理赔全流程简述, 财务收付费流程简述]
updated: 2026-09-29
---
# LLBalance 理算余额表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| BalanceNo | 结算号(主键) |  | Oracle 列注释 | 关联 LLBnf（受益人分配）；核心侧应付/实付（LJSGetClaim/LJAGetClaim）经结案接口生成，非外键（LJSGetClaim 无 BalanceNo 字段，2026-09-30 源码核验修正） |
| ClmNo | 总赔案号 |  |  | =RgtNo |
| FeeOperationType | 业务类型 |  | Oracle 列注释 + 实数据 GROUP BY（dbq.py 2026-09-29） | A-赔付金额(193751,绝对主流),B-预付(15),C01~C38-保单结算系列(退费/补费/贷款/生存金/红利/垫缴/豁免等),D01-理赔(3002),D02,E-系列；完整含义看 Oracle 注释 |
| SubFeeOperationType | 子业务类型 |  | Oracle 列注释 | 100-意外医疗,101-意外伤残,102-意外死亡,103-意外高残,200-疾病医疗,201-疾病伤残,202-疾病死亡,204-疾病大病 等 |
| FeeFinaType | 财务类型 |  | Oracle 列注释 | BF-补交保费,TB-现金价值,TF-退还保费,DQPK-短期险赔款,YLPK-医疗给付赔款,SCPK-伤残给付,SWPK-死亡给付,YFPK-预付赔款 等 |
| ContNo/PolNo/DutyCode/GetDutyCode/GetDutyKind | 保单责任定位五件套 |  |  |  |
| Pay | 赔付金额 |  |  |  |
| EndCaseInterest | 结案利息 |  |  | 结案时算利息（mEndCaseInterest） |
| AssignedPay | 已分配赔付金额 |  |  | 受益人分配后回写 |
| PayFlag | 支付标志 | payflag | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存 2 值 + 实数据 GROUP BY（dbq.py 2026-09-29）；源码无 codetype 字面引用 | 0-未支付(89909),1-已支付(120696) |
| State | 状态 |  | Oracle 列注释 + 实数据 GROUP BY（dbq.py 2026-09-29） | 0-有效(210603),1-无效(2)——拒付时置 1，受益人分配跳过无效金额 |
| BatNo | 批次号 |  |  | 非预付业务为 0，预付业务为预付批次号 |
| OtherNo/OtherNoType | 其它号码/类型 |  |  | 5=赔付应收表给付通知书号（即赔案号） |
| CustomerNo | 出险人客户号 |  |  |  |
| OriginalCalculatePay | 原结算金额 |  | Oracle 列注释 | 合同处理调整保单结算金额时，原 pay 存此、调整后存 pay；仅保单结算用此逻辑 |
| GetDate | 给付日期 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ClmNo | LLClaim.ClmNo | N:1 |  |
| ContNo | LCCont.ContNo | N:1 | 跨库（ICIS_PRD） |
| PolNo | LCPol.PolNo | N:1 | 跨库（ICIS_PRD，险种层级） |
| CustomerNo | LDPerson.CustomerNo | N:1 | 跨库：出险人客户主档在核心库（ICIS_PRD） |
| BalanceNo | LLBnf.BalanceNo | 1:N | 受益人分配（领款人层级） |

## 业务说明

理算汇总（`LLClaimCalFinalBL`）的落地表，也是赔付支付的追踪表：金额分配（Pay→AssignedPay 经受益人分配）、支付状态（PayFlag）、有效性（State，拒付置无效）。业务类型三层定位：FeeOperationType（业务大类）→SubFeeOperationType（险种子类）→FeeFinaType（财务口径）。支付链路：本表 BalanceNo → LLBnf（受益人分配）→ 结案调核心接口（交易码 040025）→ 核心侧生成应付/实付（LJSGetClaim/LJAGetClaim，跨系统找钱去 ciis-code）——与核心侧应付是**接口传递的业务对应，无外键**。预付业务看 BatNo≠0。结案利息 EndCaseInterest 在结案动作时计算。
