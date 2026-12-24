#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""DBX MCP stdio 客户端：按项目 .mcp.json 启动 dbx-mcp.exe，只读查询。

技能不保存数据库密码：连接、只读策略和 scope 全部来自项目已有的
`.mcp.json`（`.zcode/config.json` / `.codex/config.toml` 与它同一组 ID）。
普通 Python 进程不会继承 MCP 服务器的环境变量，因此这里显式读取
`mcpServers.dbx.env` 后再启动子进程；不设置 DBX_DATA_DIR，不绕过只读。
"""
from __future__ import annotations

import atexit
import json
import os
import queue
import re
import subprocess
import threading
import time
from collections import deque
from pathlib import Path
from typing import Any


class DBXError(RuntimeError):
    """DBX MCP 调用失败或返回了无法识别的结果。"""


class DBXClient:
    """常驻 dbx-mcp 子进程，按 MCP stdio JSON-RPC 发送只读查询。"""

    def __init__(self, mcp_config: str, server: str = "dbx", query_tool: str = "dbx_query"):
        self.mcp_config = Path(mcp_config)
        self.server = server
        self.query_tool = query_tool
        self.proc: subprocess.Popen | None = None
        self._q: queue.Queue[str] | None = None
        self._lock = threading.RLock()
        self._next_id = 1
        self._stderr_tail: deque[str] = deque(maxlen=30)
        self._atexit = False

    def _server_config(self) -> dict[str, Any]:
        if not self.mcp_config.is_file():
            raise DBXError(f"找不到项目 MCP 配置文件: {self.mcp_config}")
        try:
            raw = json.loads(self.mcp_config.read_text(encoding="utf-8"))
        except Exception as exc:
            raise DBXError(f"读取 MCP 配置失败: {self.mcp_config}: {exc}") from exc
        cfg = (raw.get("mcpServers") or {}).get(self.server)
        if not isinstance(cfg, dict) or not cfg.get("command"):
            raise DBXError(f"{self.mcp_config} 中没有 mcpServers.{self.server}.command")
        return cfg

    def _start(self) -> None:
        if self.proc is not None and self.proc.poll() is not None:
            self.proc = None
        cfg = self._server_config()
        env_cfg = {str(k): str(v) for k, v in (cfg.get("env") or {}).items()}
        scope = env_cfg.get("DBX_MCP_SCOPE_CONNECTION_IDS", "").strip()
        if not scope:
            raise DBXError("mcpServers.dbx.env 缺少 DBX_MCP_SCOPE_CONNECTION_IDS（禁止无 scope 启动）")
        if env_cfg.get("DBX_MCP_ALLOW_WRITES", "0") != "0":
            raise DBXError("mcpServers.dbx.env 必须 DBX_MCP_ALLOW_WRITES=0（只读）")
        if env_cfg.get("DBX_DATA_DIR"):
            raise DBXError("禁止通过 DBX_DATA_DIR 指向其他 dbx 数据目录")
        env = os.environ.copy()
        env.update(env_cfg)
        args = [cfg["command"], *(cfg.get("args") or [])]
        self.proc = subprocess.Popen(
            args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
            text=True, encoding="utf-8", errors="replace", bufsize=1, env=env,
        )
        self._q = queue.Queue()
        threading.Thread(target=self._pump_stdout, daemon=True).start()
        threading.Thread(target=self._pump_stderr, daemon=True).start()
        if not self._atexit:
            atexit.register(self.close)
            self._atexit = True
        self._request("initialize", {
            "protocolVersion": "2024-11-05",
            "capabilities": {},
            "clientInfo": {"name": "icis-policy-copilot", "version": "0.8.1"},
        }, timeout=20)
        self._send({"jsonrpc": "2.0", "method": "notifications/initialized"})

    def _pump_stdout(self) -> None:
        assert self.proc and self.proc.stdout
        for line in self.proc.stdout:
            if self._q is not None:
                self._q.put(line)

    def _pump_stderr(self) -> None:
        assert self.proc and self.proc.stderr
        for line in self.proc.stderr:
            self._stderr_tail.append(line.rstrip())

    def _send(self, payload: dict) -> None:
        if self.proc is None or self.proc.stdin is None or self.proc.poll() is not None:
            raise DBXError("dbx-mcp 进程未运行")
        self.proc.stdin.write(json.dumps(payload, ensure_ascii=False) + "\n")
        self.proc.stdin.flush()

    def _request(self, method: str, params: dict, timeout: float = 60) -> dict:
        if self.proc is None or self.proc.poll() is not None:
            self._start()
        with self._lock:
            req_id = self._next_id
            self._next_id += 1
            self._send({"jsonrpc": "2.0", "id": req_id, "method": method, "params": params})
            deadline = time.monotonic() + timeout
            assert self._q is not None
            while True:
                remaining = deadline - time.monotonic()
                if remaining <= 0:
                    err = " | ".join(self._stderr_tail)[-600:]
                    raise DBXError(f"dbx-mcp {method} 超时 {timeout}s；stderr: {err}")
                try:
                    line = self._q.get(timeout=min(remaining, 1.0))
                except queue.Empty:
                    if self.proc.poll() is not None:
                        raise DBXError(f"dbx-mcp 已退出 ({self.proc.returncode})")
                    continue
                line = line.strip()
                if not line.startswith("{"):
                    continue
                try:
                    msg = json.loads(line)
                except json.JSONDecodeError:
                    continue
                if msg.get("id") != req_id:
                    continue
                if "error" in msg:
                    raise DBXError(f"dbx-mcp {method} 错误: {json.dumps(msg['error'], ensure_ascii=False)}")
                return msg.get("result") or {}

    def call_tool(self, name: str, arguments: dict, timeout: float = 60) -> dict:
        result = self._request("tools/call", {"name": name, "arguments": arguments}, timeout=timeout)
        if result.get("isError"):
            text = "\n".join(c.get("text", "") for c in result.get("content", [])
                             if isinstance(c, dict) and c.get("type") == "text")
            raise DBXError(text.strip() or f"DBX 工具 {name} 返回错误")
        return result

    def close(self) -> None:
        proc, self.proc = self.proc, None
        if proc is None:
            return
        try:
            if proc.stdin:
                proc.stdin.close()
        except Exception:
            pass
        try:
            proc.terminate()
            proc.wait(timeout=3)
        except Exception:
            try:
                proc.kill()
            except Exception:
                pass

    def query(self, connection_id: str, database: str, sql: str,
              timeout_s: float = 60, max_rows: int = 1000) -> list[dict]:
        """执行单条只读 SQL，返回 list[dict]（键名小写）。"""
        secs = int(max(1, min(3600, round(timeout_s or 60))))
        args = {
            "connection_id": connection_id,
            "database": database,
            "sql": sql,
            "max_rows": max(1, min(1000, int(max_rows))),
            "timeout_secs": secs,
        }
        result = self.call_tool(self.query_tool, args, timeout=secs + 30)
        structured = result.get("structuredContent")
        text = "\n".join(c.get("text", "") for c in (result.get("content") or [])
                         if isinstance(c, dict) and c.get("type") == "text")
        if structured:
            if _truncated(structured):
                raise DBXError("DBX 查询结果被截断（truncated=true）；缩小查询范围或分页后再执行")
            table = _find_table(structured)
            if table is not None:
                return _rows_to_dicts(*table)
        rows = _parse_markdown_table(text)
        if rows is not None:
            return rows
        keys = list(structured.keys()) if isinstance(structured, dict) else type(structured).__name__
        raise DBXError(f"无法解析 DBX 查询结果（structured={keys}，text={text[:200]!r}）")


def _truncated(obj: Any) -> bool:
    if isinstance(obj, dict):
        for key in ("truncated", "rowsTruncated", "rows_truncated", "hasMore", "has_more"):
            if obj.get(key) is True:
                return True
        return any(_truncated(v) for v in obj.values() if isinstance(v, (dict, list)))
    if isinstance(obj, list):
        return any(_truncated(v) for v in obj if isinstance(v, (dict, list)))
    return False


def _column_names(columns: Any) -> list[str]:
    if not isinstance(columns, list):
        return []
    names: list[str] = []
    for col in columns:
        if isinstance(col, str):
            names.append(col)
        elif isinstance(col, dict):
            for key in ("name", "column_name", "column", "key", "label", "field"):
                if col.get(key) is not None:
                    names.append(str(col[key]))
                    break
    return names


def _find_table(obj: Any) -> tuple[Any, Any] | None:
    """在 structuredContent 里找 (columns, rows)，兼容几层包装。"""
    if isinstance(obj, dict):
        for rk in ("rows", "data", "records", "results"):
            rows = obj.get(rk)
            if isinstance(rows, list):
                cols = obj.get("columns") or obj.get("fields") or \
                    obj.get("columnNames") or obj.get("column_names") or obj.get("headers")
                return cols, rows
        for value in obj.values():
            if isinstance(value, (dict, list)):
                found = _find_table(value)
                if found is not None:
                    return found
    elif isinstance(obj, list) and obj and all(isinstance(x, dict) for x in obj):
        return None, obj
    return None


def _rows_to_dicts(columns: Any, rows: list) -> list[dict]:
    cols = _column_names(columns) or ([columns] if isinstance(columns, str) else [])
    out: list[dict] = []
    for row in rows:
        if isinstance(row, dict):
            out.append({str(k).lower(): v for k, v in row.items()})
            continue
        if isinstance(row, (list, tuple)) and cols:
            out.append({cols[i].lower(): (row[i] if i < len(row) else None)
                        for i in range(len(cols))})
            continue
        raise DBXError(f"DBX 返回行结构无法识别: {type(row).__name__}")
    return out


def _split_md_row(line: str) -> list[str]:
    body = line.strip()
    if body.startswith("|"):
        body = body[1:]
    if body.endswith("|"):
        body = body[:-1]
    cells, cur, i = [], [], 0
    while i < len(body):
        ch = body[i]
        if ch == "\\" and i + 1 < len(body) and body[i + 1] == "|":
            cur.append("|")
            i += 2
            continue
        if ch == "|":
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(ch)
        i += 1
    cells.append("".join(cur).strip())
    return cells


def _parse_markdown_table(text: str) -> list[dict] | None:
    lines = text.splitlines()
    sep = re.compile(r"^\s*\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?\s*$")
    for start in range(len(lines) - 1):
        if not lines[start].lstrip().startswith("|"):
            continue
        header = _split_md_row(lines[start])
        if not header:
            continue
        if not sep.match(lines[start + 1]):
            continue
        keys = [h.lower() for h in header]
        rows: list[dict] = []
        for line in lines[start + 2:]:
            if not line.lstrip().startswith("|"):
                break
            cells = _split_md_row(line)
            if not cells:
                continue
            rows.append({keys[i] if i < len(keys) else f"col{i}":
                         (cells[i] if i < len(cells) else None)
                         for i in range(len(keys))})
        return rows
    return None
