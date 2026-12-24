---
title: LPEdorAdditionalInfo 保全额外信息表
type: 表结构
table: LPEdorAdditionalInfo
cn_name: 保全额外信息表
schema: POS
domains: [保全]
pk: [EdorAcceptNo, EdorNo, Key]
summary: 保全附加信息 KV 表（Key-Value），存各保全项自定义的扩展数据（如 BM 变更红利处理方式绑定的保单号），不固定 schema 的保全项都往这里塞。
tags: [表结构, 保全]
related_docs: [线下常规保全业务流程简述]
updated: 2026-09-29
---
# LPEdorAdditionalInfo 保全额外信息表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| EdorAcceptNo | 保全受理号（→LPEdorApp.EdorAcceptNo） | | | |
| EdorNo | 批单号（→LPEdorMain.EdorNo） | | | |
| Key | 键 | | Oracle 列注释 | 各保全项自定义，无统一码表 |
| Value | 值 | | Oracle 列注释 | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EdorAcceptNo | LPEdorApp.EdorAcceptNo | N:1 | 受理主表 |
| EdorNo | LPEdorMain.EdorNo | N:1 | 批单 |

## 业务说明

保全附加信息 KV 表：明细保存/确认链路里各保全项 BL 自行写入（如 PEdorBMConfirmBL 查它获取绑定保单号）。排查某保全项的扩展数据先按 EdorAcceptNo+EdorNo 拉全量 KV 看 Key。UAT3 约 0.9 万行（另有 _BAK 历史备份表，勿查错）。
