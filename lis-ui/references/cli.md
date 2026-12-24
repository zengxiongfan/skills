# CLI 使用协议

脚本位置为技能的 `scripts/`。启动只打开页面，不需要账号密码。登录就是普通表单填写和点击：

```powershell
python scripts/lis_cli.py start --headed    # 默认 UAT 或已有 LIS_URL。改用其它环境时选下行，二选一
python scripts/lis_cli.py start --headed --url '<入口网址>'
python scripts/lis_cli.py inspect
# 按当前页面实际控件填写；下例为已实测 LIS 登录页
python scripts/lis_cli.py fill '#UserCode2' '<账号>'
python scripts/lis_cli.py fill '#PWD2' '<密码>'
python scripts/lis_cli.py click '#logon'
python scripts/lis_cli.py status
python scripts/lis_cli.py menus '保单查询'
```

目标地址直接传给 `start --url`；启动与登录时不设置或组合任何环境变量，包括终端编码变量，也不把账号密码放入环境变量。`--url` 优先于已有 `LIS_URL`；不传时优先已有的非空 `LIS_URL`，否则使用 `https://icis-uat.test-cignacmb.com/indexlis.jsp`。`start` 返回时即可 `inspect/fill/click`，`login_required` 是正常的待登录状态；点击后检查页面反馈，`menu_ready` 表示菜单已出现。登录失败时按实际提示修改输入，不自动重试。账号、密码与其它表单字段使用同一套动作，无专用登录命令、环境凭据要求或终端提示。密码框的填写值在动作记录和返回中脱敏。菜单搜索和导航会读取当前页面菜单，重新登录后无需重启驱动。

复现按钮锁或定时器异常时，可在启动驱动时加 `--observe-ui`，在各文档加入只读观测器。通过指定框架的 `eval` 读取 `window.__lisUiProbe`，包含独立心跳、最近按钮属性变化和异常堆栈；不采集普通表单输入，也不解除控件禁用。它会额外运行一个每秒心跳，属于可选诊断仪表，可能影响时序，不能仅凭启用后未复现就宣称修复。

新进程动作包含 `startedAt/completedAt/durationSeconds`，页面异常包含时刻和堆栈。健康检查的 `activeAction` 可显示 UI 线程当前处理中的动作；它不代表浏览器或业务服务器的所有在途请求。旧驱动不会自动获得这些字段。浏览器组件回归可设置 `LIS_TEST_HEADED=1` 使用可见测试窗口。

常用命令：`status`、`menus <关键字>`、`menu <业务编号>`、`inspect`、`windows`、`snapshot`、`stop`。

`status.session.state=login_required` 表示实际回到登录页，`menu_ready` 只表示页面菜单可读，不保证后台登录令牌仍有效。`ready=true` 是驱动健康状态，缓存菜单数不是会话有效性的依据。`start` 不会默默复用另一个部署或把已有无头窗口说成可见。

`feedback` 读取当前及已关闭的 `MessagePage.jsp` 窗口，返回正文、`state`、窗口编号及可见确认按钮。`pending` 表示尚未出现确认控件，`feedback` 表示消息可读，`closed` 表示该窗口已关闭；这些都不替代业务结果判定。成功反馈也可能使用 `picture=C`。

控件命令：

```powershell
python scripts/lis_cli.py fill '#CustomerName' '测试'
python scripts/lis_cli.py select '#queryMode' '2'
python scripts/lis_cli.py check '#checkBox1' true
python scripts/lis_cli.py check '#checkBox1' false
python scripts/lis_cli.py press 'select[name=codeselect]' Enter
python scripts/lis_cli.py open-window 'input[onclick="getLoanRate()"]' --page 1
python scripts/lis_cli.py upload '#fileName' '<本任务文件路径>/probe.xls'
python scripts/lis_cli.py download '#downloadTemplate'
```

任意结构化动作使用 UTF-8 JSON，避免 shell 转义：

```powershell
@'
{"op":"grid_select","page":"1","frame":"fraInterface","grid":"AgentGrid","row":0}
'@ | python scripts/lis_cli.py action --stdin
```

`action --stdin` 也接受动作数组，一次调用按序执行，遇到失败停止，返回每个动作的结果和耗时。例如已观察清楚的普通查询：

```json
[
  {"op":"fill","selector":"#ContNo","text":"<测试保单号>"},
  {"op":"click","selector":"#querybutton"}
]
```

### 动作数组的等待与停止条件

数组按顺序发送 UI 动作，顺序执行仍需等待页面的异步结果。列表选行后插入详情就绪的 `wait`，分区保存后读取 `feedback` 并核对回调，再开始另一分区的保存。确认过定位与前提的同一区域普通填写可继续成组执行。

数组的“遇到失败停止”按工具动作状态判断。页面弹出“字段不能为空”“记录已存在”等 alert 时，点击本身仍可能返回 `status=completed`，后续动作会继续。校验或保存之后先检查 `dialogs` 和页面结果，再决定下一组动作。

`wait.timeout` 单位为毫秒。等待表达式使用当前记录的业务键和预期字段值，超时后读取实际状态再决定下一步。

登录页同样使用普通填写、点击动作；无需专用登录接口。

也可 `action --file '<UTF-8 JSON 文件>'`。不要用手拼 shell 命令传递多行脚本、含特殊字符的大段文本。

常用 op：

| op | 参数 | 行为 |
| --- | --- | --- |
| inspect | page、frame | 读取该框架及子框架，包含字段值、可见控件、事件与 select 选项 |
| eval | expression | 在指定框架读取结构/状态；正常输入与点击优先使用浏览器事件 |
| explain | selector | 读取实际事件与处理函数体、表单 action 和 JSP 路由 |
| verify | checks | 核对输入值、可见性、勾选状态、数量或只读表达式的实际结果 |
| wait | expression、timeout | 等待明确的页面状态，不替代动作后的结果检查 |
| open_window | selector、double | 点击/双击，识别新建或复用窗口，返回 page 编号 |
| code | selector、value | LIS 代码选择框选择与编码回填检查 |
| calendar_day | selector、day | 点击相邻日历图标，选择当前显示月份的日 |
| grid_select | grid、row | 勾选 MulLine 行单选，row 从 0 开始，检查 getSelNo |
| file | selector、files | 设置文件输入框；不会自动代表上传解析完成 |
| download | selector | 点击下载，保存真实文件与 SHA-256 |
| evidence | label | 保存全部未关闭窗口的快照/截图 |
| responses | last | 查看最近网络响应状态与请求体长度，不保存密码请求体 |
| response_body | contains、limit | 读取匹配响应，追踪 JSP 回调和错误原因 |
| close_page | page | 关闭指定窗口 |
| recover | 无 | 保存证据并重新打开入口页；随后通过普通页面填写、点击登录，不重放业务动作 |

所有动作默认 `page=0, frame=fraInterface`，主文档用 `frame=top`，也可以用 `windows` 返回的框架数字索引。原生 alert 自动读取并关闭；confirm/prompt 默认取消，确实需要确认当前授权动作时在 JSON 中设置 `accept_confirm=true`。

嵌套同名业务框架成单链时取末端；多个末端中仅一个处于当前视口时取该框架。仍不唯一时按 `inspect` 的数字 `indexPath`，例如 `--frame top/0/5`。数字路径以窗口顶层为起点；每次切换、重载后重新读取。`windows` 的平铺 index 与 `indexPath` 是两种定位方式，不能混用。

结构化 `click` 可带 `button:"right"`；该参数已接入浏览器事件，当前历史摘要尚未包含 LIS 右键菜单成功样本。不要把驱动参数已实现当作组件验证通过。

My97 日历可用 `frame=calendar` 按可见日历内容定位，不固定框架数字。跨年月的箭头为 `.NavImgrr a`（下一年）、`.NavImgr a`（下一月），已经验证从1990年1月切换至1991年2月并选日回填。

通过 `run_case.py <JSON场景>` 可以执行带 verify 的步骤序列，遇到失败立即停下并保存截图/快照；不自动重试写入动作。

HTTP 驱动仅绑定 `127.0.0.1:18796`，用于本机 CLI。CLI 不经系统代理。若启动失败，读取输出目录的 driver.log；不要持续建立多个浏览器会话。

修改驱动或交互封装后，已运行的驱动进程不会自动加载新代码。保留需要的页面状态后，在具备当前目标登录环境时重新启动并复测；不要把旧会话中的任务探针验证说成新驱动进程已经验收。`feedback` 等仅在客户端组合既有只读动作的命令不受此限制。

## 登录及采证耗时

`status.startup` 记录新驱动的 Python 初始化、Playwright 启动、Chromium 启动、上下文与页面创建、入口导航和驱动就绪耗时；单位秒。`start` 在本机端口未监听时使用短 TCP 探测，避免 Windows 连接拒绝每轮拖延约两秒；已连接后的 HTTP 读取仍保留正常超时。

确认登录使用实际菜单就绪条件或 `status`，不要固定等待所有资源加载，也不把 `snapshot` 当成登录必要步骤。UAT 首页实测有 104 个框架，完整快照逐框架读取并截图，可额外占用十余秒；这时页面已经登录，驱动正在采证。`snapshot` 保留完整采证用途，单独计时。

连续动作已明确时，可用动作数组减少每条命令重复启动 Python 及宿主模型步骤间的空档；这不替代页面反馈检查。诊断时同时记录外层命令墙钟时间与返回的 `durationSeconds`：差值含进程、HTTP 排队、日志写入和返回开销，不能全部归到业务服务器。

## 页面不动时的分层诊断

先保存现有日志与页面状态，不重复点击保存或提交，也不因页面停在下拉框就重启浏览器。

- 对齐聊天工具调用的开始/返回时间、shell 的退出码和进程句柄、`session.json` 最后一条动作。CLI 返回 `completed` 且 shell 已退出，表示该次命令已结束；返回进程句柄时才继续轮询该句柄。
- `/health` 在单独 HTTP 线程返回，只证明服务监听；用 `status` 或指定业务框架的只读 `eval` 验证驱动 UI 线程也能处理命令。不要仅凭 `ready=true` 排除队列阻塞。
- 检查实际业务框架的 `readyState`、代码列表选项及 `mCs.getVar('ShowCodeObj')` 所属字段。选项已返回但目标字段仍空，可能只是尚未发送选择命令；已打开列表不等于选择动作完成。
- 工具完成后长时间没有下一条调用，应对齐宿主聊天的会话记录和应用日志，区分待审批、仍在推理、传输中断与已手动停止。宿主告警与停顿同期出现只能作为线索，不能直接证明因果；没有细分证据时明确原因未定。
- `start` 启动的 stdout 在 `driver.log`；直接运行驱动时 stdout 留在其终端。结合终端句柄、监听 PID 和 `session.json` 检查，不能将日志文件不存在当成驱动退出。
- 部分历史 `session.json` 没有逐条时间戳或未完成请求追踪，不能据此还原历史等待。新进程记录逐条动作时间与启动分段；仍需结合工具端时间、activeAction 和退出码，不把一次正常返回扩展为整个间隔内都无阻塞。

恢复时先核对单号、未保存字段、最近业务反馈及提交记录，从实际未完成的动作继续。只读诊断成功不算业务完成。

按钮倒计时长时间不变时，先记录文字、disabled、相关计时属性、可见性/焦点、页面错误及最近请求反馈，再判断是否需要重开；不要在采集计时器现场前主动关闭文档。禁用按钮的点击超时不能算业务点击已执行，也不能直接用改属性或强制点击绕过。关闭重开时按实时工作池的业务键重新定位行，不沿用旧行号；源码中的解锁分支只能作为候选，需与实际执行证据关联后才能定根因。

依赖见 scripts/requirements.txt，首次部署后运行 `python -m playwright install chromium`。换机器时可通过 `LIS_URL`、`LIS_SOURCE_ROOT`、`LIS_KB_ROOT` 指定系统地址、核心系统源码根、LIS-KB 根目录，不需要把登录密码写入配置。

## 任务输出目录

从任务根目录调用本技能脚本，或设置 `LIS_TASK_ROOT`。浏览器日志、快照、下载、场景结果和任务覆盖记录默认写入 `<任务根目录>/artifacts/lis-ui/`；`run_case.py` 不会再把结果写在技能用例旁。`--out` 可指定本任务中的路径，脚本拒绝写入技能目录。复用会话时先通过 `status` 核对实际输出目录；输出仍属另一个任务时使用 `start` 切换记录目录，保留浏览器业务上下文。

## 环境路径配置

技能不包含任何个人磁盘路径默认值。目标地址直接用 `start --url` 提供，未指定时才使用兼容配置或默认 UAT 入口。通常从当前任务根目录运行，无需设置 `LIS_TASK_ROOT`。以下路径仅在确有对应辅助功能需要时配置，不是启动或登录的前提：

- `LIS_SOURCE_ROOT`：LIS 源码检出根目录，应包含 `ui/`。不设置时可照常操作浏览器；源码库存构建会明确报配置缺失。
- `LIS_KB_ROOT`：可选知识库根目录，应包含 `scripts/kb.py`。未设置时不执行 KB 子进程；配置后查询失败、超时或输出无效时，使用实时菜单规则并在状态中报告告警。
- `LIS_MENU_SCOPE_FILE`：任务中经过核实的额外菜单编号 JSON，例如 `{"approvedMenuIds":["5358"]}`。它可用于已核实的出单、理赔、保全及共享入口，不放行外部或异常路由。不要根据示例直接批准菜单，先核对当前部署归属。

无 KB 时，共享管理、报表等无法确认归属的菜单会标记 `needs_review`，可以搜索但暂不导航。KB/菜单规则用于辨识候选，实际权限仍来自登录账号实时菜单。

菜单候选覆盖出单、理赔和保全；具体操作按本轮任务授权范围执行。驱动状态中的候选数为 `coreMenus`，菜单分类证据为 `core-menu-scope.json`；旧会话可能仍使用 `issuanceMenus` 和 `issuance-menu-scope.json`。常驻进程需下次启动后加载本次筛选调整，现有会话不会自动更新。
