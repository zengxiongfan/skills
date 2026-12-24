#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""测试数据工厂：生成合法身份证/姓名/手机/地址/银行卡。"""
from __future__ import annotations

import datetime as dt
import random
import re

ID_WEIGHTS = [7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2]
ID_CHECK = "10X98765432"
SURNAMES = list("王李张刘陈杨黄赵吴周徐孙马朱胡郭何高林罗郑梁谢宋唐许韩冯邓曹彭曾肖田董袁潘于蒋蔡余杜叶程苏魏吕丁任沈姚卢姜崔钟谭陆汪范金石廖贾夏韦付方白邹孟熊秦邱江尹薛闫段雷侯龙史陶黎贺顾毛郝龚邵万钱严覃武戴莫孔向汤")
GIVEN = list("伟芳娜秀英敏静丽强磊军洋勇艳杰娟涛明超秀霞平刚桂英建华文博宇轩浩然子涵欣怡雨泽梓萱一诺思远晨曦")


def make_id(area: str, birthday: str, sex: int) -> str:
    birth = birthday.replace("-", "")
    seq = random.randint(1, 499) * 2 + (1 if sex == 0 else 0)
    id17 = f"{area}{birth}{seq:03d}"
    total = sum(int(ch) * w for ch, w in zip(id17, ID_WEIGHTS))
    return id17 + ID_CHECK[total % 11]


def parse_id(id_no: str) -> tuple[str, int] | None:
    """18 位身份证 → (生日, 性别 0 男 / 1 女)；格式或校验位不对返回 None。"""
    s = str(id_no or "").strip().upper()
    if not re.fullmatch(r"\d{17}[\dX]", s):
        return None
    total = sum(int(c) * w for c, w in zip(s[:17], ID_WEIGHTS))
    if ID_CHECK[total % 11] != s[17]:
        return None
    try:
        birthday = dt.date(int(s[6:10]), int(s[10:12]), int(s[12:14])).isoformat()
    except ValueError:
        return None
    sex = 0 if int(s[16]) % 2 == 1 else 1
    return birthday, sex


def age_on(birthday: str, ref_date: str | None = None) -> int:
    """生日 → 指定日（默认今天）算的周岁。"""
    b = dt.date.fromisoformat(str(birthday)[:10])
    ref = dt.date.fromisoformat(str(ref_date)[:10]) if ref_date else dt.date.today()
    return ref.year - b.year - ((ref.month, ref.day) < (b.month, b.day))


def birthday_for_age(age: int, ref_date=None) -> str:
    """按指定参考日反推 random 生日，使参考日当天周岁正好为 age。

    age 为满周岁；ref_date 为 YYYY-MM-DD / date；默认今天。
    保证计龄口径与核心一致（核心按 CValiDate 算周岁）。
    """
    age = int(age)
    if age < 0:
        raise ValueError(f"年龄不能为负: {age}")
    ref = (dt.date.fromisoformat(str(ref_date)[:10]) if ref_date else dt.date.today())
    year = ref.year - age
    try:
        cutoff = dt.date(year, ref.month, ref.day)
    except ValueError:  # 2 月 29 日参考日且目标年非闰年
        cutoff = dt.date(year, 2, 28)
    month = random.randint(1, 12)
    day = random.randint(1, 28)
    candidate = dt.date(year, month, day)
    if candidate > cutoff:
        candidate = dt.date(year - 1, month, day)
    got = age_on(candidate.isoformat(), ref.isoformat())
    if got != age:  # 防御性校正（仅极端闰年日期）
        candidate = cutoff
    return candidate.isoformat()


def make_name(sex: int) -> str:
    surname = random.choice(SURNAMES)
    given = "".join(random.choice(GIVEN) for _ in range(random.choice([1, 2])))
    return surname + given


def make_phone() -> str:
    return "1" + random.choice("3589") + "".join(str(random.randint(0, 9)) for _ in range(9))


def make_email() -> str:
    return f"test{random.randint(100000, 999999)}@example.com"


def luhn(card15: str) -> str:
    digits = [int(c) for c in card15]
    for i in range(len(digits) - 1, -1, -1):
        if (len(digits) - i) % 2 == 0:
            digits[i] *= 2
            if digits[i] > 9:
                digits[i] -= 9
    return card15 + str((10 - sum(digits) % 10) % 10)


def make_bank_card() -> str:
    return luhn("622588" + "".join(str(random.randint(0, 9)) for _ in range(9)))


def make_person(sex: int = 0, age: int | None = None, name: str | None = None,
                area: str = "440305", birthday: str | None = None,
                id_type: str = "I", id_no: str | None = None,
                ref_date: str | None = None, age_days: int | None = None) -> dict:
    """五要素只要给了就照用：证件号是身份证时，生日/性别/年龄以号码为准。

    ref_date：计龄参考日（核心按 CValiDate 算周岁）；默认今天。
    age_days：精确出生天数（相对 ref_date），用于 29 天/30 天等日龄边界。
    """
    if birthday is not None and age_days is not None:
        raise ValueError("birthday 与 age_days 不能同时指定")
    if age is not None and age_days is not None:
        raise ValueError("age 与 age_days 不能同时指定")
    ref = dt.date.fromisoformat(str(ref_date)[:10]) if ref_date else dt.date.today()
    if birthday is not None:
        birthday = str(birthday).strip()[:10]
        try:
            dt.date.fromisoformat(birthday)
        except ValueError as exc:
            raise ValueError(f"生日不是合法日期: {birthday!r}") from exc

    id_no = (str(id_no).strip().upper() if id_no else None)
    if id_no and (id_type or "I") == "I":
        parsed = parse_id(id_no)
        if parsed:
            birthday, sex = parsed
            age = age_on(birthday, ref.isoformat())
            if age_days is not None:
                days = (ref - dt.date.fromisoformat(birthday)).days
                if days != int(age_days):
                    raise ValueError(
                        f"证件号生日与 age_days 不一致: 证件号 {days} 天 vs age_days={age_days}"
                    )

    if age_days is not None:
        try:
            days = int(age_days)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"age_days 必须是整数: {age_days!r}") from exc
        if days < 0:
            raise ValueError(f"age_days 不能为负: {age_days!r}")
        birthday = (ref - dt.timedelta(days=days)).isoformat()

    if birthday is not None and age is None:
        age = age_on(birthday, ref.isoformat())
    if age is None:
        age = 39
    if birthday is None:
        birthday = birthday_for_age(age, ref)
    sex = 0 if sex not in (0, 1) else sex
    id_no = id_no or make_id(area, birthday, sex)
    if age < 18:
        stature, avoirdupois = 120, 25
    elif age < 60:
        stature, avoirdupois = 170, 65
    else:
        stature, avoirdupois = 168, 62

    return {
        "name": name or make_name(sex),
        "id_no": id_no,
        "id_type": id_type or "I",
        "sex": sex,
        "birthday": birthday,
        "age": age,
        "stature": stature,
        "avoirdupois": avoirdupois,
        "phone": make_phone(),
        "email": make_email(),
        "bank_card": make_bank_card(),
        "bank_code": "308",
        "address": "广东省深圳市南山区科技南十二路康佳研发大厦" + str(random.randint(1, 30)) + "层",
        "occupation": "0001001",
        "company": "深圳测试科技有限公司",
        "area": area,
    }


if __name__ == "__main__":
    import json
    print(json.dumps(make_person(), ensure_ascii=False, indent=2))
