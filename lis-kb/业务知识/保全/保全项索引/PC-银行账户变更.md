---
title: 保全项文件索引 PC 银行账户变更
domain: 保全
type: 文件索引
tags: [保全项, PC, 银行账户变更, 源码索引]
related_codes: [PC]
summary: 保全项 PC（变更银行账号）的后端 Java、前端页面、SQL 配置文件清单，支持投保人/生存受益人/红利领取人三类角色
updated: 2026-09-23
---
# 保全项文件索引：PC-银行账户变更

保全项 PC（BQoption 码表 CODE=3）＝变更银行账号（交费形式变更）。变更保单的交费/领取银行账号，支持投保人（Appnt）、生存类保险金受益人（SC）、指定红利领取人（HL）三类角色的账户变更。

路径均相对**保全源码根**（源码根的唯一配置见 lis-kb 技能「系统术语速查表」）。`ui/bqs/` 下同名旧版页面不在此列。

## 后端 Java（java/com/sinosoft/lis/bq/）

| 文件 | 用途 |
|------|------|
| PEdorPCDetailBL.java | PC 明细保存业务处理核心：接收页面数据、校验（账户变更/缴费渠道变更/特殊规则、SC/HL 角色校验等）、组装提交并落库（含 POSA-22783 角色账户变更、信托校验、副卡删除、受托支付等逻辑） |
| PEdorPCDetailBLF.java | 同功能变体（实现 EdorDetail 接口），交费形式变更明细保存 |
| PEdorPCDetailUI.java | 前端受理入口（UI 层），统一接收前端请求并转发业务处理 |
| PEdorPCDetailCommon.java | PC 公共逻辑：账户/渠道/盘片规则判断等共用方法 |
| PEdorPCConfirmBL.java | 保全确认类（实现 EdorConfirm 接口）：确认时处理交费形式/账户变更业务并更新变更日志 |
| PEdorPCPrintBL.java | 交费信息变更（PC）批单打印 |

## 前端页面（ui/bq/）

| 文件 | 用途 |
|------|------|
| BqQueryPC.jsp | 变更银行账号查询/录入 Frameset 外壳（框架布局） |
| BqQueryPCInit.jsp | 页面初始化脚本：初始化投保人/生存受益人/指定红利领取人/原账号列表，数据回显、银保信实名认证查询 |
| BqQueryPCInput.jsp | 录入页面主体：页面框架与控件，录入新账号信息，包含 BqQueryPCInit.jsp |
| BqQueryPC.js | BqQueryPC 系列客户端逻辑（被 BqQueryPCInput.jsp 引用） |
| PEdorTypePC.jsp | 变更银行账号编辑录入 Frameset 外壳 |
| PEdorTypePCInit.jsp | 操作界面初始化：初始化各信息 grid、默认选中投保人行、恢复 SC/HL 上次保存角色等 |
| PEdorTypePCInput.jsp | 明细录入页面 |
| PEdorTypePCSubmit.jsp | 表单提交处理页面 |
| PEdorTypePC.js | 客户端逻辑：收件日/证件校验、保存提交、账号变更规则判断、翻页等（约 3800 行） |
| PEdorTypePCCommon.js | PC 公共前端逻辑（校验/规则） |
| CSBqQueryPC.js / CSBqQueryPC.jsp / CSBqQueryPCInit.jsp / CSBqQueryPCInput.jsp | CS 渠道版本页面（4 个文件，功能同上） |
| PCSEdorTypePC.js / PCSEdorTypePC.jsp / PCSEdorTypePCInit.jsp / PCSEdorTypePCInput.jsp / PCSEdorTypePCSubmit.jsp | PCS 渠道版本页面（5 个文件，功能同上） |

## SQL 配置（java/SqlInfo/bq/）

| 文件 | 用途 |
|------|------|
| PEdorTypePCInputSql.properties | PC 录入页面 SQL（BqQueryPC.js、PEdorTypePC.js 引用 bq.PEdorTypePCInputSql） |
| PEdorTypePCCommonSql.properties | PC 公共 SQL（PEdorTypePCCommon.js 引用 bq.PEdorTypePCCommonSql） |
| PCSEdorTypePC.properties | PCS 渠道页面 SQL（PCSEdorTypePC.js 引用 bq.PCSEdorTypePC） |
| PEdorTypePCnputSql.properties | 疑似废弃（文件名拼写错误，未见任何引用） |