# Changelog

## [0.8.1] - 2026-12-24

ZSXN 项目适配：DBX MCP 数据库访问、UAT/SIT 环境对齐、运行资产按环境隔离、输出/文档口径更新。

### Changed

- **数据库访问改为项目 DBX MCP**：新增 `scripts/dbx_client.py`（stdio 启动 `dbx-mcp.exe`，
  读取 `F:\Projects_zsxn\.mcp.json` 的 `dbx` 命令与 scope，强制 `DBX_MCP_ALLOW_WRITES=0`），
  `scripts/db.py` 改为 DBX 只读查询；`:name` 参数安全渲染为 Oracle 字面量（扫描器跳过字符串/注释），
  记录 `db_audit` 审计清单。移除 `dbq.py`/`ICIS_DBQ_PY`/`datasource` 依赖。
- **环境对齐项目**：`config/env.json` 的 `UAT3` → `UAT`（兼容别名），`SIT` 改用项目真实 SIT DBX 连接
  `招商信诺-个险-出单-SIT`（`szcisdb`）；每环境记录 `connection_id`/`connection_name`/`database=ICIS_PRD`；
  只允许 UAT/SIT，禁止生产/STG；`core_client.check_endpoint` 强制校验 `allowed_hosts`。
- **资产按环境隔离**：`data/products/<env>/`、`data/verified/<env>/`、`data/schema_<env>.db`、
  `config/codes_<env>.json`；`data/successes`/`diagnostics` 与 `index.db` 增加 `env` 并只复用同环境资产；
  `config/verified_schema.json` 增加必填 `env`/`system`/`schema`；历史 UAT3 数据统一迁移标记为 `UAT`。
- **输出与口径**：`spec/quote/create/show/trace/diagnose` 输出带 `source`（env/system/schema/连接/时间）
  与 `db_audit`；修复 `auto_retry` 硬编码日期 `2026-11-06`、`diag.fail` 传字符串时 `raise ... from` 报错、
  `product_notes verify` 在 GBK 控制台输出 `✅` 崩溃。
- **文档/前端**：`SKILL.md`/`AGENTS.md`/`references/`/`data/README.md`/安装说明更新项目路径与 DBX 口径；
  `prompt-studio` 环境预设、标题、`复制 env.json` 改为 UAT/SIT + DBX 连接字段；技能描述明确仅出单 ICIS。

### Verified (offline)

- `python -m py_compile scripts/*.py`、`python tests/test_units.py` 通过（含新增 env/binder/allowed_hosts 校验用例）。
- `data/verified/UAT/index.jsonl` 75 条通过 schema 校验；`product_notes verify` 76 个产品一致。
- 内网未连通时 DBX 查询按预期报 `dial tcp ... i/o timeout`；真实 UAT/SIT 查询/造单待 VPN 恢复后验证。

## [0.8.0] - 2026-12-16

承保/试算补齐计划与责任要素、可选责任限额、同单多被保人和精确日龄/年龄边界。

### Added

- **计划/被保人计费要素**：`quote`/`create` 新增 `--deductible`、`--spcopay`
 （兼容别名 `--scopay` / `--spopay`；支持小数或 `100%` 写法）、`--social-insu-flag`
  （0/1/2）与通用 `--plan-param NAME=VALUE`。写入 010001 的 Duty 子节点
  `Deductible`/`Spcopay`/`AnnuPayLimitMoney` 等，社保身份写 `LCInsured/SocialInsuFlag`。
- **责任选择与限额**：`--duty CODE[:LIMIT|:FACTOR=VALUE,...]` 可重复；`CODE:LIMIT`
  按实时 `LDPlanDutyParam` 自动映射限额要素（PNSR043/PNSR044 的 047/048 映射为
  `AnnuPayLimitMoney`）。`catalog.build_spec` 增加 `plan_duty_params`；校验计划固定值、
  允许值、责任是否存在/重复。产品经验库新增 `dutyRules`（PNSR043/PNSR044 核心医疗
  045/046 二选一），通用校验不写死产品代码。
- **多被保人同单**：`--insured JSON`（可重复）、`--insureds-file`（数组或
  `{appnt, insureds}`）、`--appnt`/`--appnt-file`；XML 生成 `LCInsuredCount>1`、
  多人 `Plans/Plan`（各自 `InsuredSeqNo`、`ContArea`、`Risk/Dutys`），每被保人可独立
  设置年龄/性别/关系/社保/免赔/自负/责任与限额。旧单人/投被保人不同参数保持兼容。
- **精确日龄/年龄边界**：新增 `--age-days` 与每人 JSON `age_days`（相对 `CValiDate`），
  `--age` 按 `CValiDate` 反推生日；`--birthday`/每人 `birthday` 继续逐日生效。
- **测试**：`tests/test_units.py` 增加责任/限额/免赔/自负/社保/双人 XML、045/046 互斥、
  计划允许值/固定值、多被保人、29/30 天与 65/66 周岁生日、参数解析与锁定/身份重试
  保留计费要素等单元测试。

### Changed

- `people.make_people(intent, spec=None)` 支持多被保人结构（同一人 / 投被保人两人 /
  `{appnt, insureds}`），按 `CValiDate` 推导生日；`preflight` 逐个被保人校验年龄；
  `auto_retry` 在发送前按当前 `ProductSpec` 校验要素并在身份换证件时保留每人计费要素。
- `xml_builder` 统一设置 `LCInsured`/`LCAppnt`、多计划/多险种与每人 `Dutys`；
  新增 `cvali_date()` 供计龄、预检和生效日共用。

### Verified (UAT3)

- 试算（TryOrDeal=0）：PNSR044 CZTX2 35 岁 046 / 自负 1 / 免赔 0 / 社保 2 = 30,746；
  免赔 10,000 = 15,357；社保 1 = 31,360.92；046+047(2000) = 32,593；
  046+048(20000) = 39,689；两人（成人 35 + 儿童 9，不同免赔/社保/047 限额）= 50,278.63；
  PNSR043 CZ2 两人（不同免赔/社保/047+048 限额）= 52,707.57。
- 真实承保 1 张：PNSR044 CZTX2 35 岁，046+047(2000)+048(5000)，免赔 0、自负 1、
  社保 2，`--commit` 一次：`ContNo=P00025107337`，`PrtNo=R1279224333`，
  `Prem=36257.0`，`AppFlag=1`。

## [0.7.9] - 2026-11-24

行为规则：**承保成功即返回**，不再回头核验。

### Changed

- **`SKILL.md` §6 造单工作流**新增第 9 步「成功即返回」：`AppFlag=1`（+ `ResultCode=Y` + `SuccFlg=S`）
  就是终点，立刻按 §9 报结果，不再跑 `show`/`trace`/补查库、不再核验领取时间与字段明细。
- **`SKILL.md` §9 成功**补同一句约束：成功只报结果，用户追问细节再查。
- **`SKILL.md` §5.2** 把 `show` 的用途从「造完单核验」改成「按需查」，并强调不要另写 SQL。

### 起因

一次年金造单成功后，为确认「这单到底是什么」又跑 `show`、再手写 `LCPol`/`LCGet` 查询，
多出数轮往返。成功判定已在 create 响应里给出，不需要二次取证。

## [0.7.8] - 2026-11-19

文档：明确「页面是锁定项的可视化，不是能力清单」。

### Docs

- **`prompt-studio/README.md`** 顶部新增一节：页面每个控件只负责“把某一项显式钉死”，
  页面上没有的字段不代表技能不支持，只是默认交给技能决定。附「只给一个产品编码」的实测输出
  （自动按计划、选 AMR1、带 3 个附加险、期限/限额/年龄全自动）。并写明判断能力要看
  `SKILL.md` 与 `scripts/`，不要看页面有没有那个输入框。
- **`SKILL.md` §8.1** 加一条判定规则：页面增减控件属于交互取舍，底层能力不进不退；
  用户可能完全不打开页面，只用自然语言（"造个 PNSR049 的单""份数 3 造一张"）。
- **`AGENTS.md` §1** 加开发约束：**增删页面控件不得顺带削减 `scripts/` 的能力**；
  页面上没有的输入框 ≠ 技能不支持。以 v1.1 移除计划、v1.8 移除份数为例
  （`build_spec` 仍自动选计划、`policy.py --mult` 仍可造份数单）。

> 起因：这几轮把页面当成了能力清单——计划被移除就以为“不能按计划投保”，
> 份数被要求下掉就差点连 CLI 一起删。方向错了：页面是锁定项，技能才是底座。

## [0.7.7] - 2026-11-19

页面：计划选择补回、份数移除（能力不删）。

### Added

- **「计划」选择补回界面**（`prompt-studio/index.html`）：`01 产品` 下新增一行计划下拉，
  选项为「自动（技能选 X）」+ 各计划编码/名称，未审批（`state != 9`）的计划禁用。
  锁定计划后提示词写 `- 计划：AMR1 优选版`，等效 CLI 带 `--plan AMR1`，计划计入锁定项。
- **期限跟随计划要素**：选了计划时，缴费方式/保险期间/缴费年期的下拉选项与默认值都取
  `LMRiskParamsDef` 的计划要素（`plan.allowed` / `plan.terms`），hint 标注“计划要素”，
  避免页面按产品的 10 年、计划却是 1 年这种自相矛盾。
- **无计划产品显式提示**：产品没有计划数据（如 PMLD024）时下拉禁用并显示
  「该产品按险种投保（无计划）」，提示词写“自动（该产品无计划时按险种投保）”。
- 计划校验：计划已过销售截止日 → error（红字提示，按 0.7.6 口径不阻止复制）；
  指定了不在当前产品可用列表里的计划 → warn 提示重选。

### Changed

- **份数输入框从界面移除**：份数只对按份数投保（`CalMode=O`）的少数产品有意义，
  多数产品上填了没用。`state.mult`、`renderMult()`、提示词「份数」行、锁定项一并删除。
  **底层能力保留**：`policy.py create --mult N` 与自然语言“份数 N”照常可用，
  `auto_retry` / `xml_builder` 的份数处理一行未动。

## [0.7.6] - 2026-11-19

校验只提示，不拦复制（撤掉 0.7.1 里那条禁用逻辑）。

### Fixed

- **有必失败项时「复制提示词」按钮被禁用**：这个工作台是给测试造单用的，"故意造一张一定被拦的单"
  （保额越界、年龄超限、停售产品、锁定证件号撞相似客户…）本身就是正常需求，把复制按钮堵住
  等于不许做负向测试。现在红字照常提示、按钮始终可用；复制成功后 toast 附带一句
  「注意：N 个必失败项，按提示照跑即可」——知道大概率会被拦，但照样能拿去跑。
- 校验区标题改为「校验（只是提示，不阻止复制）」，免得看的人以为这里会拦路。

## [0.7.5] - 2026-11-18

产品搜索框：已选中产品后再点，重新弹出完整下拉。

### Fixed

- **选中产品后再点输入框没有下拉可选**：`makeCombo` 的 `focus` 原来直接把输入框整串文字当搜索词
  （`PMLD024  招商信诺特定疾病保险B款`），`scoreProduct` 拿这串去匹配一条也命不中，于是点开只有
  "没有匹配的产品"或只剩当前那一项，换产品得先手动清空。
  现在区分两种打开方式：**框里正好是已选项的整串文字 → 浏览模式**（忽略输入框文字，列出全部 77 个
  在售主险，并把高亮落在当前选中的那个上，↑↓ 就从它旁边选）；**一旦键入 → 回到正常过滤**。
  `ArrowDown/ArrowUp` 在列表未打开时也按同样规则决定是浏览还是过滤。

### Changed

- 浏览全部候选时不再截断到 40 条（否则当前选中的产品可能不在列表里，高亮不到）；
  计数文案在浏览模式下不再显示 `+`（没有截断就不该有加号）。

## [0.7.4] - 2026-11-18

页面视觉分层 + 分段控件滑动动画。

### Changed

- **配色分层**（`prompt-studio/index.html` `:root`）：原来卡片/背景/输入框几乎同色（边框是 12% 墨色混色，
  屏幕上基本看不见）。改为四层：页面底 `#eceff4` → 卡片 `#fff` + `0 1px 3px` 阴影 → 卡片标题栏 `#f7f9fc`
   → 分段控件轨道 `#e6ebf2`；输入框边框 `#ccd3de`、hover `#aab4c4`；`01/02/03/04` 编号改强调蓝
  `#1a4be0`；环境徽标改蓝底蓝字；header 与状态栏各加一层浅阴影。
- **分段控件真滑块**：`.seg` 改为凹陷轨道 + 白色拇指（`.seg-thumb`），
  `transition: transform 260ms cubic-bezier(.2,.8,.2,1), width 260ms`；切 UAT3/SIT、造单/只试算时
  拇指滑过去，不再只是背景色突变。`syncSegThumb()` 按 `offsetLeft/offsetWidth` 定位，
  窗口 resize 与首次渲染都会重算；`prefers-reduced-motion` 下仍瞬时到位。
- 输入框 hover 边框加深（原 hover 与常态同色，看不出可交互）。

### Fixed

- **中等宽度 header 徽标挤压**：721px 左右「数据 2026-11-17…」被挤成「026-11-17…」、环境徽标被顶掉。
  现在 `#dataBadge` 可收缩省略（`min-width:0` + `text-overflow:ellipsis`），其余徽标 `flex:0 0 auto`，
  header `overflow:hidden`；实测 721px 无溢出、徽标完整。

## [0.7.3] - 2026-11-18

SIT 造单打通：从官方造单工具取到 SIT3 真实地址，实测承保成功。

### Added

- **SIT3 造单地址** `config/env.json` → `environments.SIT.soap_url =
  http://10.142.124.240:9080/iCIS/services/WebServiceServer`。来源：官方「核心个险承保造单工具」
  （`10.142.152.228:8080/cc-admin/.../icisInterface.html`）的「地址」下拉 `select#sourcesys`
  选项值；该表里 UAT3 = `10.142.124.246` 与本技能原配置一致，可作可信度校验。WSDL 实测 200。
- **SIT 真实造单验证**：`ICIS_ENV=SIT python scripts/policy.py create --product PNSR049 --plan AMR1
  --sex 0 --age 39 --amount 100000 --commit` → `P00024505876` / `AppFlag=1` / 保费 1102.9，一次成功。
- **官方环境地址表** `references/environments.md`：SIT1-3、UAT1-8、各项目验收/预生产环境的
  `WebServiceServer` 地址、人工造单工具入口、「地址/试算投保标记/交易方式标志」三开关与
  `TryOrDeal`/`DealType` 的对应关系。
- **UAT3 Web 入口纠正**：`https://icis-uat.test-cignacmb.com/indexlis.jsp`（实测可开）；
  `icis-uat3.test-cignacmb.com` 域名不存在。

### Changed

- **跨环境数据源告警**（`db._warn_datasource_drift`）：环境名与 `datasource` 不一致时
  `diag.warn` 一次，说明"产品配置读的是另一个库，配置差异会被核心拒绝"。SIT 业务库尚未纳管，
  `SIT.datasource` 暂指 `UAT3`，因此每次 SIT 连库都会明确警告，不静默降级。
- **页面环境卡**：SIT 默认带 SIT3 造单地址与 Web 入口；`datasource != 环境名` 时 hint 与校验区
  都显示跨环境警示（"造的出来不代表配置一致"）。

### 已知边界

- **SIT 业务库未纳管**：lis-db `datasources.json` 只有 UAT3（`10.141.165:1521/icisuat3`）。
  SIT 的产品配置/码值/规则排查仍读 UAT3 库；SIT 造单若失败，先怀疑产品配置差异。
- SIT 的 BRMS 地址未知（`brms_url` 留空），规则排查走核心侧 `LCRULEVERIFYRESULT` 仍可用。

## [0.7.2] - 2026-11-18

环境可配版：`config/env.json` 升级为多环境结构（UAT3 + SIT 骨架），页面加「环境」卡，造单语句带目标环境。

### Added

- **多环境配置** `config/env.json`：新增 `environments` 段（每环境 `datasource/soap_url/brms_url/web_url/allowed_hosts`），
  顶层 `env` 键指名当前环境。UAT3 地址保持原值并补 `web_url`；新增 SIT 骨架（Web 入口
  `https://icis-sit.test-cignacmb.com/indexlis.jsp`，SOAP/数据源留空待补）。
  `db.load_env()` 兼容新旧两种结构：选当前环境平铺返回，调用方零改动；
  环境变量 `ICIS_ENV` 可运行时覆盖（不改文件切 UAT3↔SIT）。
  当前环境缺 `datasource/soap_url` 时显式报错并说明补全路径，不静默回退。
- **页面「环境」卡**（`prompt-studio/index.html`）：UAT3/SIT 切换 + 「编辑地址」（Web 入口/SOAP/数据源/BRMS
  四项，localStorage 持久化）+ 「复制 env.json」（导出多环境 JSON，`allowed_hosts` 从 SOAP 地址自动提取 host，
  合并进 `config/env.json` 保留 `dbq_py` 等顶层键）。header 徽标、提示词标题、指定参数里的「目标环境」行
  全部跟随所选环境；环境计入锁定项。未配 SOAP/数据源的环境给出 warn 而非拦死。
- **UAT3 Web 入口确认** `https://icis-uat.test-cignacmb.com/indexlis.jsp`（DNS 解析 10.142.147.151，
  浏览器实测打开「个险核心业务系统」登录页）；SIT 入口实测可达。`icis-uat3.*` 域名不存在，勿用。

### 已知边界

- **SIT 造单通道未通**：SIT 的 SOAP 地址与数据源名尚未提供（`config/env.json` 里留空）。
  在页面/`env.json` 里补全前，切到 SIT 的造单请求会被 `load_env` 显式拦下。

## [0.7.1] - 2026-11-17

界面重构版：产品→投被保人→金额与期限，五要素可填，界面紧凑化；另修一个会吞掉锁定证件号的重试缺陷。

### Fixed

- **搜索框脏文本不还原**（`prompt-studio/index.html` 的 `sync()`）：输入不存在的编码（如 `PNSR999`）
  后失焦或点别的字段，框里留着脏文本，提示词和 `locked` 却还是上一个产品——看得见的是 A，发出去的是 B。
  根因是 `sync()` 只比较 `input.dataset.key`，用户键入时 `dataset.key` 没变，被当成"没变化"提前 return。
  现在按**输入框文字**判断并写回；手输编码按 Enter 未命中产品时也会还原。
- **提示词输出页面上没有的领取三项**（`buildPrompt`）：医疗/重疾/意外类产品的提示词不再出现
  「起领时间：第 0 年 / 领取期间：未配置 / 领取间隔：一次性」。界面本来就用 `getBox` 隐藏了这组控件
  （产品没有 `GetYear/GetPeriod/GetIntv` 白名单），提示词却按 `defaults` 兜底写了出来，64/76 个产品命中，
  `PPLE014` 还会写成「第 6 年」。现在两处共用 `hasGetTerms()` 判据。
- **`VERSION` 带 UTF-8 BOM**（`EF BB BF`）：`export_catalog.py` / `coverage.py` 读版本号改用 `utf-8-sig`，
  `VERSION` 重写为无 BOM；`catalog.js` 的 `skill_version` 不再是 `"\ufeff0.7.0"`，页面顶部不再显示成 `技能 v0.7.0`。
- **prompt-studio README**：第 4 节示例去掉已移除的「计划」行、把「按产品配置选」改成「按产品默认」，
  删掉第 125-131 行重复破损的表格；补一句领取三项的出现条件。
- **锁了证件号仍被自动换身份**（`auto_retry._adjust` 的 `identity` 杠杆）：原来只认 `locked["id_no"]`，
  而界面/CLI 传的是 `insured_id_no` / `appnt_id_no`，于是「被保人存在相似客户」时把用户锁定的证件号
  静默换掉（实测 P00025100579：给定的 440305199411164941 被换成 440305199410099009）。
  现在锁了任一角色的证件号就直接停并说明；只锁姓名/生日/证件类型时，换身份会保留这几项。

### Changed

- **界面重排 + 紧凑化**：左栏改成「01 产品 → 02 投被保人 → 03 金额与期限 → 04 备注」；
  控件高度 44→26px、卡片间距 16→8px、正文 16→12.5px，缴费/期限和领取各三列一排，一屏能看到整组参数。
- **投被保人五要素**：每个角色可填姓名、性别、出生日期、证件类型（`LDCODE(idtype)`：I 身份证 / P 护照 /
  H 户口簿 / A 军官证 / O 其他）、证件号。生日算出的周岁标在角色标题旁，超出产品年龄区间标红；
  身份证号会校验生日/性别是否与号码自洽（不一致提醒，不拦）。
- **「同一人」三态**：留空 = 随机（程序决定是否同一人）、「是」= 只填一套、「否」= 多一个投保人框。
  切到「是」时清掉投保人那套，避免残值混进提示词。
- **技能侧接五要素**：`policy.py` 增 `--birthday/--id-type/--id-no` 及 `--appnt-*/--insured-*` 同类参数、
  `--same-person`；`data_factory.make_person` 支持证件号覆盖并从身份证反推生日/性别/年龄；
  `people.make_people` 认 `same_person`，已按角色传的字段优先，没传的才程序生成。
- **界面去掉「业务大类」**：产品只剩一个编码输入框，全部在售主险（当前 77 个）缓存在 `data/catalog.js`，
  输编码或名称直接匹配，不用先选分类；批量造单也不再选大类，从全部在售产品轮换。
  `state.category`、`productsInCategory()`、`renderCategories()`、`fillSelect()` 一并删掉，
  旧 `localStorage` 里的 `category` 在 `load()` 里直接丢弃。
- 有必失败项（`validate()` 返回 `error`）时「复制提示词」按钮禁用、`Ctrl+Enter` 也拦下：
  这些参数发出去就是一次注定被拦的请求。
- 批量的标题/按钮/备注/下载文件名跟随当前任务：造单页是「批量造单」，试算页是「批量试算」，
  不再出现"批量造单"里装一批只试算的提示词；批量按目标年龄反推生日，不再单独给 age。

## [0.7.0] - 2026-11-16

### Added

- **批量造单** `policy.py batch`（`batch.py`）：三层粒度 Plan → Task → Attempt；
  计划展开、预检（不出网）、探路单（同组先试 1 单再放量）、熔断、四分类报告
  （`fail_fixable`/`fail_document`/`need_confirm`/`fail_system`）、断点续跑、系统故障退避。
  实测 20 单真实承保 100% 成功，单均 5.2 秒，续跑 `pending=0`。
- **产品经验库** `product_notes.py` + `data/products/`：一产品一文件（1~3 KB）+ 轻量索引
  `index.json`（18 KB），**渐进式加载**——取单个产品只读它自己那个文件（进程内缓存，
  热读 0.0012 ms，旧版每次读整库 83 KB）。
- **要素配方** `product_recipes.py`：从 `LCPOL` 历史成功单学习该产品该填什么要素
  （`PayIntv/InsuYear/PayEndYear/GetYear/GetPeriod`），参数取「最近一张成功单」而非中位数
  （中位数会落在不可用的组合上）。
- **全量扫描** `product_sweep.py`：75 个在售产品逐个试算，输出通过率与失败原因，
  是"这个技能到底能造多少产品"的可复现基线。
- **产品体检/模板** `product_audit.py`、`product_templates.py`：生成
  `references/product-templates.md`（75 张产品卡片）。
- **报文能力**（`xml_builder.py`）：
  - 要素三层优先级 `intent > 配方 elements > 计划要素 > 默认值`；
  - `Duty` 责任明细节点（是否需要由产品档案 `needDuty` 决定，**与 ChoFlag 无关，只能实测**）；
  - `InsuAccounts` 投连账户节点（账户清单来自 `LMRiskToAcc`）；
  - `GetStartDate`/`GetStartType` 起领时间（缺了报「必须录起领时间」/「给付金额计算失败」）；
  - `TempFee/PayMoney` 按实际保费写入（模板里写死 200000；清空会在**承保**时报「收款金额不能为空」，
    而试算不校验——这类字段级差异只有 create 才能暴露）。
- **`catalog.build_spec` 支持 `forceRisk`**：产品档案标记后强制按险种投保，
  绕开「计划都挂着已停售附加险」的情况（PNGA001 即由此打通）。
- **`local_catalog.py` + `data/catalog.db`**：sqlite 快照版产品库，供批量/扫描离线使用；
  与实时版 `catalog.py` **并存**，同名函数语义不同，不能混传连接。
- 索引一致性检查：`product_notes.py verify [--fix]` / `reindex`；
  `rebuild` 结束自动自检，退出码非 0 表示不一致。

### Changed

- `AGENTS.md` 增加第 12 章「产品经验库的索引一致性（铁律）」与新增模块分层说明。

### Fixed

- 年金/领取类产品报文缺 `GetPeriod`/`GetStartDate` 导致算不了给付金额。
- 全可选责任（全 C）与含 M 责任的两类产品，`Duty` 节点的取舍规律（实测回填）。
- 算费类失败不再按客户身份空转（由 `classify` 的 `product`/`terms` 杠杆接手）。

### 覆盖基线（2026-11-16 全量实测）

75 个在售产品：**71 可造（94.7%）**。4 个未通过及原因：

| 产品 | 原因 |
|---|---|
| `PPLQ010` | 承保险种 `QULQ001` 销售区间 2002-07-01~2017-09-30，业务已停售 |
| `PVLE013` | 投连险：`LCPerInvestPlanBL` 从 `LCPrem` 读总保费，试算/承保都在落库前校验 → 核心侧确认入口 |
| `PNSA047` | 算费走 `Calculator`+`LDPlanDutyParam`，要素与成功单一致仍 `result<=0`，需查费率表覆盖 |
| `PMLD024` | 要素与成功单一致仍返回 `null`，疑缺特定疾病选项字段 |

## [0.6.2] - 2026-11-10

### Added

- `policy show --cont-no|--prt-no [--json]`：一张保单的落库字段视图（`LCCont` + `LCPol`），
  含红利领取方式/领取人、保险期间/缴费期/领取期间、生效日/期末日，码值走 `config/codes.json` 翻译。
  造完单核验“这单到底是什么”用这条命令，不再现场手写 SQL。
- `db.check_sql()` + `db.SqlColumnError`：单表 SQL 发库前按 `data/schema.db` 校验列名，
  写错列名在本地就抛错，并指出该列真正属于哪张表（多表 JOIN/子查询跳过，`ORA-00904` 兜底时同样翻译成该异常）。
- 新增模块 `scripts/policy_record.py`；`config/queries.json` 增加 `record` 段（4 条固定 SQL）。
- `metadata.code_types` 增加 `payintv` / `sex` / `bonusgetmode`，`sync` 后 `codes.json` 可直接翻译。
- 单元回归：`test_sql_column_guard`（列名墙）、`test_record_format`（红利视图）。

### Why

- 2026-11-10 造分红单后核验红利字段时临时手写 SQL，把 `LCPol` 的列名（`BONUSMAN`/`RISKCODE`/`PAYYEARS`）
  写进 `LCCont`，连报 3 次 `ORA-00904`；造单本身 7.8s，核验却多花三分多钟。
  根因不是结构知识缺失（`schema.db` 与 UAT3 完全一致），而是**“核验一张单的字段”没有现成命令**，
  逼出了现场拼 SQL。现在这条路被命令 + 列名校验堵住。

## [0.6.1] - 2026-11-06

### Added

- `coverage --create`（L2）：每个业务大类（意外/重疾/医疗/护理/寿险/两全/年金）选 1 个 L1 spec 通过的产品，用**同一份 generated input** 真实 create 一张；`--max-attempts` 默认 3；`--commit` 才写入核心库，`--dry-run` 只预览。
- 生成字段全部锁定（产品/计划/性别/年龄/保额或保费；少儿险再加被保人/投保人年龄），不重新随机、不换产品绕过；只有 `AppFlag=1` 才写 `verified`，失败写 `blocked` + `reason`。
- 失败归因：`off_sale` / `age_limit` / `rule_block` / `config_missing` / `manual_docs` / `unknown`；零保费（`AppFlag=1` 且 prem=0）记 `verified` + `notes: ["zero_premium"]`。
- 新增 `data/verified/l2_summary.json`：每个大类的 create 结果（contno/appflag/prem/amnt/attempts/attempt_log/evidence/diagnostic）。
- `summary.json` 在 L2 后按 index 重算 totals/by_category/reasons，并挂 `l2` 摘要；产品明细补 `create` 结果。
- 选品规则：优先无成功资产、再优先子类产品数少（覆盖最差），最后按产品代码；优先已审批计划。
- 单元回归：intent 锁定/少儿险分人、失败归因、verified/blocked 写回、按大类选品、summary 重算。

### Verified

- L2 实测 7 类各 1 张，create 请求 7 次，无额外探索单：
  - `PPLE014` 两全 → `P00025098365`，AppFlag=1，保费 10,000，保额 21,950，1 次。
  - `PNGH009` 医疗 → `P00025098366`，AppFlag=1，保费 5,460，保额 100,000，1 次。
  - `PNLW007/CJDY00601` 寿险 → `P00025098367`，AppFlag=1，保费 44,896，保额 100,000，1 次。
  - `PNLA006` 意外 → `P00025098370`，AppFlag=1，保费 382，保额 100,000，1 次。
  - `PNLC002` 护理 → `P00025098371`，AppFlag=1，保费 10,000，保额 170,084，1 次。
  - `PPLQ010/IL1` 年金 → blocked `off_sale`：计划内附加险 `QULQ001` 销售区间 2002-07-01~2017-09-30 已停售。
  - `PMLD024` 重疾 → blocked `config_missing`：核心要求“产品须以计划投保”，但 `LDPlanRisk` 无该产品计划数据。
- `index.jsonl` 75 条全部通过 `config/verified_schema.json`；状态 5 verified / 2 blocked / 68 unverified。

### Known issues

- 可观测性：`auto_retry._adjust` 没有 `product` 分支，产品被锁定时核心返回“产品须以计划投保”会被兜底成 `message=未知杠杆`，index 的 `notes` 只能记到这句；真实错误已完整保存在 `l2_summary.attempt_log` 与 diagnostics。计划在 L3 前修正归因文案（属重试主逻辑，单独改）。

### Not yet

- L3（逐产品 create、可恢复、只把 `AppFlag=1` 写 `verified`）未实现。

## [0.6.0] - 2026-11-06

### Added

- 新增 `scripts/coverage.py` 与 `policy coverage` 子命令：**产品覆盖 runner（L1，只跑 spec）**。
  - 枚举 UAT3 当前在售主险（排除附加险、按基准日销售区间过滤）；
  - 从产品配置推导“最小合法参数”，不随机：年龄优先 40，越界取区间中值；性别按产品代码稳定哈希；金额按 `driver` 取保额/保费并 clamp 到 `LMRiskComCtrl`；计划取第一个“审批通过”的在售计划，没有审批通过才退回第一个在售计划；
  - 少儿险等被保人年龄超出投保人区间时，自动生成“投保人≠被保人”（`relation=03`，投保人 40 岁），不再生成非法单人参数；
  - L1 只跑 spec + 本地预检，**不发 create、不产生保单**；成功记 `unverified`，失败记 `blocked` + `reason`（`config_missing` / `age_limit` / `off_sale` / `unknown`）；
  - 输出 `data/verified/index.jsonl`（写入前按 `config/verified_schema.json` 校验）与 `data/verified/summary.json`（按大类、失败原因、配置告警汇总）；
  - 默认跳过已记录的产品（`verified` 永不重跑，`--force` 才重跑）；中断后从 `index.jsonl` 续跑；产品下架后旧记录标 `stale`，不删除。
- `domains.classify()`：把 `(RiskType, RiskType1)` 反查成业务口径名；覆盖矩阵按大类统计复用 `config/domains.json`，不写死分类。
- `coverage.validate_entry()`：`config/verified_schema.json` 的最小校验器（必填/枚举/类型/不允许字段），脏记录直接报错，不写进 index。
- 单元回归：覆盖参数生成（年龄/性别/金额/计划）、少儿险分人、原因映射、大类反查、schema 校验、index 读写。

### Changed

- `data/verified/README.md` 指向唯一 schema `config/verified_schema.json`，不再描述重复的 `data/verified/schema.json`。

### Not yet

- L2（每个大类选 1 个 spec 通过的产品 create 一张）与 L3（逐产品 create、写 verified）未实现；`coverage` 目前只做 L1。

## [0.5.2] - 2026-11-06

### Added

- 新增经验沉淀规范：`AGENTS.md` 第 11 节；`config/verified_schema.json`；`data/verified/README.md`。
- 明确区分：产品覆盖矩阵（tracked）、成功原始证据（运行期资产）、人工笔记（说明，不作硬事实）。
- 明确优先级：实时产品数据 > 已验证经验 > 失败记忆 > 人工笔记。

## [0.5.1] - 2026-11-06

### Added

- 新增 `AGENTS.md`：定义分层、命名、SQL/配置边界、锁定字段、异常、测试、扩展清单、版本与完成定义。
- `SKILL.md` 增加 `AGENTS.md` 与 `references/architecture.md` 入口。

## [0.5.0] - 2026-11-06

### Changed

- **内存表结构单一来源**：新增 `config/model_schema.json`，`runtime_schema.py` 只负责生成 DDL；`live_catalog` 写入前校验实时查询列，发现 queries/model 漂移直接报错。
- **拆分核心文件**：`auto_retry.py` 从 566 行降到约 424 行；预检拆到 `preflight.py`，投保人/被保人构造与资产匹配拆到 `people.py`。
- **首次运行补强**：`schema` 在 `data/schema.db` 不存在时提示先 `sync`；`dbq.py` 支持 `ICIS_DBQ_PY` 环境变量覆盖，换机器不用改配置。
- 新增 `references/architecture.md`：分层、边界规则、新增东西改哪里。

### Verified

- `python tests/test_units.py`：新增 model_schema 单一来源回归，全部通过。
- `spec PPLQ025`：`_source=live`，列校验通过，未出现 model/queries 漂移。

## [0.4.5] - 2026-11-06

### Fixed

- `--appnt-name` 锁定姓名在 identity 重试时被替换：同一人分支原来只读 `locked["name"]`，不认 `locked["appnt_name"]`；现在 `name/appnt_name/insured_name` 都认，锁定的“卡夫卡”不再变成随机姓名。
- 预检年龄取错字段：原来只看 `intent["age"]`（默认 39），现在按 `insured_age → appnt_age → age` 取，锁定的 60 岁会在本地被正确检查。
- `保费计算失败` 在未锁产品时归 `product`，继续换产品；产品锁定时才走 `terms`。
- 预检/重载 spec 时遇到“产品年龄上限不足”且产品未锁，继续换下一个候选产品，不再直接 `need_confirm`。
- 换产品后清空同错计数；`attempt_log` 补 `product/contno`，`action` 记录真实切换动作；熔断/失败也返回 `timings`。
- 同一人场景诊断 `relation=00`，不再沿用 CLI 默认 01。

### Verified

- `PPLQ025` 子代理测试：`P00025098278`，AppFlag=1，保费 10,000，保额 27,896.8，1 次。
- 意外险 60 岁案例：`P00025098359`，PNSA042，保费 35，保额 100,000，AppFlag=1，投保人/被保人“卡夫卡”，relation=00，1 次。
- `python tests/test_units.py`：新增锁定姓名、保费失败产品切换回归，全部通过。

## [0.4.4] - 2026-11-06

### Changed

- **SQL 全部配置化**：`config/queries.json` 分为 `product`（9 条）、`search`（基础检索 + 存在性）、`rules`（7 条规则/核保排查）、`metadata`（表清单、码值类型、结构/码值同步 SQL）。
- 新增 `scripts/sql_store.py`：统一读取/缓存/校验 SQL 配置；Python 只负责取 SQL、绑参数、执行和编排。
- `rule_triage.py` 不再内嵌 SQL，只调 `sql_store.rule(...)`；`sync_schema.py` 的表清单与基础 SQL 也来自配置，新增表/码值类型只改 JSON。
- `live_catalog.search_products` 的基础 SQL 外置到配置，Python 只拼可选 WHERE 和 limit。

### Verified

- `python tests/test_units.py`：全部通过。
- `products --category 意外`：实时返回。
- `trace --cont-no P00025098235`：规则/台账/核保结论正常。
- `schema LCCont`：113 列。
- `sync`：3.38s，22 张表 / 794 列，24 个码值。

## [0.4.3] - 2026-11-06

### Fixed

- `data/schema.db` 从 15 张产品表 / 290 列扩到 **22 张 / 794 列**，补 `LCCont`、`LCPol`、`LCAppnt`、`LCInsured`、`LCRULEVERIFYRESULT`、`WEBJSONTRANSLOG`、`LCCUWMASTER`；写 ad-hoc SQL 前可用 `schema <表>` 校验列名。
- 明确查询纪律：查表/字段先走 `lis-kb`，再走 `lis-db`；禁止凭通用命名猜 `NAME/SEX/BIRTHDAY` 这类列。

### Verified

- `python scripts/policy.py sync`：3.42s，22 tables / 794 columns。
- `schema LCCont` 返回 113 列；`schema LCAppnt` 返回 75 列。

## [0.4.2] - 2026-11-06

### Changed

- 合并并发会话的 v0.4.0/v0.4.1：本地只存 `schema.db`/`domains.json`/`codes.json`，产品数据全部实时查；异常统一 `diag.warn()`/`diag.fail()`，不再静默回退。
- 版本元数据对齐：`SKILL.md`、`VERSION`、`CHANGELOG.md` 统一到 0.4.2。

### Fixed

- 只传 `--appnt-*`、不传 `--insured-*` 时，按“投保人=被保人”处理，不再因 `insured_age=None` 崩溃或随机生成另一个被保人。
- 生日按当天精确到请求年龄；60 岁不会再生成 59 岁生日。
- `schema` 查询未收录表时直接报错并列出已收录表，不再静默打印 0 列。

### Verified

- `python tests/test_units.py`：日期交集、计划/产品切换、资产年龄匹配、期交年龄分类、只给投保人、60 岁生日精确，全部通过。
- `products --category 意外` 实时返回；`spec PPLQ023/13W` 为 `_source=live`，不再依赖 `catalog.db`。
- `schema LMRISK` 返回 20 列；`schema LCCont` 明确报“未收录”。
- `PPLQ025` 直接承保 `P00025098235`：`AppFlag=1`，保费 10,000，保额 27,896.8，关系 00，耗时 6.5s。

## [0.4.1] - 2026-11-06

### Changed

- 全仓审计异常处理：删除所有静默回退，统一走新增的 `scripts/diag.py`（`warn()` 写 stderr，`fail()` 带上下文抛出）。
- SKILL 新增硬边界「不静默回退」：异常即缺陷，禁止 `except: pass` 和用默认值/旧数据顶替。

### Fixed

- 损坏的成功资产 JSON：原来静默当成“没有资产”，现改为告警 + 隔离为 `*.json.corrupt`，避免反复踩坏数据。
- 成功结果里的生效日：原来推导失败时静默用 `cvali_date` 顶替，现改为 `effective_date=null` 并附 `effective_date_error`。
- 销售结束日 / 投保日不是合法日期：原来静默原样使用，现在 `[WARN]` 说明后再继续（XML 必须能生成）。
- 核心 SOAP 连接失败 / 超时：原来抛裸 `URLError`，现包装成带 endpoint 的 `RuntimeError`。
- `live_catalog.load_product` 的内存库关闭逻辑整理为失败必关、异常必抛。

### Verified

- 损坏资产：告警 + `BAD_1.json.corrupt` 生成；`latest_success` 返回 None 但不再无声。
- 断库：`search_products` 抛 `RuntimeError: live_catalog.search_products: db down | 实时查询 UAT3 失败…`，无回退。
- 非法日期：`choose_date('2025-13-45')` 告警“month must be in 1..12”。
- `products --category 重疾` 仍返回 15 款；`python tests/test_units.py` 通过。

## [0.4.0] - 2026-11-06

### Changed

- **本地只存结构与知识，不存产品数据**：删除 `data/catalog.db`（782 产品/9,820 计划险种等快照）；改为 `data/schema.db`（15 张核心表、290 个字段的结构）+ `config/codes.json`（LDCode 码值）+ `config/domains.json`（业务口径映射）。`sync` 从 217 秒降到 4 秒。
- **分类口径从代码搬到配置**：`catalog.CATEGORY` 废弃，改为 `config/domains.json`（含别名、码值来源）。新增分类只改 JSON。
- **产品查询一律实时**：`products`/`plans`/`spec` 每次查 UAT3；实时失败直接报错，不再静默退回快照。
- CLI 新增 `domains` / `schema` / `codes` 三个自查命令；`products` 默认按今天在售过滤，`--all` 查全部，`--limit` 默认 200。

### Fixed

- 实时产品检索 SQL 引用了不存在的 `LDPlan.MainRiskCode`（报 `ORA-00904`）导致 100% 静默降级到快照；改为 `LDPlanRisk.MainRiskCode`。
- 计划数重复计数：快照按 plan-risk 行数统计会虚高（PNLD025 20→16、PNLD028 22→20），实时改为 `COUNT(DISTINCT ContPlanCode)`。
- `--active-on` / `--date` 默认值硬编码 `2026-11-06`，改为取当天；不传日期不再悄悄按历史日期过滤。
- 码值纠正：`RiskType1=H1` 的官方名是「疾病保险」，不是「重疾」；重疾是业务口径，覆盖重疾/防癌/特定疾病。

### Notes

- 码值表里 `pd_calmode.G` 的官方名是「保额算保额」，与 SKILL 里「G=保额算保费」的算法含义不一致；以 `LMDuty.CalMode` 的算法行为（输入保额、反算保费）为准，代码里保留「保额算保费」。
- `RiskType1` 官方码名：H1 疾病保险 / H2 医疗保险 / H3 失能收入损失 / H4 护理 / L1 定期寿 / L2 终身寿 / L3 两全 / R1 持续年金 / R2 非持续年金；`RiskType` 的 R 是「责任险」，年金靠 R1/R2 区分。

### Verified

- `products --category 重疾 --all` = 77 款；默认（今天在售）= 15 款；与手写 SQL 一致。
- `products --category 年金/意外` 正常（R1+R2=94；意外 `RiskType1` 为空，只按 `RiskType=A`）。
- `spec PNSR049 --plan AMR1` 实时返回 `_source=live`；`python tests/test_units.py` 通过。

## [0.3.5] - 2026-11-06

### Fixed

- 成功资产复用增加年龄/性别匹配：39 岁的 `PNGA001` 成功资产不会再被 60 岁请求优先选中。
- “期交产品，投保人年龄不得达到或超过 60 周岁”归为 `product` 杠杆；产品未锁定时会切产品，不再反复调期限。
- 补单元回归：资产年龄匹配、期交年龄分类。

### Verified

- `python tests/test_units.py`：日期交集、计划/产品切换、资产年龄匹配、期交年龄分类全过。

## [0.3.4] - 2026-11-06

### Changed

- 术语统一：删除“本人单/双人单”；业务上只有一张保单，投保人/被保人是角色，同一人 `RelationToAppnt=00`，不同人按 01/02/03… 填关系。
- 代码内部 `dual` 改为 `separate`；`TC-001` 文件改名为 `TC-001-annuity-appnt-insured.md`；文档统一写“投保人=被保人 / 投保人≠被保人”。

### Verified

- `python tests/test_units.py`：日期交集、计划切换、产品切换全过。
- 仅改术语/变量名，未改承保路径；0.3.3 的 `P00025098068`、`P00025098045` 结果仍有效。

## [0.3.3] - 2026-11-06

### Fixed

- 规则命中即崩：`error_code` 经 `rule_index` 映射后从报文文案换成 CALCODE，但计数仍按文案先写，导致 `KeyError: 'ZLPD025188'`，第一次规则失败就中断。改为先归一 `error_code` 再计数（仍保留“同一错误连续 2 次熔断”）。
- 锁定姓名被静默替换：identity 杠杆里 `name = p["name"] if not locked else None` 写反，`--name 卡夫卡` 遇到“在途保单”重试时会变成随机姓名。改为锁定即回传原姓名。

### Verified

- `PNSA042/D99` 投保人=被保人（卡夫卡，60 岁，男）直接承保 `P00025098068`：`AppFlag=1`、`UWFlag=9`、保费 35、保额 100,000、趸交 1 年期、关系 00，1 次请求通过。
- 60 岁投保人只能投趸交：`PNGA001` 等期交产品报“期交产品，投保人年龄不得达到或超过60周岁”。
- 已知边界：`PNSA046/01N` 费率为 0（产品本身零费），承保成功但保费为 0，不适合当保费样本。
- `python tests/test_units.py`：通过。

## [0.3.2] - 2026-11-06

### Fixed

- 投保人=被保人时，成功输出 `relation=00`；投保人/被保人不同才用 CLI 的 `relation`（默认 01）。
- 停售产品未显式传历史 `date` 时，预检直接停止并提示“销售结束日，不含当日”，不再发无效 create。
- 产品/计划切换抽成 `_next_product`/`_adjust`，补单元回归。

### Verified

- `PPLQ025` 投保人=被保人直接承保 `P00025098042`，关系 00，`AppFlag=1`。
- `PPLQ023/13W` 投保人≠被保人直接承保 `P00025098045`，许临街/张跑跑，关系 01，`AppFlag=1`。
- `PNLQ003/39S` 不传 date：预检直接停“已停售”，未发 create。
- `python tests/test_units.py`：日期交集、计划切换、产品切换全过。

## [0.3.1] - 2026-11-06

### Added

- 成功结果直接带 `appnt_name`、`insured_name`、`relation`、`effective_date`。
- `timings` 拆出 `spec_ms`、`last_create_ms`、`total_ms`。

### Verified

- `PPLQ023/13W` 投保人≠被保人直接承保 `P00025098038`，`AppFlag=1`；结果：许临街/张跑跑、关系 01、生效 2026-11-07；`spec_ms=3275`、`create_ms=9496`、`total_ms=12800`。

## [0.3.0] - 2026-11-06

### Added

- `config/queries.json`：产品、计划、计划要素、责任、缴费、领取、附加险、限额、参数 9 条 SQL，全部按 `risk_code` 参数化。
- `scripts/live_catalog.py`：每次请求实时查 UAT3，把单产品配置装进内存 SQLite，复用 `catalog.build_spec`；`catalog.db` 只做兜底。
- `--products/--plans/--spec` 默认走实时查询；实时失败回退快照，并在 `_source`/`_live_error` 标记。
- 成功结果带 `appnt_name`/`insured_name`；成功/最终失败带 `timings.total_ms`。

### Verified

- `PPLQ023/13W` 实时查询直接承保 `P00025098036`，`AppFlag=1`，保费 10,000，保额 9,179.8；结果带许临街/张跑跑，总耗时 12.3s。
- `PPLQ025` 实时查询直接承保 `P00025098035`，`AppFlag=1`，保费 10,000，保额 27,896.8。
- `PNSR049/AMR1` 实时查询直接承保 `P00025098037`，`AppFlag=1`，保费 1,102.9。
- `spec PPLQ025` 实时查询约 3.6s（9 条 SQL + 内存编译）。

## [0.2.0] - 2026-11-06

### Fixed

- **DEF-002 年金领取时间**：从 `LMDutyGet`/`LMDutyGetRela`/`LDPlanDutyParam` 取 `GetYear/GetYearFlag/GetPeriod/GetPeriodFlag/GetIntv`，并补进 XML；优先选 `TYPE=0` 且名称含“年金”的领取责任。
- **参数白名单**：`InsuYear/PayEndYear/PayIntv/GetYear/GetIntv` 不在 `LMRiskParamsDef` 白名单时自动改到合法值；PPLQ025 不再发 `InsuYear=150`。
- **DEF-003 销售日期**：产品/计划取交集；结束日按“不含当日”回退一天。
- **DEF-007 起领/止领**：错误文案映射到 `get_terms`，只调领取时间，不再误换身份。
- **DEF-004 产品/计划切换**：未锁定计划/产品时，`plan`/`product` 杠杆会切到下一个候选；锁定则不换。
- **成功资产 warm start**：`latest_success(product, None)` 不再只匹配 `plan IS NULL`；拿到计划后重新查资产，复用上次金额/保费。
- **同一错误熔断**：同一 `errorCode` 连续 2 次无进展，停止并写诊断。
- **appnt 年龄/销售日期预检**：投保人年龄、产品/计划交集在发送前校验。

### Verified

- `PPLQ025` 直接承保 `P00025098027`，`AppFlag=1`，保费 10,000，保额 27,896.8。
- `PPLQ023/13W` 投保人≠被保人直接承保 `P00025098026`，`AppFlag=1`，保费 10,000，保额 9,179.8。
- `PNGA001` 直接承保 `P00025098028`，`AppFlag=1`，保费 147。
- `PNSR049/AMR1` 直接承保 `P00025098029`，`AppFlag=1`，保费 1,102.9。
- `PNLQ003/39S` 销售日期已修到合法区间，但历史生效日触发“保费或保额发生变化，不允许生效”；属于过期产品限制。
- `PMLQ017/65M` 同理：领取时间已修，历史生效日仍触发“保费或保额发生变化”。

### Known issues

- 实时查询 `LiveCatalog` 未落地，仍读 `catalog.db` 快照。
- 成功输出仍不直接带姓名/关系/生效日；分阶段耗时未加。
- 过期产品的历史生效日、保费一致性仍可能失败；随机造单应过滤非活跃产品。

## [0.1.2] - 2026-11-06

### Changed

- 造单主路径去掉试算：默认直接 `create`（`TryOrDeal=1 / DealType=3`），试算只保留给“问保费”场景。
- 测试系统失败单不清理；`diagnostics` 只用于排查，不作为避免脏数据的手段。

## [0.1.1] - 2026-11-06

### Fixed

- `sync_catalog.py` 改为临时库 + `os.replace` 原子替换。之前中断会把线上 `catalog.db` 清空；现在中断只留 `.tmp`，线上库不动。
- 全量同步实测：**216.99 秒**；产品数据 782 / 计划 9,820 / 计划要素 57,042 / 责任 1,095 / 缴费 1,242 / 领取 2,563 / 附加险 765 / 限额 775 / 参数 93,247，约 15 MB。

## [0.1.0] - 2026-11-06

### Added

- 本地产品库 `data/catalog.db`：产品、计划、责任、缴费、领取、附加险、限额、参数。
- `scripts/policy.py`：`sync` / `products` / `plans` / `spec` / `quote` / `create` / `trace` / `diagnose` / `rule`。
- ProductSpec 自动编译：按 `LMDuty.CalMode` 判断保额/保费方向，自动选择按险种/按计划、计划与期限。
- 自动闯关：每次独立 `PrtNo`/`TransSeq`/客户/XML，成功判定 `AppFlag=1`。
- 成功资产：`data/successes/` + `data/index.db`，保存 XML、`attemptLog`、`winningLevers`。
- 失败诊断：`data/diagnostics/`，只排查，不复用。
- 规则排查：`LCRULEVERIFYRESULT` + `WEBJSONTRANSLOG` + `LCCUWMASTER`，常见 `CALCODE` → 杠杆映射。

### Fixed

- **DEF-001**：原技能默认投保人=被保人；首次年金单现场补了投保人/被保人分别录入（`LCAppnt`/`LCInsured` 分离、关系、支付人）。0.1.0 已安装路径复测通过（`P00025098013`），**已关闭**。

### Known issues

- **DEF-002**：年金领取时间未完整映射/预检；PPLQ025、PMLQ017 分别报“必须录起领时间”“必须录入止领时间单位”。
- **DEF-003**：销售日期未取“产品 ∩ 计划”交集；PNLQ003 产品 2025-09-01 停售，技能仍发 2026-11-06。
- **DEF-004**：没有年金安全池；首次使用人工试了 4 个产品才选中 PPLQ023/13W。
- **DEF-005**：没有分阶段耗时输出。
- **DEF-006**：成功输出缺姓名/关系/生效日，需事后查库。
- **DEF-007**：“起领/止领”未映射到 `get_terms` 杠杆，可能被误判为 `identity`。

### Verified

- `PNGA001` 承保 `P00025097939`，`AppFlag=1`，保费 147。
- `PNSR049` 计划 `AMR1` 承保 `P00025097945`，`AppFlag=1`，保费 1,102.9。
- `PPLQ023` 计划 `13W` 承保 `P00025097956`，`AppFlag=1`，保费 10,000，保额 9,179.8，投保人许临街、被保人张跑跑。
- 2026-11-06 12:15 已安装路径复测：`PPLQ023/13W` 承保 `P00025098013`，未改代码，1 次成功，`AppFlag=1`，保费 10,000，保额 9,179.8；quote 3.25s / create 8.35s。
- `P00025097842` trace：`ruleEngineTB/HB` 均 Y，`LCCUWMASTER PassFlag=9`。

### Test infrastructure

- **INFRA-001**：两次独立子代理均在完成前失败，无 closing message；属于测试运行器问题，不是技能代码卡点。详见 `tests/INFRA-001-subagent-runner-failure.md`。
