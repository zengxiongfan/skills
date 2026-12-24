// 由 prompt-studio/tools/export_catalog.py 生成，不要手改。
// 生成时间：2026-11-17T16:32:51+08:00  环境：UAT  产品数：77
window.CATALOG = {
 "generated_at": "2026-11-17T16:32:51+08:00",
 "env": "UAT",
 "soap_url": "http://10.142.124.246:9080/iCIS/services/WebServiceServer",
 "skill_version": "0.7.1",
 "today": "2026-11-17",
 "categories": [
  {
   "name": "重疾",
   "code_name": "疾病保险"
  },
  {
   "name": "医疗",
   "code_name": "医疗保险"
  },
  {
   "name": "失能",
   "code_name": "失能收入损失保险"
  },
  {
   "name": "护理",
   "code_name": "护理保险"
  },
  {
   "name": "意外",
   "code_name": "意外险"
  },
  {
   "name": "寿险",
   "code_name": "寿险"
  },
  {
   "name": "定期寿险",
   "code_name": "定期寿险"
  },
  {
   "name": "终身寿险",
   "code_name": "终身寿险"
  },
  {
   "name": "两全",
   "code_name": "两全保险"
  },
  {
   "name": "年金",
   "code_name": "持续年金+非持续年金"
  },
  {
   "name": "持续年金",
   "code_name": "持续年金"
  },
  {
   "name": "非持续年金",
   "code_name": "非持续年金"
  }
 ],
 "counts": {
  "products": 77,
  "failed": 0
 },
 "products": [
  {
   "code": "PMLD024",
   "name": "招商信诺特定疾病保险B款",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "L",
   "start": "2024-07-01",
   "end": null,
   "min_age": 18,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 50000,
    "max_amnt": 400000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "10",
     "20"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "5",
     "10",
     "20"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "unknown",
    "successCount": 0,
    "failureCount": 1,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 10,
    "insu_year_flag": "Y",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "10",
     "20"
    ],
    "pay_end_year": [
     "5",
     "10",
     "20"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 4,
   "warnings": []
  },
  {
   "code": "PMLP005",
   "name": "招商信诺养老年金保险B款（互联网专属）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2023-01-19",
   "end": null,
   "min_age": 0,
   "max_age": 45,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "1",
     "12"
    ],
    "GetYear": [
     "55",
     "60"
    ],
    "GetYearFlag": [
     "A"
    ],
    "InsuYear": [
     "100"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "5",
     "10",
     "15",
     "20"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 100,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 55,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "100"
    ],
    "pay_end_year": [
     "0",
     "5",
     "10",
     "15",
     "20"
    ],
    "get_year": [
     "55",
     "60"
    ],
    "get_period": [],
    "get_intv": [
     "1",
     "12"
    ]
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNGA001",
   "name": "招商信诺身故及残疾意外伤害保险",
   "category": "意外",
   "groups": [
    "意外"
   ],
   "risk_type": "A",
   "risk_type1": "",
   "risk_period": "M",
   "start": "2019-01-01",
   "end": "9999-01-01",
   "min_age": 18,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 2,
   "default_plan": null,
   "plans": [
    {
     "code": "Q5",
     "name": "身故及残疾意外伤害保险交1年保1年Q5",
     "state": "9",
     "start": "2003-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "Q6",
     "name": "身故及残疾意外伤害保险交1年保1年Q6",
     "state": "9",
     "start": "2003-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 1000,
    "max_amnt": 2000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 3,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [
    {
     "code": "QNGA001",
     "name": "招商信诺附加机动车相关意外伤害保险"
    },
    {
     "code": "QNGA002",
     "name": "招商信诺附加旅行意外伤害保险"
    },
    {
     "code": "QNGA003",
     "name": "招商信诺附加残疾意外伤害保险"
    },
    {
     "code": "QNGA004",
     "name": "招商信诺附加公共运输工具意外伤害保险"
    },
    {
     "code": "QNGA005",
     "name": "招商信诺附加身故每月伙食补贴意外伤害保险"
    },
    {
     "code": "QNGA007",
     "name": "招商信诺附加海陆空公共运输工具意外伤害保险"
    },
    {
     "code": "QNGA008",
     "name": "招商信诺附加消费安心意外伤害保险"
    },
    {
     "code": "QNGA016",
     "name": "招商信诺附加航空意外伤害保险"
    },
    {
     "code": "QNGA017",
     "name": "招商信诺附加节假日意外伤害保险"
    },
    {
     "code": "QNGA018",
     "name": "招商信诺附加重大自然灾害意外伤害保险"
    },
    {
     "code": "QNGA021",
     "name": "招商信诺附加每月关爱津贴意外伤害保险"
    },
    {
     "code": "QNGH001",
     "name": "招商信诺附加住院手术医疗保险"
    }
   ],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNGH009",
   "name": "招商信诺家庭定额给付医疗保险A款",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2010-06-01",
   "end": null,
   "min_age": 0,
   "max_age": 64,
   "min_appnt_age": 18,
   "max_appnt_age": 64,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 5,
   "warnings": []
  },
  {
   "code": "PNLA006",
   "name": "招商信诺百万无忧意外伤害保险C款",
   "category": "意外",
   "groups": [
    "意外"
   ],
   "risk_type": "A",
   "risk_type1": "",
   "risk_period": "L",
   "start": "2010-03-01",
   "end": null,
   "min_age": 0,
   "max_age": 55,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 1000,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "30"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 30,
    "insu_year_flag": "Y",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "30"
    ],
    "pay_end_year": [
     "10"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [
    {
     "code": "QNLE006",
     "name": "招商信诺附加百万无忧两全保险C款"
    }
   ],
   "duties": 2,
   "warnings": []
  },
  {
   "code": "PNLC002",
   "name": "招商信诺财护宝终身护理保险B款（互联网专属）",
   "category": "护理",
   "groups": [
    "护理"
   ],
   "risk_type": "H",
   "risk_type1": "H4",
   "risk_period": "L",
   "start": "2005-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10",
     "20"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10",
     "20"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNLC003",
   "name": "招商信诺守护一生（臻享版）护理保险",
   "category": "护理",
   "groups": [
    "护理"
   ],
   "risk_type": "H",
   "risk_type1": "H4",
   "risk_period": "L",
   "start": "2010-01-01",
   "end": null,
   "min_age": 18,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 8,
   "default_plan": "37W",
   "plans": [
    {
     "code": "37W",
     "name": "【守护一生（臻享版）-单独主险】5年交保终身",
     "state": "9",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "38W",
     "name": "【守护一生（臻享版）-单独主险】10年交保终身",
     "state": "9",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "39W",
     "name": "【守护一生（臻享版）-单独主险】15年交保终身",
     "state": "9",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "40W",
     "name": "【守护一生（臻享版）-单独主险】20年交保终身",
     "state": "9",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "41W",
     "name": "【守护一生（臻享版）-主险+两全】5年交保终身",
     "state": "9",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "42W",
     "name": "【守护一生（臻享版）-主险+两全】10年交保终身",
     "state": "9",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "43W",
     "name": "【守护一生（臻享版）-主险+两全】15年交保终身",
     "state": "9",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "44W",
     "name": "【守护一生（臻享版）-主险+两全】20年交保终身",
     "state": "9",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "5",
     "10",
     "15",
     "20"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 5,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "5",
     "10",
     "15",
     "20"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [
    {
     "code": "QNLE010",
     "name": "招商信诺附加守护一生（臻享版）两全保险"
    }
   ],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNLC004",
   "name": "招商信诺守护一生护理保险",
   "category": "护理",
   "groups": [
    "护理"
   ],
   "risk_type": "H",
   "risk_type1": "H4",
   "risk_period": "L",
   "start": "2010-01-01",
   "end": null,
   "min_age": 18,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 4,
   "default_plan": "33W",
   "plans": [
    {
     "code": "33W",
     "name": "【守护一生-单独主险】5年交保终身",
     "state": "",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "34W",
     "name": "【守护一生-单独主险】10年交保终身",
     "state": "",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "35W",
     "name": "【守护一生-单独主险】15年交保终身",
     "state": "",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "36W",
     "name": "【守护一生-单独主险】20年交保终身",
     "state": "",
     "start": "2010-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "5",
     "10",
     "15",
     "20"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 5,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "5",
     "10",
     "15",
     "20"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNLC005",
   "name": "招商信诺财护丰润护理保险",
   "category": "护理",
   "groups": [
    "护理"
   ],
   "risk_type": "H",
   "risk_type1": "H4",
   "risk_period": "L",
   "start": "2026-07-02",
   "end": null,
   "min_age": 0,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "10",
     "20"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "10",
     "20"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNLD012",
   "name": "招商信诺少儿重大疾病保险B款（互联网专属）",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "L",
   "start": "2005-01-15",
   "end": null,
   "min_age": 0,
   "max_age": 17,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 4,
   "default_plan": null,
   "plans": [
    {
     "code": "05T",
     "name": "【蚂蚁少儿百万重疾】计划一-基础责任",
     "state": "",
     "start": "2025-01-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    },
    {
     "code": "06T",
     "name": "【蚂蚁少儿百万重疾】计划二-基础+轻症/中症",
     "state": "",
     "start": "2025-01-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    },
    {
     "code": "07T",
     "name": "【蚂蚁少儿百万重疾】计划三-基础+少儿特定疾病",
     "state": "",
     "start": "2025-01-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    },
    {
     "code": "08T",
     "name": "【蚂蚁少儿百万重疾】计划四-基础+轻症/中症+少儿特定疾病",
     "state": "",
     "start": "2025-01-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    }
   ],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "23"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "23"
    ],
    "PayEndYearFlag": [
     "A"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 23,
    "insu_year_flag": "A",
    "pay_end_year": 23,
    "pay_end_year_flag": "A",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "23"
    ],
    "pay_end_year": [
     "23"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 4,
   "warnings": []
  },
  {
   "code": "PNLD021",
   "name": "招商信诺如意保重大疾病保险",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "L",
   "start": "2025-05-01",
   "end": null,
   "min_age": 30,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 10,
   "default_plan": "64V",
   "plans": [
    {
     "code": "64V",
     "name": "【如意保】交10年保20年",
     "state": "",
     "start": "2025-04-25",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 20,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30",
       "70"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "65V",
     "name": "【如意保】交15年保20年",
     "state": "",
     "start": "2025-04-25",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 20,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30",
       "70"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "66V",
     "name": "【如意保】交20年保20年",
     "state": "",
     "start": "2025-04-25",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 20,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30",
       "70"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "67V",
     "name": "【如意保】交10年保30年",
     "state": "",
     "start": "2025-04-25",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 30,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30",
       "70"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "68V",
     "name": "【如意保】交15年保30年",
     "state": "",
     "start": "2025-04-25",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 30,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30",
       "70"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "69V",
     "name": "【如意保】交20年保30年",
     "state": "",
     "start": "2025-04-25",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 30,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30",
       "70"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "70V",
     "name": "【如意保】交10年保至70岁",
     "state": "",
     "start": "2025-04-25",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 70,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30",
       "70"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "71V",
     "name": "【如意保】交15年保至70岁",
     "state": "",
     "start": "2025-04-25",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 70,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30",
       "70"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "72V",
     "name": "【如意保】交20年保至70岁",
     "state": "",
     "start": "2025-04-25",
     "end": "9999-01-01"
    },
    {
     "code": "73V",
     "name": "【如意保】交30年保至70岁",
     "state": "",
     "start": "2025-04-25",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 1000,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "20",
     "30",
     "70"
    ],
    "InsuYearFlag": [
     "A",
     "Y"
    ],
    "PayEndYear": [
     "10",
     "15",
     "20",
     "30"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 20,
    "insu_year_flag": "Y",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "20",
     "30",
     "70"
    ],
    "pay_end_year": [
     "10",
     "15",
     "20",
     "30"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNLD022",
   "name": "招商信诺金小葵少儿重大疾病保险（互联网专属）",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "L",
   "start": "2025-05-21",
   "end": null,
   "min_age": 0,
   "max_age": 15,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "25"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "25"
    ],
    "PayEndYearFlag": [
     "A"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 25,
    "insu_year_flag": "A",
    "pay_end_year": 25,
    "pay_end_year_flag": "A",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "25"
    ],
    "pay_end_year": [
     "25"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 2,
   "warnings": []
  },
  {
   "code": "PNLD025",
   "name": "招商信诺福享康健臻享版重大疾病保险",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "L",
   "start": "2005-08-01",
   "end": null,
   "min_age": 0,
   "max_age": 55,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 16,
   "default_plan": "01W",
   "plans": [
    {
     "code": "01W",
     "name": "【福享康健（臻享版）-计划三】10年交保至70岁",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 70,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "70",
       "150"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "02W",
     "name": "【福享康健（臻享版）-计划三】15年交保至70岁",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 70,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "70",
       "150"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "03W",
     "name": "【福享康健（臻享版）-计划三】20年交保至70岁",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 70,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "70",
       "150"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "04W",
     "name": "【福享康健（臻享版）-计划三】30年交保至70岁",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 70,
      "pay_end_year": 30
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "70",
       "150"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "05W",
     "name": "【福享康健（臻享版）-计划四】10年交保至70岁",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 70,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "70",
       "150"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "06W",
     "name": "【福享康健（臻享版）-计划四】15年交保至70岁",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 70,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "70",
       "150"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "07W",
     "name": "【福享康健（臻享版）-计划四】20年交保至70岁",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 70,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "70",
       "150"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "08W",
     "name": "【福享康健（臻享版）-计划四】30年交保至70岁",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 70,
      "pay_end_year": 30
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "70",
       "150"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "92V",
     "name": "【福享康健（臻享版）-计划一】10年交保终身",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01"
    },
    {
     "code": "93V",
     "name": "【福享康健（臻享版）-计划一】15年交保终身",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01"
    },
    {
     "code": "94V",
     "name": "【福享康健（臻享版）-计划一】20年交保终身",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01"
    },
    {
     "code": "95V",
     "name": "【福享康健（臻享版）-计划一】30年交保终身",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01"
    },
    {
     "code": "96V",
     "name": "【福享康健（臻享版）-计划二】10年交保终身",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01"
    },
    {
     "code": "97V",
     "name": "【福享康健（臻享版）-计划二】15年交保终身",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01"
    },
    {
     "code": "98V",
     "name": "【福享康健（臻享版）-计划二】20年交保终身",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01"
    },
    {
     "code": "99V",
     "name": "【福享康健（臻享版）-计划二】30年交保终身",
     "state": "",
     "start": "2025-08-01",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "70",
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "10",
     "15",
     "20",
     "30"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 70,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "70",
     "150"
    ],
    "pay_end_year": [
     "10",
     "15",
     "20",
     "30"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [
    {
     "code": "QNLE009",
     "name": "招商信诺附加福享康健臻享版两全保险"
    }
   ],
   "duties": 4,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNLD026",
   "name": "招商信诺爱享加倍2025重大疾病保险",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "L",
   "start": "2005-09-15",
   "end": null,
   "min_age": 0,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 12,
   "default_plan": "AXZJ00307",
   "plans": [
    {
     "code": "AXZJ00307",
     "name": "招商信诺爱享加倍重大疾病保险2025（基础计划，趸交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "5",
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "AXZJ00308",
     "name": "招商信诺爱享加倍重大疾病保险2025（基础计划，5年交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "5",
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "AXZJ00309",
     "name": "招商信诺爱享加倍重大疾病保险2025（基础计划，10年交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "5",
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "AXZJ00310",
     "name": "招商信诺爱享加倍重大疾病保险2025（基础计划，15年交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "5",
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "AXZJ00311",
     "name": "招商信诺爱享加倍重大疾病保险2025（基础计划，20年交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "5",
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "AXZJ00312",
     "name": "招商信诺爱享加倍重大疾病保险2025（基础计划，30年交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 30
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "5",
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "AXZJ00407",
     "name": "招商信诺爱享加倍重大疾病保险2025（优选计划，趸交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "5",
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "AXZJ00408",
     "name": "招商信诺爱享加倍重大疾病保险2025（优选计划，5年交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "5",
       "10",
       "15",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "AXZJ00409",
     "name": "招商信诺爱享加倍重大疾病保险2025（优选计划，10年交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01"
    },
    {
     "code": "AXZJ00410",
     "name": "招商信诺爱享加倍重大疾病保险2025（优选计划，15年交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01"
    },
    {
     "code": "AXZJ00411",
     "name": "招商信诺爱享加倍重大疾病保险2025（优选计划，20年交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01"
    },
    {
     "code": "AXZJ00412",
     "name": "招商信诺爱享加倍重大疾病保险2025（优选计划，30年交）",
     "state": "",
     "start": "2025-09-15",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "5",
     "10",
     "15",
     "20",
     "30"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "5",
     "10",
     "15",
     "20",
     "30"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 2,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNLD027",
   "name": "招商信诺重大疾病保险C款（互联网专属）",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "L",
   "start": "2015-10-15",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 2,
   "default_plan": null,
   "plans": [
    {
     "code": "45W",
     "name": "【蚂蚁成人百万重疾】计划一-基础责任",
     "state": "",
     "start": "2015-10-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 10,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "10"
      ],
      "pay_end_year": [
       "10"
      ]
     }
    },
    {
     "code": "46W",
     "name": "【蚂蚁成人百万重疾】计划二-基础责任+轻中症",
     "state": "",
     "start": "2015-10-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 10,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "10"
      ],
      "pay_end_year": [
       "10"
      ]
     }
    }
   ],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "10"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 10,
    "insu_year_flag": "Y",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "10"
    ],
    "pay_end_year": [
     "10"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 2,
   "warnings": []
  },
  {
   "code": "PNLD028",
   "name": "招商信诺百万康爱特定疾病保险",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "L",
   "start": "2018-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 20,
   "default_plan": "01X",
   "plans": [
    {
     "code": "01X",
     "name": "【百万康爱】计划三重度+轻度+轻度豁免+男女特定+身故（交20保30）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 30,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "02X",
     "name": "【百万康爱】计划四重度+轻度+轻度豁免+重度持续津贴+身故（交10保20）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 20,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "03X",
     "name": "【百万康爱】计划四重度+轻度+轻度豁免+重度持续津贴+身故（交15保20）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 20,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "04X",
     "name": "【百万康爱】计划四重度+轻度+轻度豁免+重度持续津贴+身故（交20保20）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 20,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "05X",
     "name": "【百万康爱】计划四重度+轻度+轻度豁免+重度持续津贴+身故（交10保30）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 30,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "06X",
     "name": "【百万康爱】计划四重度+轻度+轻度豁免+重度持续津贴+身故（交15保30）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 30,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "07X",
     "name": "【百万康爱】计划四重度+轻度+轻度豁免+重度持续津贴+身故（交20保30）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 30,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "87W",
     "name": "【百万康爱】计划一重度+轻度+附加两全（交10保30）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 30,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "20",
       "30"
      ],
      "pay_end_year": [
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "88W",
     "name": "【百万康爱】计划一重度+轻度+附加两全（交15保30）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "89W",
     "name": "【百万康爱】计划二重度+轻度+轻度豁免+身故（交10保20）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "90W",
     "name": "【百万康爱】计划二重度+轻度+轻度豁免+身故（交15保20）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "91W",
     "name": "【百万康爱】计划二重度+轻度+轻度豁免+身故（交20保20）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "92W",
     "name": "【百万康爱】计划二重度+轻度+轻度豁免+身故（交10保30）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "93W",
     "name": "【百万康爱】计划二重度+轻度+轻度豁免+身故（交15保30）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "94W",
     "name": "【百万康爱】计划二重度+轻度+轻度豁免+身故（交20保30）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "95W",
     "name": "【百万康爱】计划三重度+轻度+轻度豁免+男女特定+身故（交10保20）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "96W",
     "name": "【百万康爱】计划三重度+轻度+轻度豁免+男女特定+身故（交15保20）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "97W",
     "name": "【百万康爱】计划三重度+轻度+轻度豁免+男女特定+身故（交20保20）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "98W",
     "name": "【百万康爱】计划三重度+轻度+轻度豁免+男女特定+身故（交10保30）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "99W",
     "name": "【百万康爱】计划三重度+轻度+轻度豁免+男女特定+身故（交15保30）",
     "state": "",
     "start": "2018-01-01",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "20",
     "30"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "10",
     "15",
     "20"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 30,
    "insu_year_flag": "Y",
    "pay_end_year": 20,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "20",
     "30"
    ],
    "pay_end_year": [
     "10",
     "15",
     "20"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [
    {
     "code": "QNLE011",
     "name": "招商信诺附加百万康爱两全保险"
    }
   ],
   "duties": 4,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNLD031",
   "name": "招商信诺少儿重大疾病保险C款（互联网专属）",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "L",
   "start": "2017-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 17,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 12,
   "default_plan": null,
   "plans": [
    {
     "code": "01Y",
     "name": "【少儿百万重疾升级】计划十：必选+中轻症+特定医疗津贴（10%）",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    },
    {
     "code": "02Y",
     "name": "【少儿百万重疾升级】计划十一：必选+特疾+特定医疗津贴（10%）",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    },
    {
     "code": "03Y",
     "name": "【少儿百万重疾升级】计划十二：必选+中轻症+特疾+特定医疗津贴（10%）",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    },
    {
     "code": "91X",
     "name": "【少儿百万重疾升级】计划一：必选",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    },
    {
     "code": "92X",
     "name": "【少儿百万重疾升级】计划二：必选+中轻症",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    },
    {
     "code": "93X",
     "name": "【少儿百万重疾升级】计划三：必选+特疾",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    },
    {
     "code": "94X",
     "name": "【少儿百万重疾升级】计划四：必选+中轻症+特疾",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    },
    {
     "code": "95X",
     "name": "【少儿百万重疾升级】计划五：必选+特定医疗津贴（20%）",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 23,
      "pay_end_year": 23
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "23"
      ],
      "pay_end_year": [
       "23"
      ]
     }
    },
    {
     "code": "96X",
     "name": "【少儿百万重疾升级】计划六：必选+中轻症+特定医疗津贴（20%）",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "97X",
     "name": "【少儿百万重疾升级】计划七：必选+特疾+特定医疗津贴（20%）",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "98X",
     "name": "【少儿百万重疾升级】计划八：必选+中轻症+特疾+特定医疗津贴（20%）",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "99X",
     "name": "【少儿百万重疾升级】计划九：必选+特定医疗津贴（10%）",
     "state": "",
     "start": "2017-01-01",
     "end": "9999-01-01"
    }
   ],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "23"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "23"
    ],
    "PayEndYearFlag": [
     "A"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 23,
    "insu_year_flag": "A",
    "pay_end_year": 23,
    "pay_end_year_flag": "A",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "23"
    ],
    "pay_end_year": [
     "23"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 12,
   "warnings": []
  },
  {
   "code": "PNLW005",
   "name": "招商信诺安心人生（臻享版）终身寿险",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2005-06-01",
   "end": null,
   "min_age": 0,
   "max_age": 59,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 4,
   "default_plan": "87V",
   "plans": [
    {
     "code": "87V",
     "name": "【安心人生臻享版】3年交",
     "state": "",
     "start": "2025-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "3",
       "5",
       "10",
       "15"
      ]
     }
    },
    {
     "code": "88V",
     "name": "【安心人生臻享版】5年交",
     "state": "",
     "start": "2025-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "3",
       "5",
       "10",
       "15"
      ]
     }
    },
    {
     "code": "89V",
     "name": "【安心人生臻享版】10年交",
     "state": "",
     "start": "2025-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "3",
       "5",
       "10",
       "15"
      ]
     }
    },
    {
     "code": "90V",
     "name": "【安心人生臻享版】15年交",
     "state": "",
     "start": "2025-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "3",
       "5",
       "10",
       "15"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "3",
     "5",
     "10",
     "15"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 3,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "3",
     "5",
     "10",
     "15"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNLW007",
   "name": "招商信诺传家典佑终身寿险C款",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2026-06-01",
   "end": null,
   "min_age": 18,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 12,
   "default_plan": "CJDY00601",
   "plans": [
    {
     "code": "CJDY00601",
     "name": "招商信诺传家典佑终身寿险C款（悦享计划，趸交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "CJDY00602",
     "name": "招商信诺传家典佑终身寿险C款（悦享计划，3年交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "CJDY00603",
     "name": "招商信诺传家典佑终身寿险C款（悦享计划，5年交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "CJDY00604",
     "name": "招商信诺传家典佑终身寿险C款（悦享计划，10年交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "CJDY00605",
     "name": "招商信诺传家典佑终身寿险C款（悦享计划，20年交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "CJDY00606",
     "name": "招商信诺传家典佑终身寿险C款（悦享计划，30年交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 30
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "CJDY00701",
     "name": "招商信诺传家典佑终身寿险C款（尊享计划，趸交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "CJDY00702",
     "name": "招商信诺传家典佑终身寿险C款（尊享计划，3年交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20",
       "30"
      ]
     }
    },
    {
     "code": "CJDY00703",
     "name": "招商信诺传家典佑终身寿险C款（尊享计划，5年交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01"
    },
    {
     "code": "CJDY00704",
     "name": "招商信诺传家典佑终身寿险C款（尊享计划，10年交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01"
    },
    {
     "code": "CJDY00705",
     "name": "招商信诺传家典佑终身寿险C款（尊享计划，20年交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01"
    },
    {
     "code": "CJDY00706",
     "name": "招商信诺传家典佑终身寿险C款（尊享计划，30年交）",
     "state": "9",
     "start": "2026-06-01",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10",
     "20",
     "30"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10",
     "20",
     "30"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 2,
   "warnings": []
  },
  {
   "code": "PNSA024",
   "name": "招商信诺心意保一年期意外伤害保险",
   "category": "意外",
   "groups": [
    "意外"
   ],
   "risk_type": "A",
   "risk_type1": "",
   "risk_period": "M",
   "start": "2003-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 1,
   "default_plan": null,
   "plans": [
    {
     "code": "AX",
     "name": "招商信诺心意保一年期意外伤害",
     "state": "9",
     "start": "2003-01-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 50000,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNSA042",
   "name": "招商信诺一年期意外伤害保险A款（互联网专属）",
   "category": "意外",
   "groups": [
    "意外"
   ],
   "risk_type": "A",
   "risk_type1": "",
   "risk_period": "M",
   "start": "2021-12-01",
   "end": null,
   "min_age": 18,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 2,
   "default_plan": "81Q",
   "plans": [
    {
     "code": "81Q",
     "name": "刷刷保·意外保险A款宝贝版",
     "state": "",
     "start": "2023-12-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 1,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "D99",
     "name": "刷刷保·百万意外保障A款",
     "state": "9",
     "start": "2021-12-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 1,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 50,
    "max_amnt": 1000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "3",
     "6"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 6,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "3",
     "6"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSA043",
   "name": "招商信诺交通宝意外伤害保险（互联网专属）",
   "category": "意外",
   "groups": [
    "意外"
   ],
   "risk_type": "A",
   "risk_type1": "",
   "risk_period": "S",
   "start": "2021-11-30",
   "end": null,
   "min_age": 0,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 68,
   "default_plan": "25L",
   "plans": [
    {
     "code": "25L",
     "name": "【交通宝】主险（航空）-30天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 30,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "26L",
     "name": "【交通宝】主险（航空）-90天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 90,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "27L",
     "name": "【交通宝】主险（航空）-180天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 180,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "28L",
     "name": "【交通宝】主险（航空）-1年",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 1,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "29L",
     "name": "【交通宝】主险（水路公交）-30天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 30,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "30L",
     "name": "【交通宝】主险（水路公交）-90天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 90,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "31L",
     "name": "【交通宝】主险（水路公交）-180天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 180,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "32L",
     "name": "【交通宝】主险（水路公交）-1年",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 1,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "33L",
     "name": "【交通宝】主险（陆路公交）-30天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "34L",
     "name": "【交通宝】主险（陆路公交）-90天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "35L",
     "name": "【交通宝】主险（陆路公交）-180天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "36L",
     "name": "【交通宝】主险（陆路公交）-1年",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "37L",
     "name": "【交通宝】主险（特定非营运机动车辆）-30天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "38L",
     "name": "【交通宝】主险（特定非营运机动车辆）-90天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "39L",
     "name": "【交通宝】主险（特定非营运机动车辆）-180天",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "40L",
     "name": "【交通宝】主险（特定非营运机动车辆）-1年",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "41L",
     "name": "【交通宝】主险（水路公交+陆路公交）-30天-1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "42L",
     "name": "【交通宝】主险（水路公交+陆路公交）-90天-1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "43L",
     "name": "【交通宝】主险（水路公交+陆路公交）-180天-1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "44L",
     "name": "【交通宝】主险（水路公交+陆路公交）-1年-1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "45L",
     "name": "【交通宝】主险（陆路公交+航空）-30天-1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "46L",
     "name": "【交通宝】主险（陆路公交+航空）-90天-1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "47L",
     "name": "【交通宝】主险（陆路公交+航空）-180天-1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "48L",
     "name": "【交通宝】主险（陆路公交+航空）-1年-1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "49L",
     "name": "【交通宝】主险（陆路公交+航空）-30天-1:5",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "50L",
     "name": "【交通宝】主险（陆路公交+航空）-90天-1:5",
     "state": "",
     "start": null,
     "end": "9999-01-01"
    },
    {
     "code": "51L",
     "name": "【交通宝】主险（陆路公交+航空）-180天-1:5",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "52L",
     "name": "【交通宝】主险（陆路公交+航空）-1年-1:5",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "53L",
     "name": "【交通宝】主险（特定非营运机动车辆+陆路公交）-30天-1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "54L",
     "name": "【交通宝】主险（特定非营运机动车辆+陆路公交）-90天-1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "55L",
     "name": "【交通宝】主险（特定非营运机动车辆+陆路公交）-180天-1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "56L",
     "name": "【交通宝】主险（特定非营运机动车辆+陆路公交）-1年-1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "57L",
     "name": "【交通宝】主险（特定非营运机动车辆+陆路公交）-30天-1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "58L",
     "name": "【交通宝】主险（特定非营运机动车辆+陆路公交）-90天-1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "59L",
     "name": "【交通宝】主险（特定非营运机动车辆+陆路公交）-180天-1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "60L",
     "name": "【交通宝】主险（特定非营运机动车辆+陆路公交）-1年-1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "61L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-30天-1:1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "62L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-90天-1:1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "63L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-180天-1:1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "64L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-1年-1:1:1",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "65L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-30天-1:1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "66L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-90天-1:1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "67L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-180天-1:1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "68L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-1年-1:1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "69L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-30天-1:1:4",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "70L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-90天-1:1:4",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "71L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-180天-1:1:4",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "72L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-1年-1:1:4",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "73L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-30天-1:1:6",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "74L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-90天-1:1:6",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "75L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-180天-1:1:6",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "76L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-1年-1:1:6",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "77L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-30天-1:1:10",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "78L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-90天-1:1:10",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "79L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-180天-1:1:10",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "80L",
     "name": "【交通宝】主险（水路公交+陆路公交+航空）-1年-1:1:10",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "81L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-30天-1:1:1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "82L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-90天-1:1:1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "83L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-180天-1:1:1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "84L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-1年-1:1:1:2",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "85L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-30天-1:1:1:4",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "86L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-90天-1:1:1:4",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "87L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-180天-1:1:1:4",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "88L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-1年-1:1:1:4",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "89L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-30天-1:1:1:5",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "90L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-90天-1:1:1:5",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "91L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-180天-1:1:1:5",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    },
    {
     "code": "92L",
     "name": "【交通宝】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-1年-1:1:1:5",
     "state": "",
     "start": "2021-11-30",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 1000,
    "max_amnt": 1000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1",
     "2",
     "3",
     "4",
     "5",
     "6",
     "7",
     "8",
     "9",
     "10",
     "11",
     "12",
     "13",
     "14",
     "15",
     "16",
     "17",
     "18",
     "19",
     "20",
     "21",
     "22",
     "23",
     "24",
     "25",
     "26",
     "27",
     "28",
     "29",
     "30",
     "31",
     "32",
     "33",
     "34",
     "35",
     "36",
     "37",
     "38",
     "39",
     "40",
     "41",
     "42",
     "43",
     "44",
     "45",
     "46",
     "47",
     "48",
     "49",
     "50",
     "51",
     "52",
     "53",
     "54",
     "55",
     "56",
     "57",
     "58",
     "59",
     "60",
     "61",
     "62",
     "63",
     "64",
     "65",
     "66",
     "67",
     "68",
     "69",
     "70",
     "71",
     "72",
     "73",
     "74",
     "75",
     "76",
     "77",
     "78",
     "79",
     "80",
     "81",
     "82",
     "83",
     "84",
     "85",
     "86",
     "87",
     "88",
     "89",
     "90",
     "91",
     "92",
     "93",
     "94",
     "95",
     "96",
     "97",
     "98",
     "99",
     "100",
     "101",
     "102",
     "103",
     "104",
     "105",
     "106",
     "107",
     "108",
     "109",
     "110",
     "111",
     "112",
     "113",
     "114",
     "115",
     "116",
     "117",
     "118",
     "119",
     "120",
     "121",
     "122",
     "123",
     "124",
     "125",
     "126",
     "127",
     "128",
     "129",
     "130",
     "131",
     "132",
     "133",
     "134",
     "135",
     "136",
     "137",
     "138",
     "139",
     "140",
     "141",
     "142",
     "143",
     "144",
     "145",
     "146",
     "147",
     "148",
     "149",
     "150",
     "151",
     "152",
     "153",
     "154",
     "155",
     "156",
     "157",
     "158",
     "159",
     "160",
     "161",
     "162",
     "163",
     "164",
     "165",
     "166",
     "167",
     "168",
     "169",
     "170",
     "171",
     "172",
     "173",
     "174",
     "175",
     "176",
     "177",
     "178",
     "179",
     "180",
     "181",
     "182",
     "183",
     "184",
     "185",
     "186",
     "187",
     "188",
     "189",
     "190",
     "191",
     "192",
     "193",
     "194",
     "195",
     "196",
     "197",
     "198",
     "199",
     "200",
     "201",
     "202",
     "203",
     "204",
     "205",
     "206",
     "207",
     "208",
     "209",
     "210",
     "211",
     "212",
     "213",
     "214",
     "215",
     "216",
     "217",
     "218",
     "219",
     "220",
     "221",
     "222",
     "223",
     "224",
     "225",
     "226",
     "227",
     "228",
     "229",
     "230",
     "231",
     "232",
     "233",
     "234",
     "235",
     "236",
     "237",
     "238",
     "239",
     "240",
     "241",
     "242",
     "243",
     "244",
     "245",
     "246",
     "247",
     "248",
     "249",
     "250",
     "251",
     "252",
     "253",
     "254",
     "255",
     "256",
     "257",
     "258",
     "259",
     "260",
     "261",
     "262",
     "263",
     "264",
     "265",
     "266",
     "267",
     "268",
     "269",
     "270",
     "271",
     "272",
     "273",
     "274",
     "275",
     "276",
     "277",
     "278",
     "279",
     "280",
     "281",
     "282",
     "283",
     "284",
     "285",
     "286",
     "287",
     "288",
     "289",
     "290",
     "291",
     "292",
     "293",
     "294",
     "295",
     "296",
     "297",
     "298",
     "299",
     "300",
     "301",
     "302",
     "303",
     "304",
     "305",
     "306",
     "307",
     "308",
     "309",
     "310",
     "311",
     "312",
     "313",
     "314",
     "315",
     "316",
     "317",
     "318",
     "319",
     "320",
     "321",
     "322",
     "323",
     "324",
     "325",
     "326",
     "327",
     "328",
     "329",
     "330",
     "331",
     "332",
     "333",
     "334",
     "335",
     "336",
     "337",
     "338",
     "339",
     "340",
     "341",
     "342",
     "343",
     "344",
     "345",
     "346",
     "347",
     "348",
     "349",
     "350",
     "351",
     "352",
     "353",
     "354",
     "355",
     "356",
     "357",
     "358",
     "359",
     "360",
     "361",
     "362",
     "363",
     "364",
     "365"
    ],
    "InsuYearFlag": [
     "D",
     "Y"
    ],
    "PayEndYear": [
     "0"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 30,
    "insu_year_flag": "D",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0"
    ],
    "insu_year": [
     "1",
     "2",
     "3",
     "4",
     "5",
     "6",
     "7",
     "8",
     "9",
     "10",
     "11",
     "12",
     "13",
     "14",
     "15",
     "16",
     "17",
     "18",
     "19",
     "20",
     "21",
     "22",
     "23",
     "24",
     "25",
     "26",
     "27",
     "28",
     "29",
     "30",
     "31",
     "32",
     "33",
     "34",
     "35",
     "36",
     "37",
     "38",
     "39",
     "40",
     "41",
     "42",
     "43",
     "44",
     "45",
     "46",
     "47",
     "48",
     "49",
     "50",
     "51",
     "52",
     "53",
     "54",
     "55",
     "56",
     "57",
     "58",
     "59",
     "60",
     "61",
     "62",
     "63",
     "64",
     "65",
     "66",
     "67",
     "68",
     "69",
     "70",
     "71",
     "72",
     "73",
     "74",
     "75",
     "76",
     "77",
     "78",
     "79",
     "80",
     "81",
     "82",
     "83",
     "84",
     "85",
     "86",
     "87",
     "88",
     "89",
     "90",
     "91",
     "92",
     "93",
     "94",
     "95",
     "96",
     "97",
     "98",
     "99",
     "100",
     "101",
     "102",
     "103",
     "104",
     "105",
     "106",
     "107",
     "108",
     "109",
     "110",
     "111",
     "112",
     "113",
     "114",
     "115",
     "116",
     "117",
     "118",
     "119",
     "120",
     "121",
     "122",
     "123",
     "124",
     "125",
     "126",
     "127",
     "128",
     "129",
     "130",
     "131",
     "132",
     "133",
     "134",
     "135",
     "136",
     "137",
     "138",
     "139",
     "140",
     "141",
     "142",
     "143",
     "144",
     "145",
     "146",
     "147",
     "148",
     "149",
     "150",
     "151",
     "152",
     "153",
     "154",
     "155",
     "156",
     "157",
     "158",
     "159",
     "160",
     "161",
     "162",
     "163",
     "164",
     "165",
     "166",
     "167",
     "168",
     "169",
     "170",
     "171",
     "172",
     "173",
     "174",
     "175",
     "176",
     "177",
     "178",
     "179",
     "180",
     "181",
     "182",
     "183",
     "184",
     "185",
     "186",
     "187",
     "188",
     "189",
     "190",
     "191",
     "192",
     "193",
     "194",
     "195",
     "196",
     "197",
     "198",
     "199",
     "200",
     "201",
     "202",
     "203",
     "204",
     "205",
     "206",
     "207",
     "208",
     "209",
     "210",
     "211",
     "212",
     "213",
     "214",
     "215",
     "216",
     "217",
     "218",
     "219",
     "220",
     "221",
     "222",
     "223",
     "224",
     "225",
     "226",
     "227",
     "228",
     "229",
     "230",
     "231",
     "232",
     "233",
     "234",
     "235",
     "236",
     "237",
     "238",
     "239",
     "240",
     "241",
     "242",
     "243",
     "244",
     "245",
     "246",
     "247",
     "248",
     "249",
     "250",
     "251",
     "252",
     "253",
     "254",
     "255",
     "256",
     "257",
     "258",
     "259",
     "260",
     "261",
     "262",
     "263",
     "264",
     "265",
     "266",
     "267",
     "268",
     "269",
     "270",
     "271",
     "272",
     "273",
     "274",
     "275",
     "276",
     "277",
     "278",
     "279",
     "280",
     "281",
     "282",
     "283",
     "284",
     "285",
     "286",
     "287",
     "288",
     "289",
     "290",
     "291",
     "292",
     "293",
     "294",
     "295",
     "296",
     "297",
     "298",
     "299",
     "300",
     "301",
     "302",
     "303",
     "304",
     "305",
     "306",
     "307",
     "308",
     "309",
     "310",
     "311",
     "312",
     "313",
     "314",
     "315",
     "316",
     "317",
     "318",
     "319",
     "320",
     "321",
     "322",
     "323",
     "324",
     "325",
     "326",
     "327",
     "328",
     "329",
     "330",
     "331",
     "332",
     "333",
     "334",
     "335",
     "336",
     "337",
     "338",
     "339",
     "340",
     "341",
     "342",
     "343",
     "344",
     "345",
     "346",
     "347",
     "348",
     "349",
     "350",
     "351",
     "352",
     "353",
     "354",
     "355",
     "356",
     "357",
     "358",
     "359",
     "360",
     "361",
     "362",
     "363",
     "364",
     "365"
    ],
    "pay_end_year": [
     "0"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 4,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSA044",
   "name": "招商信诺综合意外伤害保险A款（互联网专属）",
   "category": "意外",
   "groups": [
    "意外"
   ],
   "risk_type": "A",
   "risk_type1": "",
   "risk_period": "S",
   "start": "2022-05-01",
   "end": null,
   "min_age": 0,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1",
     "2",
     "3",
     "4",
     "5",
     "6",
     "7",
     "8",
     "9",
     "10",
     "11",
     "12",
     "13",
     "14",
     "15",
     "16",
     "17",
     "18",
     "19",
     "20",
     "21",
     "22",
     "23",
     "24",
     "25",
     "26",
     "27",
     "28",
     "29",
     "30",
     "31",
     "32",
     "33",
     "34",
     "35",
     "36",
     "37",
     "38",
     "39",
     "40",
     "41",
     "42",
     "43",
     "44",
     "45",
     "46",
     "47",
     "48",
     "49",
     "50",
     "51",
     "52",
     "53",
     "54",
     "55",
     "56",
     "57",
     "58",
     "59",
     "60",
     "61",
     "62",
     "63",
     "64",
     "65",
     "66",
     "67",
     "68",
     "69",
     "70",
     "71",
     "72",
     "73",
     "74",
     "75",
     "76",
     "77",
     "78",
     "79",
     "80",
     "81",
     "82",
     "83",
     "84",
     "85",
     "86",
     "87",
     "88",
     "89",
     "90",
     "91",
     "92",
     "93",
     "94",
     "95",
     "96",
     "97",
     "98",
     "99",
     "100",
     "101",
     "102",
     "103",
     "104",
     "105",
     "106",
     "107",
     "108",
     "109",
     "110",
     "111",
     "112",
     "113",
     "114",
     "115",
     "116",
     "117",
     "118",
     "119",
     "120",
     "121",
     "122",
     "123",
     "124",
     "125",
     "126",
     "127",
     "128",
     "129",
     "130",
     "131",
     "132",
     "133",
     "134",
     "135",
     "136",
     "137",
     "138",
     "139",
     "140",
     "141",
     "142",
     "143",
     "144",
     "145",
     "146",
     "147",
     "148",
     "149",
     "150",
     "151",
     "152",
     "153",
     "154",
     "155",
     "156",
     "157",
     "158",
     "159",
     "160",
     "161",
     "162",
     "163",
     "164",
     "165",
     "166",
     "167",
     "168",
     "169",
     "170",
     "171",
     "172",
     "173",
     "174",
     "175",
     "176",
     "177",
     "178",
     "179",
     "180",
     "181",
     "182",
     "183",
     "184",
     "185",
     "186",
     "187",
     "188",
     "189",
     "190",
     "191",
     "192",
     "193",
     "194",
     "195",
     "196",
     "197",
     "198",
     "199",
     "200",
     "201",
     "202",
     "203",
     "204",
     "205",
     "206",
     "207",
     "208",
     "209",
     "210",
     "211",
     "212",
     "213",
     "214",
     "215",
     "216",
     "217",
     "218",
     "219",
     "220",
     "221",
     "222",
     "223",
     "224",
     "225",
     "226",
     "227",
     "228",
     "229",
     "230",
     "231",
     "232",
     "233",
     "234",
     "235",
     "236",
     "237",
     "238",
     "239",
     "240",
     "241",
     "242",
     "243",
     "244",
     "245",
     "246",
     "247",
     "248",
     "249",
     "250",
     "251",
     "252",
     "253",
     "254",
     "255",
     "256",
     "257",
     "258",
     "259",
     "260",
     "261",
     "262",
     "263",
     "264",
     "265",
     "266",
     "267",
     "268",
     "269",
     "270",
     "271",
     "272",
     "273",
     "274",
     "275",
     "276",
     "277",
     "278",
     "279",
     "280",
     "281",
     "282",
     "283",
     "284",
     "285",
     "286",
     "287",
     "288",
     "289",
     "290",
     "291",
     "292",
     "293",
     "294",
     "295",
     "296",
     "297",
     "298",
     "299",
     "300",
     "301",
     "302",
     "303",
     "304",
     "305",
     "306",
     "307",
     "308",
     "309",
     "310",
     "311",
     "312",
     "313",
     "314",
     "315",
     "316",
     "317",
     "318",
     "319",
     "320",
     "321",
     "322",
     "323",
     "324",
     "325",
     "326",
     "327",
     "328",
     "329",
     "330",
     "331",
     "332",
     "333",
     "334",
     "335",
     "336",
     "337",
     "338",
     "339",
     "340",
     "341",
     "342",
     "343",
     "344",
     "345",
     "346",
     "347",
     "348",
     "349",
     "350",
     "351",
     "352",
     "353",
     "354",
     "355",
     "356",
     "357",
     "358",
     "359",
     "360",
     "361",
     "362",
     "363",
     "364",
     "365"
    ],
    "InsuYearFlag": [
     "D",
     "Y"
    ],
    "PayEndYear": [
     "0"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 150,
    "insu_year_flag": "Y",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0"
    ],
    "insu_year": [
     "1",
     "2",
     "3",
     "4",
     "5",
     "6",
     "7",
     "8",
     "9",
     "10",
     "11",
     "12",
     "13",
     "14",
     "15",
     "16",
     "17",
     "18",
     "19",
     "20",
     "21",
     "22",
     "23",
     "24",
     "25",
     "26",
     "27",
     "28",
     "29",
     "30",
     "31",
     "32",
     "33",
     "34",
     "35",
     "36",
     "37",
     "38",
     "39",
     "40",
     "41",
     "42",
     "43",
     "44",
     "45",
     "46",
     "47",
     "48",
     "49",
     "50",
     "51",
     "52",
     "53",
     "54",
     "55",
     "56",
     "57",
     "58",
     "59",
     "60",
     "61",
     "62",
     "63",
     "64",
     "65",
     "66",
     "67",
     "68",
     "69",
     "70",
     "71",
     "72",
     "73",
     "74",
     "75",
     "76",
     "77",
     "78",
     "79",
     "80",
     "81",
     "82",
     "83",
     "84",
     "85",
     "86",
     "87",
     "88",
     "89",
     "90",
     "91",
     "92",
     "93",
     "94",
     "95",
     "96",
     "97",
     "98",
     "99",
     "100",
     "101",
     "102",
     "103",
     "104",
     "105",
     "106",
     "107",
     "108",
     "109",
     "110",
     "111",
     "112",
     "113",
     "114",
     "115",
     "116",
     "117",
     "118",
     "119",
     "120",
     "121",
     "122",
     "123",
     "124",
     "125",
     "126",
     "127",
     "128",
     "129",
     "130",
     "131",
     "132",
     "133",
     "134",
     "135",
     "136",
     "137",
     "138",
     "139",
     "140",
     "141",
     "142",
     "143",
     "144",
     "145",
     "146",
     "147",
     "148",
     "149",
     "150",
     "151",
     "152",
     "153",
     "154",
     "155",
     "156",
     "157",
     "158",
     "159",
     "160",
     "161",
     "162",
     "163",
     "164",
     "165",
     "166",
     "167",
     "168",
     "169",
     "170",
     "171",
     "172",
     "173",
     "174",
     "175",
     "176",
     "177",
     "178",
     "179",
     "180",
     "181",
     "182",
     "183",
     "184",
     "185",
     "186",
     "187",
     "188",
     "189",
     "190",
     "191",
     "192",
     "193",
     "194",
     "195",
     "196",
     "197",
     "198",
     "199",
     "200",
     "201",
     "202",
     "203",
     "204",
     "205",
     "206",
     "207",
     "208",
     "209",
     "210",
     "211",
     "212",
     "213",
     "214",
     "215",
     "216",
     "217",
     "218",
     "219",
     "220",
     "221",
     "222",
     "223",
     "224",
     "225",
     "226",
     "227",
     "228",
     "229",
     "230",
     "231",
     "232",
     "233",
     "234",
     "235",
     "236",
     "237",
     "238",
     "239",
     "240",
     "241",
     "242",
     "243",
     "244",
     "245",
     "246",
     "247",
     "248",
     "249",
     "250",
     "251",
     "252",
     "253",
     "254",
     "255",
     "256",
     "257",
     "258",
     "259",
     "260",
     "261",
     "262",
     "263",
     "264",
     "265",
     "266",
     "267",
     "268",
     "269",
     "270",
     "271",
     "272",
     "273",
     "274",
     "275",
     "276",
     "277",
     "278",
     "279",
     "280",
     "281",
     "282",
     "283",
     "284",
     "285",
     "286",
     "287",
     "288",
     "289",
     "290",
     "291",
     "292",
     "293",
     "294",
     "295",
     "296",
     "297",
     "298",
     "299",
     "300",
     "301",
     "302",
     "303",
     "304",
     "305",
     "306",
     "307",
     "308",
     "309",
     "310",
     "311",
     "312",
     "313",
     "314",
     "315",
     "316",
     "317",
     "318",
     "319",
     "320",
     "321",
     "322",
     "323",
     "324",
     "325",
     "326",
     "327",
     "328",
     "329",
     "330",
     "331",
     "332",
     "333",
     "334",
     "335",
     "336",
     "337",
     "338",
     "339",
     "340",
     "341",
     "342",
     "343",
     "344",
     "345",
     "346",
     "347",
     "348",
     "349",
     "350",
     "351",
     "352",
     "353",
     "354",
     "355",
     "356",
     "357",
     "358",
     "359",
     "360",
     "361",
     "362",
     "363",
     "364",
     "365"
    ],
    "pay_end_year": [
     "0"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 11,
   "warnings": []
  },
  {
   "code": "PNSA045",
   "name": "招商信诺综合意外伤害保险A款（互联网专属）",
   "category": "意外",
   "groups": [
    "意外"
   ],
   "risk_type": "A",
   "risk_type1": "",
   "risk_period": "S",
   "start": "2022-08-01",
   "end": null,
   "min_age": 0,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1",
     "2",
     "3",
     "4",
     "5",
     "6",
     "7",
     "8",
     "9",
     "10",
     "11",
     "12",
     "13",
     "14",
     "15",
     "16",
     "17",
     "18",
     "19",
     "20",
     "21",
     "22",
     "23",
     "24",
     "25",
     "26",
     "27",
     "28",
     "29",
     "30",
     "31",
     "32",
     "33",
     "34",
     "35",
     "36",
     "37",
     "38",
     "39",
     "40",
     "41",
     "42",
     "43",
     "44",
     "45",
     "46",
     "47",
     "48",
     "49",
     "50",
     "51",
     "52",
     "53",
     "54",
     "55",
     "56",
     "57",
     "58",
     "59",
     "60",
     "61",
     "62",
     "63",
     "64",
     "65",
     "66",
     "67",
     "68",
     "69",
     "70",
     "71",
     "72",
     "73",
     "74",
     "75",
     "76",
     "77",
     "78",
     "79",
     "80",
     "81",
     "82",
     "83",
     "84",
     "85",
     "86",
     "87",
     "88",
     "89",
     "90",
     "91",
     "92",
     "93",
     "94",
     "95",
     "96",
     "97",
     "98",
     "99",
     "100",
     "101",
     "102",
     "103",
     "104",
     "105",
     "106",
     "107",
     "108",
     "109",
     "110",
     "111",
     "112",
     "113",
     "114",
     "115",
     "116",
     "117",
     "118",
     "119",
     "120",
     "121",
     "122",
     "123",
     "124",
     "125",
     "126",
     "127",
     "128",
     "129",
     "130",
     "131",
     "132",
     "133",
     "134",
     "135",
     "136",
     "137",
     "138",
     "139",
     "140",
     "141",
     "142",
     "143",
     "144",
     "145",
     "146",
     "147",
     "148",
     "149",
     "150",
     "151",
     "152",
     "153",
     "154",
     "155",
     "156",
     "157",
     "158",
     "159",
     "160",
     "161",
     "162",
     "163",
     "164",
     "165",
     "166",
     "167",
     "168",
     "169",
     "170",
     "171",
     "172",
     "173",
     "174",
     "175",
     "176",
     "177",
     "178",
     "179",
     "180",
     "181",
     "182",
     "183",
     "184",
     "185",
     "186",
     "187",
     "188",
     "189",
     "190",
     "191",
     "192",
     "193",
     "194",
     "195",
     "196",
     "197",
     "198",
     "199",
     "200",
     "201",
     "202",
     "203",
     "204",
     "205",
     "206",
     "207",
     "208",
     "209",
     "210",
     "211",
     "212",
     "213",
     "214",
     "215",
     "216",
     "217",
     "218",
     "219",
     "220",
     "221",
     "222",
     "223",
     "224",
     "225",
     "226",
     "227",
     "228",
     "229",
     "230",
     "231",
     "232",
     "233",
     "234",
     "235",
     "236",
     "237",
     "238",
     "239",
     "240",
     "241",
     "242",
     "243",
     "244",
     "245",
     "246",
     "247",
     "248",
     "249",
     "250",
     "251",
     "252",
     "253",
     "254",
     "255",
     "256",
     "257",
     "258",
     "259",
     "260",
     "261",
     "262",
     "263",
     "264",
     "265",
     "266",
     "267",
     "268",
     "269",
     "270",
     "271",
     "272",
     "273",
     "274",
     "275",
     "276",
     "277",
     "278",
     "279",
     "280",
     "281",
     "282",
     "283",
     "284",
     "285",
     "286",
     "287",
     "288",
     "289",
     "290",
     "291",
     "292",
     "293",
     "294",
     "295",
     "296",
     "297",
     "298",
     "299",
     "300",
     "301",
     "302",
     "303",
     "304",
     "305",
     "306",
     "307",
     "308",
     "309",
     "310",
     "311",
     "312",
     "313",
     "314",
     "315",
     "316",
     "317",
     "318",
     "319",
     "320",
     "321",
     "322",
     "323",
     "324",
     "325",
     "326",
     "327",
     "328",
     "329",
     "330",
     "331",
     "332",
     "333",
     "334",
     "335",
     "336",
     "337",
     "338",
     "339",
     "340",
     "341",
     "342",
     "343",
     "344",
     "345",
     "346",
     "347",
     "348",
     "349",
     "350",
     "351",
     "352",
     "353",
     "354",
     "355",
     "356",
     "357",
     "358",
     "359",
     "360",
     "361",
     "362",
     "363",
     "364",
     "365"
    ],
    "InsuYearFlag": [
     "D",
     "Y"
    ],
    "PayEndYear": [
     "0"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 150,
    "insu_year_flag": "Y",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0"
    ],
    "insu_year": [
     "1",
     "2",
     "3",
     "4",
     "5",
     "6",
     "7",
     "8",
     "9",
     "10",
     "11",
     "12",
     "13",
     "14",
     "15",
     "16",
     "17",
     "18",
     "19",
     "20",
     "21",
     "22",
     "23",
     "24",
     "25",
     "26",
     "27",
     "28",
     "29",
     "30",
     "31",
     "32",
     "33",
     "34",
     "35",
     "36",
     "37",
     "38",
     "39",
     "40",
     "41",
     "42",
     "43",
     "44",
     "45",
     "46",
     "47",
     "48",
     "49",
     "50",
     "51",
     "52",
     "53",
     "54",
     "55",
     "56",
     "57",
     "58",
     "59",
     "60",
     "61",
     "62",
     "63",
     "64",
     "65",
     "66",
     "67",
     "68",
     "69",
     "70",
     "71",
     "72",
     "73",
     "74",
     "75",
     "76",
     "77",
     "78",
     "79",
     "80",
     "81",
     "82",
     "83",
     "84",
     "85",
     "86",
     "87",
     "88",
     "89",
     "90",
     "91",
     "92",
     "93",
     "94",
     "95",
     "96",
     "97",
     "98",
     "99",
     "100",
     "101",
     "102",
     "103",
     "104",
     "105",
     "106",
     "107",
     "108",
     "109",
     "110",
     "111",
     "112",
     "113",
     "114",
     "115",
     "116",
     "117",
     "118",
     "119",
     "120",
     "121",
     "122",
     "123",
     "124",
     "125",
     "126",
     "127",
     "128",
     "129",
     "130",
     "131",
     "132",
     "133",
     "134",
     "135",
     "136",
     "137",
     "138",
     "139",
     "140",
     "141",
     "142",
     "143",
     "144",
     "145",
     "146",
     "147",
     "148",
     "149",
     "150",
     "151",
     "152",
     "153",
     "154",
     "155",
     "156",
     "157",
     "158",
     "159",
     "160",
     "161",
     "162",
     "163",
     "164",
     "165",
     "166",
     "167",
     "168",
     "169",
     "170",
     "171",
     "172",
     "173",
     "174",
     "175",
     "176",
     "177",
     "178",
     "179",
     "180",
     "181",
     "182",
     "183",
     "184",
     "185",
     "186",
     "187",
     "188",
     "189",
     "190",
     "191",
     "192",
     "193",
     "194",
     "195",
     "196",
     "197",
     "198",
     "199",
     "200",
     "201",
     "202",
     "203",
     "204",
     "205",
     "206",
     "207",
     "208",
     "209",
     "210",
     "211",
     "212",
     "213",
     "214",
     "215",
     "216",
     "217",
     "218",
     "219",
     "220",
     "221",
     "222",
     "223",
     "224",
     "225",
     "226",
     "227",
     "228",
     "229",
     "230",
     "231",
     "232",
     "233",
     "234",
     "235",
     "236",
     "237",
     "238",
     "239",
     "240",
     "241",
     "242",
     "243",
     "244",
     "245",
     "246",
     "247",
     "248",
     "249",
     "250",
     "251",
     "252",
     "253",
     "254",
     "255",
     "256",
     "257",
     "258",
     "259",
     "260",
     "261",
     "262",
     "263",
     "264",
     "265",
     "266",
     "267",
     "268",
     "269",
     "270",
     "271",
     "272",
     "273",
     "274",
     "275",
     "276",
     "277",
     "278",
     "279",
     "280",
     "281",
     "282",
     "283",
     "284",
     "285",
     "286",
     "287",
     "288",
     "289",
     "290",
     "291",
     "292",
     "293",
     "294",
     "295",
     "296",
     "297",
     "298",
     "299",
     "300",
     "301",
     "302",
     "303",
     "304",
     "305",
     "306",
     "307",
     "308",
     "309",
     "310",
     "311",
     "312",
     "313",
     "314",
     "315",
     "316",
     "317",
     "318",
     "319",
     "320",
     "321",
     "322",
     "323",
     "324",
     "325",
     "326",
     "327",
     "328",
     "329",
     "330",
     "331",
     "332",
     "333",
     "334",
     "335",
     "336",
     "337",
     "338",
     "339",
     "340",
     "341",
     "342",
     "343",
     "344",
     "345",
     "346",
     "347",
     "348",
     "349",
     "350",
     "351",
     "352",
     "353",
     "354",
     "355",
     "356",
     "357",
     "358",
     "359",
     "360",
     "361",
     "362",
     "363",
     "364",
     "365"
    ],
    "pay_end_year": [
     "0"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 11,
   "warnings": []
  },
  {
   "code": "PNSA046",
   "name": "招商信诺海陆空意外伤害保险",
   "category": "意外",
   "groups": [
    "意外"
   ],
   "risk_type": "A",
   "risk_type1": "",
   "risk_period": "S",
   "start": "2022-07-01",
   "end": null,
   "min_age": 0,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 76,
   "default_plan": "01N",
   "plans": [
    {
     "code": "01N",
     "name": "【海陆空】主险（陆路公交+航空）-1年-1:5",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 1,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "02N",
     "name": "【海陆空】主险（特定非营运机动车辆+陆路公交）-30天-1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 30,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "03N",
     "name": "【海陆空】主险（特定非营运机动车辆+陆路公交）-90天-1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 90,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "04N",
     "name": "【海陆空】主险（特定非营运机动车辆+陆路公交）-180天-1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 180,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "05N",
     "name": "【海陆空】主险（特定非营运机动车辆+陆路公交）-1年-1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 1,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "06N",
     "name": "【海陆空】主险（特定非营运机动车辆+陆路公交）-30天-1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 30,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "07N",
     "name": "【海陆空】主险（特定非营运机动车辆+陆路公交）-90天-1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 90,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "08N",
     "name": "【海陆空】主险（特定非营运机动车辆+陆路公交）-180天-1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 180,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182",
       "183",
       "184",
       "185",
       "186",
       "187",
       "188",
       "189",
       "190",
       "191",
       "192",
       "193",
       "194",
       "195",
       "196",
       "197",
       "198",
       "199",
       "200",
       "201",
       "202",
       "203",
       "204",
       "205",
       "206",
       "207",
       "208",
       "209",
       "210",
       "211",
       "212",
       "213",
       "214",
       "215",
       "216",
       "217",
       "218",
       "219",
       "220",
       "221",
       "222",
       "223",
       "224",
       "225",
       "226",
       "227",
       "228",
       "229",
       "230",
       "231",
       "232",
       "233",
       "234",
       "235",
       "236",
       "237",
       "238",
       "239",
       "240",
       "241",
       "242",
       "243",
       "244",
       "245",
       "246",
       "247",
       "248",
       "249",
       "250",
       "251",
       "252",
       "253",
       "254",
       "255",
       "256",
       "257",
       "258",
       "259",
       "260",
       "261",
       "262",
       "263",
       "264",
       "265",
       "266",
       "267",
       "268",
       "269",
       "270",
       "271",
       "272",
       "273",
       "274",
       "275",
       "276",
       "277",
       "278",
       "279",
       "280",
       "281",
       "282",
       "283",
       "284",
       "285",
       "286",
       "287",
       "288",
       "289",
       "290",
       "291",
       "292",
       "293",
       "294",
       "295",
       "296",
       "297",
       "298",
       "299",
       "300",
       "301",
       "302",
       "303",
       "304",
       "305",
       "306",
       "307",
       "308",
       "309",
       "310",
       "311",
       "312",
       "313",
       "314",
       "315",
       "316",
       "317",
       "318",
       "319",
       "320",
       "321",
       "322",
       "323",
       "324",
       "325",
       "326",
       "327",
       "328",
       "329",
       "330",
       "331",
       "332",
       "333",
       "334",
       "335",
       "336",
       "337",
       "338",
       "339",
       "340",
       "341",
       "342",
       "343",
       "344",
       "345",
       "346",
       "347",
       "348",
       "349",
       "350",
       "351",
       "352",
       "353",
       "354",
       "355",
       "356",
       "357",
       "358",
       "359",
       "360",
       "361",
       "362",
       "363",
       "364",
       "365"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "09N",
     "name": "【海陆空】主险（特定非营运机动车辆+陆路公交）-1年-1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "10N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-30天-1:1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "11N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-90天-1:1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "12N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-180天-1:1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "13N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-1年-1:1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "14N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-30天-1:1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "15N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-90天-1:1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "16N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-180天-1:1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "17N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-1年-1:1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "18N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-30天-1:1:4",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "19N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-90天-1:1:4",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "20N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-180天-1:1:4",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "21N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-1年-1:1:4",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "22N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-30天-1:1:6",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "23N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-90天-1:1:6",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "24N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-180天-1:1:6",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "25N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-1年-1:1:6",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "26N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-30天-1:1:10",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "27N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-90天-1:1:10",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "28N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-180天-1:1:10",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "29N",
     "name": "【海陆空】主险（水路公交+陆路公交+航空）-1年-1:1:10",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "30N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-30天-1:1:1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "31N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-90天-1:1:1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "32N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-180天-1:1:1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "33N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-1年-1:1:1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "34N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-30天-1:1:1:4",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "35N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-90天-1:1:1:4",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "36N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-180天-1:1:1:4",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "37N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-1年-1:1:1:4",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "38N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-30天-1:1:1:5",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "39N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-90天-1:1:1:5",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "40N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-180天-1:1:1:5",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "41N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-1年-1:1:1:5",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "42N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-30天-1:1:1:10",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "43N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-90天-1:1:1:10",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "44N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-180天-1:1:1:10",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "45N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-1年-1:1:1:10",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "73M",
     "name": "【海陆空】主险（航空）-30天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "74M",
     "name": "【海陆空】主险（航空）-90天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "75M",
     "name": "【海陆空】主险（航空）-180天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "76M",
     "name": "【海陆空】主险（航空）-1年",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "77M",
     "name": "【海陆空】主险（水路公交）-30天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "78M",
     "name": "【海陆空】主险（水路公交）-90天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "79M",
     "name": "【海陆空】主险（水路公交）-180天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "80M",
     "name": "【海陆空】主险（水路公交）-1年",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "81M",
     "name": "【海陆空】主险（陆路公交）-30天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "82M",
     "name": "【海陆空】主险（陆路公交）-90天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "83M",
     "name": "【海陆空】主险（陆路公交）-180天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "84M",
     "name": "【海陆空】主险（陆路公交）-1年",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "85M",
     "name": "【海陆空】主险（特定非营运机动车辆）-30天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "86M",
     "name": "【海陆空】主险（特定非营运机动车辆）-90天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "87M",
     "name": "【海陆空】主险（特定非营运机动车辆）-180天",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "88M",
     "name": "【海陆空】主险（特定非营运机动车辆）-1年",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "89M",
     "name": "【海陆空】主险（水路公交+陆路公交）-30天-1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "90M",
     "name": "【海陆空】主险（水路公交+陆路公交）-90天-1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "91M",
     "name": "【海陆空】主险（水路公交+陆路公交）-180天-1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "91N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-30天-1:1:1:20",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "92M",
     "name": "【海陆空】主险（水路公交+陆路公交）-1年-1:1",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "92N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-90天-1:1:1:20",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "93M",
     "name": "【海陆空】主险（陆路公交+航空）-30天-1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "93N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-180天-1:1:1:20",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "94M",
     "name": "【海陆空】主险（陆路公交+航空）-90天-1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "94N",
     "name": "【海陆空】主险（水路公交+陆路公交+特定非营运机动车辆+航空）-1年-1:1:1:20",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "95M",
     "name": "【海陆空】主险（陆路公交+航空）-180天-1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "96M",
     "name": "【海陆空】主险（陆路公交+航空）-1年-1:2",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "97M",
     "name": "【海陆空】主险（陆路公交+航空）-30天-1:5",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "98M",
     "name": "【海陆空】主险（陆路公交+航空）-90天-1:5",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    },
    {
     "code": "99M",
     "name": "【海陆空】主险（陆路公交+航空）-180天-1:5",
     "state": "9",
     "start": "2022-07-01",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 1000,
    "max_amnt": 1000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1",
     "2",
     "3",
     "4",
     "5",
     "6",
     "7",
     "8",
     "9",
     "10",
     "11",
     "12",
     "13",
     "14",
     "15",
     "16",
     "17",
     "18",
     "19",
     "20",
     "21",
     "22",
     "23",
     "24",
     "25",
     "26",
     "27",
     "28",
     "29",
     "30",
     "31",
     "32",
     "33",
     "34",
     "35",
     "36",
     "37",
     "38",
     "39",
     "40",
     "41",
     "42",
     "43",
     "44",
     "45",
     "46",
     "47",
     "48",
     "49",
     "50",
     "51",
     "52",
     "53",
     "54",
     "55",
     "56",
     "57",
     "58",
     "59",
     "60",
     "61",
     "62",
     "63",
     "64",
     "65",
     "66",
     "67",
     "68",
     "69",
     "70",
     "71",
     "72",
     "73",
     "74",
     "75",
     "76",
     "77",
     "78",
     "79",
     "80",
     "81",
     "82",
     "83",
     "84",
     "85",
     "86",
     "87",
     "88",
     "89",
     "90",
     "91",
     "92",
     "93",
     "94",
     "95",
     "96",
     "97",
     "98",
     "99",
     "100",
     "101",
     "102",
     "103",
     "104",
     "105",
     "106",
     "107",
     "108",
     "109",
     "110",
     "111",
     "112",
     "113",
     "114",
     "115",
     "116",
     "117",
     "118",
     "119",
     "120",
     "121",
     "122",
     "123",
     "124",
     "125",
     "126",
     "127",
     "128",
     "129",
     "130",
     "131",
     "132",
     "133",
     "134",
     "135",
     "136",
     "137",
     "138",
     "139",
     "140",
     "141",
     "142",
     "143",
     "144",
     "145",
     "146",
     "147",
     "148",
     "149",
     "150",
     "151",
     "152",
     "153",
     "154",
     "155",
     "156",
     "157",
     "158",
     "159",
     "160",
     "161",
     "162",
     "163",
     "164",
     "165",
     "166",
     "167",
     "168",
     "169",
     "170",
     "171",
     "172",
     "173",
     "174",
     "175",
     "176",
     "177",
     "178",
     "179",
     "180",
     "181",
     "182",
     "183",
     "184",
     "185",
     "186",
     "187",
     "188",
     "189",
     "190",
     "191",
     "192",
     "193",
     "194",
     "195",
     "196",
     "197",
     "198",
     "199",
     "200",
     "201",
     "202",
     "203",
     "204",
     "205",
     "206",
     "207",
     "208",
     "209",
     "210",
     "211",
     "212",
     "213",
     "214",
     "215",
     "216",
     "217",
     "218",
     "219",
     "220",
     "221",
     "222",
     "223",
     "224",
     "225",
     "226",
     "227",
     "228",
     "229",
     "230",
     "231",
     "232",
     "233",
     "234",
     "235",
     "236",
     "237",
     "238",
     "239",
     "240",
     "241",
     "242",
     "243",
     "244",
     "245",
     "246",
     "247",
     "248",
     "249",
     "250",
     "251",
     "252",
     "253",
     "254",
     "255",
     "256",
     "257",
     "258",
     "259",
     "260",
     "261",
     "262",
     "263",
     "264",
     "265",
     "266",
     "267",
     "268",
     "269",
     "270",
     "271",
     "272",
     "273",
     "274",
     "275",
     "276",
     "277",
     "278",
     "279",
     "280",
     "281",
     "282",
     "283",
     "284",
     "285",
     "286",
     "287",
     "288",
     "289",
     "290",
     "291",
     "292",
     "293",
     "294",
     "295",
     "296",
     "297",
     "298",
     "299",
     "300",
     "301",
     "302",
     "303",
     "304",
     "305",
     "306",
     "307",
     "308",
     "309",
     "310",
     "311",
     "312",
     "313",
     "314",
     "315",
     "316",
     "317",
     "318",
     "319",
     "320",
     "321",
     "322",
     "323",
     "324",
     "325",
     "326",
     "327",
     "328",
     "329",
     "330",
     "331",
     "332",
     "333",
     "334",
     "335",
     "336",
     "337",
     "338",
     "339",
     "340",
     "341",
     "342",
     "343",
     "344",
     "345",
     "346",
     "347",
     "348",
     "349",
     "350",
     "351",
     "352",
     "353",
     "354",
     "355",
     "356",
     "357",
     "358",
     "359",
     "360",
     "361",
     "362",
     "363",
     "364",
     "365"
    ],
    "InsuYearFlag": [
     "D",
     "Y"
    ],
    "PayEndYear": [
     "0"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 3,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0"
    ],
    "insu_year": [
     "1",
     "2",
     "3",
     "4",
     "5",
     "6",
     "7",
     "8",
     "9",
     "10",
     "11",
     "12",
     "13",
     "14",
     "15",
     "16",
     "17",
     "18",
     "19",
     "20",
     "21",
     "22",
     "23",
     "24",
     "25",
     "26",
     "27",
     "28",
     "29",
     "30",
     "31",
     "32",
     "33",
     "34",
     "35",
     "36",
     "37",
     "38",
     "39",
     "40",
     "41",
     "42",
     "43",
     "44",
     "45",
     "46",
     "47",
     "48",
     "49",
     "50",
     "51",
     "52",
     "53",
     "54",
     "55",
     "56",
     "57",
     "58",
     "59",
     "60",
     "61",
     "62",
     "63",
     "64",
     "65",
     "66",
     "67",
     "68",
     "69",
     "70",
     "71",
     "72",
     "73",
     "74",
     "75",
     "76",
     "77",
     "78",
     "79",
     "80",
     "81",
     "82",
     "83",
     "84",
     "85",
     "86",
     "87",
     "88",
     "89",
     "90",
     "91",
     "92",
     "93",
     "94",
     "95",
     "96",
     "97",
     "98",
     "99",
     "100",
     "101",
     "102",
     "103",
     "104",
     "105",
     "106",
     "107",
     "108",
     "109",
     "110",
     "111",
     "112",
     "113",
     "114",
     "115",
     "116",
     "117",
     "118",
     "119",
     "120",
     "121",
     "122",
     "123",
     "124",
     "125",
     "126",
     "127",
     "128",
     "129",
     "130",
     "131",
     "132",
     "133",
     "134",
     "135",
     "136",
     "137",
     "138",
     "139",
     "140",
     "141",
     "142",
     "143",
     "144",
     "145",
     "146",
     "147",
     "148",
     "149",
     "150",
     "151",
     "152",
     "153",
     "154",
     "155",
     "156",
     "157",
     "158",
     "159",
     "160",
     "161",
     "162",
     "163",
     "164",
     "165",
     "166",
     "167",
     "168",
     "169",
     "170",
     "171",
     "172",
     "173",
     "174",
     "175",
     "176",
     "177",
     "178",
     "179",
     "180",
     "181",
     "182",
     "183",
     "184",
     "185",
     "186",
     "187",
     "188",
     "189",
     "190",
     "191",
     "192",
     "193",
     "194",
     "195",
     "196",
     "197",
     "198",
     "199",
     "200",
     "201",
     "202",
     "203",
     "204",
     "205",
     "206",
     "207",
     "208",
     "209",
     "210",
     "211",
     "212",
     "213",
     "214",
     "215",
     "216",
     "217",
     "218",
     "219",
     "220",
     "221",
     "222",
     "223",
     "224",
     "225",
     "226",
     "227",
     "228",
     "229",
     "230",
     "231",
     "232",
     "233",
     "234",
     "235",
     "236",
     "237",
     "238",
     "239",
     "240",
     "241",
     "242",
     "243",
     "244",
     "245",
     "246",
     "247",
     "248",
     "249",
     "250",
     "251",
     "252",
     "253",
     "254",
     "255",
     "256",
     "257",
     "258",
     "259",
     "260",
     "261",
     "262",
     "263",
     "264",
     "265",
     "266",
     "267",
     "268",
     "269",
     "270",
     "271",
     "272",
     "273",
     "274",
     "275",
     "276",
     "277",
     "278",
     "279",
     "280",
     "281",
     "282",
     "283",
     "284",
     "285",
     "286",
     "287",
     "288",
     "289",
     "290",
     "291",
     "292",
     "293",
     "294",
     "295",
     "296",
     "297",
     "298",
     "299",
     "300",
     "301",
     "302",
     "303",
     "304",
     "305",
     "306",
     "307",
     "308",
     "309",
     "310",
     "311",
     "312",
     "313",
     "314",
     "315",
     "316",
     "317",
     "318",
     "319",
     "320",
     "321",
     "322",
     "323",
     "324",
     "325",
     "326",
     "327",
     "328",
     "329",
     "330",
     "331",
     "332",
     "333",
     "334",
     "335",
     "336",
     "337",
     "338",
     "339",
     "340",
     "341",
     "342",
     "343",
     "344",
     "345",
     "346",
     "347",
     "348",
     "349",
     "350",
     "351",
     "352",
     "353",
     "354",
     "355",
     "356",
     "357",
     "358",
     "359",
     "360",
     "361",
     "362",
     "363",
     "364",
     "365"
    ],
    "pay_end_year": [
     "0"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 4,
   "warnings": []
  },
  {
   "code": "PNSA047",
   "name": "招商信诺境外旅行意外伤害保险（互联网专属）",
   "category": "意外",
   "groups": [
    "意外"
   ],
   "risk_type": "A",
   "risk_type1": "",
   "risk_period": "S",
   "start": "2023-03-20",
   "end": null,
   "min_age": 0,
   "max_age": 80,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 3,
   "default_plan": "09Q",
   "plans": [
    {
     "code": "09Q",
     "name": "【境外旅游险-亚洲】主险",
     "state": "",
     "start": "2023-03-20",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "48P",
     "name": "【境外旅游险-全球】主险",
     "state": "",
     "start": "2023-03-20",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "78P",
     "name": "【境外旅游险-申根】主险",
     "state": "",
     "start": "2023-03-20",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "2",
       "3",
       "4",
       "5",
       "6",
       "7",
       "8",
       "9",
       "10",
       "11",
       "12",
       "13",
       "14",
       "15",
       "16",
       "17",
       "18",
       "19",
       "20",
       "21",
       "22",
       "23",
       "24",
       "25",
       "26",
       "27",
       "28",
       "29",
       "30",
       "31",
       "32",
       "33",
       "34",
       "35",
       "36",
       "37",
       "38",
       "39",
       "40",
       "41",
       "42",
       "43",
       "44",
       "45",
       "46",
       "47",
       "48",
       "49",
       "50",
       "51",
       "52",
       "53",
       "54",
       "55",
       "56",
       "57",
       "58",
       "59",
       "60",
       "61",
       "62",
       "63",
       "64",
       "65",
       "66",
       "67",
       "68",
       "69",
       "70",
       "71",
       "72",
       "73",
       "74",
       "75",
       "76",
       "77",
       "78",
       "79",
       "80",
       "81",
       "82",
       "83",
       "84",
       "85",
       "86",
       "87",
       "88",
       "89",
       "90",
       "91",
       "92",
       "93",
       "94",
       "95",
       "96",
       "97",
       "98",
       "99",
       "100",
       "101",
       "102",
       "103",
       "104",
       "105",
       "106",
       "107",
       "108",
       "109",
       "110",
       "111",
       "112",
       "113",
       "114",
       "115",
       "116",
       "117",
       "118",
       "119",
       "120",
       "121",
       "122",
       "123",
       "124",
       "125",
       "126",
       "127",
       "128",
       "129",
       "130",
       "131",
       "132",
       "133",
       "134",
       "135",
       "136",
       "137",
       "138",
       "139",
       "140",
       "141",
       "142",
       "143",
       "144",
       "145",
       "146",
       "147",
       "148",
       "149",
       "150",
       "151",
       "152",
       "153",
       "154",
       "155",
       "156",
       "157",
       "158",
       "159",
       "160",
       "161",
       "162",
       "163",
       "164",
       "165",
       "166",
       "167",
       "168",
       "169",
       "170",
       "171",
       "172",
       "173",
       "174",
       "175",
       "176",
       "177",
       "178",
       "179",
       "180",
       "181",
       "182"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1",
     "2",
     "3",
     "4",
     "5",
     "6",
     "7",
     "8",
     "9",
     "10",
     "11",
     "12",
     "13",
     "14",
     "15",
     "16",
     "17",
     "18",
     "19",
     "20",
     "21",
     "22",
     "23",
     "24",
     "25",
     "26",
     "27",
     "28",
     "29",
     "30",
     "31",
     "32",
     "33",
     "34",
     "35",
     "36",
     "37",
     "38",
     "39",
     "40",
     "41",
     "42",
     "43",
     "44",
     "45",
     "46",
     "47",
     "48",
     "49",
     "50",
     "51",
     "52",
     "53",
     "54",
     "55",
     "56",
     "57",
     "58",
     "59",
     "60",
     "61",
     "62",
     "63",
     "64",
     "65",
     "66",
     "67",
     "68",
     "69",
     "70",
     "71",
     "72",
     "73",
     "74",
     "75",
     "76",
     "77",
     "78",
     "79",
     "80",
     "81",
     "82",
     "83",
     "84",
     "85",
     "86",
     "87",
     "88",
     "89",
     "90",
     "91",
     "92",
     "93",
     "94",
     "95",
     "96",
     "97",
     "98",
     "99",
     "100",
     "101",
     "102",
     "103",
     "104",
     "105",
     "106",
     "107",
     "108",
     "109",
     "110",
     "111",
     "112",
     "113",
     "114",
     "115",
     "116",
     "117",
     "118",
     "119",
     "120",
     "121",
     "122",
     "123",
     "124",
     "125",
     "126",
     "127",
     "128",
     "129",
     "130",
     "131",
     "132",
     "133",
     "134",
     "135",
     "136",
     "137",
     "138",
     "139",
     "140",
     "141",
     "142",
     "143",
     "144",
     "145",
     "146",
     "147",
     "148",
     "149",
     "150",
     "151",
     "152",
     "153",
     "154",
     "155",
     "156",
     "157",
     "158",
     "159",
     "160",
     "161",
     "162",
     "163",
     "164",
     "165",
     "166",
     "167",
     "168",
     "169",
     "170",
     "171",
     "172",
     "173",
     "174",
     "175",
     "176",
     "177",
     "178",
     "179",
     "180",
     "181",
     "182"
    ],
    "InsuYearFlag": [
     "D",
     "Y"
    ],
    "PayEndYear": [
     "0"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0"
    ]
   },
   "experience": {
    "status": "unknown",
    "successCount": 0,
    "failureCount": 1,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 150,
    "insu_year_flag": "Y",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0"
    ],
    "insu_year": [
     "1",
     "2",
     "3",
     "4",
     "5",
     "6",
     "7",
     "8",
     "9",
     "10",
     "11",
     "12",
     "13",
     "14",
     "15",
     "16",
     "17",
     "18",
     "19",
     "20",
     "21",
     "22",
     "23",
     "24",
     "25",
     "26",
     "27",
     "28",
     "29",
     "30",
     "31",
     "32",
     "33",
     "34",
     "35",
     "36",
     "37",
     "38",
     "39",
     "40",
     "41",
     "42",
     "43",
     "44",
     "45",
     "46",
     "47",
     "48",
     "49",
     "50",
     "51",
     "52",
     "53",
     "54",
     "55",
     "56",
     "57",
     "58",
     "59",
     "60",
     "61",
     "62",
     "63",
     "64",
     "65",
     "66",
     "67",
     "68",
     "69",
     "70",
     "71",
     "72",
     "73",
     "74",
     "75",
     "76",
     "77",
     "78",
     "79",
     "80",
     "81",
     "82",
     "83",
     "84",
     "85",
     "86",
     "87",
     "88",
     "89",
     "90",
     "91",
     "92",
     "93",
     "94",
     "95",
     "96",
     "97",
     "98",
     "99",
     "100",
     "101",
     "102",
     "103",
     "104",
     "105",
     "106",
     "107",
     "108",
     "109",
     "110",
     "111",
     "112",
     "113",
     "114",
     "115",
     "116",
     "117",
     "118",
     "119",
     "120",
     "121",
     "122",
     "123",
     "124",
     "125",
     "126",
     "127",
     "128",
     "129",
     "130",
     "131",
     "132",
     "133",
     "134",
     "135",
     "136",
     "137",
     "138",
     "139",
     "140",
     "141",
     "142",
     "143",
     "144",
     "145",
     "146",
     "147",
     "148",
     "149",
     "150",
     "151",
     "152",
     "153",
     "154",
     "155",
     "156",
     "157",
     "158",
     "159",
     "160",
     "161",
     "162",
     "163",
     "164",
     "165",
     "166",
     "167",
     "168",
     "169",
     "170",
     "171",
     "172",
     "173",
     "174",
     "175",
     "176",
     "177",
     "178",
     "179",
     "180",
     "181",
     "182"
    ],
    "pay_end_year": [
     "0"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [
    {
     "code": "QNSR012",
     "name": "招商信诺附加泰国突发急性病住院医疗保险（互联网专属）"
    }
   ],
   "duties": 5,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSD011",
   "name": "招商信诺心意保一年期重大疾病保险A款",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "M",
   "start": "2020-12-01",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNSD012",
   "name": "招商信诺特定疾病保险A款（互联网专属）",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "S",
   "start": "2022-07-15",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1",
     "180",
     "270"
    ],
    "InsuYearFlag": [
     "D",
     "Y"
    ],
    "PayEndYear": [
     "0"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 1,
    "insu_year_flag": "D",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0"
    ],
    "insu_year": [
     "1",
     "180",
     "270"
    ],
    "pay_end_year": [
     "0"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 5,
   "warnings": []
  },
  {
   "code": "PNSD013",
   "name": "招商信诺实惠保重度恶性肿瘤疾病保险（互联网专属）",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "M",
   "start": "2020-09-11",
   "end": null,
   "min_age": 0,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": 430,
    "max_amnt": 107170,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 1,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNSD014",
   "name": "招商信诺重大疾病保险D款（互联网专属）",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "S",
   "start": "2005-11-15",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 5,
   "default_plan": "65W",
   "plans": [
    {
     "code": "65W",
     "name": "【蚂蚁免费重疾险】保30天",
     "state": "",
     "start": "2025-11-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 30,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "30",
       "60",
       "90",
       "180"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "66W",
     "name": "【蚂蚁免费重疾险】保60天",
     "state": "",
     "start": "2025-11-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 60,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "30",
       "60",
       "90",
       "180"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "67W",
     "name": "【蚂蚁免费重疾险】保90天",
     "state": "",
     "start": "2025-11-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 90,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "30",
       "60",
       "90",
       "180"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "68W",
     "name": "【蚂蚁免费重疾险】保180天",
     "state": "",
     "start": "2025-11-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 180,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "30",
       "60",
       "90",
       "180"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    },
    {
     "code": "69W",
     "name": "【蚂蚁免费重疾险】保1年",
     "state": "",
     "start": "2025-11-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 1,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0"
      ],
      "insu_year": [
       "1",
       "30",
       "60",
       "90",
       "180"
      ],
      "pay_end_year": [
       "0"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1",
     "30",
     "60",
     "90",
     "180"
    ],
    "InsuYearFlag": [
     "D",
     "Y"
    ],
    "PayEndYear": [
     "0"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 30,
    "insu_year_flag": "D",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0"
    ],
    "insu_year": [
     "1",
     "30",
     "60",
     "90",
     "180"
    ],
    "pay_end_year": [
     "0"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSD015",
   "name": "招商信诺少儿白血病疾病保险（互联网专属）",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "M",
   "start": "2025-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 17,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 1,
   "default_plan": null,
   "plans": [
    {
     "code": "70W",
     "name": "【蚂蚁少儿白血病】必选责任",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 50000,
    "max_amnt": 200000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNSD016",
   "name": "招商信诺倍加护重度恶性肿瘤疾病保险（互联网专属）",
   "category": "重疾",
   "groups": [
    "重疾"
   ],
   "risk_type": "H",
   "risk_type1": "H1",
   "risk_period": "M",
   "start": "2026-09-18",
   "end": null,
   "min_age": 0,
   "max_age": 75,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 100000,
    "max_amnt": 100000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNSH005",
   "name": "招商信诺惠众住院收入保障保险",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2003-01-01",
   "end": "9999-01-01",
   "min_age": 18,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 1,
   "default_plan": null,
   "plans": [
    {
     "code": "HC",
     "name": "惠众住院收入保障保险交1年保1年HC",
     "state": "9",
     "start": "2003-01-01",
     "end": "2030-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 10,
    "max_amnt": 2000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNSR035",
   "name": "招商信诺醇享人生Pro高端医疗保险",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2023-12-29",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 4,
   "default_plan": "IG2",
   "plans": [
    {
     "code": "IG2",
     "name": "全球计划",
     "state": "",
     "start": "2023-12-29",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "IH2",
     "name": "全球除美计划",
     "state": "",
     "start": "2023-12-29",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "II2",
     "name": "亚洲计划",
     "state": "",
     "start": "2023-12-29",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "IJ2",
     "name": "大陆计划",
     "state": "",
     "start": "2023-12-29",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 6000000,
    "max_amnt": 8000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 3,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSR037",
   "name": "招商信诺爱相守癌症医疗保险",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2024-11-10",
   "end": null,
   "min_age": 35,
   "max_age": 80,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 9,
   "default_plan": null,
   "plans": [
    {
     "code": "121S",
     "name": "【爱相守防癌】（有社保）主责任",
     "state": "",
     "start": "2024-11-28",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "122S",
     "name": "【爱相守防癌】（有社保）主责任+院外特药",
     "state": "",
     "start": "2024-11-28",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "123S",
     "name": "【爱相守防癌】（有社保）主责任+癌症住院津贴",
     "state": "",
     "start": "2024-11-28",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "124S",
     "name": "【爱相守防癌】（有社保）主责任+院外特药+癌症住院津贴",
     "state": "",
     "start": "2024-11-28",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "125S",
     "name": "【爱相守防癌】（无社保）主责任",
     "state": "",
     "start": "2024-11-28",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "126S",
     "name": "【爱相守防癌】（无社保）主责任+院外特药",
     "state": "",
     "start": "2024-11-28",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "127S",
     "name": "【爱相守防癌】（无社保）主责任+癌症住院津贴",
     "state": "",
     "start": "2024-11-28",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "128S",
     "name": "【爱相守防癌】（无社保）主责任+院外特药+癌症住院津贴",
     "state": "",
     "start": "2024-11-28",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "AXS",
     "name": "爱相守",
     "state": "",
     "start": "2024-11-10",
     "end": "9999-09-09"
    }
   ],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 4000000,
    "max_amnt": 6060000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 3,
   "warnings": []
  },
  {
   "code": "PNSR039",
   "name": "招商信诺少儿百万医疗保险A款（互联网专属）",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2020-03-01",
   "end": null,
   "min_age": 0,
   "max_age": 17,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 9,
   "default_plan": null,
   "plans": [
    {
     "code": "19T",
     "name": "【蚂蚁少儿百万医疗】必选责任",
     "state": "",
     "start": "2020-03-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "20T",
     "name": "【蚂蚁少儿百万医疗】必选+意外门急诊",
     "state": "",
     "start": "2025-03-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "21T",
     "name": "【蚂蚁少儿百万医疗】必选+一般医疗费用补偿",
     "state": "",
     "start": "2025-03-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "22T",
     "name": "【蚂蚁少儿百万医疗】必选+特定疾病特需",
     "state": "",
     "start": "2025-03-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "23T",
     "name": "【蚂蚁少儿百万医疗】必选+意外门急诊+一般医疗费用补偿",
     "state": "",
     "start": "2025-03-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "24T",
     "name": "【蚂蚁少儿百万医疗】必选+意外门急诊+特定疾病特需",
     "state": "",
     "start": "2025-03-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "25T",
     "name": "【蚂蚁少儿百万医疗】必选+一般医疗费用补偿+特定疾病特需",
     "state": "",
     "start": "2025-03-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "26T",
     "name": "【蚂蚁少儿百万医疗】必选+意外门急诊+一般医疗费用补偿+特定疾病特需",
     "state": "",
     "start": "2020-03-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "CMI",
     "name": "蚂蚁少儿医疗",
     "state": "",
     "start": "2025-03-01",
     "end": "9999-09-09"
    }
   ],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": 4000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 8,
   "warnings": []
  },
  {
   "code": "PNSR040",
   "name": "招商信诺明医保医疗保险（互联网专属）",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2010-06-15",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 6,
   "default_plan": "PTA",
   "plans": [
    {
     "code": "PTA",
     "name": "普通版计划A",
     "state": "",
     "start": "2010-06-15",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "PTB",
     "name": "普通版计划B",
     "state": "",
     "start": "2010-06-15",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "PTC",
     "name": "普通版计划C",
     "state": "",
     "start": "2010-06-15",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "TXA",
     "name": "特需版计划A",
     "state": "",
     "start": "2010-06-15",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "TXB",
     "name": "特需版计划B",
     "state": "",
     "start": "2010-06-15",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "TXC",
     "name": "特需版计划C",
     "state": "",
     "start": "2010-06-15",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 6,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSR042",
   "name": "招商信诺特定药品费用医疗保险B款（互联网专属）",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2024-07-01",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 2,
   "default_plan": null,
   "plans": [
    {
     "code": "91V",
     "name": "【蚂蚁特药】交1保1",
     "state": "",
     "start": "2024-07-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "SM1",
     "name": "蚂蚁商保码特药险",
     "state": "",
     "start": "2024-07-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": 2120000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNSR043",
   "name": "招商信诺醇致人生高端医疗保险",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2025-09-16",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 4,
   "default_plan": "CZ1",
   "plans": [
    {
     "code": "CZ1",
     "name": "全球计划",
     "state": "9",
     "start": "2025-09-16",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "CZ2",
     "name": "全球除美计划",
     "state": "9",
     "start": "2025-09-16",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "CZ3",
     "name": "亚洲计划",
     "state": "9",
     "start": "2025-09-16",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "CZ4",
     "name": "大陆计划",
     "state": "9",
     "start": "2025-09-16",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": 8000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 4,
   "warnings": []
  },
  {
   "code": "PNSR044",
   "name": "招商信诺醇致人生特享版高端医疗保险",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2025-10-06",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 4,
   "default_plan": "CZTX1",
   "plans": [
    {
     "code": "CZTX1",
     "name": "全球计划",
     "state": "9",
     "start": "2025-10-06",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "CZTX2",
     "name": "全球除美计划",
     "state": "9",
     "start": "2025-10-06",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "CZTX3",
     "name": "亚洲计划",
     "state": "9",
     "start": "2025-10-06",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "CZTX4",
     "name": "大陆计划",
     "state": "9",
     "start": "2025-10-06",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": 8000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 4,
   "warnings": []
  },
  {
   "code": "PNSR045",
   "name": "招商信诺百万医疗保险A款（互联网专属）",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2025-09-16",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 5,
   "default_plan": "29W",
   "plans": [
    {
     "code": "29W",
     "name": "【蚂蚁0健告医疗】必选责任",
     "state": "",
     "start": "2025-09-16",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "30W",
     "name": "【蚂蚁0健告医疗】必选+一般医疗费用补偿",
     "state": "",
     "start": "2025-09-16",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "31W",
     "name": "【蚂蚁0健告医疗】必选+重疾特需",
     "state": "",
     "start": "2025-09-16",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "32W",
     "name": "【蚂蚁0健告医疗】必选+一般医疗费用补偿+重疾特需",
     "state": "",
     "start": "2025-09-16",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "DMI",
     "name": "蚂蚁百万医疗",
     "state": "9",
     "start": "2025-09-16",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 8,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSR046",
   "name": "招商信诺家和健康尊享1号高端医疗保险",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2025-10-01",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 12,
   "default_plan": "JHJK00101",
   "plans": [
    {
     "code": "JHJK00101",
     "name": "招商信诺家和健康尊享1号高端医疗保险-全球计划",
     "state": "",
     "start": "2025-10-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "JHJK00102",
     "name": "招商信诺家和健康尊享1号高端医疗保险-全球除美计划",
     "state": "",
     "start": "2025-10-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "JHJK00103",
     "name": "招商信诺家和健康尊享1号高端医疗保险-寰亚计划",
     "state": "",
     "start": "2025-10-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "JHJK00104",
     "name": "招商信诺家和健康尊享1号高端医疗保险-神州-香港计划",
     "state": "",
     "start": "2025-10-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "JHJK00105",
     "name": "招商信诺家和健康尊享1号高端医疗保险-神州精选计划",
     "state": "",
     "start": "2025-10-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "JHJK00106",
     "name": "招商信诺家和健康尊享1号高端医疗保险-神州计划",
     "state": "",
     "start": "2025-10-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "JHZX1",
     "name": "全球计划",
     "state": "9",
     "start": "2025-10-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "JHZX2",
     "name": "全球除美计划",
     "state": "9",
     "start": "2025-10-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "JHZX3",
     "name": "寰亚计划",
     "state": "9",
     "start": "2025-10-01",
     "end": "9999-09-09"
    },
    {
     "code": "JHZX4",
     "name": "神州-香港计划",
     "state": "9",
     "start": "2025-10-01",
     "end": "9999-09-09"
    },
    {
     "code": "JHZX5",
     "name": "神州精选计划",
     "state": "9",
     "start": "2025-10-01",
     "end": "9999-09-09"
    },
    {
     "code": "JHZX6",
     "name": "神州计划",
     "state": "9",
     "start": "2025-10-01",
     "end": "9999-09-09"
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": 8000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 4,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSR047",
   "name": "招商信诺智惠人生Ⅲ医疗保险",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2026-03-26",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 4,
   "default_plan": "ZHRS1",
   "plans": [
    {
     "code": "ZHRS1",
     "name": "基础计划",
     "state": "",
     "start": "2026-03-26",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "ZHRS2",
     "name": "惠选计划",
     "state": "",
     "start": "2026-03-26",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "ZHRS3",
     "name": "欣选计划",
     "state": "",
     "start": "2026-03-26",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "ZHRS4",
     "name": "智选计划",
     "state": "",
     "start": "2026-03-26",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": 6000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 4,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSR048",
   "name": "招商信诺醇悦人生Ⅲ高端医疗保险",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2026-03-27",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 3,
   "default_plan": "IP6",
   "plans": [
    {
     "code": "IP6",
     "name": "全球计划",
     "state": "9",
     "start": "2026-03-27",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "IP7",
     "name": "全球除美国计划",
     "state": "9",
     "start": "2026-03-27",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "IP8",
     "name": "大中华计划",
     "state": "9",
     "start": "2026-03-27",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 6000000,
    "max_amnt": 8000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 2,
   "warnings": []
  },
  {
   "code": "PNSR049",
   "name": "招商信诺金小葵中高端意外医疗保险",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2024-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 2,
   "default_plan": "AMR1",
   "plans": [
    {
     "code": "AMR1",
     "name": "优选版",
     "state": "9",
     "start": "2024-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "AMR2",
     "name": "尊享版",
     "state": "9",
     "start": "2024-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 100000,
    "max_amnt": 400000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 7,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [
    {
     "code": "QNSH045",
     "name": "招商信诺附加意外骨折津贴医疗保险"
    },
    {
     "code": "QNSH046",
     "name": "招商信诺附加意外重大烧烫伤津贴医疗保险"
    },
    {
     "code": "QNSH047",
     "name": "招商信诺附加意外狂犬疫苗津贴医疗保险"
    }
   ],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PNSR050",
   "name": "招商信诺母婴医疗保险（互联网专属）",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2025-01-01",
   "end": null,
   "min_age": 20,
   "max_age": 45,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 65,
   "default_plan": null,
   "plans": [
    {
     "code": "12X",
     "name": "【母婴】必选",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "13X",
     "name": "【母婴】必选+早产",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "14X",
     "name": "【母婴】必选+唐筛复查津贴",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "15X",
     "name": "【母婴】必选+孕妇一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "16X",
     "name": "【母婴】必选+宝宝一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "17X",
     "name": "【母婴】必选+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "18X",
     "name": "【母婴】必选+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "19X",
     "name": "【母婴】必选+早产+唐筛复查津贴",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "20X",
     "name": "【母婴】必选+早产+孕妇一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "21X",
     "name": "【母婴】必选+早产+宝宝一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "22X",
     "name": "【母婴】必选+早产+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "23X",
     "name": "【母婴】必选+早产+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "24X",
     "name": "【母婴】必选+唐筛复查津贴+孕妇一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "25X",
     "name": "【母婴】必选+唐筛复查津贴+宝宝一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "26X",
     "name": "【母婴】必选+唐筛复查津贴+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "27X",
     "name": "【母婴】必选+唐筛复查津贴+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "28X",
     "name": "【母婴】必选+孕妇一般住院医疗+宝宝一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "29X",
     "name": "【母婴】必选+孕妇一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "30X",
     "name": "【母婴】必选+孕妇一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "31X",
     "name": "【母婴】必选+宝宝一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "32X",
     "name": "【母婴】必选+宝宝一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "33X",
     "name": "【母婴】必选+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "34X",
     "name": "【母婴】必选+早产+唐筛复查津贴+孕妇一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "35X",
     "name": "【母婴】必选+早产+唐筛复查津贴+宝宝一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "36X",
     "name": "【母婴】必选+早产+唐筛复查津贴+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "37X",
     "name": "【母婴】必选+早产+唐筛复查津贴+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "38X",
     "name": "【母婴】必选+早产+孕妇一般住院医疗+宝宝一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "39X",
     "name": "【母婴】必选+早产+孕妇一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "40X",
     "name": "【母婴】必选+早产+孕妇一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "41X",
     "name": "【母婴】必选+早产+宝宝一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "42X",
     "name": "【母婴】必选+早产+宝宝一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "43X",
     "name": "【母婴】必选+早产+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "44X",
     "name": "【母婴】必选+唐筛复查津贴+孕妇一般住院医疗+宝宝一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "45X",
     "name": "【母婴】必选+唐筛复查津贴+孕妇一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "46X",
     "name": "【母婴】必选+唐筛复查津贴+孕妇一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "47X",
     "name": "【母婴】必选+唐筛复查津贴+宝宝一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "48X",
     "name": "【母婴】必选+唐筛复查津贴+宝宝一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "49X",
     "name": "【母婴】必选+唐筛复查津贴+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "50X",
     "name": "【母婴】必选+孕妇一般住院医疗+宝宝一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "51X",
     "name": "【母婴】必选+孕妇一般住院医疗+宝宝一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "52X",
     "name": "【母婴】必选+孕妇一般住院医疗+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "53X",
     "name": "【母婴】必选+宝宝一般住院医疗+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "54X",
     "name": "【母婴】必选+早产+唐筛+孕妇一般住院医疗+宝宝一般住院医疗",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "55X",
     "name": "【母婴】必选+早产+唐筛+孕妇一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "56X",
     "name": "【母婴】必选+早产+唐筛+孕妇一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "57X",
     "name": "【母婴】必选+早产+唐筛+宝宝一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "58X",
     "name": "【母婴】必选+早产+唐筛+宝宝一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "59X",
     "name": "【母婴】必选+早产+唐筛+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "60X",
     "name": "【母婴】必选+早产+孕妇一般住院医疗+宝宝一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "61X",
     "name": "【母婴】必选+早产+孕妇一般住院医疗+宝宝一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "62X",
     "name": "【母婴】必选+早产+孕妇一般住院医疗+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "63X",
     "name": "【母婴】必选+早产+宝宝一般住院医疗+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "64X",
     "name": "【母婴】必选+唐筛+孕妇一般住院医疗+宝宝一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "65X",
     "name": "【母婴】必选+唐筛+孕妇一般住院医疗+宝宝一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "66X",
     "name": "【母婴】必选+唐筛+孕妇一般住院医疗+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "67X",
     "name": "【母婴】必选+唐筛+宝宝一般住院医疗+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "68X",
     "name": "【母婴】必选+孕妇一般住院医疗+宝宝一般住院医疗+妊娠并发症拓展特需+先天性疾病拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "69X",
     "name": "【母婴】必选+早产+唐筛+孕妇一般住院医疗+宝宝一般住院医疗+妊娠并发症住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "70X",
     "name": "【母婴】必选+早产+唐筛+孕妇一般住院医疗+宝宝一般住院医疗+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "71X",
     "name": "【母婴】必选+早产+唐筛+孕妇一般住院医疗+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "72X",
     "name": "【母婴】必选+早产+唐筛+宝宝一般住院医疗+妊娠并发症住院拓展特需+先天性疾病住院拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "73X",
     "name": "【母婴】必选+早产+孕妇一般住院+宝宝一般住院+妊娠并发症拓展特需+先天性疾病拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "74X",
     "name": "【母婴】必选+唐筛+孕妇一般住院+宝宝一般住院+妊娠并发症拓展特需+先天性疾病拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "75X",
     "name": "【母婴】必选+早产+唐筛+孕妇一般住院+宝宝一般住院+妊娠并发症拓展特需+先天性疾病拓展特需",
     "state": "",
     "start": "2025-01-01",
     "end": "9999-01-01"
    },
    {
     "code": "HLWMY",
     "name": "互联网母婴",
     "state": "9",
     "start": "2025-01-01",
     "end": "9999-01-01"
    }
   ],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 12,
   "warnings": [
    "no_limits"
   ]
  },
  {
   "code": "PNSR051",
   "name": "招商信诺成人百万医疗保险A款（互联网专属）",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2020-07-15",
   "end": null,
   "min_age": 30,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 6,
   "default_plan": "76X",
   "plans": [
    {
     "code": "76X",
     "name": "计划一",
     "state": "",
     "start": "2020-07-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "77X",
     "name": "计划二",
     "state": "",
     "start": "2020-07-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "78X",
     "name": "计划三",
     "state": "",
     "start": "2020-07-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "MEPMI1",
     "name": "蚂蚁中老年百万医疗计划一",
     "state": "",
     "start": "2020-07-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "MEPMI2",
     "name": "蚂蚁中老年百万医疗计划二",
     "state": "",
     "start": "2020-07-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "MEPMI3",
     "name": "蚂蚁中老年百万医疗计划三",
     "state": "",
     "start": "2020-07-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 6,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSR052",
   "name": "招商信诺悦健康2026中端医疗保险",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2026-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 3,
   "default_plan": "YJ5",
   "plans": [
    {
     "code": "YJ5",
     "name": "0免赔计划",
     "state": "",
     "start": "2026-01-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "YJ6",
     "name": "1万免赔计划",
     "state": "",
     "start": "2026-01-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "YJ7",
     "name": "2万免赔计划",
     "state": "",
     "start": "2026-01-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": 5000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSR053",
   "name": "招商信诺醇悦人生优享版医疗保险",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2026-10-20",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 1,
   "default_plan": "DelightPremium",
   "plans": [
    {
     "code": "DelightPremium",
     "name": "中国大陆计划",
     "state": "",
     "start": "2026-10-20",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": 6000000,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 2,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PNSR054",
   "name": "招商信诺百万医疗保险B款（互联网专属）",
   "category": "医疗",
   "groups": [
    "医疗"
   ],
   "risk_type": "H",
   "risk_type1": "H2",
   "risk_period": "M",
   "start": "2025-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 9,
   "default_plan": "04Y",
   "plans": [
    {
     "code": "04Y",
     "name": "计划一",
     "state": "9",
     "start": "2025-01-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "05Y",
     "name": "计划二",
     "state": "9",
     "start": "2026-10-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "06Y",
     "name": "计划三",
     "state": "9",
     "start": "2026-10-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "07Y",
     "name": "计划一（含住院期间外购药械医疗保险金）",
     "state": "9",
     "start": "2026-10-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "08Y",
     "name": "计划二（含住院期间外购药械医疗保险金）",
     "state": "9",
     "start": "2026-10-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "09Y",
     "name": "计划三（含住院期间外购药械医疗保险金）",
     "state": "9",
     "start": "2026-10-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "GMI1",
     "name": "计划一",
     "state": "9",
     "start": "2026-10-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "GMI2",
     "name": "计划二",
     "state": "9",
     "start": "2026-10-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 1,
      "pay_end_year": 1
     },
     "allowed": {
      "pay_intv": [
       "1",
       "12"
      ],
      "insu_year": [
       "1"
      ],
      "pay_end_year": [
       "1"
      ]
     }
    },
    {
     "code": "GMI3",
     "name": "计划三",
     "state": "9",
     "start": "2026-10-01",
     "end": "9999-09-09"
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "1"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "1"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 1,
    "insu_year_flag": "Y",
    "pay_end_year": 1,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "12"
    ],
    "insu_year": [
     "1"
    ],
    "pay_end_year": [
     "1"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 10,
   "warnings": []
  },
  {
   "code": "PPLE014",
   "name": "招商信诺稳享利两全保险（分红型）",
   "category": "两全",
   "groups": [
    "寿险",
    "两全"
   ],
   "risk_type": "L",
   "risk_type1": "L3",
   "risk_period": "L",
   "start": "2017-10-01",
   "end": null,
   "min_age": 0,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": 1000,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "6"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "2"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 3,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 6,
    "insu_year_flag": "Y",
    "pay_end_year": 2,
    "pay_end_year_flag": "Y",
    "get_year": 6,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "6"
    ],
    "pay_end_year": [
     "2"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [
    {
     "code": "QPLE001",
     "name": "招商信诺附加稳享利两全保险（分红型）"
    }
   ],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PPLP010",
   "name": "招商信诺信享盈家悦享版养老年金保险（分红型）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2025-02-01",
   "end": null,
   "min_age": 0,
   "max_age": 75,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "1",
     "12"
    ],
    "GetYear": [
     "1",
     "55",
     "60",
     "65"
    ],
    "GetYearFlag": [
     "A",
     "H"
    ],
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 3,
    "pay_end_year_flag": "Y",
    "get_year": 1,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5"
    ],
    "get_year": [
     "1",
     "55",
     "60",
     "65"
    ],
    "get_period": [],
    "get_intv": [
     "1",
     "12"
    ]
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PPLP011",
   "name": "招商信诺信享盈家养老年金保险（分红型）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2025-02-01",
   "end": null,
   "min_age": 0,
   "max_age": 75,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 18,
   "default_plan": "47W",
   "plans": [
    {
     "code": "47W",
     "name": "【信享盈家】主险（3年交，55岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "48W",
     "name": "【信享盈家】主险（3年交，58岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "49W",
     "name": "【信享盈家】主险（3年交，60岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "50W",
     "name": "【信享盈家】主险（3年交，63岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "51W",
     "name": "【信享盈家】主险（3年交，65岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "52W",
     "name": "【信享盈家】主险（3年交，犹豫期后）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "53W",
     "name": "【信享盈家】主险（5年交，55岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "54W",
     "name": "【信享盈家】主险（5年交，58岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "55W",
     "name": "【信享盈家】主险（5年交，60岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01"
    },
    {
     "code": "56W",
     "name": "【信享盈家】主险（5年交，63岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01"
    },
    {
     "code": "57W",
     "name": "【信享盈家】主险（5年交，65岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01"
    },
    {
     "code": "58W",
     "name": "【信享盈家】主险（5年交，犹豫期后）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01"
    },
    {
     "code": "59W",
     "name": "【信享盈家】主险（10年交，55岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01"
    },
    {
     "code": "60W",
     "name": "【信享盈家】主险（10年交，58岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01"
    },
    {
     "code": "61W",
     "name": "【信享盈家】主险（10年交，60岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01"
    },
    {
     "code": "62W",
     "name": "【信享盈家】主险（10年交，63岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01"
    },
    {
     "code": "63W",
     "name": "【信享盈家】主险（10年交，65岁领）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01"
    },
    {
     "code": "64W",
     "name": "【信享盈家】主险（10年交，犹豫期后）",
     "state": "",
     "start": "2025-02-01",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "1",
     "12"
    ],
    "GetYear": [
     "1",
     "55",
     "58",
     "60",
     "63",
     "65"
    ],
    "GetYearFlag": [
     "A",
     "H"
    ],
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 3,
    "pay_end_year_flag": "Y",
    "get_year": 55,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10"
    ],
    "get_year": [
     "1",
     "55",
     "58",
     "60",
     "63",
     "65"
    ],
    "get_period": [],
    "get_intv": [
     "1",
     "12"
    ]
   },
   "riders": [],
   "duties": 1,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PPLP012",
   "name": "招商信诺及时福养老年金保险（分红型）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2025-11-01",
   "end": null,
   "min_age": 0,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 16,
   "default_plan": "71W",
   "plans": [
    {
     "code": "71W",
     "name": "【及时福】主险（趸交，55岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "72W",
     "name": "【及时福】主险（趸交，60岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "73W",
     "name": "【及时福】主险（趸交，65岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "74W",
     "name": "【及时福】主险（趸交，犹豫期后）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "75W",
     "name": "【及时福】主险（3年交，55岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "76W",
     "name": "【及时福】主险（3年交，60岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "77W",
     "name": "【及时福】主险（3年交，65岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "78W",
     "name": "【及时福】主险（3年交，犹豫期后）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "79W",
     "name": "【及时福】主险（5年交，55岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01"
    },
    {
     "code": "80W",
     "name": "【及时福】主险（5年交，60岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01"
    },
    {
     "code": "81W",
     "name": "【及时福】主险（5年交，65岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01"
    },
    {
     "code": "82W",
     "name": "【及时福】主险（5年交，犹豫期后）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01"
    },
    {
     "code": "83W",
     "name": "【及时福】主险（10年交，55岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01"
    },
    {
     "code": "84W",
     "name": "【及时福】主险（10年交，60岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01"
    },
    {
     "code": "85W",
     "name": "【及时福】主险（10年交，65岁领）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01"
    },
    {
     "code": "86W",
     "name": "【及时福】主险（10年交，犹豫期后）",
     "state": "",
     "start": "2025-11-01",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "1",
     "12"
    ],
    "GetYear": [
     "1",
     "55",
     "60",
     "65"
    ],
    "GetYearFlag": [
     "A",
     "H"
    ],
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 55,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10"
    ],
    "get_year": [
     "1",
     "55",
     "60",
     "65"
    ],
    "get_period": [],
    "get_intv": [
     "1",
     "12"
    ]
   },
   "riders": [],
   "duties": 1,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PPLP013",
   "name": "招商信诺自在人生（悦享版）养老年金保险D款（分红型）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2026-06-10",
   "end": null,
   "min_age": 0,
   "max_age": 75,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "1",
     "12"
    ],
    "GetYear": [
     "1",
     "55",
     "58",
     "60",
     "63",
     "65",
     "70"
    ],
    "GetYearFlag": [
     "A",
     "Y"
    ],
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 1,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10"
    ],
    "get_year": [
     "1",
     "55",
     "58",
     "60",
     "63",
     "65",
     "70"
    ],
    "get_period": [],
    "get_intv": [
     "1",
     "12"
    ]
   },
   "riders": [
    {
     "code": "PULP002",
     "name": "招商信诺养老年金保险B款（万能型）"
    }
   ],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PPLQ010",
   "name": "招商信诺招盈三号年金保险（分红型）",
   "category": "非持续年金",
   "groups": [
    "年金",
    "非持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R2",
   "risk_period": "L",
   "start": "2016-01-01",
   "end": "9999-01-01",
   "min_age": 0,
   "max_age": 55,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 6,
   "default_plan": "IL1",
   "plans": [
    {
     "code": "IL1",
     "name": "招盈三号",
     "state": "9",
     "start": "2016-01-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 88,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "88"
      ],
      "pay_end_year": [
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "IM",
     "name": "招盈三号",
     "state": "9",
     "start": "2016-01-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 88,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "88"
      ],
      "pay_end_year": [
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "IN",
     "name": "招盈三号",
     "state": "9",
     "start": "2016-01-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 88,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "88"
      ],
      "pay_end_year": [
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "IO",
     "name": "招盈三号",
     "state": "9",
     "start": "2016-01-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 88,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "88"
      ],
      "pay_end_year": [
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "IP",
     "name": "招盈三号",
     "state": "9",
     "start": "2016-01-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 88,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "88"
      ],
      "pay_end_year": [
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "IQ",
     "name": "招盈三号",
     "state": "9",
     "start": "2016-01-01",
     "end": "9999-09-09",
     "terms": {
      "pay_intv": 12,
      "insu_year": 88,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "88"
      ],
      "pay_end_year": [
       "3",
       "5",
       "10"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 1000,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "88"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "blocked",
    "successCount": 0,
    "failureCount": 1,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 88,
    "insu_year_flag": "A",
    "pay_end_year": 3,
    "pay_end_year_flag": "Y",
    "get_year": 1,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "88"
    ],
    "pay_end_year": [
     "3",
     "5",
     "10"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [
    {
     "code": "QMLT003",
     "name": "招商信诺附加招盈三号定期寿险"
    },
    {
     "code": "QULQ001",
     "name": "招商信诺附加年金保险A款（万能型）"
    }
   ],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PPLQ012",
   "name": "招商信诺招盈二号（2018）年金保险（分红型）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2008-03-01",
   "end": "9999-01-01",
   "min_age": 0,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": 1000,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "1",
     "12"
    ],
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 5,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "3",
     "5",
     "10"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": [
     "1",
     "12"
    ]
   },
   "riders": [
    {
     "code": "PULQ001",
     "name": "招商信诺年金保险（万能型）"
    },
    {
     "code": "QMLA009",
     "name": "招商信诺附加臻安航空意外伤害保险B款"
    },
    {
     "code": "QMLT005",
     "name": "招商信诺附加臻爱定期寿险"
    }
   ],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PPLQ023",
   "name": "招商信诺定期年金保险C款（分红型）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2025-08-02",
   "end": null,
   "min_age": 0,
   "max_age": 70,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 16,
   "default_plan": "13W",
   "plans": [
    {
     "code": "13W",
     "name": "【蚂蚁长钱保分红年金】计划一，趸交保8年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 8,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "8",
       "10"
      ],
      "pay_end_year": [
       "0",
       "3",
       "4",
       "5"
      ]
     }
    },
    {
     "code": "14W",
     "name": "【蚂蚁长钱保分红年金】计划一，3年交保8年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 8,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "8",
       "10"
      ],
      "pay_end_year": [
       "0",
       "3",
       "4",
       "5"
      ]
     }
    },
    {
     "code": "15W",
     "name": "【蚂蚁长钱保分红年金】计划一，4年交保8年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 8,
      "pay_end_year": 4
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "8",
       "10"
      ],
      "pay_end_year": [
       "0",
       "3",
       "4",
       "5"
      ]
     }
    },
    {
     "code": "16W",
     "name": "【蚂蚁长钱保分红年金】计划一，5年交保8年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 8,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "8",
       "10"
      ],
      "pay_end_year": [
       "0",
       "3",
       "4",
       "5"
      ]
     }
    },
    {
     "code": "17W",
     "name": "【蚂蚁长钱保分红年金】计划二，趸交保8年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 8,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "8",
       "10"
      ],
      "pay_end_year": [
       "0",
       "3",
       "4",
       "5"
      ]
     }
    },
    {
     "code": "18W",
     "name": "【蚂蚁长钱保分红年金】计划二，3年交保8年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 8,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "8",
       "10"
      ],
      "pay_end_year": [
       "0",
       "3",
       "4",
       "5"
      ]
     }
    },
    {
     "code": "19W",
     "name": "【蚂蚁长钱保分红年金】计划二，4年交保8年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 8,
      "pay_end_year": 4
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "8",
       "10"
      ],
      "pay_end_year": [
       "0",
       "3",
       "4",
       "5"
      ]
     }
    },
    {
     "code": "20W",
     "name": "【蚂蚁长钱保分红年金】计划二，5年交保8年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 8,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "8",
       "10"
      ],
      "pay_end_year": [
       "0",
       "3",
       "4",
       "5"
      ]
     }
    },
    {
     "code": "21W",
     "name": "【蚂蚁长钱保分红年金】计划一，趸交保10年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01"
    },
    {
     "code": "22W",
     "name": "【蚂蚁长钱保分红年金】计划一，3年交保10年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01"
    },
    {
     "code": "23W",
     "name": "【蚂蚁长钱保分红年金】计划一，4年交保10年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01"
    },
    {
     "code": "24W",
     "name": "【蚂蚁长钱保分红年金】计划一，5年交保10年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01"
    },
    {
     "code": "25W",
     "name": "【蚂蚁长钱保分红年金】计划二，趸交保10年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01"
    },
    {
     "code": "26W",
     "name": "【蚂蚁长钱保分红年金】计划二，3年交保10年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01"
    },
    {
     "code": "27W",
     "name": "【蚂蚁长钱保分红年金】计划二，4年交保10年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01"
    },
    {
     "code": "28W",
     "name": "【蚂蚁长钱保分红年金】计划二，5年交保10年",
     "state": "9",
     "start": "2025-08-02",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "12"
    ],
    "GetYear": [
     "5"
    ],
    "GetYearFlag": [
     "Y"
    ],
    "InsuYear": [
     "8",
     "10"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "0",
     "3",
     "4",
     "5"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 10,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 8,
    "insu_year_flag": "Y",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 5,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "8",
     "10"
    ],
    "pay_end_year": [
     "0",
     "3",
     "4",
     "5"
    ],
    "get_year": [
     "5"
    ],
    "get_period": [],
    "get_intv": [
     "12"
    ]
   },
   "riders": [],
   "duties": 2,
   "warnings": []
  },
  {
   "code": "PPLQ025",
   "name": "招商信诺岁岁盈定期年金保险（分红型）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2025-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 80,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "1",
     "12"
    ],
    "GetYear": [
     "5"
    ],
    "GetYearFlag": [
     "Y"
    ],
    "InsuYear": [
     "10",
     "15",
     "20"
    ],
    "InsuYearFlag": [
     "Y"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 12,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 10,
    "insu_year_flag": "Y",
    "pay_end_year": 3,
    "pay_end_year_flag": "Y",
    "get_year": 5,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "10",
     "15",
     "20"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5"
    ],
    "get_year": [
     "5"
    ],
    "get_period": [],
    "get_intv": [
     "1",
     "12"
    ]
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PPLQ026",
   "name": "招商信诺常青人生（尊享版）年金保险A款（分红型）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2026-08-18",
   "end": null,
   "min_age": 0,
   "max_age": 75,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "1",
     "12"
    ],
    "GetYear": [
     "5",
     "18",
     "25",
     "60"
    ],
    "GetYearFlag": [
     "A",
     "Y"
    ],
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 5,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10"
    ],
    "get_year": [
     "5",
     "18",
     "25",
     "60"
    ],
    "get_period": [],
    "get_intv": [
     "1",
     "12"
    ]
   },
   "riders": [
    {
     "code": "PULP002",
     "name": "招商信诺养老年金保险B款（万能型）"
    }
   ],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PPLQ027",
   "name": "招商信诺玺悦人生（尊享版）年金保险A款（分红型）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2001-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 80,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "1",
     "12"
    ],
    "GetYear": [
     "5",
     "6",
     "7"
    ],
    "GetYearFlag": [
     "Y"
    ],
    "InsuYear": [
     "105"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 105,
    "insu_year_flag": "A",
    "pay_end_year": 3,
    "pay_end_year_flag": "Y",
    "get_year": 5,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "105"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5"
    ],
    "get_year": [
     "5",
     "6",
     "7"
    ],
    "get_period": [],
    "get_intv": [
     "1",
     "12"
    ]
   },
   "riders": [
    {
     "code": "PULP002",
     "name": "招商信诺养老年金保险B款（万能型）"
    }
   ],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PPLQ028",
   "name": "招商信诺玺悦人生（悦享版）年金保险A款（分红型）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2016-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 75,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "1",
     "12"
    ],
    "GetYear": [
     "5",
     "6",
     "7"
    ],
    "GetYearFlag": [
     "Y"
    ],
    "InsuYear": [
     "100"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 100,
    "insu_year_flag": "A",
    "pay_end_year": 3,
    "pay_end_year_flag": "Y",
    "get_year": 5,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "100"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5"
    ],
    "get_year": [
     "5",
     "6",
     "7"
    ],
    "get_period": [],
    "get_intv": [
     "1",
     "12"
    ]
   },
   "riders": [
    {
     "code": "PULP002",
     "name": "招商信诺养老年金保险B款（万能型）"
    }
   ],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PPLW005",
   "name": "招商信诺福享康健长盈版终身寿险（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2026-08-15",
   "end": null,
   "min_age": 0,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 12,
   "default_plan": "79X",
   "plans": [
    {
     "code": "79X",
     "name": "【福享康健长盈版】主险5年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "80X",
     "name": "【福享康健长盈版】主险10年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "81X",
     "name": "【福享康健长盈版】主险15年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "82X",
     "name": "【福享康健长盈版】主险20年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "83X",
     "name": "【福享康健长盈版】主险+附加险1 5年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "84X",
     "name": "【福享康健长盈版】主险+附加险1 10年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "85X",
     "name": "【福享康健长盈版】主险+附加险1 15年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 15
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "86X",
     "name": "【福享康健长盈版】主险+附加险1 20年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "5",
       "10",
       "15",
       "20"
      ]
     }
    },
    {
     "code": "87X",
     "name": "【福享康健长盈版】主险+附加险1+附加险2 5年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01"
    },
    {
     "code": "88X",
     "name": "【福享康健长盈版】主险+附加险1+附加险2 10年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01"
    },
    {
     "code": "89X",
     "name": "【福享康健长盈版】主险+附加险1+附加险2 15年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01"
    },
    {
     "code": "90X",
     "name": "【福享康健长盈版】主险+附加险1+附加险2 20年交",
     "state": "",
     "start": "2026-08-15",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": 50000,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "5",
     "10",
     "15",
     "20"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 5,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "5",
     "10",
     "15",
     "20"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [
    {
     "code": "QNLD045",
     "name": "招商信诺附加提前给付重大疾病保险A款"
    },
    {
     "code": "QNLD046",
     "name": "招商信诺附加福享康健长盈版疾病保险"
    }
   ],
   "duties": 1,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PRLW012",
   "name": "招商信诺传家和美终身寿险B款（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2020-08-10",
   "end": null,
   "min_age": 18,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 18,
   "default_plan": "CJHM0121",
   "plans": [
    {
     "code": "CJHM0121",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划一，趸交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20"
      ]
     }
    },
    {
     "code": "CJHM0122",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划一，3年交，月交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20"
      ]
     }
    },
    {
     "code": "CJHM0123",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划一，3年交，年交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20"
      ]
     }
    },
    {
     "code": "CJHM0124",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划一，5年交，月交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20"
      ]
     }
    },
    {
     "code": "CJHM0125",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划一，5年交，年交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20"
      ]
     }
    },
    {
     "code": "CJHM0126",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划一，10年交，月交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20"
      ]
     }
    },
    {
     "code": "CJHM0127",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划一，10年交，年交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20"
      ]
     }
    },
    {
     "code": "CJHM0128",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划一，20年交，月交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 20
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10",
       "20"
      ]
     }
    },
    {
     "code": "CJHM0129",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划一，20年交，年交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01"
    },
    {
     "code": "CJHM0130",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划二，趸交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01"
    },
    {
     "code": "CJHM0131",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划二，3年交，月交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01"
    },
    {
     "code": "CJHM0132",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划二，3年交，年交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01"
    },
    {
     "code": "CJHM0133",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划二，5年交，月交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01"
    },
    {
     "code": "CJHM0134",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划二，5年交，年交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01"
    },
    {
     "code": "CJHM0135",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划二，10年交，月交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01"
    },
    {
     "code": "CJHM0136",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划二，10年交，年交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01"
    },
    {
     "code": "CJHM0137",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划二，20年交，月交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01"
    },
    {
     "code": "CJHM0138",
     "name": "招商信诺传家和美终身寿险B款（分红型）（计划二，20年交，年交）",
     "state": "",
     "start": "2020-08-10",
     "end": "9999-01-01"
    }
   ],
   "mode": "plan",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10",
     "20"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10",
     "20"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 2,
   "warnings": [
    "plan_not_approved"
   ]
  },
  {
   "code": "PRLW017",
   "name": "招商信诺信享传世尊享版终身寿险（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2023-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PRLW020",
   "name": "招商信诺信享传耀尊贵版终身寿险（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2009-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10",
     "15",
     "20"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10",
     "15",
     "20"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 2,
   "warnings": []
  },
  {
   "code": "PRLW022",
   "name": "招商信诺传家典御（尊享版）终身寿险（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2018-01-01",
   "end": null,
   "min_age": 0,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10",
     "20",
     "30"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10",
     "20",
     "30"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PRLW023",
   "name": "招商信诺和瑞人生（尊享版）终身寿险A款（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2018-06-20",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PRLW024",
   "name": "招商信诺瑞享鑫生臻悦版终身寿险（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2018-06-20",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 4,
   "default_plan": "08X",
   "plans": [
    {
     "code": "08X",
     "name": "【瑞享鑫生臻悦版】趸交",
     "state": "9",
     "start": "2018-06-20",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 150,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "09X",
     "name": "【瑞享鑫生臻悦版】3年交",
     "state": "9",
     "start": "2018-06-20",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 3
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "10X",
     "name": "【瑞享鑫生臻悦版】5年交",
     "state": "9",
     "start": "2018-06-20",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    },
    {
     "code": "11X",
     "name": "【瑞享鑫生臻悦版】10年交",
     "state": "9",
     "start": "2018-06-20",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 150,
      "pay_end_year": 10
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "150"
      ],
      "pay_end_year": [
       "0",
       "3",
       "5",
       "10"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PRLW025",
   "name": "招商信诺和瑞人生（悦享版）终身寿险A款（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2018-06-20",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PRLW026",
   "name": "招商信诺传家和美（悦享版）终身寿险A款（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2026-05-21",
   "end": null,
   "min_age": 18,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10",
     "20"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10",
     "20"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PRLW027",
   "name": "招商信诺传家典御（悦享版）终身寿险（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2026-08-01",
   "end": null,
   "min_age": 0,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "G",
   "driver": "amount",
   "driver_label": "保额算保费",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10",
     "20",
     "30"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10",
     "20",
     "30"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PRLW028",
   "name": "招商信诺和瑞悦享终身寿险A款（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2026-11-01",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PRLW029",
   "name": "招商信诺和瑞长盈终身寿险A款（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2026-10-29",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 1,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PRLW031",
   "name": "招商信诺和瑞尊享终身寿险A款（分红型）",
   "category": "终身寿险",
   "groups": [
    "寿险",
    "终身寿险"
   ],
   "risk_type": "L",
   "risk_type1": "L2",
   "risk_period": "L",
   "start": "2026-11-11",
   "end": null,
   "min_age": 0,
   "max_age": 65,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0",
     "3",
     "5",
     "10"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "12"
    ]
   },
   "experience": {
    "status": null,
    "successCount": null,
    "failureCount": null,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 150,
    "insu_year_flag": "A",
    "pay_end_year": 10,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "12"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0",
     "3",
     "5",
     "10"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PULP002",
   "name": "招商信诺养老年金保险B款（万能型）",
   "category": "持续年金",
   "groups": [
    "年金",
    "持续年金"
   ],
   "risk_type": "R",
   "risk_type1": "R1",
   "risk_period": "L",
   "start": "2015-07-10",
   "end": null,
   "min_age": 0,
   "max_age": 75,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 0,
   "default_plan": null,
   "plans": [],
   "mode": "risk",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "GetIntv": [
     "12"
    ],
    "InsuYear": [
     "150"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "0"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0"
    ]
   },
   "experience": {
    "status": "usable",
    "successCount": 2,
    "failureCount": 0,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 0,
    "insu_year": 150,
    "insu_year_flag": "Y",
    "pay_end_year": 0,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 12
   },
   "allowed": {
    "pay_intv": [
     "0"
    ],
    "insu_year": [
     "150"
    ],
    "pay_end_year": [
     "0"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": [
     "12"
    ]
   },
   "riders": [
    {
     "code": "PPLP008",
     "name": "招商信诺自在人生（悦享版）养老年金保险B款（分红型）"
    },
    {
     "code": "PPLQ018",
     "name": "招商信诺招盈十号（尊享版）年金保险B款（分红型）"
    },
    {
     "code": "PPLQ021",
     "name": "招商信诺玺悦一号年金保险（分红型）"
    }
   ],
   "duties": 1,
   "warnings": []
  },
  {
   "code": "PVLE013",
   "name": "招商信诺运筹帷幄两全保险C款（投资连结型）",
   "category": "两全",
   "groups": [
    "寿险",
    "两全"
   ],
   "risk_type": "L",
   "risk_type1": "L3",
   "risk_period": "L",
   "start": "2017-01-01",
   "end": null,
   "min_age": 18,
   "max_age": 60,
   "min_appnt_age": 18,
   "max_appnt_age": 1000,
   "plan_count": 2,
   "default_plan": "W02",
   "plans": [
    {
     "code": "W01",
     "name": "运筹帷幄C款-趸缴",
     "state": "9",
     "start": "2016-12-02",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 0,
      "insu_year": 100,
      "pay_end_year": 0
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "100"
      ],
      "pay_end_year": [
       "5"
      ]
     }
    },
    {
     "code": "W02",
     "name": "运筹帷幄C款-5年缴",
     "state": "9",
     "start": "2016-12-02",
     "end": "9999-01-01",
     "terms": {
      "pay_intv": 12,
      "insu_year": 100,
      "pay_end_year": 5
     },
     "allowed": {
      "pay_intv": [
       "0",
       "1",
       "3",
       "6",
       "12"
      ],
      "insu_year": [
       "100"
      ],
      "pay_end_year": [
       "5"
      ]
     }
    }
   ],
   "mode": "plan",
   "cal_mode": "P",
   "driver": "premium",
   "driver_label": "保费算保额",
   "limits": {
    "min_amnt": null,
    "max_amnt": null,
    "min_prem": null,
    "max_prem": null,
    "min_mult": null,
    "max_mult": null
   },
   "whitelist": {
    "InsuYear": [
     "100"
    ],
    "InsuYearFlag": [
     "A"
    ],
    "PayEndYear": [
     "5"
    ],
    "PayEndYearFlag": [
     "Y"
    ],
    "PayIntv": [
     "0",
     "1",
     "3",
     "6",
     "12"
    ]
   },
   "experience": {
    "status": "blocked",
    "successCount": 0,
    "failureCount": 1,
    "elements": {}
   },
   "defaults": {
    "pay_intv": 12,
    "insu_year": 100,
    "insu_year_flag": "A",
    "pay_end_year": 5,
    "pay_end_year_flag": "Y",
    "get_year": 0,
    "get_intv": 0
   },
   "allowed": {
    "pay_intv": [
     "0",
     "1",
     "3",
     "6",
     "12"
    ],
    "insu_year": [
     "100"
    ],
    "pay_end_year": [
     "5"
    ],
    "get_year": [],
    "get_period": [],
    "get_intv": []
   },
   "riders": [],
   "duties": 1,
   "warnings": []
  }
 ],
 "failed": []
};
