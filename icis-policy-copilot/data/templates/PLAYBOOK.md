# 默认模板收集 Playbook（子代理执行手册）

主控：Claude 主会话。执行：最多 4 个并行子代理，按批次滚动，完成一个补一个。

## 1. 目标

为 `data/templates/products.json` 里的每个产品，找到一个**默认模板**：

> 一组页面可锁定的参数，使得**全新随机身份、第一次 `create` 请求**就拿到
> `ResultCode=Y + SuccFlg=S + AppFlag=1`。

模板会以 `data/templates/<CODE>.json` 落盘，主控再合并进 prompt-studio 的「加载默认模板」按钮。

## 2. 已确认口径（不可偏离）

| 项 | 口径 |
|---|---|
| 产品清单 | `prompt-studio/data/catalog.js` 下拉里的 77 个在售主险，以 `products.json` 为准 |
| 性别/年龄 | **锁定在模板里**（费率表按性别/年龄匹配） |
| 姓名/证件/手机/地址/职业/银行卡 | 每次随机，模板不记录具体身份 |
| 生效日期 | 不传，技能自动选销售区间内日期 |
| 通过标准 | **一次请求成功**：`--max-attempts 1`，`ok=true` 且 `result.app_flag="1"` |
| 请求预算 | **每个产品最多 6 次 `create` 请求**（失败也计数） |
| 不可造 | 最多试 6 次后写 `blocked` + 证据，不硬造、不伪造 |

## 3. 上下文文件（先读再动手）

| 文件 | 用途 |
|---|---|
| `data/templates/products.json` | 77 个产品的 limits / whitelist / plans / driver / defaults |
| `data/products/<CODE>.json` | 产品经验：`status`、`recipes`、`needDuty`、`forceRisk`、`insuAccounts`、`pitfalls`、`evidence` |
| `data/successes/<CODE>_*.json` | 历史成功资产（**最强种子**），`xml` 字段是完整成功报文 |
| `data/verified/index.jsonl` | 覆盖 runner 的 historical input / 结论 |
| `references/business-rules.md` | 责任明细、计划模式、失败分层（L0~L3）等实测规则 |
| `config/env.json` | 目标环境（UAT3），只读 |

## 4. 每个产品的执行流程

### Step 0 读经验

1. 如果 `data/templates/<CODE>.json` 已存在 → 跳过（不覆盖）。
2. 读 `data/products/<CODE>.json`：有没有 `needDuty` / `forceRisk` / 历史 `pitfalls`。
3. 找 `data/successes/<CODE>_*.json`（按文件名时间倒序），**优先复用最近成功资产的参数**：
   - `asset["plan"]`、`asset["intent"]` 里的 sex/age/amount/prem/pay_intv/insu_year/pay_end_year/get_*
   - `asset["xml"]` 里 `<ProductDetails>` 的最终值（**以报文为准**，因为可能是重试后调整过的）
4. 读 `data/verified/index.jsonl` 里该产品的 `input`（如果有）。

### Step 1 选参数（没有成功资产时）

- **被保人**：sex 默认 0（男）；若产品女性专属才用 1。age：优先资产年龄；否则 39；若不在 `[min_age,max_age]` 取区间中值（向下取整）。
- **投保人**：默认同被保人（不传 appnt 参数）。若 `insured_age < 18` 或产品 `min_appnt_age` 明显大于被保人年龄 →
  必须另给成年投保人：`--appnt-sex 0 --appnt-age 40`（此时自动变成「不同人」）。
- **计划**：`plan_count > 0` → 显式 `--plan <code>`（优先成功资产/`default_plan`）；无计划 → 不传。
- **金额**：`driver=amount` → amount 优先取资产 observed，否则 100000；
  夹到 `[min_amnt, max_amnt]` 内（max 为 0/空时按 100000 用）。
  `driver=premium` → prem 优先取资产，否则 10000，夹到 `[min_prem,max_prem]`。
- **期限**：优先成功资产/recipe 要素，其次 `defaults`（必须在该产品 whitelist 内），再其次 whitelist 第一个值。
  `pay_intv` 默认 12 若在白名单，否则白名单第一个。
- **领取三项**：只有白名单有 `GetYear/GetPeriod/GetIntv` 时才传；优先资产，否则白名单第一个值。
- **生效日期**：不传（自动）。
- **份数**：仅当产品 `cal_mode=O`（按份数）才用 `--mult`，默认不传。

> 金额/年龄/期限都必须是"用户可以在页面上锁定"的字段；最终模板要把它们全部写清楚。

### Step 2 发请求（每次 1 次预算）

```powershell
cd C:\Users\xulij\.agents\skills\icis-policy-copilot
python scripts\policy.py create --product <CODE> [--plan <PLAN>] --sex 0 --age 39 `
  --amount 100000 [--pay-intv 12 --insu-year 10 --pay-end-year 10] `
  --commit --max-attempts 1
```

- 输出是 JSON：`ok`、`result.app_flag`、`result.cont.contno/prtno/prem/amnt`、`attempts`、`asset`（成功资产路径）。
- `attempts` 就是本次消耗的请求数（应等于 1，若 0 说明预检就拦下了，没发请求）。
- 每次调用都计入该产品的 6 次预算；失败也算。

### Step 3 判定

成功 = `ok == true` 且 `result.app_flag == "1"`。
成功立即去 Step 4 **收工该产品**，不要再发请求。

### Step 4 成功后提取"报文参数"（用户明确要求）

从 `output["asset"]` 指向的成功资产里读 `xml`，提取最终请求参数：

```python
import json, re
case = json.load(open(asset_path, encoding="utf-8"))
xml = case["xml"]
def tag(name):
    m = re.search(r"<%s>(.*?)</%s>" % (name, name), xml, re.S)
    return m.group(1) if m else None
params = {k: tag(k) for k in ("ContPlanCode", "DutyCode", "Amnt", "Prem", "PayIntv",
                              "InsuYear", "InsuYearFlag", "PayEndYear", "PayEndYearFlag",
                              "GetYear", "GetYearFlag", "GetPeriod", "GetPeriodFlag",
                              "GetIntv", "Mult", "CValiDate")}
```

同时从 `case["person"]` 取出生日期（同人是一个 dict；不同人是 `{"appnt":…, "insured":…}`），
模板里记录 `sex/age/birthday`。

### Step 5 写模板文件

见第 6 节 schema，写到 `data/templates/<CODE>.json`。

## 5. 失败 → 杠杆（每个杠杆最多用 2 次）

| 核心报错/现象 | 动作 |
|---|---|
| `产品须以计划投保！` | 先补 `--plan`；仍不行 → 按 business-rules §3 给该产品设 `needDuty=true` 再试（Duty 由技能自动取第一个责任） |
| `此产品不可按计划方式投保` | 给产品设 `forceRisk=true`，不传 `--plan` |
| `null`（L1，内部异常） | 查是否为责任明细/领取要素缺失；设 `needDuty=true`；核对期限组合在费率表是否存在（见下） |
| `保费或保额发生变化，不允许生效` | 日期问题，确认未传 `--date`；产品过期则 `blocked/off_sale` |
| 保额/保费超限 | 夹到限额内（模板记录夹后值） |
| 年龄/期限/缴费不匹配 | 换白名单内组合（年龄优先 39，其次区间中值；期限按白名单） |
| 销售日期区间 | 不传日期；仍报 → `blocked/off_sale` |
| 手机号重复/相似客户/在途保单 | 换身份重发（新请求，计入预算），最多 2 次；仍不行按 `rule_blocked` |
| SOAP 超时/系统异常 | 重试 1 次（算 1 次请求）；仍异常按 `system_error` |

**费率表缺行**（经常表现为 `null` 或"保费计算失败"）：
产品的 `LMDutyPay.CalCode` 可在 `ICIS_PRD.LMCALMODE` 查到算费 SQL，SQL 的 WHERE 子句列出费率表过滤条件
（insuyear / payendyear / age / sex / ContPlanCode 等）。可以用 `scripts/db.py` 只读查询对应 `RATE_*` 表，
确认候选组合是否有费率行，再决定下一次请求的性别/年龄/期限组合。

**产品级标记（needDuty / forceRisk）**：
只允许改你负责的产品的 `data/products/<CODE>.json`，通过 `product_notes` 的 API 写入（不要手改 index.json）：

```python
import sys; sys.path.insert(0, r"C:\Users\xulij\.agents\skills\icis-policy-copilot\scripts")
import product_notes
prof = product_notes.get("<CODE>"); prof["needDuty"] = True
prof["needDutyReason"] = "<原因，含日期>"
product_notes.put("<CODE>", prof)
```

只有它**帮你成功**才保留；没帮上就撤销，并在最终报告说明。改完跑 `python scripts\product_notes.py verify`。

## 6. 模板 JSON schema

### verified

```json
{
  "product": "PNLD027",
  "name": "招商信诺重大疾病保险C款（互联网专属）",
  "category": "重疾",
  "status": "verified",
  "reason": null,
  "plan": "45W",
  "persons": {
    "same": true,
    "insured": {"sex": 0, "age": 39, "birthday": "1987-11-23"},
    "appnt": null
  },
  "driver": "amount",
  "amount": 400000,
  "prem": null,
  "terms": {"pay_intv": 12, "insu_year": 10, "pay_end_year": 10,
            "get_year": null, "get_period": null, "get_intv": null, "mult": null},
  "duty": null,
  "product_flags": {"needDuty": null, "forceRisk": null},
  "request_params": {
    "ContPlanCode": "45W", "DutyCode": null, "Amnt": "400000", "Prem": "",
    "PayIntv": "12", "InsuYear": "10", "InsuYearFlag": "Y",
    "PayEndYear": "10", "PayEndYearFlag": "Y", "GetYear": "", "GetYearFlag": "Y",
    "GetPeriod": "10", "GetPeriodFlag": "Y", "GetIntv": "0", "Mult": "1",
    "CValiDate": "2026-11-24"
  },
  "evidence": {"contno": "P00025101493", "prtno": "R1068487942",
               "prem": "1852.8", "amnt": "400000.0", "appflag": "1"},
  "attempts_used": 1,
  "attempt_log": [
    {"n": 1, "contno": "P00025101493", "result_code": "Y", "result_msg": "…", "params": "…"}
  ],
  "verifiedAt": "2026-11-23T10:48:47",
  "command": "python scripts\\policy.py create --product PNLD027 --plan 45W --sex 0 --age 39 --amount 400000 --pay-intv 12 --insu-year 10 --pay-end-year 10 --commit --max-attempts 1",
  "note": ""
}
```

### blocked

```json
{
  "product": "PMLD024",
  "name": "招商信诺特定疾病保险B款",
  "category": "重疾",
  "status": "blocked",
  "reason": "config_missing",
  "detail": "核心返回：…（原话）；已确认 LDPlan/LDPlanRisk 无数据",
  "attempts_used": 6,
  "attempt_log": [{"n": 1, "contno": "…", "result_code": "N", "result_msg": "…"}],
  "checkedAt": "2026-11-23T…"
}
```

`reason` 取值：`off_sale` / `config_missing` / `rate_gap` / `rule_blocked` / `document` / `system_error` / `unknown`。

> 注意：`attempt_log` 只记录**你本次跑的**请求；历史失败写进 `detail` 即可。

## 7. 预算与计数

- 每个产品 6 次请求上限，按 `policy.py create` 的 `attempts` 累加。
- 建议顺序：先 1 次最强种子（成功资产/产品经验），失败后针对错误换 1~2 个杠杆，再不行才逐项对齐白名单。
- 不允许为了"多试"而重复发相同参数的请求：同参失败两次即换杠杆。
- 同一错误连续 2 次无进展 → 停止该产品，写 `blocked`。

## 8. 禁止事项

- 不修改 `scripts/`、`config/`、`prompt-studio/` 下的文件；不 `git` 操作。
- 不跑 `coverage` / `batch` / 批量脚本（会造出大量计划外保单）。
- 不清理/删除任何历史失败单或成功资产。
- 不伪造影像/健康告知/签名；不碰生产环境；不改 BRMS 规则。
- 不越界改其他产品的 `data/products/*.json`。
- 不把"重试后碰巧通过"当作模板：模板必须能由页面锁定的参数直接复现（人员随机）。

## 9. 最终报告格式（回给主控）

```
批次 N 完成
- CODE1  ✅ verified  plan=… sex=… age=… amount/prem=… pay=…/…/…  contno=P…  请求 1 次
- CODE2  ⛔ blocked   reason=…  请求 6 次  证据：…
…
共 X 个：通过 Y，阻塞 Z；模板文件已写入 data/templates/
```
