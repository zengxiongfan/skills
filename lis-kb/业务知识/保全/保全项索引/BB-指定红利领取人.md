---
title: 保全项文件索引 BB 指定红利领取人
domain: 保全
type: 文件索引
tags: [保全项, BB, 指定红利领取人, 源码索引]
related_codes: [BB]
summary: 保全项 BB（指定红利领取人）的后端 Java、前端页面、SQL 配置文件清单
updated: 2026-09-23
---
# 保全项文件索引：BB-变更红利指定领取人

保全项 BB（BQoption 码表 CODE=38）＝变更红利指定领取人。变更保单红利指定领取人，支持自然人与金融机构（信托）两类领取对象（POSA-22783 信托综合需求）。

路径均相对**保全源码根**（源码根的唯一配置见 lis-kb 技能「系统术语速查表」）。`ui/bqs/` 下同名旧版页面不在此列。

## 后端 Java（java/com/sinosoft/lis/bq/）

| 文件 | 用途 |
|------|------|
| PEdorBBDetailBL.java | 明细保存业务处理核心：保存变更明细（收件日/申请日、新领取人客户号 CHECKGRADE、变更原因/客户类型/客户名称备用字段），金融机构（信托）信息落库 |
| PEdorBBDetailBLF.java | 同功能变体（实现 EdorDetail 接口） |
| PEdorBBConfirmBL.java | 保全确认类（实现 EdorConfirm 接口） |
| PEdorBBPrintBL.java | 变更红利指定领取人批单打印 |

## 前端页面（ui/bq/）

| 文件 | 用途 |
|------|------|
| BqQueryBB.jsp / BqQueryBBInit.jsp / BqQueryBBInput.jsp | 变更红利指定领取人查询/录入系列页面（3 个文件，BqQueryBBInit/Input 引用 PEdorTypeBB 资源） |
| PEdorTypeBB.jsp | Frameset 外壳（框架布局） |
| PEdorTypeBBInit.jsp | 界面初始化 |
| PEdorTypeBBInput.jsp | 明细录入页面 |
| PEdorTypeBBSubmit.jsp | 表单提交处理页面（busiName=EdorDetailUI，走 EdorDetailUI 公共提交链） |
| PEdorTypeBBSubmit1.jsp | 表单提交处理页面：组装变更原因、新领取客户类型/客户号/名称、金融机构信托专户与相关人信息（LPPolicyPayeeTrustRelaInfoSet）等参数后提交，返回处理结果 |
| PEdorTypeBB.js | 客户端逻辑：录入校验、保存提交（saveEdorTypeBB）、提交后结果处理与列表刷新 |

## SQL 配置（java/SqlInfo/bq/）

| 文件 | 用途 |
|------|------|
| PEdorTypeBBInputSql1.properties | BB 录入/校验 SQL（PEdorTypeBB.js 引用 bq.PEdorTypeBBInputSql1，含 17 条 SQL：原红利领取人/投保人信息查询、资料完整性校验、信托机构/专户信息查询等） |
| PEdorTypeBBInputSql.properties | 疑似废弃（未见任何页面/代码引用） |