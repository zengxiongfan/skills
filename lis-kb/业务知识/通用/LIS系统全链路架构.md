---
title: LIS 系统全链路架构
domain: 通用
type: 架构
tags: [架构, 全链路, JSP, Servlet, 分层, 开发规范]
related_tables: [LDMENU]
summary: LIS 系统 10 层架构总览、以保全初核为例的全链路详解、三条数据流转路径、核心设计模式、开发规范与 FAQ
updated: 2026-09-23
---
# LIS (POSA) 系统全链路架构

> 本文档通过"保全初核"(WFEdorApp) 功能的全链路追踪，梳理 LIS 系统的整体架构设计、代码分层、数据流转和开发规范，便于 AI 快速理解并参与开发。

---

## 一、架构总览

LIS 系统（POSA 保全子系统）采用经典的 **JSP + Servlet + JavaBean + DB** 分层架构，不依赖 Struts/Spring MVC 等框架。请求从菜单配置表开始，依次经过 JSP、JS、SaveJSP、Java UI、Java BL、DB 等层次。

### 架构分层图

```
┌──────────────────────────────────────────────────────────────┐
│  1. 菜单配置 (ICIS_PRD.LDMENU)                                │
│     NODECODE → RUNSCRIPT(指向 JSP)                             │
├──────────────────────────────────────────────────────────────┤
│  2. 表示层 - JSP (ui/)                                        │
│     XXInput.jsp  (入口，加载Init.jsp + .js)                    │
│     XXInit.jsp   (初始化逻辑，包括在Input.jsp中)                │
│     XXSave.jsp   (表单提交处理，调用Java后端)                   │
│     XXImageCopy.jsp 等辅助页面                                  │
├──────────────────────────────────────────────────────────────┤
│  3. 客户端逻辑 - JavaScript (ui/)                              │
│     XX.js         (查询、校验、提交、回调)                      │
│     使用 SqlClass 直接执行SQL查询                               │
├──────────────────────────────────────────────────────────────┤
│  4. SQL 属性文件 (java/SqlInfo/)                               │
│     XX.properties  - SQL 外部化配置文件                        │
│     通过 SqlClass.setResourceName("路径") 引用                  │
├──────────────────────────────────────────────────────────────┤
│  5. 服务路由层 - BusinessDelegate                              │
│     BusinessDelegate.submitData(VData, operate, "beanName")    │
│     根据 beanName 反射/查找对应的 UI.java 类                    │
├──────────────────────────────────────────────────────────────┤
│  6. 业务控制层 - UI.java (com.sinosoft.lis.*)                 │
│     XXUI.java     - 薄控制器，校验输入，委托给 BL              │
│     实现 BusinessService 接口                                  │
├──────────────────────────────────────────────────────────────┤
│  7. 业务逻辑层 - BL.java (com.sinosoft.lis.*)                  │
│     XXBL.java     - 核心业务逻辑，数据处理                     │
│     使用 MMap 批量提交数据库操作                                │
├──────────────────────────────────────────────────────────────┤
│  8. 数据映射层 - Schema / DB                                   │
│     XXSchema.java - 表结构映射 (java_schema/)                  │
│     XXDB.java     - 数据库访问对象 (java_schema/)              │
│     字段类型：String(CHAR)、Date、double(金额)                  │
├──────────────────────────────────────────────────────────────┤
│  9. 工作流引擎 (java_other/)                                   │
│     WorkFlowUI/BL - 任务分发、活动节点管理                     │
├──────────────────────────────────────────────────────────────┤
│  10. 公共组件 (com.sinosoft.lis.helper)                       │
│      PubFun / PubFun1 - 工具函数                               │
│      GlobalInput     - 全局会话信息(操作员、机构)              │
│      VData / TransferData - 数据容器                           │
│      MMap            - 批量数据库操作容器                      │
└──────────────────────────────────────────────────────────────┘
```

---

## 二、全链路详解（以"保全初核"为例）

### 2.1 菜单配置 → JSP 入口

**配置表**: `ICIS_PRD.LDMENU`

| 字段 | 值 | 说明 |
|------|-----|------|
| NODECODE | 8073 | 菜单节点编号 |
| PARENTNODECODE | 1014 | 父节点（1014=保全工作流菜单） |
| NODENAME | 保全初核 | 菜单显示名称 |
| RUNSCRIPT | `../bq/WFEdorAppInput.jsp` | 点击菜单后跳转的 JSP |
| NODEORDER | 21 | 排序 |
| SOURCEMODULE | POS | 所属模块 |

**关键点**: 菜单配置直接映射到 JSP 文件路径，没有经过任何 URL 路由框架。

### 2.2 JSP 层

#### 入口 JSP: `ui/bq/WFEdorAppInput.jsp`

```html
<body onload="initForm();">
  <form action="./WFEdorAppSave.jsp" method=post name=fm target="fraSubmit">
    <!-- 页面控件：任务统计信息、查询条件、按钮 -->
    <!-- 隐藏域：MissionID, SubMissionID, ActivityID, EdorAcceptNo -->
  </form>
  <iframe id="fraSubmit" name="fraSubmit" style='display:none'></iframe>
  <!-- 包含初始化JSP和JS -->
  <%@include file="WFEdorAppInit.jsp"%>
  <SCRIPT src="WFEdorApp.js"></SCRIPT>
</body>
```

**职责**: 
- 加载页面布局
- 包含初始化 JSP (`WFEdorAppInit.jsp`)
- 加载 JavaScript (`WFEdorApp.js`)
- 表单提交到 Save JSP 处理
- 通过 `<iframe>` 实现异步表单提交

#### 初始化 JSP: `ui/bq/WFEdorAppInit.jsp`

**关键函数**:
- `initForm()` — 页面入口初始化
- `initWFEdorAppPool()` — 初始化工作池组件（共享池 + 个人池）
- `initEdorItemGrid()` — 初始化查询条件网格
- `initSetColor()` — 初始化行颜色（按超期天数着色）

**工作池配置**:
- `functionId: "10020001"` — 功能ID，用于 SQL 查询过滤活动节点
- `public` — 共享工作池（公共任务池）
- `private` — 个人工作池（我的任务）
- 使用 jQuery 插件 `.workpool(config)` 渲染

### 2.3 JavaScript 层

#### 主 JS: `ui/bq/WFEdorApp.js`

**核心函数**:

| 函数 | 作用 | 调用方式 |
|------|------|----------|
| `initForm()` | 页面初始化入口 | `onload` |
| `queryconent()` | 按保单号/投保人等条件查询 | 点击"查询"按钮 |
| `easyQueryClickAll()` | 查询共享工作池 | 初始化时调用 |
| `applyMission()` | 从共享池申请任务 | 点击任务行 |
| `apply()` | 新建案件 | 点击"新建案件"按钮 |
| `GoToBusiDeal()` | 打开待处理任务 | 双击个人池任务 |
| `afterSubmit()` | 提交完成后回调 | Save JSP 回调 |

**${POSATOCIISUSER}**: 这是 JS 中的动态变量，运行时替换为实际数据库用户前缀（如 `ICIS_PRD.`）

### 2.4 SQL 属性文件

#### 旧版: `java/SqlInfo/bq/WFEdorApp.properties`
#### 新版: `java/SqlInfo/newbq/bq/WFEdorAppSql.properties`

```properties
# 格式
SqlId=SELECT ... FROM ... WHERE ...
```

JS 中通过 `SqlClass` 引用：
```javascript
var mySql = new SqlClass();
mySql.setResourceName("bq.WFEdorApp");     // 对应 java/SqlInfo/bq/WFEdorApp.properties
mySql.setResourceName("newbq.bq.WFEdorAppSql");  // 对应 java/SqlInfo/newbq/bq/WFEdorAppSql.properties
mySql.setSqlId("WFEdorAppSql5");            // SQL ID
mySql.addSubPara(value);                    // 填入参数 #{value}
var sql = mySql.getString();                // 获取完整 SQL
var result = easyExecSql(sql);              // 执行查询
```

**设计意图**: 前端 JS 可以直接执行 SQL 查询（轻量级），无需每次都经过 Java 后端。

**重要 SQL ID 参考**:

| SQL ID | 用途 |
|--------|------|
| WFEdorAppSql4 | 获取初核/复核/审批待办计数 |
| WFEdorAppSql5 | 查询共享工作池 |
| WFEdorAppSql18 | 查询个人工作池 |
| WFEdorAppSql7 | 新建案件后查找 MissionID |
| WFEdorAppSql26 | 查询用户业务等级权限 |
| WFEdorAppSql30 | 查询特殊业务标记 |

### 2.5 Save JSP — 表单提交处理

#### 新建案件: `ui/bq/WFEdorNoscanAppSave.jsp`

**流程**:
1. 创建受理号 (`PubFun1.createMaxNo("EdorAcceptNo", ...)`)
2. 封装 `TransferData`（保单号、受理号、业务类型、操作员等）
3. 调用 `DealPolicyInfoCommon.submitData()` — 保单抄单处理
4. 调用 `BusinessDelegate.submitData()` → `WorkFlowUI` — 创建工作流
5. 调用 `BusinessDelegate.submitData()` → `PEdorApplyAppBL` — 插入 `LPEdorApp`
6. 成功后调用前端 `afterSubmit()` 回调

#### 申请任务: `ui/bq/MissionApply.jsp`

**流程**:
1. 检查并发锁（`PubConcurrencyLockUI`）
2. 调用 `BusinessDelegate.submitData()` → `cbcheckUWApplyUI`
3. 释放并发锁

### 2.6 BusinessDelegate — 服务路由层

**调用方式**:
```java
BusinessDelegate tBusinessDelegate = BusinessDelegate.getBusinessDelegate();
tBusinessDelegate.submitData(tVData, operate, "beanName");
```

`beanName` 是 UI 类的标识名（如 `"WorkFlowUI"`、`"UWApplyUI"`、`"PEdorApplyAppBL"`），BusinessDelegate 通过内部映射找到对应的类并调用其 `submitData` 方法。

**数据容器**:
- `VData` — 通用数据向量，可以存储任意对象
- `TransferData` — 键值对数据传输对象
- `GlobalInput` — 全局会话信息（Operator, ManageCom, ComCode）

### 2.7 Java UI 层

#### 示例: `java/com/sinosoft/lis/bq/PEdorAppMainUI.java`

```java
public class PEdorAppMainUI {
    private CErrors mErrors = new CErrors();  // 错误处理
    private VData mResult = new VData();      // 结果容器

    public boolean submitData(VData cInputData, String cOperate) {
        PEdorAppMainBL tBL = new PEdorAppMainBL();
        if (!tBL.submitData(cInputData, cOperate)) {
            CError.buildErr(this, "处理失败", tBL.getErrors());
            return false;
        }
        mResult = tBL.getResult();
        return true;
    }

    public VData getResult() { return mResult; }
    public CErrors getErrors() { return mErrors; }
}
```

**UI 层职责**:
- 实现 `BusinessService` 接口（`submitData`/`getResult`/`getErrors`）
- 从 `VData` 中提取输入数据
- 实例化对应的 BL 类并委托处理
- 传递错误信息
- **不包含业务逻辑**

### 2.8 Java BL 层

#### 示例: `java/com/sinosoft/lis/bq/PEdorAppMainBL.java`

```java
public class PEdorAppMainBL {
    private CErrors mErrors = new CErrors();
    private VData mInputData;
    private VData mResult = new VData();
    private String mOperate;
    private LPEdorAppSchema mLPEdorAppSchema;  // Schema 对象
    private GlobalInput mGlobalInput;
    private MMap map = new MMap();              // 批量操作容器

    public boolean submitData(VData cInputData, String cOperate) {
        // 1. 获取输入数据
        if (!getInputData(mInputData)) return false;
        // 2. 校验数据
        if (!checkData()) return false;
        // 3. 业务处理
        if (cOperate.equals("INSERT||EDORAPP")) {
            if (!dealData()) return false;
        }
        // 4. 准备输出
        if (!prepareOutputData()) return false;
        return true;
    }
}
```

**BL 层职责**:
- `getInputData()` — 从 VData 提取 Schema 对象和全局信息
- `checkData()` — 业务校验（保单有效性、权限等）
- `dealData()` — 核心业务处理，填充 Schema 对象
- `prepareOutputData()` — 将 Schema + MMap 放入 VData 返回

**MMap 机制**: BL 层将数据库操作（INSERT/UPDATE/DELETE）累积到 `MMap` 中，最后统一提交，类似工作单元（Unit of Work）模式。

### 2.9 Schema / DB 层

**Schema**: `java_schema/com/sinosoft/lis/schema/LPEdorAppSchema.java`
- 对应数据库表 `LPEdorApp`（保全申请表）
- 每个字段有 getter/setter
- 字段类型：`String`(CHAR/VARCHAR)、`Date`、`double`(金额)

**DB**: `java_schema/com/sinosoft/lis/db/LPEdorAppDB.java`
- 数据库访问对象
- `query()`/`insert()`/`update()`/`delete()` 方法
- BL 层通常不直接使用 DB 类，而是通过 MMap 统一提交

---

## 三、核心数据流转路径

### 路径一：新建案件

```
用户点击"新建案件"
    ↓
WFEdorApp.js → apply()
    ├─ 前端校验（保单号、请求类型、业务等级）
    ├─ 检查保单状态/重复
    └─ fm.submit() → WFEdorNoscanAppSave.jsp
                            ↓
                WFEdorNoscanAppSave.jsp
                    ├─ 创建受理号 (EdorAcceptNo)
                    ├─ DealPolicyInfoCommon.submitData() → 抄单
                    ├─ BusinessDelegate → WorkFlowUI → WorkFlowBL → 创建工作流任务
                    ├─ BusinessDelegate → PEdorApplyAppBL → 写入LPEdorApp
                    └─ afterSubmit("Succ", ...) → JS回调
                            ↓
                WFEdorApp.js → afterSubmit()
                    ├─ 查询新创建的 MissionID/SubMissionID
                    ├─ 打开 BQApplyInfoFrame.jsp (保单信息)
                    └─ 打开 pedorframe.jsp + pedoritem.jsp (保全项目)
```

### 路径二：申请任务（从共享池领取）

```
用户从共享池选择一个任务，点击"申请"
    ↓
WFEdorApp.js → applyMission()
    ├─ 校验权限（选项权限、初核≠复核、影像锁、业务等级）
    └─ fm.submit() → MissionApply.jsp
                            ↓
                    MissionApply.jsp
                        ├─ PubConcurrencyLockUI → 加锁
                        ├─ BusinessDelegate → cbcheckUWApplyUI → UWApplyUI → UWApplyBL
                        └─ PubConcurrencyLockUI → 解锁
                            ↓
                    afterSubmit("Succ", ...) → 刷新工作池
```

### 路径三：处理任务（从个人池打开）

```
用户双击个人池中的任务
    ↓
WFEdorApp.js → GoToBusiDeal()
    └─ OpenWindowNew("BQApplyInfoFrame.jsp?EdorAcceptNo=...")
    └─ OpenWindowNew("pedorframe.jsp?Interface=pedoritem.jsp&...")
                            ↓
                    BQApplyInfoFrame.jsp   pedorframe.jsp
                    (保单信息展示)         (保全项目编辑)
                            ↓
                    用户完成编辑后提交
                            ↓
                    pedoritem.jsp → Save → PEdorAppItemUI → PEdorAppItemBL
```

---

## 四、项目目录结构

```
保全源码根\
├── ui/                           # 前端代码
│   ├── bq/                       # 保全业务 JSP/JS
│   │   ├── WFEdorAppInput.jsp    # 保全初核入口
│   │   ├── WFEdorAppInit.jsp     # 保全初核初始化
│   │   ├── WFEdorApp.js          # 保全初核 JS
│   │   ├── WFEdorNoscanAppSave.jsp # 新建案件提交
│   │   ├── WFEdorApproveInput.jsp  # 保全审批入口
│   │   ├── WFEdorApproveInit.jsp   # 保全审批初始化
│   │   ├── WFEdorApprove.js        # 保全审批 JS
│   │   ├── WFEdorApproveSave.jsp   # 审批申请提交
│   │   └── MissionApply.jsp        # 工作流任务申请
│   ├── common/                   # 公共组件
│   │   ├── javascript/           # 公共 JS (jQuery, Common.js 等)
│   │   ├── css/                  # 样式
│   │   └── jsp/                  # 公共 JSP (UsrCheck, AccessCheck 等)
│   ├── cs/                       # 电话服务中心
│   ├── sys/                      # 系统功能
│   └── WEB-INF/
│       └── web.xml               # 应用部署描述符
│
├── java/                         # Java 源代码
│   └── com/sinosoft/
│       ├── lis/
│       │   ├── bq/               # 保全业务 (核心)
│       │   │   ├── PEdorAppMainUI.java    # 申请主控 UI
│       │   │   ├── PEdorAppMainBL.java    # 申请主控 BL
│       │   │   ├── PEdorApproveBL.java    # 审批 BL
│       │   │   ├── PEdorAppItemUI.java    # 保全项目 UI
│       │   │   ├── PEdorAppItemBL.java    # 保全项目 BL
│       │   │   ├── PEdorAppAcceptUI.java  # 受理 UI
│       │   │   └── ...                    # 数十个 UI/BL 对
│       │   ├── cbcheck/          # 核保/审批
│       │   │   ├── UWApplyUI.java
│       │   │   └── UWApplyBL.java
│       │   ├── sys/              # 系统功能
│       │   ├── authority/        # 权限管理
│       │   ├── helper/           # 公共帮助类
│       │   │   ├── MMap.java     # 批量数据库操作
│       │   │   ├── PubFun.java   # 公共函数
│       │   │   └── GlobalInput   # 全局输入对象
│       │   ├── workflowmanage/   # 工作流管理
│       │   └── ...               # 其他子包
│       ├── service/              # 服务层
│       │   └── BusinessClient.java
│       └── webservice/           # Web Service 接口
│
├── java_schema/                  # Schema + DB 自动生成代码
│   └── com/sinosoft/lis/
│       ├── schema/               # 表映射 (LPEdorAppSchema.java)
│       └── db/                   # 数据库访问 (LPEdorAppDB.java)
│
├── java_other/                   # 其他模块
│   └── com/sinosoft/
│       ├── workflowengine/       # 工作流引擎
│       │   ├── WorkFlowUI.java
│       │   └── WorkFlowBL.java
│       ├── print/                # 打印
│       └── report/               # 报表
│
├── java/SqlInfo/                 # SQL 属性文件
│   ├── bq/                       # 保全 SQL
│   │   ├── WFEdorApp.properties
│   │   └── WFEdorNoScanAppSql.properties
│   └── newbq/bq/                 # 新版安全改造 SQL
│       └── WFEdorAppSql.properties
│
└── AI_LIS系统上下文构建/          # 领域知识文档
    ├── 保全/                      # 保全相关资料
    └── 通用/                      # 通用资料
        ├── 通用开发规范.md
        ├── 保单信息数据结构.md
        └── LIS系统全链路架构.md    # ← 本文档
```

---

## 五、核心设计模式

### 5.1 UI/BL 分层模式

**规则**: 每个业务功能对应一对 UI/BL 类。

```
XXUI.java (薄控制器)              XXBL.java (业务逻辑)
    │                                   │
    ├─ submitData(VData, String)         ├─ getInputData()
    ├─ getResult() → VData              ├─ checkData()
    ├─ getErrors() → CErrors            ├─ dealData()
    └─ new XXBL().submitData()          └─ prepareOutputData()
```

### 5.2 MMap 批量操作模式

BL 层不直接操作数据库，而是将所有增删改操作放入 `MMap`：

```java
MMap map = new MMap();
map.put(schema, "INSERT");     // 插入
map.put(schema, "UPDATE");     // 更新
map.put(schema, "DELETE");     // 删除
mResult.add(map);              // 放入结果容器
```

框架层统一提交 MMap 中的操作，保证事务一致性。

### 5.3 BusinessDelegate 服务路由

```java
BusinessDelegate.getBusinessDelegate()
    .submitData(VData, operate, "beanName");
```

- `beanName` 是类的逻辑名称（如 `"WorkFlowUI"`、`"UWApplyUI"`）
- 内部通过反射或映射查找对应的 UI 类
- 调用该类的 `submitData` 方法

### 5.4 前端 SQL 直查模式

JS 层可以直接执行 SQL 查询数据库：
```javascript
var mySql = new SqlClass();
mySql.setResourceName("bq.WFEdorApp");   // 指定 properties 文件
mySql.setSqlId("WFEdorAppSql5");         // 指定 SQL ID
mySql.addSubPara(value);                  // 填充参数
var sql = mySql.getString();              // 汇编完整 SQL
var result = easyExecSql(sql);            // 执行查询
```

**SQL 参数替换规则**:
- `#{value}` → addSubPara 传入的值
- `${POSATOCIISUSER}` → 运行时替换为数据库用户前缀（如 `ICIS_PRD.`）
- `${PosaToCiisUser}` → 同上，保全→核心的跨库访问前缀

### 5.5 工作池组件 (workpool)

JSP 页面通过 jQuery 插件 `.workpool(config)` 渲染任务池：

```javascript
jQuery("#elementId").workpool({
    functionId: "10020001",        // 功能ID
    public: {                       // 共享池配置
        queryTitle: "查询条件",
        resultTitle: "共享工作池",
        result: {
            selBoxEventFuncName: "applyMission",  // 点击行触发函数
            condition: { ... },                    // SQL WHERE 条件
            arrayInfo: { col: { ... } }            // 列定义
        }
    },
    private: {                      // 个人池配置
        resultTitle: "我的任务",
        result: {
            selBoxEventFuncName: "GoToBusiDeal",   // 双击行触发函数
            ...
        }
    }
});
```

### 5.6 工作流引擎

工作流（Workflow）是本系统的核心概念：
- **功能ID** (`functionId`)：标识一组业务功能（如 `10020001`=初核，`10020006`=审批）
- **活动ID** (`ActivityID`)：标识工作流中的一个节点（如 `0000000001`=初核申请，`0000000007`=审批）
- **任务ID** (`MissionID`)：每个工作流实例的唯一标识
- **子任务ID** (`SubMissionID`)：任务下的子任务标识

**任务状态流转**:
```
新建案件 → 初核申请 → 初核 → 复核 → 审批 → 结案
                    ↑        ↑      ↑
                 共享池    共享池   共享池
                 (申请分配)  (申请分配) (申请分配)
```

---

## 六、代码开发规范

### 6.1 文件命名规范

| 文件类型 | 命名规则 | 示例 |
|----------|----------|------|
| 入口 JSP | `XXInput.jsp` | `WFEdorAppInput.jsp` |
| 初始化 JSP | `XXInit.jsp` | `WFEdorAppInit.jsp` |
| 提交 JSP | `XXSave.jsp` | `WFEdorNoscanAppSave.jsp` |
| JavaScript | `XX.js` | `WFEdorApp.js` |
| Java UI | `XXUI.java` | `PEdorAppMainUI.java` |
| Java BL | `XXBL.java` | `PEdorAppMainBL.java` |
| Schema | `XXSchema.java` | `LPEdorAppSchema.java` |
| DB | `XXDB.java` | `LPEdorAppDB.java` |
| SQL Properties | `XX.properties` | `WFEdorApp.properties` |

### 6.2 Java 包命名

| 包路径 | 功能域 |
|--------|--------|
| `com.sinosoft.lis.bq` | 保全业务 (核心) |
| `com.sinosoft.lis.cbcheck` | 核保/审批 |
| `com.sinosoft.lis.sys` | 系统功能/查询 |
| `com.sinosoft.lis.authority` | 权限管理 |
| `com.sinosoft.lis.workflowmanage` | 工作流配置 |
| `com.sinosoft.lis.helper` | 公共工具类 |
| `com.sinosoft.lis.logmanage` | 日志管理 |
| `com.sinosoft.lis.taskservice` | 定时任务 |
| `com.sinosoft.workflowengine` | 工作流引擎 |
| `com.sinosoft.service` | 服务路由 |
| `com.sinosoft.webservice` | 外部接口 |

### 6.3 异常处理规范

每个 UI/BL 类都包含：
```java
private CErrors mErrors = new CErrors();
```
错误处理模式：
```java
if (error) {
    CError tError = new CError();
    tError.moduleName = "ClassName";
    tError.functionName = "methodName";
    tError.errorMessage = "错误描述";
    this.mErrors.addOneError(tError);
    return false;
}
```

### 6.4 业务编号生成

使用 `PubFun1.createMaxNo("序列名称", 限制条件)` 生成业务编号：
- `EdorAcceptNo` — 保全受理号
- 格式由序列模板定义

### 6.5 SQL 属性文件规范

```properties
# 文件位置: java/SqlInfo/{模块}/{文件名}.properties
# 旧版: java/SqlInfo/bq/WFEdorApp.properties
# 新版: java/SqlInfo/newbq/bq/WFEdorAppSql.properties (安全改造后)

SqlId=SELECT ... FROM ${POSATOCIISUSER}表名 WHERE 条件
     AND 字段 = '#{value}'    -- #{value} 会被 addSubPara 替换
```

**引用方式**:
- 旧版: `mySql.setResourceName("bq.WFEdorApp")`
- 新版: `mySql.setResourceName("newbq.bq.WFEdorAppSql")`

### 6.6 前端调用后端的方式

前端 JS 有三种方式与后端交互：

1. **表单提交 (`fm.submit()`)**: Save JSP → BusinessDelegate → Java 后端，适合 CRUD
2. **SQL 直查 (`easyExecSql()`)**: 通过 SqlClass 直接执行 SQL，适合查询
3. **AJAX (`$.ajax()`)**: 异步调用 JSP 页面，适合轻量操作

---

## 七、相关表结构简述

### 7.1 保全核心表

| 表名 | 别名 | 说明 |
|------|------|------|
| `LPEdorApp` | 保全申请表 | 保全案件主表，记录受理号、状态、操作员 |
| `LPEdorItem` | 保全项目表 | 保全申请的具体变更项目 |
| `LPEdorMain` | 保全主表 | 保全操作主记录 |
| `LPEdorRequest` | 保全请求表 | 请求类型、来源系统 |
| `LWEdorMission` | 工作流任务表 | 工作流任务/活动实例 |
| `LBEdorMission` | 业务任务表 | 业务级任务记录 |
| `LPEdorGradeOfService` | 业务等级表 | 案件业务等级（审计用） |

### 7.2 核心字段映射 (LPEdorApp)

| Schema 字段 | 表字段 | 说明 |
|-------------|--------|------|
| `EdorAcceptNo` | 保全受理号 | 主键 |
| `EdorState` | 状态 | 1=新建, 2=受理中, ... |
| `ContNo` | 保单号 | 关联保单 |
| `Operator` | 操作员 | 创建人 |
| `ManageCom` | 管理机构 | 所属机构 |
| `MakeDate` | 创建日期 | |
| `MakeTime` | 创建时间 | |

---

## 八、开发 FAQ

### Q1: 如何添加一个新的保全功能？

1. 在 `ICIS_PRD.LDMENU` 中添加菜单记录，`RUNSCRIPT` 指向新的 Input JSP
2. 创建 `XXInput.jsp`（入口页面）+ `XXInit.jsp`（初始化）
3. 创建 `XX.js`（客户端逻辑）
4. 创建 `XXSave.jsp`（表单提交处理）
5. 创建 `XXUI.java` 和 `XXBL.java`（业务逻辑）
6. 在 `java/SqlInfo/` 下添加 SQL properties 文件
7. 如果需要工作流，配置工作流引擎的活动节点

### Q2: Save JSP 和 UI.java 的关系是什么？

- Save JSP 是表单提交的**接收端**，负责从 request 获取参数、组装 VData、调用 BusinessDelegate
- UI.java 是业务**控制端**，负责解析 VData、委托 BL 处理、返回结果
- Save JSP 通过 `BusinessDelegate.submitData(VData, operate, "beanName")` 调用 UI.java

### Q3: 什么时候用 SQL 直查，什么时候用 Java BL？

- **SQL 直查**: 简单查询（工作池列表、计数、简单校验），特点是 SQL 逻辑直接写在 properties 文件中
- **Java BL**: 复杂的业务逻辑（创建案件、审批处理、数据校验），需要事务和多表操作时

### Q4: 新旧两套 SQL properties 文件的区别？

- **旧版** (`java/SqlInfo/bq/`): SQL 直接硬编码在 properties 中
- **新版** (`java/SqlInfo/newbq/`): 这是安全改造项目后迁移的版本，将原来写在 JS 中的明文 SQL 抽取到 properties 文件中。JSP/JS 中的硬编码 SQL 应逐步迁移到新的 properties 文件中。

### Q5: MMap 的作用是什么？

MMap 是一个批量操作容器，类似 Hibernate 的 Session 或 JDBC 的 Batch。BL 层将所有数据库操作（INSERT/UPDATE/DELETE）放入 MMap，由框架层统一提交和执行，确保事务一致性。一个 BL 方法中的多个数据库操作会通过 MMap 在同一个事务中完成。

---

> **最后更新**: 2026-07-15
> **依据代码**: POSA 保全子系统，以"保全初核"(WFEdorApp) 功能为分析样本
