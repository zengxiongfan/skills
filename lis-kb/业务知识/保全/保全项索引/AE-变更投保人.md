---
title: 保全项文件索引 AE 变更投保人
domain: 保全
type: 文件索引
tags: [保全项, AE, 变更投保人, 源码索引]
related_codes: [AE]
summary: 保全项 AE（变更投保人）的后端 Java、前端页面、SQL 配置文件清单
updated: 2026-09-23
---
# 保全项文件索引：AE-变更投保人

保全项 AE＝变更投保人（投保人变更）。变更保单投保人，录入新投保人信息（姓名、证件、账号等）并同步客户信息。

路径均相对**保全源码根**（源码根的唯一配置见 lis-kb 技能「系统术语速查表」）。`ui/bqs/` 下同名旧版页面不在此列。

## 后端 Java（java/com/sinosoft/lis/bq/）

| 文件 | 用途 |
|------|------|
| PEdorAEDetailBL.java | 投保人变更明细保存业务处理 |
| PEdorAEDetailBLF.java | 同功能变体（实现 EdorDetail 接口） |
| PEdorAEDetailUI.java | 前端受理入口（UI 层），统一接收前端请求并转发业务处理 |
| PEdorAEConfirmBL.java | 保全确认类（实现 EdorConfirm 接口）：投保人更改确认业务处理，同步新投保人客户信息 |
| PEdorAEPrintBL.java | 投保人变更批单打印 |

## 前端页面（ui/bq/）

| 文件 | 用途 |
|------|------|
| BqQueryAE.jsp / BqQueryAEInit.jsp / BqQueryAEInput.jsp | 投保人变更查询/录入系列页面（3 个文件） |
| PEdorTypeAE.jsp | 变更投保人 Frameset 外壳（框架布局） |
| PEdorTypeAEInit.jsp | 界面初始化 |
| PEdorTypeAEInput.jsp | 明细录入页面 |
| PEdorTypeAESubmit.jsp | 表单提交处理页面 |
| PEdorTypeAE.js | 客户端逻辑：新旧投保人信息录入与校验、银行账号/证件校验、保存提交等（约 9500 行） |
| PEdorTypeAEIpmi.js / PEdorTypeAEIpmiInit.jsp / PEdorTypeAEIpmiInput.jsp / PEdorTypeAEIpmiSubmit.jsp | Ipmi 渠道版本页面（4 个文件，功能同上） |

## SQL 配置（java/SqlInfo/bq/）

| 文件 | 用途 |
|------|------|
| PEdorTypeAE.properties | AE 录入页面 SQL（PEdorTypeAE.js 引用 bq.PEdorTypeAE） |
| PEdorTypeAEIpmi.properties | Ipmi 渠道页面 SQL（PEdorTypeAEIpmi.js 引用 bq.PEdorTypeAEIpmi） |
| newbq/bq/PEdorTypeAESql.properties | 新版 SQL 资源（PEdorTypeAE.js 中部分 SQL 引用 newbq.bq.PEdorTypeAESql） |