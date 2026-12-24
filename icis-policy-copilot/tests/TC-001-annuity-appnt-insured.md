# TC-001 年金：投保人与被保人不同

## 输入

- 类别：年金
- 投保人：许临街
- 被保人：张跑跑
- 保费：10,000
- 其他：随机

## 期望

- 自动选一个可承保的年金产品/计划；
- 投保人、被保人姓名保持用户输入；
- 投保人/被保人为两个不同客户，关系合法；
- 保费 10,000，核心反算保额；
- 最终 `AppFlag=1`。

## 实际（0.1.0）

- 产品/计划：PPLQ023 / 13W；
- 保单：P00025097956；
- 保费 10,000，保额 9,179.8；
- 投保人许临街、被保人张跑跑，关系 01；
- `AppFlag=1`，`UWFlag=9`；
- `ruleEngineTB/HB` 均 Y，`LCCUWMASTER PassFlag=9`；
- 1 次承保成功，无自动重试。

## 0.1.0 已安装路径复测（2026-11-06 12:15）

- 路径：`D:\AI\skills\icis-policy-copilot`
- 未改任何代码
- quote：`ok=true`，1 次，3.25 秒，保费 10000，保额 9179.8
- create：`ok=true`，1 次，8.35 秒，保单 `P00025098013`，`AppFlag=1`
- 数据库核验：投保人许临街、被保人张跑跑、关系 01、保费 10000、保额 9179.8、生效 2026-11-07
- trace：`ruleEngineTB/HB` 均 Y，`LCCUWMASTER PassFlag=9`

结论：**已安装路径下不需要现场改代码，DEF-001 回归通过。**

## 子代理执行备注

两次独立子代理均在完成前失败，无 closing message；属于测试运行器问题，见 `INFRA-001-subagent-runner-failure.md`。本次复测为本地回退执行，不代表子代理通过。

## 结论

- 首次使用（0.1.0 前）：业务结果通过，但技能因 **DEF-001（默认投保人=被保人）** 需要现场改代码，判定为技能缺陷。
- 0.1.0 已安装路径复测：未改代码，1 次承保成功，DEF-001 **回归通过、关闭**。
- 子代理执行未通过，属于 **INFRA-001** 测试运行器问题，另案处理。

## 回归方式

```powershell
cd D:\AI\skills\icis-policy-copilot
python scripts\policy.py create --product PPLQ023 --plan 13W --prem 10000 `
  --appnt-name 许临街 --insured-name 张跑跑 `
  --appnt-sex 0 --appnt-age 40 --insured-sex 1 --insured-age 38 `
  --relation 01 --max-attempts 8 --commit
```

期望：不改代码、一次或自动重试后 `AppFlag=1`，姓名/关系/保费保持。
