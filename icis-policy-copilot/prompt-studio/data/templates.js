// 由 data/templates/*.json 合并生成，不要手改；重跑 python data/templates/build_studio.py
window.TEMPLATES = {
 "generated_at": "2026-11-23T11:41:09",
 "source": "data/templates/*.json（每个产品一次实测即 AppFlag=1 的参数组合）",
 "count": 77,
 "verified": 73,
 "blocked": 4,
 "templates": {
  "PMLD024": {
   "product": "PMLD024",
   "name": "招商信诺特定疾病保险B款",
   "category": "重疾",
   "status": "blocked",
   "reason": "config_missing",
   "detail": "核心返回：第1次「PMLD024,产品须以计划投保！」；带 Duty（needDuty=true，DutyCode=PMLD024092）后第2/3次均为 ResultMsg=null（L1，无规则/核保记录）。已核查 UAT3：LDPlan/LDPlanRisk 中 PMLD024 无任何计划行（历史成功单使用的 01S/19S/20S 等计划已不在配置中）；LMDUTY 仅有 4 个计划责任 PMLD024092~095；费率表 RATE_PMLD024_PMLD024266_1 按 CONTPLANCODE='计划一'/'计划二'/'计划三'/'计划四' 过滤且仅有 InsuYear 10/20、PayEndYear 5/10/20、PayIntv 12，而险种模式报文无法携带计划码，算费取不到费率行，故返回 null。实验后 needDuty 已撤销。",
   "attempts_used": 3,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101509",
     "result_code": "N",
     "result_msg": "PMLD024,产品须以计划投保！",
     "params": "plan=- sex=0 age=39 amount=100000 pay_intv=12 insu_year=10 pay_end_year=10 needDuty=false"
    },
    {
     "n": 2,
     "contno": "P00025101510",
     "result_code": "N",
     "result_msg": "null",
     "params": "plan=- sex=0 age=39 amount=300000 pay_intv=12 insu_year=20 pay_end_year=20 needDuty=true"
    },
    {
     "n": 3,
     "contno": "P00025101511",
     "result_code": "N",
     "result_msg": "null",
     "params": "plan=- sex=0 age=39 amount=300000 pay_intv=12 insu_year=10 pay_end_year=5 needDuty=true"
    }
   ],
   "checkedAt": "2026-11-23T11:04:39"
  },
  "PMLP005": {
   "product": "PMLP005",
   "name": "招商信诺养老年金保险B款（互联网专属）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-10-03"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 100,
    "pay_end_year": 10,
    "get_year": 55,
    "get_period": 100,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "100",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": "55",
    "GetYearFlag": "Y",
    "GetPeriod": "100",
    "GetPeriodFlag": "A",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101568",
    "prtno": "R1030023109",
    "prem": "10000.0",
    "amnt": "881.7",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101568",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:26:47",
   "command": "python scripts\\policy.py create --product PMLP005 --sex 1 --age 40 --prem 10000 --pay-intv 12 --insu-year 100 --pay-end-year 10 --get-year 55 --get-period 100 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PNGA001": {
   "product": "PNGA001",
   "name": "招商信诺身故及残疾意外伤害保险",
   "category": "意外",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 39,
     "birthday": "1986-12-16"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101533",
    "prtno": "R1004107902",
    "prem": "147.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101533",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:19:14",
   "command": "python scripts/policy.py create --product PNGA001 --sex 0 --age 39 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": ""
  },
  "PNGH009": {
   "product": "PNGH009",
   "name": "招商信诺家庭定额给付医疗保险A款",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-01-27"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101498",
    "prtno": "R1751873158",
    "prem": "5460.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [],
   "verifiedAt": "2026-11-23T11:02:07",
   "command": "python scripts\\policy.py create --product PNGH009 --sex 0 --age 40 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": ""
  },
  "PNLA006": {
   "product": "PNLA006",
   "name": "招商信诺百万无忧意外伤害保险C款",
   "category": "意外",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-03-10"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 30,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": 30,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "30",
    "InsuYearFlag": "Y",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "30",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101535",
    "prtno": "R1794013944",
    "prem": "382.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101535",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:19:14",
   "command": "python scripts/policy.py create --product PNLA006 --sex 0 --age 40 --amount 100000 --pay-intv 12 --insu-year 30 --pay-end-year 10 --commit --max-attempts 1",
   "note": ""
  },
  "PNLC002": {
   "product": "PNLC002",
   "name": "招商信诺财护宝终身护理保险B款（互联网专属）",
   "category": "护理",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-05-24"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": null,
    "get_intv": null,
    "mult": null
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": "",
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101536",
    "prtno": "R1355549932",
    "prem": "10000.0",
    "amnt": "170084.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101536",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！",
     "params": "--sex 1 --age 40 --prem 10000 --pay-intv 12 --insu-year 150 --pay-end-year 10"
    }
   ],
   "verifiedAt": "2026-11-23T11:18:57",
   "command": "python scripts\\policy.py create --product PNLC002 --sex 1 --age 40 --prem 10000 --pay-intv 12 --insu-year 150 --pay-end-year 10 --commit --max-attempts 1",
   "note": "driver=premium，保额由核心按费率计算（Amnt 报文留空，实测承保保额 170084）"
  },
  "PNLC003": {
   "product": "PNLC003",
   "name": "招商信诺守护一生（臻享版）护理保险",
   "category": "护理",
   "status": "verified",
   "reason": null,
   "plan": "37W",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-08-28"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 5,
    "get_year": null,
    "get_period": null,
    "get_intv": null,
    "mult": null
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "37W",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": "",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "5",
    "PayEndYearFlag": "Y",
    "GetYear": "",
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101539",
    "prtno": "R1595373241",
    "prem": "22654.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101539",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！",
     "params": "--plan 37W --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 150 --pay-end-year 5"
    }
   ],
   "verifiedAt": "2026-11-23T11:19:30",
   "command": "python scripts\\policy.py create --product PNLC003 --plan 37W --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 150 --pay-end-year 5 --commit --max-attempts 1",
   "note": "计划型产品，默认计划 37W；driver=amount，保费由核心计算"
  },
  "PNLC004": {
   "product": "PNLC004",
   "name": "招商信诺守护一生护理保险",
   "category": "护理",
   "status": "verified",
   "reason": null,
   "plan": "33W",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-07-26"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 5,
    "get_year": null,
    "get_period": null,
    "get_intv": null,
    "mult": null
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "33W",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": "",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "5",
    "PayEndYearFlag": "Y",
    "GetYear": "",
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101541",
    "prtno": "R1762388504",
    "prem": "34262.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101541",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！",
     "params": "--plan 33W --sex 0 --age 40 --amount 100000 --pay-intv 12 --insu-year 150 --pay-end-year 5"
    }
   ],
   "verifiedAt": "2026-11-23T11:19:57",
   "command": "python scripts\\policy.py create --product PNLC004 --plan 33W --sex 0 --age 40 --amount 100000 --pay-intv 12 --insu-year 150 --pay-end-year 5 --commit --max-attempts 1",
   "note": "计划型产品，默认计划 33W；driver=amount，保费由核心计算"
  },
  "PNLC005": {
   "product": "PNLC005",
   "name": "招商信诺财护丰润护理保险",
   "category": "护理",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-10-14"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": null,
    "get_intv": null,
    "mult": null
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": "",
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101545",
    "prtno": "R1299287600",
    "prem": "10000.0",
    "amnt": "199995.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101545",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！",
     "params": "--sex 1 --age 40 --prem 10000 --pay-intv 12 --insu-year 150 --pay-end-year 10"
    }
   ],
   "verifiedAt": "2026-11-23T11:20:21",
   "command": "python scripts\\policy.py create --product PNLC005 --sex 1 --age 40 --prem 10000 --pay-intv 12 --insu-year 150 --pay-end-year 10 --commit --max-attempts 1",
   "note": "driver=premium，保额由核心按费率计算（Amnt 报文留空，实测承保保额 199995）"
  },
  "PNLD012": {
   "product": "PNLD012",
   "name": "招商信诺少儿重大疾病保险B款（互联网专属）",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": "05T",
   "relation": "03",
   "persons": {
    "same": false,
    "insured": {
     "sex": 0,
     "age": 8,
     "birthday": "2018-04-05"
    },
    "appnt": {
     "sex": 1,
     "age": 40,
     "birthday": "1985-11-27"
    }
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 23,
    "pay_end_year": 23,
    "get_year": null,
    "get_period": 23,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "05T",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "23",
    "InsuYearFlag": "A",
    "PayEndYear": "23",
    "PayEndYearFlag": "A",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "23",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101610",
    "prtno": "R1111461980",
    "prem": "71.9",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101610",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:35:15",
   "command": "python scripts\\policy.py create --product PNLD012 --plan 05T --sex 0 --age 8 --insured-sex 0 --insured-age 8 --appnt-sex 1 --appnt-age 40 --relation 03 --amount 100000 --pay-intv 12 --insu-year 23 --pay-end-year 23 --commit --max-attempts 1",
   "note": ""
  },
  "PNLD021": {
   "product": "PNLD021",
   "name": "招商信诺如意保重大疾病保险",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": "64V",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-03-01"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 6,
    "insu_year": 20,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": null,
    "get_intv": null,
    "mult": null
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "64V",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": "",
    "PayIntv": "6",
    "InsuYear": "20",
    "InsuYearFlag": "Y",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": "",
    "GetYearFlag": "Y",
    "GetPeriod": "20",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101517",
    "prtno": "R1671221336",
    "prem": "1358.24",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101517",
     "result_code": "Y",
     "result_msg": "列表接口返回成功！",
     "params": "plan=64V sex=1 age=40 amount=100000 pay_intv=6 insu_year=20 pay_end_year=10"
    }
   ],
   "verifiedAt": "2026-11-23T11:05:44",
   "command": "python scripts\\policy.py create --product PNLD021 --plan 64V --sex 1 --age 40 --amount 100000 --pay-intv 6 --insu-year 20 --pay-end-year 10 --commit --max-attempts 1",
   "note": "计划 64V 在核心实际按半年交（PayIntv=6）出单，报文以最终 XML 为准。"
  },
  "PNLD022": {
   "product": "PNLD022",
   "name": "招商信诺金小葵少儿重大疾病保险（互联网专属）",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": false,
    "insured": {
     "sex": 0,
     "age": 7,
     "birthday": "2019-09-20"
    },
    "appnt": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-07-02"
    }
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 25,
    "pay_end_year": 25,
    "get_year": null,
    "get_period": 25,
    "get_intv": 0,
    "mult": 1
   },
   "duty": "PNLD022060",
   "product_flags": {
    "needDuty": true,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": "PNLD022060",
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "25",
    "InsuYearFlag": "A",
    "PayEndYear": "25",
    "PayEndYearFlag": "A",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "25",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101548",
    "prtno": "R1579891921",
    "prem": "60.7",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101548",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:23:04",
   "command": "python scripts\\policy.py create --product PNLD022 --sex 0 --age 7 --insured-sex 0 --insured-age 7 --appnt-sex 0 --appnt-age 40 --relation 03 --amount 100000 --pay-intv 12 --insu-year 25 --pay-end-year 25 --commit --max-attempts 1",
   "note": "少儿险：被保人7岁男，投保人另给40岁男；needDuty=true 走责任明细（DutyCode=PNLD022060），无计划配置",
   "relation": "03"
  },
  "PNLD025": {
   "product": "PNLD025",
   "name": "招商信诺福享康健臻享版重大疾病保险",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": "01W",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1985-12-02"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 70,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": 70,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "01W",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "70",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "70",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101552",
    "prtno": "R1183103508",
    "prem": "5092.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101552",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:23:32",
   "command": "python scripts\\policy.py create --product PNLD025 --plan 01W --sex 0 --age 40 --amount 100000 --pay-intv 12 --insu-year 70 --pay-end-year 10 --commit --max-attempts 1",
   "note": "计划 01W；男 40 岁、保额 10 万、年交、保至 70 岁/交 10 年"
  },
  "PNLD026": {
   "product": "PNLD026",
   "name": "招商信诺爱享加倍2025重大疾病保险",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": "AXZJ00307",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-09-20"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 0,
    "insu_year": 150,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "AXZJ00307",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "0",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101555",
    "prtno": "R1957216969",
    "prem": "68966.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101555",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:23:52",
   "command": "python scripts\\policy.py create --product PNLD026 --plan AXZJ00307 --sex 0 --age 40 --amount 100000 --pay-intv 0 --insu-year 150 --pay-end-year 0 --commit --max-attempts 1",
   "note": "计划 AXZJ00307；男 40 岁、保额 10 万、趸交、保终身(150/A)"
  },
  "PNLD027": {
   "product": "PNLD027",
   "name": "招商信诺重大疾病保险C款（互联网专属）",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": "45W",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 39,
     "birthday": "1987-06-05"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 400000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 10,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": 10,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "45W",
    "DutyCode": null,
    "Amnt": "400000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "10",
    "InsuYearFlag": "Y",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "10",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101556",
    "prtno": "R1407230542",
    "prem": "1852.8",
    "amnt": "400000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101556",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:24:11",
   "command": "python scripts\\policy.py create --product PNLD027 --plan 45W --sex 0 --age 39 --amount 400000 --pay-intv 12 --insu-year 10 --pay-end-year 10 --commit --max-attempts 1",
   "note": "计划 45W；男 39 岁、保额 40 万、年交、保 10 年/交 10 年"
  },
  "PNLD028": {
   "product": "PNLD028",
   "name": "招商信诺百万康爱特定疾病保险",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": "01X",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-03-04"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 6,
    "insu_year": 30,
    "pay_end_year": 20,
    "get_year": null,
    "get_period": 30,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "01X",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "6",
    "InsuYear": "30",
    "InsuYearFlag": "Y",
    "PayEndYear": "20",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "30",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101558",
    "prtno": "R1217498071",
    "prem": "1360.84",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101558",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:24:32",
   "command": "python scripts\\policy.py create --product PNLD028 --plan 01X --sex 0 --age 40 --amount 100000 --pay-intv 6 --insu-year 30 --pay-end-year 20 --commit --max-attempts 1",
   "note": "计划 01X；男 40 岁、保额 10 万、半年交、保 30 年/交 20 年"
  },
  "PNLD031": {
   "product": "PNLD031",
   "name": "招商信诺少儿重大疾病保险C款（互联网专属）",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": "01Y",
   "persons": {
    "same": false,
    "insured": {
     "sex": 1,
     "age": 8,
     "birthday": "2018-03-26"
    },
    "appnt": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-07-19"
    }
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 23,
    "pay_end_year": 23,
    "get_year": null,
    "get_period": 23,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "01Y",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "23",
    "InsuYearFlag": "A",
    "PayEndYear": "23",
    "PayEndYearFlag": "A",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "23",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101559",
    "prtno": "R1758238897",
    "prem": "82.9",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101559",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:24:55",
   "command": "python scripts\\policy.py create --product PNLD031 --plan 01Y --sex 1 --age 8 --insured-sex 1 --insured-age 8 --appnt-sex 0 --appnt-age 40 --relation 03 --amount 100000 --pay-intv 12 --insu-year 23 --pay-end-year 23 --commit --max-attempts 1",
   "note": "少儿险：被保人 8 岁女，投保人另给 40 岁男；计划 01Y、保额 10 万、年交、保 23 年",
   "relation": "03"
  },
  "PNLW005": {
   "product": "PNLW005",
   "name": "招商信诺安心人生（臻享版）终身寿险",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": "87V",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-01-01"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 3,
    "get_year": null,
    "get_period": null,
    "get_intv": null,
    "mult": null
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "87V",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": "",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "3",
    "PayEndYearFlag": "Y",
    "GetYear": "",
    "GetYearFlag": "A",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101500",
    "prtno": "R1834288202",
    "prem": "16074.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101500",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！",
     "params": "--product PNLW005 --plan 87V --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 150 --pay-end-year 3"
    }
   ],
   "verifiedAt": "2026-11-23T11:02:38",
   "command": "python scripts\\policy.py create --product PNLW005 --plan 87V --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 150 --pay-end-year 3 --commit --max-attempts 1",
   "note": ""
  },
  "PNLW007": {
   "product": "PNLW007",
   "name": "招商信诺传家典佑终身寿险C款",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": "CJDY00601",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-04-21"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 0,
    "insu_year": 150,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "CJDY00601",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "0",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101547",
    "prtno": "R1967012088",
    "prem": "44896.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101547",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:22:58",
   "command": "python scripts\\policy.py create --product PNLW007 --plan CJDY00601 --sex 1 --age 40 --amount 100000 --pay-intv 0 --insu-year 150 --pay-end-year 0 --commit --max-attempts 1",
   "note": ""
  },
  "PNSA024": {
   "product": "PNSA024",
   "name": "招商信诺心意保一年期意外伤害保险",
   "category": "意外",
   "status": "verified",
   "reason": null,
   "plan": "AX",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-03-01"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "AX",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101540",
    "prtno": "R1639197765",
    "prem": "80.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101540",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:20:37",
   "command": "python scripts/policy.py create --product PNSA024 --plan AX --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": ""
  },
  "PNSA042": {
   "product": "PNSA042",
   "name": "招商信诺一年期意外伤害保险A款（互联网专属）",
   "category": "意外",
   "status": "verified",
   "reason": null,
   "plan": "D99",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-02-07"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 0,
    "insu_year": 1,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "D99",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "0",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101542",
    "prtno": "R1832158683",
    "prem": "35.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101542",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:20:37",
   "command": "python scripts/policy.py create --product PNSA042 --plan D99 --sex 1 --age 40 --amount 100000 --pay-intv 0 --insu-year 1 --pay-end-year 0 --commit --max-attempts 1",
   "note": ""
  },
  "PNSA043": {
   "product": "PNSA043",
   "name": "招商信诺交通宝意外伤害保险（互联网专属）",
   "category": "意外",
   "status": "verified",
   "reason": null,
   "plan": "25L",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-01-23"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 0,
    "insu_year": 30,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 30,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "25L",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "0",
    "InsuYear": "30",
    "InsuYearFlag": "D",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "30",
    "GetPeriodFlag": "D",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101543",
    "prtno": "R1402585477",
    "prem": "0.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101543",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:20:37",
   "command": "python scripts/policy.py create --product PNSA043 --plan 25L --sex 1 --age 40 --amount 100000 --pay-intv 0 --insu-year 30 --pay-end-year 0 --commit --max-attempts 1",
   "note": "计划 25L 为 30 天期趸交产品，核心算出保费 0（历史成功单 P00025099331 亦为 0）"
  },
  "PNSA044": {
   "product": "PNSA044",
   "name": "招商信诺综合意外伤害保险A款（互联网专属）",
   "category": "意外",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-02-20"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 0,
    "insu_year": 1,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": "PNSA044026",
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": "PNSA044026",
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "0",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101557",
    "prtno": "R1323810953",
    "prem": "32526.6",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101557",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:24:36",
   "command": "python scripts/policy.py create --product PNSA044 --sex 1 --age 40 --amount 100000 --pay-intv 0 --insu-year 1 --pay-end-year 0 --get-period 1 --commit --max-attempts 1",
   "note": "全可选责任产品，需产品档案 needDuty=true 才带 Duty 明细"
  },
  "PNSA045": {
   "product": "PNSA045",
   "name": "招商信诺综合意外伤害保险A款（互联网专属）",
   "category": "意外",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-06-08"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 0,
    "insu_year": 1,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": "PNSA045060",
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": "PNSA045060",
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "0",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101561",
    "prtno": "R1987742575",
    "prem": "0.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101561",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:25:18",
   "command": "python scripts/policy.py create --product PNSA045 --sex 1 --age 40 --amount 100000 --pay-intv 0 --insu-year 1 --pay-end-year 0 --get-period 1 --commit --max-attempts 1",
   "note": "全可选责任产品，需产品档案 needDuty=true 才带 Duty 明细"
  },
  "PNSA046": {
   "product": "PNSA046",
   "name": "招商信诺海陆空意外伤害保险",
   "category": "意外",
   "status": "verified",
   "reason": null,
   "plan": "01N",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-11-05"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 0,
    "insu_year": 1,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "01N",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "0",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101546",
    "prtno": "R1729689068",
    "prem": "0.0",
    "amnt": "600000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101546",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:21:50",
   "command": "python scripts/policy.py create --product PNSA046 --plan 01N --sex 1 --age 40 --amount 100000 --pay-intv 0 --insu-year 1 --pay-end-year 0 --commit --max-attempts 1",
   "note": ""
  },
  "PNSA047": {
   "product": "PNSA047",
   "name": "招商信诺境外旅行意外伤害保险（互联网专属）",
   "category": "意外",
   "status": "blocked",
   "reason": "rate_gap",
   "detail": "3 次尝试：计划模式核心报「此产品不可按计划方式投保」；险种模式不带 Duty 报 null，带 Duty 报「保费计算失败：请确认缴费期间、保险期间、投保年龄、保费、保额、年金信息录入是否正确」。核查：该产品 3 个计划（09Q/48P/78P）按 ContArea 区分亚洲/全球/申根，费率依赖计划区域；UAT3 无法在不进计划模式的情况下命中费率行。与 CHANGELOG「不可造 4 个」中的 PNSA047（费率覆盖）一致。",
   "attempts_used": 3,
   "checkedAt": "2026-11-23T11:26:12"
  },
  "PNSD011": {
   "product": "PNSD011",
   "name": "招商信诺心意保一年期重大疾病保险A款",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-03-24"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101560",
    "prtno": "R1799164873",
    "prem": "398.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101560",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:25:13",
   "command": "python scripts\\policy.py create --product PNSD011 --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": "无计划；女 40 岁、保额 10 万、年交、一年期"
  },
  "PNSD012": {
   "product": "PNSD012",
   "name": "招商信诺特定疾病保险A款（互联网专属）",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 39,
     "birthday": "1987-03-26"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 0,
    "insu_year": 1,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": "PNSD012076",
   "product_flags": {
    "needDuty": true,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": "PNSD012076",
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "0",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "D",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101573",
    "prtno": "R1556329032",
    "prem": "0.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 2,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101572",
     "result_code": "N",
     "result_msg": "null",
     "params": "insu_year=1/Y(配方已修正), pay_intv=0, 不带 Duty"
    },
    {
     "n": 2,
     "contno": "P00025101573",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！",
     "params": "同一参数 + needDuty=true(DutyCode=PNSD012076)"
    }
   ],
   "verifiedAt": "2026-11-23T11:28:15",
   "command": "python scripts\\policy.py create --product PNSD012 --sex 0 --age 39 --amount 100000 --pay-intv 0 --insu-year 1 --pay-end-year 0 --commit --max-attempts 1",
   "note": "无计划；男 39 岁、保额 10 万、趸交、1 年期；需带责任明细(needDuty=true, PNSD012076)，且 InsuYearFlag 必须为 Y（catalog 默认 D 会报 null）"
  },
  "PNSD013": {
   "product": "PNSD013",
   "name": "招商信诺实惠保重度恶性肿瘤疾病保险（互联网专属）",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-10-09"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 1,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "1",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101577",
    "prtno": "R1252740274",
    "prem": "10000.0",
    "amnt": "4310.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101577",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:28:48",
   "command": "python scripts\\policy.py create --product PNSD013 --sex 1 --age 40 --prem 10000 --pay-intv 1 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": "无计划；保费驱动 prem=10000、女 40 岁、月交、1 年期（保额由核心算出 4310）"
  },
  "PNSD014": {
   "product": "PNSD014",
   "name": "招商信诺重大疾病保险D款（互联网专属）",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": "65W",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-08-03"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 0,
    "insu_year": 30,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 30,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "65W",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "0",
    "InsuYear": "30",
    "InsuYearFlag": "D",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "30",
    "GetPeriodFlag": "D",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101579",
    "prtno": "R1108769258",
    "prem": "0.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101579",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:29:07",
   "command": "python scripts\\policy.py create --product PNSD014 --plan 65W --sex 0 --age 40 --amount 100000 --pay-intv 0 --insu-year 30 --pay-end-year 0 --commit --max-attempts 1",
   "note": "计划 65W；男 40 岁、保额 10 万、趸交、30 天期（该产品保费为 0）"
  },
  "PNSD015": {
   "product": "PNSD015",
   "name": "招商信诺少儿白血病疾病保险（互联网专属）",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": "70W",
   "persons": {
    "same": false,
    "insured": {
     "sex": 1,
     "age": 8,
     "birthday": "2017-12-23"
    },
    "appnt": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-10-12"
    }
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "70W",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101581",
    "prtno": "R1329987676",
    "prem": "13.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101581",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:29:30",
   "command": "python scripts\\policy.py create --product PNSD015 --plan 70W --sex 1 --age 8 --insured-sex 1 --insured-age 8 --appnt-sex 0 --appnt-age 40 --relation 03 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": "少儿险：被保人 8 岁女，投保人另给 40 岁男；计划 70W、保额 10 万、年交、1 年期",
   "relation": "03"
  },
  "PNSD016": {
   "product": "PNSD016",
   "name": "招商信诺倍加护重度恶性肿瘤疾病保险（互联网专属）",
   "category": "重疾",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-01-04"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101583",
    "prtno": "R1678056874",
    "prem": "767.44",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101583",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:29:49",
   "command": "python scripts\\policy.py create --product PNSD016 --sex 0 --age 40 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": "无计划；男 40 岁、保额 10 万、年交、1 年期"
  },
  "PNSH005": {
   "product": "PNSH005",
   "name": "招商信诺惠众住院收入保障保险",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "HC",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-10-06"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 400.0,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "HC",
    "DutyCode": null,
    "Amnt": "400.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101503",
    "prtno": "R1553688872",
    "prem": "3820.0",
    "amnt": "400.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [],
   "verifiedAt": "2026-11-23T11:03:32",
   "command": "python scripts\\policy.py create --product PNSH005 --plan HC --sex 0 --age 40 --amount 400 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": "amount 为每日住院津贴（元/天）；规则上限 400元/天，产品 LMRiskApp 上限 2000 但规则拦截，故锁定 400"
  },
  "PNSR035": {
   "product": "PNSR035",
   "name": "招商信诺醇享人生Pro高端医疗保险",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "IG2",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-09-01"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 6000000.0,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "IG2",
    "DutyCode": null,
    "Amnt": "6000000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101506",
    "prtno": "R1550913578",
    "prem": "80851.0",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [],
   "verifiedAt": "2026-11-23T11:03:50",
   "command": "python scripts\\policy.py create --product PNSR035 --plan IG2 --sex 1 --age 40 --amount 6000000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": ""
  },
  "PNSR037": {
   "product": "PNSR037",
   "name": "招商信诺爱相守癌症医疗保险",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "121S",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-02-05"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 4000000.0,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "121S",
    "DutyCode": null,
    "Amnt": "4000000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101508",
    "prtno": "R1911872994",
    "prem": "405.0",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [],
   "verifiedAt": "2026-11-23T11:04:06",
   "command": "python scripts\\policy.py create --product PNSR037 --plan 121S --sex 1 --age 40 --amount 4000000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": ""
  },
  "PNSR039": {
   "product": "PNSR039",
   "name": "招商信诺少儿百万医疗保险A款（互联网专属）",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "19T",
   "persons": {
    "same": false,
    "insured": {
     "sex": 0,
     "age": 8,
     "birthday": "2018-03-26"
    },
    "appnt": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-07-14"
    }
   },
   "driver": "amount",
   "amount": 100000.0,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "19T",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101512",
    "prtno": "R1720249042",
    "prem": "299.0",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [],
   "verifiedAt": "2026-11-23T11:05:01",
   "command": "python scripts\\policy.py create --product PNSR039 --plan 19T --insured-sex 0 --insured-age 8 --appnt-sex 0 --appnt-age 40 --relation 03 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": "少儿产品：被保人 8 岁，必须另给成年投保人（appnt 40）。关系=03 子女。注意 CLI 预检把 appnt_age 套 0~17 的被保人年龄上限，需用 --insured-age 显式给被保人年龄来绕过（否则 attempts=0 预检拦截）。",
   "relation": "03"
  },
  "PNSR040": {
   "product": "PNSR040",
   "name": "招商信诺明医保医疗保险（互联网专属）",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "PTA",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-11-18"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000.0,
   "prem": null,
   "terms": {
    "pay_intv": 1,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "PTA",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "1",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101515",
    "prtno": "R1169016005",
    "prem": "109.44",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [],
   "verifiedAt": "2026-11-23T11:05:33",
   "command": "python scripts\\policy.py create --product PNSR040 --plan PTA --sex 0 --age 40 --amount 100000 --pay-intv 1 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": "PayIntv=1（月交）来自计划要素 PNSR040|PayIntv，白名单含 1/12；成功后核心自动带 2 条责任 PNSR040096/097。GetYearFlag=A 为产品默认。"
  },
  "PNSR042": {
   "product": "PNSR042",
   "name": "招商信诺特定药品费用医疗保险B款（互联网专属）",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "91V",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-10-13"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000.0,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "91V",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101518",
    "prtno": "R1527958014",
    "prem": "101.0",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [],
   "verifiedAt": "2026-11-23T11:05:51",
   "command": "python scripts\\policy.py create --product PNSR042 --plan 91V --sex 0 --age 40 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": ""
  },
  "PNSR043": {
   "product": "PNSR043",
   "name": "招商信诺醇致人生高端医疗保险",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "CZ1",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 25,
     "birthday": "2001-07-21"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": "PNSR043045",
   "product_flags": {
    "needDuty": true,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "CZ1",
    "DutyCode": "PNSR043045",
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101592",
    "prtno": "R1345223903",
    "prem": "14309.58",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101592",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:30:51",
   "command": "python scripts\\policy.py create --product PNSR043 --plan CZ1 --sex 0 --age 25 --amount 100000 --commit --max-attempts 1",
   "note": "产品 4 个责任均为可选（cho_flag=C），必须带第一个责任 PNSR043045；needDuty=true 后一次通过"
  },
  "PNSR044": {
   "product": "PNSR044",
   "name": "招商信诺醇致人生特享版高端医疗保险",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "CZTX1",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 33,
     "birthday": "1993-10-13"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": "PNSR044045",
   "product_flags": {
    "needDuty": true,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "CZTX1",
    "DutyCode": "PNSR044045",
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101595",
    "prtno": "R1097664922",
    "prem": "23968.98",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101595",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:31:21",
   "command": "python scripts\\policy.py create --product PNSR044 --plan CZTX1 --sex 0 --age 33 --amount 100000 --commit --max-attempts 1",
   "note": "4 个责任均为可选（cho_flag=C），needDuty=true 带第一个责任 PNSR044045 后一次通过"
  },
  "PNSR045": {
   "product": "PNSR045",
   "name": "招商信诺百万医疗保险A款（互联网专属）",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "DMI",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-08-13"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 1,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "DMI",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "1",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101599",
    "prtno": "R1559429103",
    "prem": "108.75",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101599",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:32:21",
   "command": "python scripts\\policy.py create --product PNSR045 --plan DMI --sex 0 --age 40 --amount 100000 --commit --max-attempts 1",
   "note": "复刻历史成功资产 PNSR045_DMI_20261111-160704：计划 DMI 自带 PayIntv=1，prem 与历史一致 108.75"
  },
  "PNSR046": {
   "product": "PNSR046",
   "name": "招商信诺家和健康尊享1号高端医疗保险",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "JHZX1",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 25,
     "birthday": "2000-12-19"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": "PNSR046045",
   "product_flags": {
    "needDuty": true,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "JHZX1",
    "DutyCode": "PNSR046045",
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101598",
    "prtno": "R1798480350",
    "prem": "19669.0",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101598",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:31:49",
   "command": "python scripts\\policy.py create --product PNSR046 --plan JHZX1 --sex 0 --age 25 --amount 100000 --commit --max-attempts 1",
   "note": "4 个责任均为可选（cho_flag=C），needDuty=true 带第一个责任 PNSR046045 后一次通过"
  },
  "PNSR047": {
   "product": "PNSR047",
   "name": "招商信诺智惠人生Ⅲ医疗保险",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "ZHRS1",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 25,
     "birthday": "2001-03-12"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": "PNSR047078",
   "product_flags": {
    "needDuty": true,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "ZHRS1",
    "DutyCode": "PNSR047078",
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101601",
    "prtno": "R1470938961",
    "prem": "2736.66",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101601",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:32:41",
   "command": "python scripts\\policy.py create --product PNSR047 --plan ZHRS1 --sex 0 --age 25 --amount 100000 --commit --max-attempts 1",
   "note": "4 个责任均为可选，needDuty=true 带第一个责任 PNSR047078；prem 2736.66 与 LCPOL 历史成功单 P00025098966 一致"
  },
  "PNSR048": {
   "product": "PNSR048",
   "name": "招商信诺醇悦人生Ⅲ高端医疗保险",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "IP6",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-07-11"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 6000000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "IP6",
    "DutyCode": null,
    "Amnt": "6000000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101602",
    "prtno": "R1962154609",
    "prem": "28735.85",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101602",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:33:01",
   "command": "python scripts\\policy.py create --product PNSR048 --plan IP6 --sex 1 --age 40 --amount 6000000 --commit --max-attempts 1",
   "note": "复刻历史成功资产 PNSR048_IP6_20261111-160727：女性 40 岁、保额下限 6000000，prem 与历史一致 28735.85"
  },
  "PNSR049": {
   "product": "PNSR049",
   "name": "招商信诺金小葵中高端意外医疗保险",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "AMR1",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 39,
     "birthday": "1987-07-16"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "AMR1",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101603",
    "prtno": "R1301497062",
    "prem": "1102.9",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101603",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:33:21",
   "command": "python scripts\\policy.py create --product PNSR049 --plan AMR1 --sex 0 --age 39 --amount 100000 --commit --max-attempts 1",
   "note": "复刻历史成功资产 PNSR049_AMR1_20261111-160733：prem 与历史一致 1102.9"
  },
  "PNSR050": {
   "product": "PNSR050",
   "name": "招商信诺母婴医疗保险（互联网专属）",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "54X",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 25,
     "birthday": "2000-12-06"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "54X",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101607",
    "prtno": "R1795424076",
    "prem": "1228.0",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101607",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:34:01",
   "command": "python scripts\\policy.py create --product PNSR050 --plan 54X --sex 1 --age 25 --amount 100000 --commit --max-attempts 1",
   "note": "母婴产品须女性被保人（主被保险人妊娠并发症责任），产品档案 54X 试算年龄 25；12 个责任均必选，无需 needDuty"
  },
  "PNSR051": {
   "product": "PNSR051",
   "name": "招商信诺成人百万医疗保险A款（互联网专属）",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "76X",
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-03-11"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": 1,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "76X",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101608",
    "prtno": "R1010054882",
    "prem": "775.0",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101608",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:34:19",
   "command": "python scripts\\policy.py create --product PNSR051 --plan 76X --sex 0 --age 40 --amount 100000 --commit --max-attempts 1",
   "note": "复刻历史成功资产 PNSR051_76X_20261111-160749：prem 与历史一致 775.0"
  },
  "PNSR052": {
   "product": "PNSR052",
   "name": "招商信诺悦健康2026中端医疗保险",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "YJ5",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-08-15"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": null,
    "get_intv": null,
    "mult": null
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "YJ5",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": "",
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": "",
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101496",
    "prtno": "R1227894937",
    "prem": "5776.0",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101496",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！",
     "params": "--product PNSR052 --plan YJ5 --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1"
    }
   ],
   "verifiedAt": "2026-11-23T11:01:04",
   "command": "python scripts\\policy.py create --product PNSR052 --plan YJ5 --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": ""
  },
  "PNSR053": {
   "product": "PNSR053",
   "name": "招商信诺醇悦人生优享版医疗保险",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "DelightPremium",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1985-12-14"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": null,
    "get_intv": null,
    "mult": null
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "DelightPremium",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": "",
    "PayIntv": "12",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": "",
    "GetYearFlag": "Y",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101497",
    "prtno": "R1440728430",
    "prem": "3823.0",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101497",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！",
     "params": "--product PNSR053 --plan DelightPremium --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1"
    }
   ],
   "verifiedAt": "2026-11-23T11:01:49",
   "command": "python scripts\\policy.py create --product PNSR053 --plan DelightPremium --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": ""
  },
  "PNSR054": {
   "product": "PNSR054",
   "name": "招商信诺百万医疗保险B款（互联网专属）",
   "category": "医疗",
   "status": "verified",
   "reason": null,
   "plan": "04Y",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-06-15"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 1,
    "insu_year": 1,
    "pay_end_year": 1,
    "get_year": null,
    "get_period": null,
    "get_intv": null,
    "mult": null
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "04Y",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": "",
    "PayIntv": "1",
    "InsuYear": "1",
    "InsuYearFlag": "Y",
    "PayEndYear": "1",
    "PayEndYearFlag": "Y",
    "GetYear": "",
    "GetYearFlag": "A",
    "GetPeriod": "1",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101499",
    "prtno": "R1892401095",
    "prem": "62.25",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101499",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！",
     "params": "--product PNSR054 --plan 04Y --sex 0 --age 40 --amount 100000 --pay-intv 1 --insu-year 1 --pay-end-year 1"
    }
   ],
   "verifiedAt": "2026-11-23T11:02:14",
   "command": "python scripts\\policy.py create --product PNSR054 --plan 04Y --sex 0 --age 40 --amount 100000 --pay-intv 1 --insu-year 1 --pay-end-year 1 --commit --max-attempts 1",
   "note": ""
  },
  "PPLE014": {
   "product": "PPLE014",
   "name": "招商信诺稳享利两全保险（分红型）",
   "category": "两全",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1985-12-23"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 6,
    "pay_end_year": 2,
    "get_year": 6,
    "get_period": 6,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "6",
    "InsuYearFlag": "Y",
    "PayEndYear": "2",
    "PayEndYearFlag": "Y",
    "GetYear": "6",
    "GetYearFlag": "Y",
    "GetPeriod": "6",
    "GetPeriodFlag": "Y",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101567",
    "prtno": "R1925226180",
    "prem": "10000.0",
    "amnt": "21950.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101567",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:26:31",
   "command": "python scripts/policy.py create --product PPLE014 --sex 1 --age 40 --prem 10000 --pay-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PPLP010": {
   "product": "PPLP010",
   "name": "招商信诺信享盈家悦享版养老年金保险（分红型）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 25,
     "birthday": "2000-12-11"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 0,
    "insu_year": 150,
    "pay_end_year": 0,
    "get_year": 60,
    "get_period": 150,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "0",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": "60",
    "GetYearFlag": "A",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101569",
    "prtno": "R1092578316",
    "prem": "10000.0",
    "amnt": "377.8",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101569",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:27:11",
   "command": "python scripts\\policy.py create --product PPLP010 --sex 0 --age 25 --prem 10000 --pay-intv 0 --insu-year 150 --pay-end-year 0 --get-year 60 --get-period 150 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PPLP011": {
   "product": "PPLP011",
   "name": "招商信诺信享盈家养老年金保险（分红型）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": "47W",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-10-23"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 3,
    "insu_year": 150,
    "pay_end_year": 3,
    "get_year": 55,
    "get_period": 95,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "47W",
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "3",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "3",
    "PayEndYearFlag": "Y",
    "GetYear": "55",
    "GetYearFlag": "A",
    "GetPeriod": "95",
    "GetPeriodFlag": "A",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101571",
    "prtno": "R1113279341",
    "prem": "10000.0",
    "amnt": "2228.15",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101571",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:27:29",
   "command": "python scripts\\policy.py create --product PPLP011 --plan 47W --sex 1 --age 40 --prem 10000 --pay-intv 3 --insu-year 150 --pay-end-year 3 --get-year 55 --get-period 95 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PPLP012": {
   "product": "PPLP012",
   "name": "招商信诺及时福养老年金保险（分红型）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": "72W",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 59,
     "birthday": "1967-02-26"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 100000,
   "terms": {
    "pay_intv": 0,
    "insu_year": 150,
    "pay_end_year": 0,
    "get_year": 60,
    "get_period": 150,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "72W",
    "DutyCode": null,
    "Amnt": null,
    "Prem": "100000.0",
    "PayIntv": "0",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": "60",
    "GetYearFlag": "A",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101575",
    "prtno": "R1210966196",
    "prem": "100000.0",
    "amnt": "2940.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101575",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:28:12",
   "command": "python scripts\\policy.py create --product PPLP012 --plan 72W --sex 1 --age 59 --prem 100000 --pay-intv 0 --insu-year 150 --pay-end-year 0 --get-year 60 --get-period 150 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PPLP013": {
   "product": "PPLP013",
   "name": "招商信诺自在人生（悦享版）养老年金保险D款（分红型）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 32,
     "birthday": "1993-12-18"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 3,
    "get_year": 60,
    "get_period": 150,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "3",
    "PayEndYearFlag": "Y",
    "GetYear": "60",
    "GetYearFlag": "A",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101576",
    "prtno": "R1169611456",
    "prem": "10000.0",
    "amnt": "941.2",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101576",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:28:30",
   "command": "python scripts\\policy.py create --product PPLP013 --sex 1 --age 32 --prem 10000 --pay-intv 12 --insu-year 150 --pay-end-year 3 --get-year 60 --get-period 150 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PPLQ010": {
   "product": "PPLQ010",
   "name": "招商信诺招盈三号年金保险（分红型）",
   "category": "非持续年金",
   "status": "blocked",
   "reason": "off_sale",
   "detail": "计划 IL1 的主险成分 QULQ001 销售区间为 2002-07-01 至 2017-09-30，当前日期必然落在区间外；此前 2 次 create 均报「险种QULQ001的销售日期区间为2002-07-01至2017-09-30，投保单申请日期必须在此销售区间内」。产品级 start=2016-01-01/end=9999 但附属险种已停售，属于配置性停售，随机日期无法绕过。",
   "attempts_used": 2,
   "checkedAt": "2026-11-23T11:27:45"
  },
  "PPLQ012": {
   "product": "PPLQ012",
   "name": "招商信诺招盈二号（2018）年金保险（分红型）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-06-25"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 10,
    "get_year": 5,
    "get_period": 145,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": "5",
    "GetYearFlag": "Y",
    "GetPeriod": "145",
    "GetPeriodFlag": "A",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101578",
    "prtno": "R1729482638",
    "prem": "10000.0",
    "amnt": "2319.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101578",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:28:50",
   "command": "python scripts\\policy.py create --product PPLQ012 --sex 1 --age 40 --prem 10000 --pay-intv 12 --insu-year 150 --pay-end-year 10 --get-year 5 --get-period 145 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PPLQ023": {
   "product": "PPLQ023",
   "name": "招商信诺定期年金保险C款（分红型）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": "13W",
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-01-15"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 0,
    "insu_year": 8,
    "pay_end_year": 0,
    "get_year": 5,
    "get_period": 3,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "13W",
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "0",
    "InsuYear": "8",
    "InsuYearFlag": "Y",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": "5",
    "GetYearFlag": "Y",
    "GetPeriod": "3",
    "GetPeriodFlag": "Y",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101580",
    "prtno": "R1494115472",
    "prem": "10000.0",
    "amnt": "9179.5",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101580",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:29:10",
   "command": "python scripts\\policy.py create --product PPLQ023 --plan 13W --sex 1 --age 40 --prem 10000 --pay-intv 0 --insu-year 8 --pay-end-year 0 --get-year 5 --get-period 3 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PPLQ025": {
   "product": "PPLQ025",
   "name": "招商信诺岁岁盈定期年金保险（分红型）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-02-24"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 10,
    "pay_end_year": 3,
    "get_year": 5,
    "get_period": 5,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "10",
    "InsuYearFlag": "Y",
    "PayEndYear": "3",
    "PayEndYearFlag": "Y",
    "GetYear": "5",
    "GetYearFlag": "Y",
    "GetPeriod": "5",
    "GetPeriodFlag": "Y",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101582",
    "prtno": "R1789789644",
    "prem": "10000.0",
    "amnt": "27907.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101582",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:29:30",
   "command": "python scripts\\policy.py create --product PPLQ025 --sex 1 --age 40 --prem 10000 --pay-intv 12 --insu-year 10 --pay-end-year 3 --get-year 5 --get-period 5 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PPLQ026": {
   "product": "PPLQ026",
   "name": "招商信诺常青人生（尊享版）年金保险A款（分红型）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 55,
     "birthday": "1971-07-07"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 5,
    "get_year": 5,
    "get_period": 150,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "5",
    "PayEndYearFlag": "Y",
    "GetYear": "5",
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101585",
    "prtno": "R1655109142",
    "prem": "10000.0",
    "amnt": "2057.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101585",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:29:51",
   "command": "python scripts\\policy.py create --product PPLQ026 --sex 0 --age 55 --prem 10000 --pay-intv 12 --insu-year 150 --pay-end-year 5 --get-year 5 --get-period 150 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PPLQ027": {
   "product": "PPLQ027",
   "name": "招商信诺玺悦人生（尊享版）年金保险A款（分红型）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-09-08"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 105,
    "pay_end_year": 3,
    "get_year": 5,
    "get_period": 100,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "105",
    "InsuYearFlag": "A",
    "PayEndYear": "3",
    "PayEndYearFlag": "Y",
    "GetYear": "5",
    "GetYearFlag": "Y",
    "GetPeriod": "100",
    "GetPeriodFlag": "Y",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101587",
    "prtno": "R1287052459",
    "prem": "10000.0",
    "amnt": "158.7",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101587",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:30:08",
   "command": "python scripts\\policy.py create --product PPLQ027 --sex 1 --age 40 --prem 10000 --pay-intv 12 --insu-year 105 --pay-end-year 3 --get-year 5 --get-period 100 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PPLQ028": {
   "product": "PPLQ028",
   "name": "招商信诺玺悦人生（悦享版）年金保险A款（分红型）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-08-19"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 100,
    "pay_end_year": 3,
    "get_year": 5,
    "get_period": 95,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "100",
    "InsuYearFlag": "A",
    "PayEndYear": "3",
    "PayEndYearFlag": "Y",
    "GetYear": "5",
    "GetYearFlag": "Y",
    "GetPeriod": "95",
    "GetPeriodFlag": "Y",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101589",
    "prtno": "R1832506001",
    "prem": "10000.0",
    "amnt": "71.7",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101589",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:30:26",
   "command": "python scripts\\policy.py create --product PPLQ028 --sex 1 --age 40 --prem 10000 --pay-intv 12 --insu-year 100 --pay-end-year 3 --get-year 5 --get-period 95 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PPLW005": {
   "product": "PPLW005",
   "name": "招商信诺福享康健长盈版终身寿险（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": "79X",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-04-23"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 6,
    "insu_year": 150,
    "pay_end_year": 5,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "79X",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "6",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "5",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101549",
    "prtno": "R1137159027",
    "prem": "6258.72",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101549",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:23:16",
   "command": "python scripts\\policy.py create --product PPLW005 --plan 79X --sex 0 --age 40 --amount 100000 --pay-intv 6 --insu-year 150 --pay-end-year 5 --commit --max-attempts 1",
   "note": ""
  },
  "PRLW012": {
   "product": "PRLW012",
   "name": "招商信诺传家和美终身寿险B款（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": "CJHM0121",
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-07-25"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 0,
    "insu_year": 150,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "CJHM0121",
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "0",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101551",
    "prtno": "R1709073171",
    "prem": "58961.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101551",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:23:32",
   "command": "python scripts\\policy.py create --product PRLW012 --plan CJHM0121 --sex 0 --age 40 --amount 100000 --pay-intv 0 --insu-year 150 --pay-end-year 0 --commit --max-attempts 1",
   "note": ""
  },
  "PRLW017": {
   "product": "PRLW017",
   "name": "招商信诺信享传世尊享版终身寿险（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": null,
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-03-11"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101553",
    "prtno": "R1142042498",
    "prem": "10000.0",
    "amnt": "79386.1",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101553",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:40:04",
   "command": "python scripts\\policy.py create --product PRLW017 --sex 0 --age 40 --prem 10000 --pay-intv 12 --insu-year 150 --pay-end-year 10 --commit --max-attempts 1",
   "note": ""
  },
  "PRLW020": {
   "product": "PRLW020",
   "name": "招商信诺信享传耀尊贵版终身寿险（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": null,
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 32,
     "birthday": "1994-06-02"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 0,
    "insu_year": 150,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": "PRLW020045",
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": "PRLW020045",
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "0",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101629",
    "prtno": "R1710626677",
    "prem": "52658.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101629",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:41:09",
   "command": "python scripts\\policy.py create --product PRLW020 --sex 0 --age 32 --amount 100000 --pay-intv 0 --insu-year 150 --pay-end-year 0 --commit --max-attempts 1",
   "note": "needDuty=true（否则报「产品须以计划投保」）；base_shell 的 TempFee/PayMoney 固定 200000，保额 100 万时实算保费 526580 会报「保费不足」，改用保额 10 万（保费 52658）即可用页面金额单参数复现"
  },
  "PRLW022": {
   "product": "PRLW022",
   "name": "招商信诺传家典御（尊享版）终身寿险（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": null,
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1985-11-25"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101616",
    "prtno": "R1606388403",
    "prem": "4507.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101616",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:37:35",
   "command": "python scripts\\policy.py create --product PRLW022 --sex 0 --age 40 --amount 100000 --pay-intv 12 --insu-year 150 --pay-end-year 10 --commit --max-attempts 1",
   "note": ""
  },
  "PRLW023": {
   "product": "PRLW023",
   "name": "招商信诺和瑞人生（尊享版）终身寿险A款（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": null,
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-01-21"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101617",
    "prtno": "R1860408278",
    "prem": "10000.0",
    "amnt": "82354.1",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101617",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:37:48",
   "command": "python scripts\\policy.py create --product PRLW023 --sex 0 --age 40 --prem 10000 --pay-intv 12 --insu-year 150 --pay-end-year 10 --commit --max-attempts 1",
   "note": ""
  },
  "PRLW024": {
   "product": "PRLW024",
   "name": "招商信诺瑞享鑫生臻悦版终身寿险（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": "08X",
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-08-10"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 0,
    "insu_year": 150,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": "08X",
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "0",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101618",
    "prtno": "R1399082563",
    "prem": "10000.0",
    "amnt": "8406.4",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101618",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:38:02",
   "command": "python scripts\\policy.py create --product PRLW024 --plan 08X --sex 0 --age 40 --prem 10000 --pay-intv 0 --insu-year 150 --pay-end-year 0 --commit --max-attempts 1",
   "note": ""
  },
  "PRLW025": {
   "product": "PRLW025",
   "name": "招商信诺和瑞人生（悦享版）终身寿险A款（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": null,
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-05-02"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101619",
    "prtno": "R1320143908",
    "prem": "10000.0",
    "amnt": "81346.4",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101619",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:38:15",
   "command": "python scripts\\policy.py create --product PRLW025 --sex 0 --age 40 --prem 10000 --pay-intv 12 --insu-year 150 --pay-end-year 10 --commit --max-attempts 1",
   "note": ""
  },
  "PRLW026": {
   "product": "PRLW026",
   "name": "招商信诺传家和美（悦享版）终身寿险A款（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": null,
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-02-11"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101620",
    "prtno": "R1524736339",
    "prem": "5681.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101620",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:38:29",
   "command": "python scripts\\policy.py create --product PRLW026 --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 150 --pay-end-year 10 --commit --max-attempts 1",
   "note": ""
  },
  "PRLW027": {
   "product": "PRLW027",
   "name": "招商信诺传家典御（悦享版）终身寿险（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": null,
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1985-11-25"
    },
    "appnt": null
   },
   "driver": "amount",
   "amount": 100000,
   "prem": null,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": "100000.0",
    "Prem": null,
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "A",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101621",
    "prtno": "R1640507281",
    "prem": "3713.0",
    "amnt": "100000.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101621",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:38:42",
   "command": "python scripts\\policy.py create --product PRLW027 --sex 1 --age 40 --amount 100000 --pay-intv 12 --insu-year 150 --pay-end-year 10 --commit --max-attempts 1",
   "note": ""
  },
  "PRLW028": {
   "product": "PRLW028",
   "name": "招商信诺和瑞悦享终身寿险A款（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": null,
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 1,
     "age": 40,
     "birthday": "1986-08-27"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 12,
    "insu_year": 150,
    "pay_end_year": 10,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "12",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "10",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101622",
    "prtno": "R1060764533",
    "prem": "10000.0",
    "amnt": "83174.9",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101622",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:40:12",
   "command": "python scripts\\policy.py create --product PRLW028 --sex 1 --age 40 --prem 10000 --pay-intv 12 --insu-year 150 --pay-end-year 10 --commit --max-attempts 1",
   "note": ""
  },
  "PRLW029": {
   "product": "PRLW029",
   "name": "招商信诺和瑞长盈终身寿险A款（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": null,
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-05-22"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 50000,
   "terms": {
    "pay_intv": 0,
    "insu_year": 150,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "50000.0",
    "PayIntv": "0",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101623",
    "prtno": "R1021043403",
    "prem": "50000.0",
    "amnt": "44671.5",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101623",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:39:21",
   "command": "python scripts\\policy.py create --product PRLW029 --sex 0 --age 40 --prem 50000 --pay-intv 0 --insu-year 150 --pay-end-year 0 --commit --max-attempts 1",
   "note": ""
  },
  "PRLW031": {
   "product": "PRLW031",
   "name": "招商信诺和瑞尊享终身寿险A款（分红型）",
   "category": "终身寿险",
   "status": "verified",
   "reason": null,
   "plan": null,
   "relation": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 25,
     "birthday": "2001-10-26"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 3000,
   "terms": {
    "pay_intv": 0,
    "insu_year": 150,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 150,
    "get_intv": 0,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "3000.0",
    "PayIntv": "0",
    "InsuYear": "150",
    "InsuYearFlag": "A",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "A",
    "GetIntv": "0",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101627",
    "prtno": "R1867109278",
    "prem": "3000.0",
    "amnt": "2675.82",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101627",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:39:45",
   "command": "python scripts\\policy.py create --product PRLW031 --sex 0 --age 25 --prem 3000 --pay-intv 0 --insu-year 150 --pay-end-year 0 --commit --max-attempts 1",
   "note": ""
  },
  "PULP002": {
   "product": "PULP002",
   "name": "招商信诺养老年金保险B款（万能型）",
   "category": "持续年金",
   "status": "verified",
   "reason": null,
   "plan": null,
   "persons": {
    "same": true,
    "insured": {
     "sex": 0,
     "age": 40,
     "birthday": "1986-10-04"
    },
    "appnt": null
   },
   "driver": "premium",
   "amount": null,
   "prem": 10000,
   "terms": {
    "pay_intv": 0,
    "insu_year": 150,
    "pay_end_year": 0,
    "get_year": null,
    "get_period": 150,
    "get_intv": 12,
    "mult": 1
   },
   "duty": null,
   "product_flags": {
    "needDuty": null,
    "forceRisk": null
   },
   "request_params": {
    "ContPlanCode": null,
    "DutyCode": null,
    "Amnt": null,
    "Prem": "10000.0",
    "PayIntv": "0",
    "InsuYear": "150",
    "InsuYearFlag": "Y",
    "PayEndYear": "0",
    "PayEndYearFlag": "Y",
    "GetYear": null,
    "GetYearFlag": "Y",
    "GetPeriod": "150",
    "GetPeriodFlag": "Y",
    "GetIntv": "12",
    "Mult": "1",
    "CValiDate": "2026-11-24"
   },
   "evidence": {
    "contno": "P00025101591",
    "prtno": "R1588896189",
    "prem": "10000.0",
    "amnt": "0.0",
    "appflag": "1"
   },
   "attempts_used": 1,
   "attempt_log": [
    {
     "n": 1,
     "contno": "P00025101591",
     "result_code": "Y",
     "result_msg": "承保接口请求处理成功！"
    }
   ],
   "verifiedAt": "2026-11-23T11:30:46",
   "command": "python scripts\\policy.py create --product PULP002 --sex 0 --age 40 --prem 10000 --pay-intv 0 --insu-year 150 --pay-end-year 0 --get-period 150 --get-intv 12 --commit --max-attempts 1",
   "note": ""
  },
  "PVLE013": {
   "product": "PVLE013",
   "name": "招商信诺运筹帷幄两全保险C款（投资连结型）",
   "category": "两全",
   "status": "blocked",
   "reason": "config_missing",
   "detail": "投连险需投资账户信息。已确认 LMRISKTOACC 有 2 个账户（SSK60 灵动A型账户 / SMM20 货币A型账户），在报文 Risk 层补 InsuAccounts（各 5000，合计 10000 = 保费）后，核心仍报「同一缴费帐户下的所有投资帐户的投资金额之和不等于该缴费帐户下的总保费(0.0)」——核心读到的总保费是 0，说明投连校验顺序/取数口径与普通险不同（见 business-rules §10：FinanceAccounts 在模板里存在但 Count=0）。需核心侧确认投连账户报文的正确结构，模板采集侧无法在不改脚本的前提下突破。",
   "attempts_used": 1,
   "checkedAt": "2026-11-23T11:27:37"
  }
 }
};
