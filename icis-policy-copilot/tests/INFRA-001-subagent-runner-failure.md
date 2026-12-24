# INFRA-001 子代理测试运行器失败

## 时间

2026-11-06 12:13–12:16

## 任务

用独立子代理从已安装路径测试年金投保人/被保人不同，避免主会话上下文影响。

## 现象

- 子代理 1（完整测试）：启动后未产出任何结果，状态 `failed before it finished`，无 closing message。
- 子代理 2（最小化只跑一条 quote）：同样 `failed before it finished`，无 closing message。
- 子代理 1 在收到“只报告最后错误”的消息后重新进入 running，但最终被停止，仍无结果。

## 根因（12:36 复查 session 日志）

**不是没加载到技能，是子代理根本没有拿到模型响应。**

两个子代理的 `session.v4.jsonl.zstd` 都显示：

```text
assistant/attempt:
  inputTokens=0, outputTokens=0
  finish.reason.failure:
    429: {"type":"server_error",
          "message":"Upstream request failed: [overloaded] the server is overloaded; retry shortly"}
    code=RATE_LIMIT

turn/end:
  reason=error
  code=RATE_LIMIT
```

关键证据：

- 没有 `tool/call`，没有 `tool/result`；模型连第一个 token 都没返回，不可能加载技能或执行命令。
- `llm/retry` 显示重试 5 次，退避 2s/4s/8s，仍然全部 429。
- 子代理 2 从 12:14:23 开始，到 12:14:53 结束，5 次重试全部 429。
- 子代理 1 首轮 6 次 429；我们发消息后第二轮才拿到模型响应，但已被停止。
- 子代理 provider：`opencode-go`，model：`deepseek-v4.1-flash`，reasoning effort：`max`。
- 两个子代理几乎同时启动，放大了上游并发压力。

## 影响

- 无法用独立子代理完成本次测试；
- 这是**测试运行器/子代理基础设施的程序级卡点**，不是 `icis-policy-copilot` 技能代码的卡点；
- 不能据此判定技能失败。

## 回退验证

在已安装路径本地执行同一场景（未改任何代码）：

```text
quote:  ok=true, Y, 1 attempt, 3.25s, 保费 10000, 保额 9179.8
create: ok=true, AppFlag=1, 1 attempt, 8.35s, 保单 P00025098013
```

数据库核验：

```text
投保人 许临街 / 被保人 张跑跑 / 关系 01
保费 10000 / 保额 9179.8 / 生效 2026-11-07
ruleEngineTB/HB 均 Y / LCCUWMASTER PassFlag=9
```

## 修复建议

1. **不要同时 spawn 多个子代理**：这次两个同时启动，`opencode-go` 直接 429；串行/错峰。
2. **给子代理 provider 配 fallback**：`opencode-go` 429 时切备用 provider/model，不要 5 次都撞同一个上游。
3. **测试子代理降级**：`reasoningEffort` 从 `max` 降到 `medium/low`，减少请求体积和上游压力。
4. **runner 把错误传回父代理**：现在只显示 `failed before it finished`，父代理看不到 429；应把 `turn/end.reason.error` 原样带回。
5. **429 退避加长/熔断**：当前 5 次、2/4/8s 退避不够；overloaded 持续时应熔断并提示稍后重试。

## 结论

- **不是技能没加载**：模型 0 token 返回，连 tool call 都没有，谈不上加载技能。
- 技能程序级：**PASS**（已安装路径、无代码修改、quote/create 均成功）。
- 子代理测试基础设施：**FAIL（INFRA-001，根因 429 RATE_LIMIT）**。
- 需要修的是子代理 provider/runner，不是 `icis-policy-copilot` 技能代码。
