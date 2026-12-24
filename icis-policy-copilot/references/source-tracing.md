# 源码级定位结论（2026-11-16）

> 出单承保接口源码：`D:\CODE\ciis-codeNEW\ciis-code\java`
> 入口类：`com.sinosoft.webservice.service.continput.WebContService`（`LDSERVICEINFO` 里 010001 → 该类）
> 方法：错误文案反向 grep → 读校验条件 → 反推报文该送什么。**比盲试报文高效得多。**

## 1. PVLE013 投连险：不是报文问题，是核心校验顺序限制

### 校验点

`WebContInputBL.java:3369-3380`：

```java
// 如果险种是投连险，但是没有传入账户投资信息的话，校验住
if (tLCPerInvestPlanSet.size() <= 0) {
    String sql = "select 1 from lmriskapp where risktype3 = '3' and riskcode = '...'";
    if (StringUtils.isNotBlank(risktype3)) {
        CError.buildErr(this, "该保单为投连险保单，必须传入账户信息！");
```

### 报文结构（`WebContInputBL.java:3273-3340`）

```xml
<Risk>
  ...
  <InsuAccounts>
    <InsuAccCounts>2</InsuAccCounts>   <!-- 必须等于 LMRiskToAcc 的记录数 -->
    <InputMode>0</InputMode>           <!-- 只接受 0(按金额) / 1，2 会被拒 -->
    <InsuAccount>
      <InsuAccNo>SSK60</InsuAccNo>     <!-- 账户号码 -->
      <InsuAccName>灵动A型账户</InsuAccName>
      <InsuAccBala>6000</InsuAccBala>  <!-- InputMode=0 时必填，数字 -->
      <AccountRate>0.5</AccountRate>   <!-- InputMode=1 时必填 -->
      <Currency>01</Currency>
    </InsuAccount>
    ...
  </InsuAccounts>
</Risk>
```

PVLE013 的账户（`LMRiskToAcc`）：`SSK60 灵动A型账户`、`SMM20 货币A型账户`——**必须两个都传**，
`checkRiskAccCount` 会比对数量（`WebContInputBL.java:3392-3409`）。

### 为什么补了账户还是失败

带上账户后错误变成：

```
同一缴费帐户下的所有投资帐户的投资金额之和不等于该缴费帐户下的总保费(0.0),请重新录入
```

源码在 `LCPerInvestPlanBL.java:179-202`：

```java
LCPremDB tLCPremDB = new LCPremDB();
String sQL = "select * from LCPrem where polno='...' and PayPlanCode='...'";
...
if (Arith.round(a, 2) != sumpay) { CError.buildErr(...); }
```

**总保费来自 `LCPrem` 表——那是承保落库后才生成的表。** 试算阶段 `LCPrem` 没有记录，
`sumpay` 必然为 0，而账户投资金额不可能为 0（还要大于等于 0 且与保费相等）→ 试算阶段**必然失败**。

**结论**：PVLE013 无法用 `quote` 验证，只能走 `create`（真实承保）才可能通过。
这不是报文缺陷，是核心的校验顺序限制。

### 端到端实测（2026-11-16 14:30）

报文侧已完全按源码要求拼好（`InsuAccCounts=2`、`InputMode=0`、
`SSK60 灵动A型账户 5000.00` + `SMM20 货币A型账户 5000.00`、`TempFee/PayMoney=10000`），
三条路径全试过：

| 路径 | TryOrDeal | 结果 |
|---|---|---|
| 按险种 | 0（quote） | 总保费(0.0) 不匹配 |
| 按险种 | 1（create） | 总保费(0.0) 不匹配 |
| 计划 W01 | 1（create） | 总保费(0.0) 不匹配 |
| 计划 W02 | 1（create） | 总保费(0.0) 不匹配 |

**全部卡在 `LCPrem` 这个点**：`LCPerInvestPlanBL` 的 INSERT 分支在算费落库前就校验总保费，
`LCPrem` 表此刻为空 → `sumpay=0` → 任何非零账户金额都对不上。

历史 89 张 PVLE013 成功单说明产品本身可造，但**不是通过 010001 这条路径**（或需要前置的账户登记交易）。
需核心侧确认投连险的正确投保入口。

**已实现的能力**：`xml_builder` 现在支持 `Risk/InsuAccounts` 节点，账户清单来自配方
`product_recipes.json` 的 `insuAccounts` 字段（从 `LMRiskToAcc` 抄）。核心侧给出正确入口后，
这一层可以直接复用。

## 2. PNSA047 保费计算失败：定位到算费算法

### 校验点

`TempEndowmentDeal.java:334-358`：

```java
String tPremSql = "select calcode from lmdutypay a where payplancode in (select payplancode from lmdutypayrela "
        + "where dutycode = (select dutycode from lmriskduty where riskcode='" + tRiskCode + "'))";
String tCalCode = mExeSQL.getOneValue(tPremSql);
if (StringUtils.isBlank(tCalCode)) { ...找不到算法... }

Calculator mCalculator = new Calculator();
mCalculator.setCalCode(tCalCode);
mCalculator.addBasicFactor("Get", tAmnt);          // 保额
mCalculator.addBasicFactor("PayIntv", tPayintv);
mCalculator.addBasicFactor("InsuYear", tInsuyear);
mCalculator.addBasicFactor("InsuYearFlag", tInsuyearflag);
mCalculator.addBasicFactor("PayEndYear", tPayEndYear);
mCalculator.addBasicFactor("PayEndYearFlag", tPayEndYearFlag);
mCalculator.addBasicFactor("Sex", tSex);
mCalculator.addBasicFactor("AppAge", ...);
mCalculator.addBasicFactor("ApplyDate", mCValiDate);
Double result = PubFun.round(Double.parseDouble(mCalculator.calculate()), 2);
if (result <= 0) { buildError("calPMLE017Amnt", "保费计算失败：..."); }
```

要点：

- 因子名是 **`Get`**（不是 `Amnt`）；
- `tInsuyear/tPayEndYear/tPayIntv` 来自 **`LDPlanDutyParam`（计划要素）**，不是报文——第 300-330 行；
- 只要 `calculate()` 返回 ≤ 0 就报这个错，掩盖了真实原因（费率行缺失 / 因子不匹配 / tAmnt 为 0 都可能）。

定位下一步：查 `tCalCode` 对应费率表在「该年龄/性别/期间/日期」下是否有行。

## 3. 顺带修掉的通用缺陷：`TempFee/PayMoney` 硬编码

`base_shell.xml` 里 `InputData/TempFee/PayMoney` 写死 `200000.0`，`xml_builder` 从不覆盖它——
**所有产品的报文都带着 20 万缴费金额**。已在 `xml_builder.build()` 修正：按 `intent.prem` 写，
没有保费则清空，并把 `PayDate` 改成生效日。

修复后全量回归：71/75 不变，零回归。
