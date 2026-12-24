# lis-ui Git 文件索引

本文件逐项说明当前 Git 跟踪文件的用途。目录路径均相对于本技能根目录，点击文件名可打开对应文件。

共 **41 个 Git 跟踪文件**，每个文件出现一次，包含本 README 自身。

技能保存可复用代码、经验、精炼验证摘要和代表性用例。截图、日志、完整会话、业务数据及生成库存保存在具体任务根目录，不属于技能文件索引。

增删文件或改变职责时，先在 `scripts/file_index.py` 补充用途，暂存增删项后执行：

```powershell
python scripts/file_index.py
python scripts/file_index.py --check
```

生成后检查并暂存 README。完整流程见 [持续维护规范](references/maintenance.md)。

## 入口、配置、用例与交互经验

| 文件 | 作用 |
| --- | --- |
| [.gitignore](<.gitignore>) | Git 忽略规则：排除缓存、凭据及不属于技能的原始运行产物。 |
| [README.md](<README.md>) | 本文件：逐个列出 Git 跟踪文件及用途，由 scripts/file_index.py 维护。 |
| [SKILL.md](<SKILL.md>) | 技能入口：适用范围、浏览器操作规则、源码分析方法和维护要求。 |
| [agents/openai.yaml](<agents/openai.yaml>) | 技能在客户端中的名称、简介和默认调用提示配置。 |
| [cases/release-smoke.json](<cases/release-smoke.json>) | 安装版冒烟场景：菜单、输入、代码框、日历、滚动及事件解释步骤。 |
| [docs/LIS核心系统操作技能介绍.html](<docs/LIS核心系统操作技能介绍.html>) | LIS-UI 简介：技能结构、操作指令和交互经验，单文件打开即可阅读。 |
| [references/cli.md](<references/cli.md>) | CLI 命令、结构化动作协议、参数和浏览器会话使用说明。 |
| [references/coverage.md](<references/coverage.md>) | 交互覆盖口径、验证状态、证据归档与验收说明。 |
| [references/interactions.md](<references/interactions.md>) | 当前可复用交互经验：菜单、代码框、日历、窗口、表格、文件及无扫描录入。 |
| [references/maintenance.md](<references/maintenance.md>) | 持续更新标准：资料归属、经验记录、证据检查和 Git 提交流程。 |
| [references/validation.md](<references/validation.md>) | 精炼的历史交互验证摘要和限制；不携带原始运行数据，不等于当前验收通过。 |
| [tests/test_browser_state.py](<tests/test_browser_state.py>) | 浏览器回归检查：普通表单登录与再次登录、菜单刷新、跨域框架、滑动视图、代码回填、HTML 消息和会话复用。 |
| [tests/test_environment.py](<tests/test_environment.py>) | 环境可移植性回归检查：无 KB、KB 失败/超时、核心业务域候选、路由审核和源码路径的显式配置。 |

## 业务经验（按业务域）

| 文件 | 作用 |
| --- | --- |
| [业务经验/README.md](<业务经验/README.md>) | 业务经验总索引：按出单、保全、理赔定位，渐进加载与运行后沉淀规则；独立于交互经验。 |
| [业务经验/保全/README.md](<业务经验/保全/README.md>) | 保全域轻量索引：公共流程与保全项的名称、别名、编码和实测范围。 |
| [业务经验/保全/保全项/CM-更正客户信息.md](<业务经验/保全/保全项/CM-更正客户信息.md>) | CM 保全项业务经验：基本信息变更、关联、同原客户号、保存及适用边界。 |
| [业务经验/保全/公共流程/新建-初核-复核.md](<业务经验/保全/公共流程/新建-初核-复核.md>) | 保全公共业务流程：新建、项目添加与录入、初核提交、复核及结案判断。 |
| [业务经验/出单/.gitkeep](<业务经验/出单/.gitkeep>) | 出单业务经验目录的既有占位文件。 |
| [业务经验/出单/README.md](<业务经验/出单/README.md>) | 出单域轻量索引：业务名称、菜单入口与实测范围。 |
| [业务经验/出单/人工核保.md](<业务经验/出单/人工核保.md>) | 人工核保业务经验：工作池与查询页两种进入、核保结论/流向、拒保原因显隐、弹窗与窗口复用。 |
| [业务经验/出单/保单查询与全量信息.md](<业务经验/出单/保单查询与全量信息.md>) | 保单查询业务经验：新单/核保/综合查询入口、证件号去掩码与审计、全量字段与险种回读。 |
| [业务经验/出单/承保菜单与工作池.md](<业务经验/出单/承保菜单与工作池.md>) | 出单域入口地图与工作池骨架：双池查询、翻页/全选、进入案件、空值与必填校验。 |
| [业务经验/出单/无扫描录入.md](<业务经验/出单/无扫描录入.md>) | 无扫描录入业务经验：非 TM 建案、分区保存、录入完毕、预览、提交与卡点处理。 |
| [业务经验/出单/续保单张抽档.md](<业务经验/出单/续保单张抽档.md>) | 出单续保业务经验：IPMI 单张抽档、页面回调、新年度记录和保费回读。 |
| [业务经验/理赔/.gitkeep](<业务经验/理赔/.gitkeep>) | 理赔业务经验目录占位，后续按实跑业务补充条目。 |

## 可复用运行源码与清单

| 文件 | 作用 |
| --- | --- |
| [scripts/coverage.json](<scripts/coverage.json>) | 可复用交互类型的历史经验清单；逐页面库存和本次通过证据属于具体任务。 |
| [scripts/coverage_registry.py](<scripts/coverage_registry.py>) | 在任务目录建立覆盖库存、记录原始证据并检查本次验证；可只读查看技能经验清单。 |
| [scripts/file_index.py](<scripts/file_index.py>) | 从 git ls-files 生成本 README，并检查文件清单与用途说明是否同步。 |
| [scripts/frame_observer.py](<scripts/frame_observer.py>) | 在各自来源上下文观察跨域框架，记录数字路径、可见性与视口裁剪状态。 |
| [scripts/frame_snapshot.js](<scripts/frame_snapshot.js>) | 读取控件定位、事件、表单目标、脚本和组件提示，隐藏密码字段值。 |
| [scripts/interaction_ops.py](<scripts/interaction_ops.py>) | 按实际字段映射核对代码回填，以及 My97 日历、MulLine 表格选行的操作封装。 |
| [scripts/lis_cli.py](<scripts/lis_cli.py>) | 操作助手 CLI 入口：无凭据启动、状态、菜单、普通表单操作及结构化动作转发。 |
| [scripts/lis_structure.py](<scripts/lis_structure.py>) | 从页面 MenuTree.nodes 提取业务编号、父子关系、名称与完整路由。 |
| [scripts/live_driver.py](<scripts/live_driver.py>) | 保持会话的 Playwright 驱动：打开页面即提供操作服务，按当前页面读取菜单并采集结果。 |
| [scripts/menu_scope.py](<scripts/menu_scope.py>) | 基于实时菜单路径和路由筛选 LIS 核心系统候选；KB 元数据仅在显式配置时作为可选辅助。 |
| [scripts/requirements.txt](<scripts/requirements.txt>) | 运行脚本所需的 Python 第三方依赖声明。 |
| [scripts/run_case.py](<scripts/run_case.py>) | 顺序执行 JSON 场景；遇失败停止并保留操作证据。 |
| [scripts/session_state.py](<scripts/session_state.py>) | 读取实际登录/菜单状态和 HTML 反馈消息，核验已有会话的部署与可见模式。 |
| [scripts/source_catalog.py](<scripts/source_catalog.py>) | 扫描出单页面及局部引用脚本，建立待实测的源码交互候选索引。 |
| [scripts/task_paths.py](<scripts/task_paths.py>) | 统一计算任务根目录及输出路径，拒绝把运行产物写入技能目录。 |
| [scripts/ui_observer.js](<scripts/ui_observer.js>) | 可选只读观测：按钮属性变化、独立计时心跳及页面异常；不修改业务控件。 |
