# 3 功能的设计说明

## 是否特需部就诊

**功能位置/范围**：【理赔管理】-【基础配置】-【理赔编码维护】

**功能简述**：明确哪些企补保单属于特需就诊保单，供安城迈科识别被保险人是否特需部就诊。

**业务规则**：

| 条件 | 结果 |
| --- | --- |
| 保单层含 SNOIP 标识 | 推送 Y |
| 不符合条件 | 推送空值 |

**前端修改**：
1. `ReceiptQuery.html`：新增字段<是否特需部就诊>。
2. `ReceiptDetailUpd.html`：新增字段并做只读控制。

**后端修改**：
1. `EpibolyCaseService.UploadSingleCase`：推送新增 `isSpecialDeptJudge`。

```java
// EpibolyCaseService.UploadSingleCase
String tSpecialDeptJudge = "N";
if (epibolyCaseMapper.countSnoipPolicy(llregister.getCUSTOMERNO()) > 0) {
    tSpecialDeptJudge = "Y";
}
caseinfo += "&isSpecialDeptJudge=" + tSpecialDeptJudge;
```

**数据库变更**：LLRECEIPT 新增 ISSPECIALDEPT，详见 6.1.2；配置见 6.2.1。

## 福利树配置

**功能位置/范围**：【福利管理】-【保单理赔福利录入】

**功能简述**：福利配置新增是否特需部就诊因子。

**前端修改**：无。

**后端修改**：
1. `PolicyBenefitSetService.addBenefit`：新增 ISSPECIALDEPT 插入逻辑。

**数据库变更**：LCCLAIMBENEFIT、LCCLAIMCONDITION 新增 ISSPECIALDEPT。

# 6 数据库设计

## 6.1 表结构变更

### LCCLAIMBENEFIT（新增字段）

| 表字段 | 字段类型 | 注释 | 非空 | 备注 |
| --- | --- | --- | --- | --- |
| BENEFITNO | VARCHAR2 | 福利编码 | 否 |  |
| ISSPECIAL | VARCHAR2 | 是否特需 | 是 |  |
| ISSPECIALDEPT | VARCHAR2 | 是否特需部就诊 | 是 | 本次新增字段 |

### LCCLAIMADDHOSPITALINFO（新增表）

| 表字段 | 字段类型 | 注释 | 非空 | 备注 |
| --- | --- | --- | --- | --- |
| SERIALNO | VARCHAR2(20) | 序列号 | 是 | 主键 (PK) |
| BENEFITNO | VARCHAR2(20) | 福利要素编号 | 是 |  |
| ISINCLUDE | VARCHAR2(10) | 是否包含 | 否 |  |

### FormulaConfig（新增表）

| 表字段 | 字段类型 | 注释 | 非空 | 备注 |
| --- | --- | --- | --- | --- |
| SERIALNO | VARCHAR2(100) | 流水号 | 是 | 主键 (PK) |
| FORMULA | VARCHAR2(1000) | 理算公式 | 是 |  |

## 6.2 码值变更

### 免赔额抵扣顺序（新增码值配置）

配置说明：新增免赔额抵扣顺序码值，供福利配置页下拉选择。

LDCODE：

| CODETYPE | CODE | CODENAME |
| --- | --- | --- |
| deductibleorder | 1 | 社保内->部分自付->自费 |

### 表主健序列号配置新增（LCCLAIMADDHOSPITALINFO）

配置说明：为新增表配置主键序列号。

LDMaxNo：

| NOTYPE | NOLIMIT | MAXNO |
| --- | --- | --- |
| ADDHOSPITALNO | SN | 0 |

### 新增理赔编码码值｜意外医疗事件-次免赔抵扣产品

配置说明：注册码表类型并新增码值。

LDDATADICTIONARY：

| CODETYPE | CODETYPENAME |
| --- | --- |
| AME-POD | 意外医疗事件-次免赔抵扣产品 |

LDCODE：

| CODETYPE | CODE | CODENAME | CODEALIAS |
| --- | --- | --- | --- |
| AME-POD | HNSR004 | 招商信诺附加意外伤害团体医疗保险B款 | 意外医疗事件-次免赔抵扣产品 |

### 参数表新增（LDPARAM）

配置说明：新增一个业务参数，用于控制是否启用。

LDPARAM：

| PARAMCODE | PARAMNAME | PARAMVALUE |
| --- | --- | --- |
| CLAIM_SWITCH | 理赔开关 | 1 |
