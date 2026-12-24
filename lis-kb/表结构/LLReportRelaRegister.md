---
title: LLReportRelaRegister 报案立案关联表
type: 表结构
table: LLReportRelaRegister
cn_name: 报案立案关联表
schema: CLM
domains: [理赔]
pk: [RptNo, RgtNo]
summary: 报案号↔立案号的桥表。RealRgtFlag 区分真立案与报案 SUBMIT 自动生成的临时立案（临时数据仅用于匹配理算）——排查"RgtNo 是 B 开头"必看此表。
tags: [表结构, 理赔, 报案, 立案, 陷阱]
related_docs: [理赔全流程简述]
updated: 2026-09-29
---
# LLReportRelaRegister 报案立案关联表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| RptNo | 报案号(联合主键) |  |  |  |
| RgtNo | 总赔案号(联合主键) |  |  | 临时立案时 RgtNo=RptNo（B 开头） |
| RealRgtFlag | 真立案标记 |  | Oracle 列注释 + 实数据 GROUP BY（dbq.py 2026-09-29） | 0-报案产生的临时立案(14997 行,仅用于匹配理算),1-真立案关联(111552 行)；**看到 RgtNo 以 B 开头且 RealRgtFlag=0 就是临时数据** |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| RptNo | LLReport.RptNo | N:1 |  |
| RgtNo | LLRegister.RgtNo | N:1 |  |

## 业务说明

报案与立案的关联桥。线下报案 SUBMIT 时 `LLReportBL.createLLRegisterByLLReport()` 生成 LLRegister 临时数据（RgtNo=RptNo、RgtClmState='10'）并落本表 RealRgtFlag=0；真立案号（86 开头）在受理登记/辅助立案转受理时生成，落 RealRgtFlag=1。查一个报案的真赔案号：`SELECT RgtNo FROM LLReportRelaRegister WHERE RptNo=? AND RealRgtFlag='1'`。辅助立案路径的关联还要经 LLReportToAssist（RptNo↔AssistNo）。
