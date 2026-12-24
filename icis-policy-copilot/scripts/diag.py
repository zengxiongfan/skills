#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""统一异常/告警通道。

规矩（v0.4.1 起）：
1. 异常只允许两种处理方式：向上抛（带上下文），或降级但同时 `warn()`；
2. 禁止 `except Exception: pass` / `return 默认值` 这类静默回退；
3. 警告一律写 stderr，不污染 stdout 的表格/JSON 输出。
"""
from __future__ import annotations

import sys


def warn(where: str, err, hint: str = "") -> None:
    detail = str(err) or type(err).__name__
    suffix = f" | {hint}" if hint else ""
    print(f"[WARN] {where}: {detail}{suffix}", file=sys.stderr)


def fail(where: str, err, hint: str = ""):
    """带上下文抛出；调用方不要再用 except 把异常吞掉。"""
    detail = str(err) or type(err).__name__
    suffix = f" | {hint}" if hint else ""
    cause = err if isinstance(err, BaseException) else None
    raise RuntimeError(f"{where}: {detail}{suffix}") from cause
