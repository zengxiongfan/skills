#!/usr/bin/env python3
"""dbx-onboard helper: inspect DBX connections, validate scope, render configs, verify.

Reads DBX's local sqlite in read-only mode. Never reads connection_secrets or passwords,
and never modifies DBX settings.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sqlite3
import subprocess
import sys
import threading
import time
from pathlib import Path

DEFAULT_DBX_DB = Path(os.environ.get("APPDATA", Path.home() / "AppData/Roaming")) / "com.dbx.app" / "dbx.db"
DEFAULT_COMMAND = r"C:\Users\zengx\.dbx\bin\dbx-mcp.exe"
UUID_RE = re.compile(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}")

EMPTY_INPUT_TEMPLATE = """缺少 DBX 初始化信息，先不生成任何配置。请按下面模板补充（密码不用填，留在 DBX 即可）：

## 1. 项目
- 项目名：
- 项目根目录：

## 2. 系统 / 代码目录
| 系统/模块 | 代码目录（相对项目根） | 说明 |
|---|---|---|
|  |  |  |

## 3. 环境 / 分支 / DBX 连接 / schema
| 系统 | 环境 | 代码分支 | DBX 连接名或连接 ID | schema / 库 |
|---|---|---|---|---|
| 示例：出单 | SIT | master | 招商信诺-个险-出单-SIT | ICIS_PRD |

## 4. 本次初始化范围
- 客户端：ZCode / Claude Code / Codex（默认全部）
- 本次要接入的环境：
- 只读：是（固定）
- 是否生成知识库骨架：是 / 否
"""


def load_dbx(db_path: Path):
    if not db_path.exists():
        raise SystemExit(f"DBX 数据库不存在: {db_path}")
    con = sqlite3.connect(f"file:{db_path.as_posix()}?mode=ro", uri=True)
    try:
        settings_row = con.execute("select settings_json from app_settings where id=1").fetchone()
        settings = json.loads(settings_row[0]) if settings_row else {}
        gp = settings.get("mcp_global_policy") or {}
        policies = {c.get("connectionId"): c for c in gp.get("connectionPolicies") or []}
        ap = settings.get("mcp_access_policy") or {}
        default_access = ap.get("defaultAccess")
        access_rules = {}
        for rule in ap.get("rules") or []:
            target = rule.get("target") or {}
            if target.get("kind") == "connection":
                access_rules.setdefault(target.get("id"), []).append(rule)

        result = []
        for cid, cj in con.execute("select id, config_json from connections order by rowid"):
            c = json.loads(cj)
            policy = policies.get(cid)
            rules = access_rules.get(cid, [])
            access = None
            if rules:
                access = rules[0].get("access")
            if not access:
                access = default_access
            result.append({
                "id": cid,
                "name": c.get("name", ""),
                "type": c.get("db_type", ""),
                "host": c.get("host", ""),
                "port": c.get("port", ""),
                "database": c.get("database"),
                "username": c.get("username", ""),
                "readOnly": bool(policy.get("readOnly")) if policy else False,
                "allowedDatabases": list((policy or {}).get("allowedDatabases") or []),
                "access": access,
                "hasPolicy": policy is not None,
            })
        return result
    finally:
        con.close()


def resolve_connections(all_conns, tokens):
    resolved, errors = [], []
    seen = set()
    for token in tokens:
        token = token.strip()
        if not token:
            continue
        matches = [c for c in all_conns if c["id"] == token or c["name"] == token]
        if not matches:
            errors.append(f"找不到 DBX 连接: {token}")
            continue
        if len(matches) > 1:
            errors.append(f"连接名不唯一，请改用连接 ID: {token}")
            continue
        c = matches[0]
        if c["id"] in seen:
            errors.append(f"连接重复: {c['name']} ({c['id']})")
            continue
        seen.add(c["id"])
        resolved.append(c)
    return resolved, errors


def validate_connection(c):
    errs = []
    if not c["hasPolicy"]:
        errs.append("缺少 per-connection 策略")
    if not c["readOnly"]:
        errs.append("readOnly 不是 true")
    if not c["allowedDatabases"]:
        errs.append("allowedDatabases 为空")
    if c["access"] != "read":
        errs.append(f"访问级别不是 Read（当前 {c['access']}）")
    return errs


def print_table(connections):
    print("| 连接名 | 连接 ID | 类型 | 地址 | 库 | 账号 | readOnly | allowedDatabases | access |")
    print("|---|---|---|---|---|---|---|---|---|")
    for c in connections:
        host = f"{c['host']}:{c['port']}" if c["host"] else ""
        print(f"| {c['name']} | `{c['id']}` | {c['type']} | {host} | {c['database'] or ''} | {c['username']} | {c['readOnly']} | {', '.join(c['allowedDatabases'])} | {c['access']} |")


def print_scope(resolved):
    print("\nDBX_MCP_SCOPE_CONNECTION_IDS:")
    print(",".join(c["id"] for c in resolved))


def cmd_discover(args):
    conns = load_dbx(Path(args.dbx_db))
    if args.filter:
        needle = args.filter.lower()
        conns = [c for c in conns if needle in c["name"].lower() or needle in c["id"].lower()]
    if args.json:
        print(json.dumps(conns, ensure_ascii=False, indent=2))
    else:
        print_table(conns)
        print(f"\n共 {len(conns)} 个连接（未读取密码/密钥）")
    return 0


def cmd_plan(args):
    if not args.connections:
        print(EMPTY_INPUT_TEMPLATE)
        return 2
    all_conns = load_dbx(Path(args.dbx_db))
    tokens = [x for x in args.connections.split(",") if x.strip()]
    resolved, errors = resolve_connections(all_conns, tokens)
    print("| 连接名 | 连接 ID | allowedDatabases | readOnly | access | 结果 |")
    print("|---|---|---|---|---|---|")
    for c in resolved:
        errs = validate_connection(c)
        print(f"| {c['name']} | `{c['id']}` | {', '.join(c['allowedDatabases'])} | {c['readOnly']} | {c['access']} | {'✅' if not errs else '❌ ' + '; '.join(errs)} |")
        for e in errs:
            errors.append(f"{c['name']}: {e}")
    if errors:
        print("\n无法继续，请先处理以下问题：")
        for e in errors:
            print(f"- {e}")
        return 1
    print_scope(resolved)
    print("\n请确认以上 scope 后，再执行 render。")
    return 0


def _write_json(path: Path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def _load_json(path: Path):
    if not path.exists():
        return {}
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        raise SystemExit(f"无法解析 {path}: {exc}")
    return data if isinstance(data, dict) else {}


def _codex_block(scope: str, command: str):
    cmd = command.replace("'", "''")
    return (
        "[mcp_servers.dbx]\n"
        f"command = '{cmd}'\n"
        "args = []\n"
        "startup_timeout_sec = 60\n\n"
        "[mcp_servers.dbx.env]\n"
        f'DBX_MCP_SCOPE_CONNECTION_IDS = "{scope}"\n'
        'DBX_MCP_ALLOW_WRITES = "0"\n'
    )


def _update_codex_toml(path: Path, block: str):
    text = path.read_text(encoding="utf-8") if path.exists() else ""
    pattern = re.compile(r"(?ms)^\[mcp_servers\.dbx(?:\.env)?\]\s*\n.*?(?=^\[|\Z)")
    text = pattern.sub("", text).rstrip()
    if text:
        text += "\n\n"
    text += block
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def _add_codex_trust(project_root: Path, dry_run: bool):
    cfg = Path.home() / ".codex" / "config.toml"
    text = cfg.read_text(encoding="utf-8") if cfg.exists() else ""
    key = str(project_root.resolve()).replace("/", "\\").lower()
    if re.search(r"(?mi)^\[projects\.['\"].*?['\"]\]\s*$", text):
        for line in text.splitlines():
            if line.strip().startswith("[projects.") and key in line.lower():
                print(f"Codex trust 已存在: {line.strip()}")
                return
    entry = f"[projects.'{key}']\ntrust_level = \"trusted\"\n"
    if dry_run:
        print(f"[dry-run] 将向 {cfg} 追加 Codex trust:\n{entry}")
        return
    text = text.rstrip() + ("\n\n" if text.strip() else "") + entry
    cfg.parent.mkdir(parents=True, exist_ok=True)
    cfg.write_text(text, encoding="utf-8")
    print(f"已添加 Codex trust: {key}")


def cmd_render(args):
    root = Path(args.project_root).resolve()
    if not root.exists():
        raise SystemExit(f"项目根目录不存在: {root}")
    all_conns = load_dbx(Path(args.dbx_db))
    tokens = [x for x in (args.connections or "").split(",") if x.strip()]
    if not tokens:
        print(EMPTY_INPUT_TEMPLATE)
        return 2
    resolved, errors = resolve_connections(all_conns, tokens)
    for c in resolved:
        for e in validate_connection(c):
            errors.append(f"{c['name']}: {e}")
    if errors:
        print("无法生成配置，请先处理：")
        for e in errors:
            print(f"- {e}")
        return 1

    scope = ",".join(c["id"] for c in resolved)
    command = args.command or DEFAULT_COMMAND
    env = {"DBX_MCP_SCOPE_CONNECTION_IDS": scope, "DBX_MCP_ALLOW_WRITES": "0"}

    mcp_path = root / ".mcp.json"
    zcode_path = root / ".zcode" / "config.json"
    codex_path = root / ".codex" / "config.toml"

    mcp = _load_json(mcp_path)
    mcp.setdefault("mcpServers", {})["dbx"] = {"command": command, "args": [], "env": dict(env)}

    zcode = _load_json(zcode_path)
    zcode.setdefault("mcp", {}).setdefault("servers", {})["dbx"] = {
        "type": "stdio", "command": command, "args": [], "env": dict(env)
    }

    block = _codex_block(scope, command)

    if args.dry_run:
        print(f"[dry-run] {mcp_path}:\n" + json.dumps(mcp, ensure_ascii=False, indent=2))
        print(f"[dry-run] {zcode_path}:\n" + json.dumps(zcode, ensure_ascii=False, indent=2))
        print(f"[dry-run] {codex_path}:\n" + block)
    else:
        _write_json(mcp_path, mcp)
        _write_json(zcode_path, zcode)
        _update_codex_toml(codex_path, block)
        print(f"已写入: {mcp_path}")
        print(f"已写入: {zcode_path}")
        print(f"已写入: {codex_path}")

    if args.claude_server_approval:
        p = root / ".claude" / "settings.local.json"
        s = _load_json(p)
        servers = s.setdefault("enabledMcpjsonServers", [])
        if "dbx" not in servers:
            servers.append("dbx")
        if args.dry_run:
            print(f"[dry-run] {p}: {json.dumps(s, ensure_ascii=False)}")
        else:
            _write_json(p, s)
            print(f"已写入: {p}")

    if args.trust_codex:
        _add_codex_trust(root, args.dry_run)

    if args.git_exclude and (root / ".git").exists():
        exclude = root / ".git" / "info" / "exclude"
        lines = [".mcp.json", ".zcode/", ".codex/", ".claude/settings.local.json"]
        existing = exclude.read_text(encoding="utf-8") if exclude.exists() else ""
        missing = [x for x in lines if x not in existing.splitlines()]
        if missing:
            if args.dry_run:
                print(f"[dry-run] 将向 {exclude} 追加: {', '.join(missing)}")
            else:
                exclude.parent.mkdir(parents=True, exist_ok=True)
                with exclude.open("a", encoding="utf-8") as f:
                    if existing and not existing.endswith("\n"):
                        f.write("\n")
                    f.write("\n# Local AI tool configs (machine-specific DBX connection IDs)\n")
                    for x in missing:
                        f.write(x + "\n")
                print(f"已更新: {exclude}")

    print_scope(resolved)
    return 0


def _read_scope_from_configs(root: Path):
    result = {}
    mcp = _load_json(root / ".mcp.json")
    result["claude"] = (mcp.get("mcpServers", {}).get("dbx", {}).get("env", {}).get("DBX_MCP_SCOPE_CONNECTION_IDS"), mcp.get("mcpServers", {}).get("dbx", {}).get("env", {}).get("DBX_MCP_ALLOW_WRITES"), mcp.get("mcpServers", {}).get("dbx", {}).get("command"))
    zcode = _load_json(root / ".zcode" / "config.json")
    z = zcode.get("mcp", {}).get("servers", {}).get("dbx", {}).get("env", {})
    result["zcode"] = (z.get("DBX_MCP_SCOPE_CONNECTION_IDS"), z.get("DBX_MCP_ALLOW_WRITES"), zcode.get("mcp", {}).get("servers", {}).get("dbx", {}).get("command"))
    codex_path = root / ".codex" / "config.toml"
    try:
        import tomllib
        with codex_path.open("rb") as f:
            codex = tomllib.load(f)
        c = codex.get("mcp_servers", {}).get("dbx", {})
        ce = c.get("env", {})
        result["codex"] = (ce.get("DBX_MCP_SCOPE_CONNECTION_IDS"), ce.get("DBX_MCP_ALLOW_WRITES"), c.get("command"))
    except Exception as exc:
        result["codex"] = (None, None, f"配置读取失败: {exc}")
    return result


def _mcp_list_connections(command: str, env_values: dict):
    env = os.environ.copy()
    env.update({k: str(v) for k, v in env_values.items() if v is not None})
    p = subprocess.Popen([command], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         text=True, encoding="utf-8", errors="replace", env=env, bufsize=1)
    lines = []
    t = threading.Thread(target=lambda: [lines.append(line) for line in p.stdout], daemon=True)
    t.start()

    def send(obj):
        p.stdin.write(json.dumps(obj, ensure_ascii=False) + "\n")
        p.stdin.flush()

    send({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "dbx-onboard-verify", "version": "0"}}})
    send({"jsonrpc": "2.0", "method": "notifications/initialized"})
    time.sleep(1.0)
    send({"jsonrpc": "2.0", "id": 2, "method": "tools/call", "params": {"name": "dbx_list_connections", "arguments": {}}})
    end = time.time() + 25
    while time.time() < end:
        time.sleep(0.3)
        if any(l.strip().startswith("{") and json.loads(l).get("id") == 2 for l in lines):
            break
    p.terminate()
    try:
        p.wait(3)
    except Exception:
        p.kill()
    for line in lines:
        if not line.strip().startswith("{"):
            continue
        try:
            obj = json.loads(line)
        except Exception:
            continue
        if obj.get("id") == 2:
            if "error" in obj:
                return None, json.dumps(obj["error"], ensure_ascii=False)
            r = obj.get("result", {})
            text = "\n".join(c.get("text", "") for c in r.get("content", []) if c.get("type") == "text")
            return set(UUID_RE.findall(text)), text
    return None, "no response from dbx-mcp"


def cmd_verify(args):
    root = Path(args.project_root).resolve()
    cfg = _read_scope_from_configs(root)
    ok = True
    ids = {}
    print("=== 配置检查 ===")
    for name, (scope, allow, command) in cfg.items():
        if scope is None:
            print(f"- {name}: 缺少 DBX_MCP_SCOPE_CONNECTION_IDS")
            ok = False
            continue
        values = [x for x in scope.split(",") if x]
        ids[name] = values
        print(f"- {name}: {len(values)} 个 ID, ALLOW_WRITES={allow}, command={command}")
        if not values:
            ok = False
        if allow != "0":
            ok = False
            print(f"  ! {name} DBX_MCP_ALLOW_WRITES 应为 0")
        if len(values) != len(set(values)):
            ok = False
            print(f"  ! {name} scope 有重复 ID")
    if len(ids) == 3:
        base = set(ids["claude"])
        for name, values in ids.items():
            if set(values) != base:
                ok = False
                print(f"  ! {name} scope 与 claude 不一致")
    if not ok:
        print("\n结果: FAIL")
        return 1

    if not args.skip_mcp:
        command = cfg["claude"][2] or cfg["codex"][2] or DEFAULT_COMMAND
        env_values = {"DBX_MCP_SCOPE_CONNECTION_IDS": ",".join(ids["claude"]), "DBX_MCP_ALLOW_WRITES": "0"}
        got, raw = _mcp_list_connections(command, env_values)
        print("=== dbx-mcp scope 检查 ===")
        if got is None:
            print(f"- dbx-mcp 调用失败: {raw[:300]}")
            print("\n结果: FAIL")
            return 1
        expected = set(ids["claude"])
        print(f"- 期望连接: {len(expected)} 个")
        print(f"- 实际返回: {len(got)} 个")
        if got != expected:
            print(f"  ! 缺失: {sorted(expected - got)}")
            print(f"  ! 多余: {sorted(got - expected)}")
            print("\n结果: FAIL")
            return 1
        print("- 连接 ID 集合一致")
    print("\n结果: PASS")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="DBX onboarding helper (read-only DBX inspection; no secrets)")
    parser.add_argument("--dbx-db", default=str(DEFAULT_DBX_DB), help="DBX sqlite path")
    sub = parser.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("discover", help="list DBX connections and policies")
    p.add_argument("--json", action="store_true")
    p.add_argument("--filter", default="")
    p.set_defaults(func=cmd_discover)

    p = sub.add_parser("plan", help="validate requested connections and print scope")
    p.add_argument("--connections", default="", help="comma-separated connection names or IDs")
    p.set_defaults(func=cmd_plan)

    p = sub.add_parser("render", help="write .mcp.json / .zcode/config.json / .codex/config.toml")
    p.add_argument("--project-root", required=True)
    p.add_argument("--connections", required=True)
    p.add_argument("--command", default=DEFAULT_COMMAND)
    p.add_argument("--dry-run", action="store_true")
    p.add_argument("--trust-codex", action="store_true")
    p.add_argument("--claude-server-approval", action="store_true")
    p.add_argument("--git-exclude", action="store_true")
    p.set_defaults(func=cmd_render)

    p = sub.add_parser("verify", help="validate three configs and dbx-mcp scope")
    p.add_argument("--project-root", required=True)
    p.add_argument("--skip-mcp", action="store_true")
    p.set_defaults(func=cmd_verify)

    args = parser.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
