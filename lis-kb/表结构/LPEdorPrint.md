---
title: LPEdorPrint 批单打印数据表
type: 表结构
table: LPEdorPrint
cn_name: 批单打印数据表
schema: POS
domains: [保全]
pk: [EdorNo]
summary: 批单打印数据表，按批单号（EdorNo）存打印内容（EdorInfo/MdEdorInfo 两个 BLOB），PEdorConfirmBL 结案时经 PEdor{EdorType}PrintBL 生成，打印后更新 PrtFlag/PrtTimes。
tags: [表结构, 保全, 批单]
related_docs: [线下常规保全业务流程简述]
updated: 2026-09-29
---
# LPEdorPrint 批单打印数据表

## 关键字段

| 字段 | 含义 | 码表 | 证据 | 备注 |
|------|------|------|------|------|
| EdorNo | 批单号（PK，→LPEdorMain.EdorNo） | | | |
| PrtFlag | 打印标志 | | UAT3 实数据 GROUP BY 仅 N 一个值（dbq.py 2026-09-29）；源码 bq 包无字面赋值 | 实数据全为 N（未打印）；值域未在码表/源码确认，勿臆断 Y/N 之外的值 |
| PrtTimes | 打印次数 | | | |
| EdorInfo | 批单打印内容（BLOB） | | | |
| MdEdorInfo | 批单打印内容修改版（BLOB） | | | |
| RelatimeFlag | 实时标志 | | | |
| ManageCom | 管理机构 | | | |

## 表关联

| 本表字段 | 对端表.字段 | 基数 | 说明 |
|----------|------------|------|------|
| EdorNo | LPEdorMain.EdorNo | N:1 | 一张批单一条打印数据 |

## 业务说明

批单打印数据：结案确认时 PEdorConfirmBL 反射加载 PEdor{EdorType}PrintBL 生成（PEdorConfirmBL 引用 31 处），打印内容以 BLOB 存储。UAT3 约 4.2 万行，PrtFlag 实数据全为 N——打印状态更新可能走其他链路（如 LPEdorApp.PrintFlag），排查"是否已打印"两处都看。表无列注释。
