---
title: LLClaim 赔案计算主表
type: 表结构
table: LLClaim
cn_name: 赔案计算主表
schema: CLM
domains: [理赔]
pk: [ClmNo]
summary: 赔案级金额汇总与赔付结论表：StandPay/RealPay 等四类金额、GiveType 赔付结论、ClmState 与 LLRegister.RgtClmState 同步。ClmNo=RgtNo（实数据 116392/116392 全等）。
tags: [表结构, 理赔, 理算, 核心表]
related_docs: [理赔全流程简述]
updated: 2026-09-29
---
# LLClaim 赔案计算主表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ClmNo | 总赔案号(主键) |  |  | **=RgtNo（实数据全等验证 dbq.py 2026-09-29）**；CaseNo/RgtNo 冗余同值 |
| RgtNo | 总赔案号 |  |  | →LLRegister |
| ClmState | 赔案状态 | rgtclmstate | 源码 codetype='rgtclmstate' 引用 25 处 + UAT3 ICIS_PRD.LDCODE 实存 8 值 + 实数据 GROUP BY（dbq.py 2026-09-29） | 与 LLRegister.RgtClmState 同步；实数据:50-结案(93923)为主,10-报案(6894),30-初审(7679),20-立案(6645),40-复审(768),60-完成(47),15-辅助立案(188),70-关闭(7)；**35-预付 6 行码表未配** |
| StandPay | 赔案计算金额 |  |  | 理算算出的金额 |
| BeforePay | 预付金额 |  |  |  |
| BalancePay | 保单/合同结算金额 |  |  |  |
| RealPay | 最终赔付金额 |  |  | =赔案+预付+结算合计 |
| DeclinePay | 拒赔金额 |  |  |  |
| GiveType | 赔付结论 | payconclusion | 源码 JSP codetype='payconclusion' 引用 31 处（CLMAbnormalReportSave.jsp 等翻译 GiveType，ncm-main-new）+ UAT3 ICIS_PRD.LDCODE payconclusion 实存 7 值 + 实数据 GROUP BY（dbq.py 2026-09-29） | **实际码型是 payconclusion 不是注释写的 llpayconclusion**：1-给付(104798,主流),2-协议给付,3-通融给付,4-预付,5-拒付,6-申请退回,7-资料不齐；实数据另有 0(356 行)疑 llpayconclusion 旧码(0=给付)历史数据；源码按 in('1','2','3','4')=给付类、in('5','6','7')=非正常类分组（LLClaimAudtiBL:3037） |
| CasePayType | 案件给付类型 | casepaytype | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存 6 值 + 实数据 GROUP BY（dbq.py 2026-09-29） | 0-一般给付件(115942,主流),1-短期给付件,2-协议给付件,3-预付给付件,4-责任免除件,5-简易案件 |
| GiveTypeDesc | 赔付结论描述 |  |  |  |
| EndCaseDate | 结案日期 |  |  |  |
| EndCaseFlag | 是否结案 | endcaseflag | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE 实存（dbq.py 2026-09-29） | 0-未结,1-已结 |
| GetDutyKind | 给付责任类型 | getdutykind | Oracle 列注释 + UAT3 ICIS_PRD.LDCODE（dbq.py 2026-09-29） | 10A/10B/10C/101~109/20A/20B/20C/201~209 系列 |
| BackFlag/BackNo | 回退标记/回退号 |  |  | 0或Null未回退,1已回退 |
| MngCom | 管理机构 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RgtNo | LLRegister.RgtNo | N:1 | ClmNo=RgtNo，1:1 语义 |
| ClmNo | LLClaimPolicy.ClmNo | 1:N | 赔案下多张保单 |
| ClmNo | LLBalance.ClmNo | 1:N | 赔付金额分配/余额 |

## 业务说明

赔案级汇总表，理算汇总（`LLClaimCalFinalBL`）落金额、初审/复审（`LLClaimAudtiBL`/`LLClaimConfirmBL`）落结论。金额口径：StandPay 理算→RealPay 最终（含预付与结算）；拒付金额看 DeclinePay 与 GiveType=5。GiveType 是赔付结论第一字段——**翻译用 payconclusion 码表**（Oracle 注释指 llpayconclusion 是误导，llpayconclusion 只有 0/2/5 三值与实数据对不上）。明细层结论在 LLClaimDetail.GiveType（同码型），本表是赔案级汇总。结案动作（品质标记/黑名单/ICD-10 传核心/利息/推送）由初审复审提交触发，赔付入账在核心侧（交易码 040025）。
