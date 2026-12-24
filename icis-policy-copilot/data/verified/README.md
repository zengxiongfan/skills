# data/verified — 产品覆盖经验

这里放“已经跑过、可复现”的产品级经验，**按环境分目录**，不放完整产品配置。

## 文件

```text
data/verified/<env>/index.jsonl   机器可读的覆盖矩阵，一行一个 product/plan（env=UAT|SIT）
data/verified/<env>/summary.json  最近一次 coverage 运行的汇总（按大类/失败原因/配置告警）
data/verified/<env>/l2_summary.json 每个大类的 create 结果（L2）
config/verified_schema.json       唯一 schema（env 必填 / 字段/状态/原因枚举）
data/verified/README.md           本说明
```

`index.jsonl` 由 `python scripts/policy.py coverage` 生成，不手工编辑；人工补充写在 `notes` 或 `references/`。
历史 UAT3 数据已迁移到 `data/verified/UAT/` 并补 `env=UAT`；SIT 首次运行会写入 `data/verified/SIT/`，
两个环境的记录互不复用。

## 一条记录长什么样

```json
{
  "schema_version": 1,
  "env": "UAT",
  "system": "ICIS",
  "schema": "ICIS_PRD",
  "product": "PPLQ025",
  "plan": null,
  "mode": "risk",
  "status": "verified",
  "input": {"sex": 0, "age": 40, "prem": 10000, "amount": null, "pay_intv": null, "relation": "00"},
  "expected": {"appflag": "1", "prem": 10000, "amnt": 27896.8, "plan": null},
  "result": {"contno": "P00025098362", "attempts": 1, "total_ms": 7630},
  "notes": ["get_year=5", "pay_end_year=3"],
  "evidence": "data/successes/PPLQ025_RISK_20261106-*.json",
  "verified_at": "2026-11-06T19:00:00+08:00",
  "skill_version": "0.5.1"
}
```

## 状态

| status | 含义 |
|---|---|
| `verified` | 真实 create 成功，AppFlag=1 |
| `blocked` | 明确不可承保（停售/年龄上限/硬规则），有原因 |
| `unverified` | 还没跑 |
| `stale` | 跑过，但产品/配置/版本已变，需重跑 |

## 规则

1. 只有最终 `AppFlag=1` 才写 `verified`；失败过程不写成经验。
2. 失败记忆只在“失败 → 修复 → 最终成功”后写，且记录 error_code → lever。
3. 不复制完整产品配置，只存最小可复现输入、期望结果、证据路径。
4. 不放真实客户 PII；测试客户是生成的，可以留。
5. 实时产品数据 > 已验证经验 > 失败记忆 > 人工笔记；冲突时以实时数据为准。
6. 产品下架/版本升级后，旧记录标 `stale`，不直接删。
7. 每条记录必须带 `env`，只能被同环境复用；跨环境复用视为缺陷。
