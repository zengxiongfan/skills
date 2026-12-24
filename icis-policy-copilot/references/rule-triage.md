# 规则失败排查（速查）

## 三张表

| 表 | 用途 | 关键点 |
|---|---|---|
| `WEBJSONTRANSLOG` | 规则引擎调用台账 | `TRANSCODE=ruleEngineTB/ruleEngineHB`；没记录≠没调 |
| `LCRULEVERIFYRESULT` | **只存不通过规则** | `TYPE='R'` 规则引擎；`TYPE='I'` 核心 |
| `LCCUWMASTER` | 核保结论 | `PASSFLAG=9` 通过；`STATE=9` |

## 查询

```sql
-- 调用台账
SELECT SERIALNO, TRANSCODE, CONTNO, PRTNO, RESULTCODE, RESULTMSG, CREATE_TIME
FROM ICIS_PRD.WEBJSONTRANSLOG
WHERE (CONTNO=:contNo OR PRTNO=:prtNo)
  AND TRANSCODE IN ('ruleEngineTB','ruleEngineHB')
ORDER BY CREATE_TIME;

-- 不通过规则
SELECT TYPE, RULETYPE, SUBRULETYPE, PRTNO, RISKCODE, UWCODE, CALCODE,
       REMARK, REMARK2, CREATE_TIME
FROM ICIS_PRD.LCRULEVERIFYRESULT
WHERE (CONTNO=:contNo OR PRTNO=:prtNo) AND TYPE='R'
ORDER BY CREATE_TIME;

-- 核保结论
SELECT CONTNO, UWNO, PASSFLAG, STATE, AUTOUWFLAG, UWGRADE
FROM ICIS_PRD.LCCUWMASTER WHERE CONTNO=:contNo ORDER BY UWNO;
```

## 分诊树

```text
有 R 行
  ├─ 资料类（影像/提示书/声明/签名/健康告知）→ 不能伪造；换产品/计划或停
  ├─ 客户历史（在途/未核保/相似客户/黑名单/累计风险保额）→ 换身份/联系方式
  ├─ 金额类（保额/保费/份数/收入比）→ 调金额或换计划
  ├─ 期限类（年龄/保险期间/缴费期间）→ 调期限/计划
  └─ 产品类（停售/渠道/费率缺失）→ 换计划/产品；产品编码锁定则停

没 R 行 + ruleEngine Y
  → 规则通过；查算费/产品/支付/客户/影像

没 R 行 + 没 ruleEngine
  → 没走到规则引擎；查 rule_switch、更早的字段/算费失败

ruleEngine N / 超时
  → 系统异常；先修系统，不改业务数据
```

## 杠杆映射

| 现象 | 优先改 |
|---|---|
| 手机号重复 | 手机号 |
| 在途/未核保/相似客户/黑名单/累计风险 | 证件号/姓名/手机号（整套身份） |
| 保额/保费/份数超限 | 金额（生成字段）或计划 |
| 年龄/保险期间/缴费期间 | 期限/计划 |
| 销售日期/停售 | 生效日/计划 |
| 影像/提示书/声明/签名/健康告知 | 不伪造；换产品/计划或停 |
| BRMS 超时/500 | 同请求重试，不改数据 |

## CALCODE → 杠杆（v0.1 已内置）

| CALCODE | 现象 | 杠杆 |
|---|---|---|
| `ZLPD025188` | 在途/未核保保单 | `identity` |
| `CLPDGG0016` / `CLPDGG0019` | 性别与证件不一致 | `identity` |
| `CALCKD0212` | 同一手机号超过 3 人 | `phone` |
| `UWZYFB1642` / `UWZYFB1638` | 邮箱超过 3 人 | `email` |
| `UWZYFB1423` / `UWZYFB1426` | 地址不详细 | `address` |
| `YANG001139` | 长险不能用信用卡 | `payment` |
| `CLPDGG0116` / `CLPDGG0117` | 工作单位必填 | `job` |
| `TBNA180351` / `ZLPD026294` / `ZLPD026296` | 影像/提示书缺失 | `document`（停） |
| `CALCKD0130` / `CALCKD0133` | 证件留存 | `document`（停） |

`document` 不允许伪造；直接停并解释。其他杠杆都只改 AI 生成字段，用户锁定字段先问。

## 输出

先给结论（通过/不通过/系统异常），再给命中规则 `CALCODE + REMARK`，最后给“能改/不能改/建议”。不要只报“失败”。
