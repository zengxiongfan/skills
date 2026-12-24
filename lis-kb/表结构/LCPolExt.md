---
title: LCPolExt 保单险种信息扩展表
type: 表结构
table: LCPolExt
cn_name: 保单险种信息扩展表
schema: ICIS_PRD
domains: [出单]
pk: [PolNo]
summary: 险种维度的扩展字段表，存储精算相关、费率浮动等扩展属性。与 LCPol 通过 PolNo 1:1 关联。
tags: [表结构, 承保]
related_docs: [保单信息数据结构, 承保流程简述（录入到生效）]
updated: 2026-09-29
---
# LCPolExt 保单险种信息扩展表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| PolNo | 保单险种号码 |  |  |  |
| ContNo | 保单合同号 |  |  |  |
| PlanCode | Plancode | plancode | 源码未见 codetype='plancode' 字面引用（可能经常量/SQL拼接使用，链接仅注释支撑） + Oracle 列注释 + UAT3 LDCODE 实存 1182 值（dbq.py 2026-09-29） | 值域以源码实际使用为准，完整值查 LDCODE 码型 plancode |
| GuaRNStartDate | 保证续保开始日期 |  |  |  |
| GuaRNEndDate | 保证续保终止日期 |  |  |  |
| BasePrem | 基本保费 |  |  |  |
| COIPayToDate | COI交至日期 |  |  |  |
| ADMPayToDate | ADM交至日期 |  |  |  |
| FamilyDiscount | 家庭费率 |  |  |  |
| GearPrem | 档位保费 |  |  |  |
| FreeEndDate | 险种犹豫期截止日期 |  |  |  |
| HesiStartDate | 险种犹豫期截止日期 |  |  |  |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| PolNo | LCPol.PolNo | 1:1 | 1:1 险种扩展 |

## 业务说明

险种维度的扩展字段表，存储精算相关、费率浮动等扩展属性。与 LCPol 通过 PolNo 1:1 关联。
