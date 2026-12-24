---
title: LCContExt 保单扩展信息表
type: 表结构
table: LCContExt
cn_name: 保单扩展信息表
schema: ICIS_PRD
domains: [出单]
pk: [ContNo]
summary: 存储保单的扩展业务属性，包括渠道来源、项目来源、产品类型等核心系统不便于放在主表中的业务字段。
tags: [表结构, 承保]
related_docs: [保单信息数据结构, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LCContExt 保单扩展信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| ContNo | 保单号码 |  |  |  |
| HistoryContFlag | 新旧保单标志(0-数据迁移,1-新保单) |  |  |  |
| FreeEndDate | 犹豫期截止日期 |  |  |  |
| ForceBillFlag | 强扣代码(0否,1是) | forcebillflag | 源码 codetype='forcebillflag' 引用 8 处 + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 forcebillflag |
| QCFlag | 质检状态(0未通过,1通过) | qcflag | 源码 codetype='qcflag' 引用 8 处 + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 qcflag |
| ProposalSignDate | 投保单签收日期 |  |  |  |
| SpecialContType | 特殊保单类型 | specialconttype | 源码 codetype='specialconttype' 引用 56 处 + Oracle 列注释 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 specialconttype |
| DeliveryMethod | 递送方式(P纸质,E电子,X混合) | deliverymethod | 源码 codetype='deliverymethod' 引用 142 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 deliverymethod |
| SaleChnl1 | 销售渠道1 | salechnl1 | 源码 codetype='salechnl1' 引用 360 处 + Oracle 列注释 + UAT3 LDCODE 实存 6 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 salechnl1 |
| SaleChnl2 | 销售渠道2 | salechnl2 | 源码 codetype='salechnl2' 引用 340 处 + Oracle 列注释 + UAT3 LDCODE 实存 24 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 salechnl2 |
| SaleChnl3 | 销售渠道3 | salechnl3 | 源码 codetype='salechnl3' 引用 349 处 + Oracle 列注释 + UAT3 LDCODE 实存 19 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 salechnl3 |
| OrderNo | 订单号 |  |  |  |
| Oborib | 保单投保方式(0-OB,1-IB) | oborib | 源码未见 codetype='oborib' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 oborib |
| RenewChangeChannel | 续保转渠道(0否,1是) |  |  |  |
| RenewChangeProduct | 续保转产品(0否,1是) |  |  |  |
| CaseID | Caseid |  |  |  |
| FreeFlag | 是否免费单(0-免费,1-缴费) | freeflag | 源码 codetype='freeflag' 引用 13 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 freeflag |
| EmployeeType | 员工编制(1总公司,2电话中心,3招行员工,4CDSS) | employeetype | 源码 codetype='employeetype' 引用 40 处 + Oracle 列注释 + UAT3 LDCODE 实存 6 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 employeetype |
| PrintFlag | 保单打印标志(0未打印,1已打印) |  |  |  |
| QuickFlag | 加急标志(0不加急,1加急) | quickflag | 源码 codetype='quickflag' 引用 5 处 + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 quickflag |
| ProductType | 产品类型 | producttype | 源码 codetype='producttype' 引用 2 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 producttype |
| InsUWStGrade | 核保标准等级(1私行,2钻石,3金葵花,4普通) |  |  |  |
| OverdueOption | 保费过期未付选择 | overdueoption | 源码 codetype='overdueoption' 引用 12 处 + Oracle 列注释 + UAT3 LDCODE 实存 9 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 overdueoption |
| VauleSMSIntv | 账户价值波动频率(0-5%,A-10%...G-70%) |  |  |  |
| AgentReceive | 行员代领(Y是,N否) | agentreceive | 源码 codetype='agentreceive' 引用 3 处 + Oracle 列注释 + UAT3 LDCODE 实存 3 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 agentreceive |
| CGetPolPayDate | 访后付费日期 |  |  |  |
| ReVisitPayDate | 访后付佣日期 |  |  |  |
| LetterMode | 信函方式 | lettermode | 源码 codetype='lettermode' 引用 24 处 + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 lettermode |
| EmployeeFlag | 是否员工单(Y是,N否) |  |  |  |
| VipFlag | 绿色通道(1是0否) |  |  |  |
| AuditPrem | 初审保费 |  |  |  |
| GrpContSource | 职场团险保单来源(0新单,1保全) |  |  |  |
| NBPayCount | 首期扣款期数 |  |  |  |
| IsCgbBankCard | Cgbzj项目是否本行卡标志(Y是,N否) |  |  |  |
| DiscountSource | 职团项目类型 | discountsource | 源码 codetype='discountsource' 引用 7 处 + Oracle 列注释 + UAT3 LDCODE 实存 4 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 discountsource |
| ProjectCode | 项目代码 |  |  |  |
| NeedSignIn | 用户配置校验签收结果(Y是,N否) |  |  |  |
| IsDirect | 是否机构直拓(Y是,N否) |  |  |  |
| BQPayMode | 保全支付方式 |  |  |  |
| BankSideCode | 银行端代码 |  |  |  |
| HesiStartDate | 犹豫期起期 |  |  |  |
| InsuranceType | 承保时保单产品类型 | insurancetype | 源码 codetype='insurancetype' 引用 129 处 + Oracle 列注释 + UAT3 LDCODE 实存 2 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 insurancetype |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| ContNo | LCCont.ContNo | 1:1 | 1:1 扩展 |

## 业务说明

存储保单的扩展业务属性，包括渠道来源、项目来源、产品类型等核心系统不便于放在主表中的业务字段。
