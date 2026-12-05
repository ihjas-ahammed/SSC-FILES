#!/usr/bin/env python3
"""Optima MCP gateway: one PC, Streamable HTTP MCP at /mcp, visible agent sessions.

Standard library only. Config and state live in ~/.config/optima-mcp.
"""
import base64
import hashlib
import hmac
import json
import os
import re
import shlex
import socket
import sqlite3
import subprocess
import sys
import threading
import time
import uuid
from datetime import datetime, timezone
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

VERSION = "2.5.0"
SUPPORTED = ["2025-11-25", "2025-06-18", "2025-03-26"]
HOME = Path.home().resolve()
CFG = HOME / ".config" / "optima-mcp"
TOKEN_FILE = CFG / "token"
STATE_FILE = CFG / "sessions.json"
VNC_TOKENS = CFG / "vnc-tokens"
SESS_DIR = CFG / "sessions"
TMUX_CONF = CFG / "tmux.conf"
PC = os.environ.get("OPTIMA_PC_NAME") or socket.gethostname().split(".")[0]
PORT = int(os.environ.get("OPTIMA_MCP_PORT", "8765"))
TMUX = ["tmux", "-L", "optima", "-f", str(TMUX_CONF)]
DISPLAY_START = 10
GEOMETRY = "1280x800"
MAX_UPLOAD = 10 * 1024 * 1024
IDLE_AFTER = 6.0
DEFAULT_CLAUDE_MODEL = "haiku"
# Default model per agent. gpt-6.1-terra is rejected for this ChatGPT account; gpt-5.6-terra is the nearest real Terra model.
DEFAULT_MODELS = {"claude": "haiku", "codex": "gpt-5.6-terra", "antigravity": "gemini-3.8-flash-medium"}
QUESTION_TIMEOUT = 60
AUTO_ANSWER_TEXT = "Do what's best."
ACCOUNTS_FILE = CFG / "accounts.json"
ACC_DIR = CFG / "accounts"

FILES_ROOT = Path(os.environ.get("OPTIMA_FILES_ROOT", str(HOME / "optima-files"))).resolve()
BLOCKED = [TOKEN_FILE, HOME / ".ssh", HOME / ".gnupg", VNC_TOKENS]

# Per-agent slash commands for model switching and usage/status.
SLASH = {
    "claude": {"model": "/model {m}", "usage": "/usage"},
    "codex": {"model": "/model", "usage": "/status"},
    "antigravity": {"model": "/model", "usage": "/usage"},
}

lock = threading.RLock()
sessions = {}   # id -> dict (persisted)
live = {}       # id -> {"hash":..., "changed":...} (memory only)


# ---------------------------------------------------------------- state
def save_state():
    with lock:
        tmp = STATE_FILE.with_suffix(".tmp")
        tmp.write_text(json.dumps(sessions, indent=2))
        os.chmod(tmp, 0o600)
        tmp.replace(STATE_FILE)


def load_state():
    if STATE_FILE.exists():
        try:
            sessions.update(json.loads(STATE_FILE.read_text()))
        except Exception:
            pass


def sh(cmd, timeout=20, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, timeout=timeout, **kw)


def tmux(*args, timeout=15):
    return sh(TMUX + list(args), timeout=timeout)


def tmux_alive(name):
    return tmux("has-session", "-t", name).returncode == 0


def pid_alive(pid):
    try:
        os.kill(pid, 0)
        return True
    except Exception:
        return False


def tunnel_url(kind):
    try:
        return (CFG / f"tunnel-{kind}.url").read_text().strip() or None
    except Exception:
        return None


# ------------------------------------------------------------- file scope
def safe_path(p):
    path = Path(os.path.expanduser(p))
    if not path.is_absolute():
        path = HOME / path
    real = Path(os.path.realpath(path))
    if real != HOME and HOME not in real.parents:
        raise ValueError(f"path outside home directory: {p}")
    for b in BLOCKED:
        b = Path(os.path.realpath(b))
        if real == b or b in real.parents:
            raise ValueError(f"path is blocked: {p}")
    return real


# ----------------------------------------------------------------- agents
def which(b):
    for d in os.environ.get("PATH", "").split(":"):
        p = Path(d) / b
        if p.is_file() and os.access(p, os.X_OK):
            return str(p)
    return None


def agent_info():
    out = {}
    for name, binary in (("claude", "claude"), ("codex", "codex"), ("antigravity", "agy")):
        path = which(binary)
        d = {"installed": bool(path), "binary": path, "status": "ready" if path else "missing"}
        if path:
            try:
                d["version"] = sh([binary, "--version"], timeout=15).stdout.strip().splitlines()[0]
            except Exception as e:
                d["version"] = f"error: {e}"
        if name == "claude":
            d["default_model"] = DEFAULT_MODELS["claude"]
            d["permissions"] = "bypass (--dangerously-skip-permissions)"
        elif name == "codex" and path:
            try:
                r = sh(["codex", "login", "status"], timeout=20)
                txt = (r.stdout + r.stderr).strip().splitlines()
                d["login"] = txt[0] if txt else ""
                d["status"] = "ready" if "Logged in" in (r.stdout + r.stderr) else "needs login"
            except Exception as e:
                d["status"] = f"error: {e}"
        elif name == "antigravity":
            d["note"] = "agy is a terminal agent, so it runs in tmux like the others"
        d.setdefault("default_model", DEFAULT_MODELS[name])
        d["default_account"] = accounts.get(name, {}).get("default", "default")
        d["switch_model"] = "start_session model=... or session_model"
        d["usage"] = "session_usage"
        out[name] = d
    return out


def agent_command(agent, taskfile, model, login=False, resume_id=None, continue_last=False, has_task=True):
    t = shlex.quote(str(taskfile))
    m = shlex.quote(model or DEFAULT_MODELS[agent])
    if login:
        return {"claude": "claude auth login", "codex": "codex login", "antigravity": "agy"}[agent]
    if agent == "claude":
        # Task is sent after /rc, so no prompt on the command line.
        cmd = f"claude --dangerously-skip-permissions --model {m}"
        if resume_id:
            cmd += f" --resume {shlex.quote(resume_id)}"
        elif continue_last:
            cmd += " --continue"
        return cmd
    if agent == "codex":
        if resume_id:
            cmd = f"codex resume {shlex.quote(resume_id)} -s workspace-write -a on-request -m {m}"
        elif continue_last:
            cmd = f"codex resume --last -s workspace-write -a on-request -m {m}"
        else:
            cmd = f"codex -s workspace-write -a on-request -m {m}"
        return f'{cmd} "$(cat {t})"' if has_task else cmd
    if agent == "antigravity":
        cmd = f"agy --model {m}"
        if resume_id:
            cmd += f" --conversation {shlex.quote(resume_id)}"
        elif continue_last:
            cmd += " --continue"
        return f'{cmd} -i "$(cat {t})"' if has_task else cmd
    raise ValueError("agent must be claude, codex or antigravity")


# --------------------------------------------------------------- accounts
accounts = {}   # agent -> {"default": name, "accounts": [names]}


def load_accounts():
    base = {a: {"default": "default", "accounts": ["default"]} for a in DEFAULT_MODELS}
    if ACCOUNTS_FILE.exists():
        try:
            base.update(json.loads(ACCOUNTS_FILE.read_text()))
        except Exception:
            pass
    accounts.update(base)


def save_accounts():
    ACCOUNTS_FILE.write_text(json.dumps(accounts, indent=2))
    os.chmod(ACCOUNTS_FILE, 0o600)


def account_dir(agent, name):
    return ACC_DIR / agent / name


def account_env(agent, name):
    """Extra environment that points an agent at an isolated login. 'default' = the PC's own login."""
    if not name or name == "default":
        return {}
    d = str(account_dir(agent, name))
    return {"claude": {"CLAUDE_CONFIG_DIR": d}, "codex": {"CODEX_HOME": d}, "antigravity": {"HOME": d}}[agent]


def account_logged_in(agent, name):
    env = {**os.environ, **account_env(agent, name)}
    try:
        if agent == "claude":
            r = sh(["claude", "auth", "status"], timeout=20, env=env)
            return r.returncode == 0 and "false" not in r.stdout.lower().split("loggedin")[-1][:12]
        if agent == "codex":
            r = sh(["codex", "login", "status"], timeout=20, env=env)
            return "Logged in" in r.stdout + r.stderr
        root = Path(env.get("HOME", str(HOME))) / ".gemini"
        return any(root.rglob("antigravity-oauth-token")) if root.exists() else False
    except Exception:
        return False


# -------------------------------------------------------- native sessions
UUID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}", re.I)
_CLAUDE_NOISE_RE = re.compile(
    r"^\s*(?:<local-command-caveat>|<command-name>/(?:rc|remote-control|model|clear|compact|resume|usage|status|exit|quit)\b|"
    r"<local-command-stdout>|<system-reminder>)",
    re.S,
)
_CODEX_CTX_RE = re.compile(
    r"^\s*<(?:environment_context|permissions instructions|INSTRUCTIONS|user_instructions|skill|collaboration_mode|app-context)\b",
    re.S,
)


def _agent_data_root(agent, account="default"):
    env = account_env(agent, account)
    if agent == "claude":
        return Path(env["CLAUDE_CONFIG_DIR"]) if env else (HOME / ".claude")
    if agent == "codex":
        return Path(env["CODEX_HOME"]) if env else (HOME / ".codex")
    if agent == "antigravity":
        return (Path(env["HOME"]) if env else HOME) / ".gemini" / "antigravity-cli"
    raise ValueError("agent must be claude, codex or antigravity")


def _parse_ts(val, fallback=0.0):
    if val is None or val == "":
        ts = float(fallback or 0.0)
    elif isinstance(val, (int, float)):
        ts = float(val)
        if ts > 1e11:  # epoch milliseconds
            ts /= 1000.0
    else:
        s = str(val).strip()
        if s.isdigit():
            ts = float(s)
            if ts > 1e11:
                ts /= 1000.0
        else:
            try:
                norm = s.replace(" ", "T")
                if norm.endswith("Z"):
                    norm = norm[:-1] + "+00:00"
                # Python <= 3.10 compat / fractional digits guard
                norm = re.sub(r"(\.\d{6})\d+", r"\1", norm)
                dt = datetime.fromisoformat(norm)
                if dt.tzinfo is None:
                    dt = dt.replace(tzinfo=timezone.utc)
                ts = dt.timestamp()
            except Exception:
                ts = float(fallback or 0.0)
    if ts <= 0:
        return 0.0, ""
    iso = datetime.fromtimestamp(ts, tz=timezone.utc).astimezone().strftime("%Y-%m-%dT%H:%M:%S%z")
    return ts, iso


def _short_single_line(text_val, limit=120):
    s = re.sub(r"\s+", " ", (text_val or "").strip())
    if len(s) <= limit:
        return s
    return s[: limit - 1].rstrip() + "…"


def _sqlite_ro(path):
    wal = Path(str(path) + "-wal")
    use_immutable = not wal.exists() or wal.stat().st_size == 0
    if not use_immutable:
        try:
            con = sqlite3.connect(f"file:{path}?mode=ro", uri=True, timeout=1.0)
            con.execute("PRAGMA busy_timeout=500")
            con.execute("SELECT 1").fetchone()
            return con
        except Exception:
            pass
    con = sqlite3.connect(f"file:{path}?mode=ro&immutable=1", uri=True, timeout=1.0)
    return con


def _pb_fields(data):
    i, n = 0, len(data)
    out = []
    while i < n:
        tag, shift = 0, 0
        while i < n:
            b = data[i]
            i += 1
            tag |= (b & 0x7F) << shift
            if not (b & 0x80):
                break
            shift += 7
        fn, wt = tag >> 3, tag & 7
        if wt == 0:
            v, shift = 0, 0
            while i < n:
                b = data[i]
                i += 1
                v |= (b & 0x7F) << shift
                if not (b & 0x80):
                    break
                shift += 7
            out.append((fn, wt, v))
        elif wt == 1:
            if i + 8 > n:
                break
            out.append((fn, wt, data[i : i + 8]))
            i += 8
        elif wt == 5:
            if i + 4 > n:
                break
            out.append((fn, wt, data[i : i + 4]))
            i += 4
        elif wt == 2:
            ln, shift = 0, 0
            while i < n:
                b = data[i]
                i += 1
                ln |= (b & 0x7F) << shift
                if not (b & 0x80):
                    break
                shift += 7
            if ln < 0 or i + ln > n:
                break
            out.append((fn, wt, data[i : i + ln]))
            i += ln
        else:
            break
    return out


def _pb_text(blob, path):
    """Return all UTF-8 strings matching nested protobuf field path, e.g. (19, 2)."""
    nodes = [blob]
    for target in path[:-1]:
        nxt = []
        for node in nodes:
            for fn, wt, val in _pb_fields(node):
                if fn == target and wt == 2:
                    nxt.append(val)
        nodes = nxt
        if not nodes:
            return []
    last = path[-1]
    res = []
    for node in nodes:
        for fn, wt, val in _pb_fields(node):
            if fn == last and wt == 2:
                try:
                    s = val.decode("utf-8").strip()
                    if s:
                        res.append(s)
                except Exception:
                    pass
    return res


def _extract_claude_msg_text(content, include_tools=False):
    if isinstance(content, str):
        return content.strip(), []
    if not isinstance(content, list):
        return "", []
    parts, tools = [], []
    for item in content:
        if not isinstance(item, dict):
            continue
        t = item.get("type")
        if t == "text":
            txt = (item.get("text") or "").strip()
            if txt and not _CLAUDE_NOISE_RE.match(txt):
                parts.append(txt)
        elif t == "tool_use" and include_tools:
            name = item.get("name") or "Tool"
            inp = item.get("input") or {}
            arg = ""
            if isinstance(inp, dict):
                for key in ("command", "file_path", "path", "pattern", "query", "url"):
                    v = inp.get(key)
                    if isinstance(v, str) and v.strip():
                        arg = _short_single_line(v, 90)
                        break
                if not arg:
                    for v in inp.values():
                        if isinstance(v, str) and v.strip():
                            arg = _short_single_line(v, 90)
                            break
            tools.append(f"{name}({arg})" if arg else name)
    return "\n\n".join(parts).strip(), tools


def _claude_sessions(account="default", query="", workdir_filter=None):
    root = _agent_data_root("claude", account)
    proj_dir = root / "projects"
    hist_map = {}  # sessionId -> {"first": str, "last": str, "project": str, "ts": float}
    hf = root / "history.jsonl"
    if hf.exists():
        try:
            with hf.open("r", encoding="utf-8", errors="replace") as fh:
                for line in fh:
                    if not line.strip():
                        continue
                    try:
                        d = json.loads(line)
                    except Exception:
                        continue
                    sid = d.get("sessionId")
                    if not sid:
                        continue
                    disp = (d.get("display") or "").strip()
                    ts, _ = _parse_ts(d.get("timestamp"))
                    cur = hist_map.setdefault(sid, {"first": "", "last": "", "project": "", "ts": 0.0})
                    if d.get("project") and not cur["project"]:
                        cur["project"] = d["project"]
                    if ts >= cur["ts"]:
                        cur["ts"] = ts
                    if disp and not disp.startswith("/"):
                        if not cur["first"]:
                            cur["first"] = disp
                        cur["last"] = disp
        except Exception:
            pass

    out = []
    if not proj_dir.exists():
        return out
    q = (query or "").strip().lower()
    wf = os.path.realpath(os.path.expanduser(workdir_filter)) if workdir_filter else None
    for f in proj_dir.glob("*/*.jsonl"):
        if not UUID_RE.fullmatch(f.stem):
            continue
        nid = f.stem
        try:
            st = f.stat()
        except OSError:
            continue
        if st.st_size < 40:
            continue
        hm = hist_map.get(nid, {})
        wd = hm.get("project", "")
        title = hm.get("first", "")
        preview = hm.get("last", "") or title
        ts = max(hm.get("ts", 0.0), st.st_mtime)
        if not wd or not title:
            try:
                with f.open("r", encoding="utf-8", errors="replace") as fh:
                    for _ in range(40):
                        line = fh.readline()
                        if not line:
                            break
                        try:
                            d = json.loads(line)
                        except Exception:
                            continue
                        if not wd and d.get("cwd"):
                            wd = d["cwd"]
                        if not title and d.get("type") == "user":
                            txt, _ = _extract_claude_msg_text((d.get("message") or {}).get("content"))
                            if txt and not _CLAUDE_NOISE_RE.match(txt) and not txt.startswith("/"):
                                title = _short_single_line(txt, 90)
                                preview = preview or _short_single_line(txt, 140)
                        if wd and title:
                            break
            except Exception:
                pass
        if wf and wd and os.path.realpath(wd) != wf and not os.path.realpath(wd).startswith(wf + os.sep):
            continue
        if q:
            hay = f"{title}\n{preview}\n{wd}\n{nid}".lower()
            if q not in hay:
                continue
        _, iso = _parse_ts(ts)
        out.append({
            "native_id": nid,
            "agent": "claude",
            "account": account,
            "title": _short_single_line(title or Path(wd or nid).name or nid, 90),
            "preview": _short_single_line(preview or title, 140),
            "workdir": wd or str(HOME),
            "updated_ts": ts,
            "updated_at": iso,
        })
    return out


def _codex_sessions(account="default", query="", workdir_filter=None):
    root = _agent_data_root("codex", account)
    sdir = root / "sessions"
    idx_map = {}
    idx_file = root / "session_index.jsonl"
    if idx_file.exists():
        try:
            with idx_file.open("r", encoding="utf-8", errors="replace") as fh:
                for line in fh:
                    if not line.strip():
                        continue
                    try:
                        d = json.loads(line)
                        if d.get("id"):
                            idx_map[d["id"]] = d
                    except Exception:
                        continue
        except Exception:
            pass
    out = []
    if not sdir.exists():
        return out
    q = (query or "").strip().lower()
    wf = os.path.realpath(os.path.expanduser(workdir_filter)) if workdir_filter else None
    for f in sdir.glob("*/*/*/*.jsonl"):
        m = UUID_RE.search(f.stem)
        if not m:
            continue
        nid = m.group(0)
        try:
            st = f.stat()
        except OSError:
            continue
        meta = idx_map.get(nid, {})
        wd = ""
        title = (meta.get("thread_name") or "").strip()
        preview = ""
        model = ""
        ts_val = meta.get("updated_at")
        try:
            with f.open("r", encoding="utf-8", errors="replace") as fh:
                for _ in range(150):
                    line = fh.readline()
                    if not line:
                        break
                    try:
                        d = json.loads(line)
                    except Exception:
                        continue
                    t = d.get("type")
                    p = d.get("payload") or {}
                    if t == "session_meta":
                        wd = wd or (p.get("cwd") or "")
                        ts_val = ts_val or d.get("timestamp")
                    elif t == "turn_context" and not model:
                        model = p.get("model") or ""
                    elif t == "event_msg" and p.get("type") == "user_message" and not preview:
                        preview = (p.get("message") or "").strip()
                    elif t == "response_item" and p.get("type") == "message" and p.get("role") == "user" and not preview:
                        for c in p.get("content") or []:
                            if isinstance(c, dict) and c.get("text"):
                                cand = c["text"].strip()
                                if cand and not _CODEX_CTX_RE.match(cand):
                                    preview = cand
                                    break
                    if wd and (title or preview):
                        break
        except Exception:
            pass
        if wf and wd and os.path.realpath(wd) != wf and not os.path.realpath(wd).startswith(wf + os.sep):
            continue
        title_clean = _short_single_line(title or preview or Path(wd or nid).name, 90)
        prev_clean = _short_single_line(preview or title or "", 140)
        if q:
            hay = f"{title_clean}\n{prev_clean}\n{wd}\n{nid}".lower()
            if q not in hay:
                continue
        ts, iso = _parse_ts(ts_val, st.st_mtime)
        if st.st_mtime > ts:
            ts, iso = _parse_ts(st.st_mtime)
        out.append({
            "native_id": nid,
            "agent": "codex",
            "account": account,
            "title": title_clean,
            "preview": prev_clean,
            "workdir": wd or str(HOME),
            "model": model or None,
            "updated_ts": ts,
            "updated_at": iso,
        })
    return out


def _agy_sessions(account="default", query="", workdir_filter=None):
    root = _agent_data_root("antigravity", account)
    db_path = root / "conversation_summaries.db"
    if not db_path.exists():
        return []
    out = []
    q = (query or "").strip().lower()
    wf = os.path.realpath(os.path.expanduser(workdir_filter)) if workdir_filter else None
    con = None
    try:
        con = _sqlite_ro(db_path)
        fts_ids = None
        if q:
            try:
                rows_fts = con.execute(
                    "SELECT DISTINCT conversation_id FROM conversations_fts WHERE "
                    "lower(coalesce(title,'')) LIKE ? OR lower(coalesce(user_body,'')) LIKE ? "
                    "OR lower(coalesce(agent_body,'')) LIKE ?",
                    (f"%{q}%", f"%{q}%", f"%{q}%"),
                ).fetchall()
                fts_ids = {r[0] for r in rows_fts}
            except Exception:
                fts_ids = None
        rows = con.execute(
            "SELECT conversation_id, title, preview, step_count, last_modified_time, workspace_uris, status "
            "FROM conversation_summaries ORDER BY last_modified_time DESC LIMIT 300"
        ).fetchall()
        for cid, title, preview, steps, lmt, w_uris, status in rows:
            conv_db = root / "conversations" / f"{cid}.db"
            if not conv_db.exists():
                continue
            wd = ""
            if w_uris:
                try:
                    uris = json.loads(w_uris) if isinstance(w_uris, str) else w_uris
                    if isinstance(uris, list) and uris:
                        u = str(uris[0])
                        wd = u[7:] if u.startswith("file://") else u
                except Exception:
                    pass
            if wf and wd and os.path.realpath(wd) != wf and not os.path.realpath(wd).startswith(wf + os.sep):
                continue
            title_s = _short_single_line((title or preview or Path(wd or cid).name), 90)
            prev_s = _short_single_line((preview or title or ""), 140)
            if q:
                hay = f"{title_s}\n{prev_s}\n{wd}\n{cid}".lower()
                if q not in hay and (fts_ids is None or cid not in fts_ids):
                    continue
            ts, iso = _parse_ts(lmt)
            out.append({
                "native_id": cid,
                "agent": "antigravity",
                "account": account,
                "title": title_s,
                "preview": prev_s,
                "workdir": wd or str(HOME),
                "step_count": int(steps or 0),
                "updated_ts": ts,
                "updated_at": iso,
            })
    except Exception:
        pass
    finally:
        if con is not None:
            try:
                con.close()
            except Exception:
                pass
    return out


def discover_native_sessions(agent=None, query="", workdir=None, account=None, limit=40):
    agents = [agent] if agent else ["claude", "codex", "antigravity"]
    optima_by_native = {}
    with lock:
        for s in sessions.values():
            nid = s.get("native_id")
            if nid:
                optima_by_native.setdefault((s["agent"], s.get("account", "default"), nid), s["id"])
    rows = []
    seen = set()
    for ag in agents:
        if ag not in DEFAULT_MODELS:
            raise ValueError("agent must be claude, codex or antigravity")
        accs = [account] if account else accounts.get(ag, {}).get("accounts", ["default"])
        for acc in accs:
            if ag == "claude":
                found = _claude_sessions(acc, query, workdir)
            elif ag == "codex":
                found = _codex_sessions(acc, query, workdir)
            else:
                found = _agy_sessions(acc, query, workdir)
            for item in found:
                key = (item["agent"], item["account"], item["native_id"])
                if key in seen:
                    continue
                seen.add(key)
                if key in optima_by_native:
                    item["optima_session_id"] = optima_by_native[key]
                rows.append(item)
    rows.sort(key=lambda r: r.get("updated_ts", 0.0), reverse=True)
    return rows[: max(1, min(int(limit or 40), 200))]


def _format_user_lines(prefix, text_val):
    lines = [l.rstrip() for l in (text_val or "").splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    if not lines:
        return []
    out = [f"{prefix}{lines[0]}"]
    out.extend(f"  {l}" if l else "" for l in lines[1:])
    return out


def _format_prefixed_prose(prefix, text_val, cont_indent="  "):
    lines = [l.rstrip() for l in (text_val or "").splitlines()]
    while lines and not lines[0].strip():
        lines.pop(0)
    while lines and not lines[-1].strip():
        lines.pop()
    if not lines:
        return []
    out = [f"{prefix}{lines[0]}"]
    out.extend(f"{cont_indent}{l}" if l else "" for l in lines[1:])
    return out


def _format_codex_tool(name, args_raw):
    if name == "exec" and isinstance(args_raw, str):
        cmds = re.findall(r'cmd\s*:\s*"([^"]+)"', args_raw)
        if cmds:
            label = cmds[0] if len(cmds) == 1 else f"{cmds[0]} (+{len(cmds) - 1} more)"
            return f"• Ran {_short_single_line(label, 100)}"
        return "• Ran command"
    try:
        args = json.loads(args_raw) if isinstance(args_raw, str) else (args_raw or {})
    except Exception:
        args = {}
    if not isinstance(args, dict):
        args = {}
    if name in ("exec_command", "shell_command", "shell"):
        cmd = args.get("cmd") or args.get("command") or ""
        if isinstance(cmd, list):
            cmd = " ".join(str(x) for x in cmd)
        return f"• Ran {_short_single_line(str(cmd), 100)}" if cmd else "• Ran command"
    if name == "apply_patch":
        return "• Edited files (patch)"
    if name in ("read_file", "view_image"):
        p = args.get("path") or args.get("file_path") or ""
        return f"• Read {_short_single_line(str(p), 90)}" if p else "• Read file"
    return f"• Called {name}"


def _format_agy_tool(name, args_raw):
    try:
        args = json.loads(args_raw) if isinstance(args_raw, str) else (args_raw or {})
    except Exception:
        args = {}
    if not isinstance(args, dict):
        args = {}
    if name == "run_command":
        cmd = args.get("CommandLine") or args.get("toolSummary") or ""
        return f"● Ran {_short_single_line(str(cmd), 100)}" if cmd else "● Ran command"
    if name == "read_file":
        return f"● Read {_short_single_line(str(args.get('Path') or ''), 90)}"
    if name in ("write_file", "edit_file", "replace_file_content", "multi_replace_file_content"):
        return f"● Edited {_short_single_line(str(args.get('Path') or args.get('TargetFile') or ''), 90)}"
    if name in ("search_web", "grep_search", "find_by_name"):
        q = args.get("query") or args.get("Query") or args.get("Pattern") or ""
        return f"● Searched {_short_single_line(str(q), 90)}"
    return f"● {name}"


def extract_native_transcript(agent, native_id, account="default", lines=300):
    root = _agent_data_root(agent, account)
    out_lines = []
    meta = {"agent": agent, "native_id": native_id, "account": account, "title": "", "workdir": "", "model": "", "message_count": 0}
    if agent == "claude":
        matches = list((root / "projects").glob(f"*/{native_id}.jsonl")) if (root / "projects").exists() else []
        if not matches:
            return {**meta, "output": ""}
        fp = matches[0]
        try:
            with fp.open("r", encoding="utf-8", errors="replace") as fh:
                for raw in fh:
                    if not raw.strip():
                        continue
                    try:
                        d = json.loads(raw)
                    except Exception:
                        continue
                    if not meta["workdir"] and d.get("cwd"):
                        meta["workdir"] = d["cwd"]
                    t = d.get("type")
                    if t == "user":
                        if d.get("isMeta"):
                            continue
                        txt, _ = _extract_claude_msg_text((d.get("message") or {}).get("content"))
                        if not txt or _CLAUDE_NOISE_RE.match(txt) or txt.startswith("/"):
                            continue
                        if not meta["title"]:
                            meta["title"] = _short_single_line(txt, 90)
                        if out_lines:
                            out_lines.append("")
                        out_lines.extend(_format_user_lines("❯ ", txt))
                        meta["message_count"] += 1
                    elif t == "assistant":
                        msg = d.get("message") or {}
                        if not meta["model"] and msg.get("model"):
                            meta["model"] = msg["model"]
                        txt, tools = _extract_claude_msg_text(msg.get("content"), include_tools=True)
                        for tool_line in tools:
                            out_lines.append(f"● {tool_line}")
                        if txt:
                            if out_lines:
                                out_lines.append("")
                            out_lines.extend(_format_prefixed_prose("● ", txt))
                            meta["message_count"] += 1
        except Exception:
            pass
    elif agent == "codex":
        matches = list((root / "sessions").glob(f"*/*/*/*{native_id}.jsonl")) if (root / "sessions").exists() else []
        if not matches:
            return {**meta, "output": ""}
        fp = matches[0]
        events = []  # ("user"|"assistant"|"tool", text)
        fallback_msgs = []
        has_event_msgs = False
        try:
            with fp.open("r", encoding="utf-8", errors="replace") as fh:
                for raw in fh:
                    if not raw.strip():
                        continue
                    try:
                        d = json.loads(raw)
                    except Exception:
                        continue
                    t = d.get("type")
                    p = d.get("payload") or {}
                    if t == "session_meta":
                        meta["workdir"] = meta["workdir"] or (p.get("cwd") or "")
                    elif t == "turn_context" and not meta["model"]:
                        meta["model"] = p.get("model") or ""
                    elif t == "event_msg":
                        et = p.get("type")
                        msg = (p.get("message") or "").strip()
                        if et == "user_message" and msg:
                            has_event_msgs = True
                            events.append(("user", msg))
                        elif et == "agent_message" and msg:
                            has_event_msgs = True
                            events.append(("assistant", msg))
                    elif t == "response_item":
                        rt = p.get("type")
                        if rt in ("function_call", "custom_tool_call"):
                            tool_str = _format_codex_tool(p.get("name") or "tool", p.get("arguments") or p.get("input") or "")
                            events.append(("tool", tool_str))
                            fallback_msgs.append(("tool", tool_str))
                        elif rt == "message" and p.get("role") in ("user", "assistant"):
                            role = p["role"]
                            chunks = []
                            for c in p.get("content") or []:
                                if isinstance(c, dict) and c.get("text"):
                                    txt = c["text"].strip()
                                    if txt and not _CODEX_CTX_RE.match(txt):
                                        chunks.append(txt)
                            joined = "\n\n".join(chunks).strip()
                            if joined:
                                fallback_msgs.append((role, joined))
        except Exception:
            pass
        stream = events if has_event_msgs else fallback_msgs
        for kind, val in stream:
            if kind == "user":
                if not meta["title"]:
                    meta["title"] = _short_single_line(val, 90)
                if out_lines:
                    out_lines.append("")
                out_lines.extend(_format_user_lines("› ", val))
                meta["message_count"] += 1
            elif kind == "tool":
                out_lines.append(val)
            elif kind == "assistant":
                if out_lines:
                    out_lines.append("")
                out_lines.extend(_format_prefixed_prose("• ", val))
                meta["message_count"] += 1
    elif agent == "antigravity":
        sum_db = root / "conversation_summaries.db"
        if sum_db.exists():
            con_s = None
            try:
                con_s = _sqlite_ro(sum_db)
                row = con_s.execute(
                    "SELECT title, workspace_uris FROM conversation_summaries WHERE conversation_id=?",
                    (native_id,),
                ).fetchone()
                if row:
                    meta["title"] = _short_single_line(row[0] or "", 90)
                    try:
                        uris = json.loads(row[1]) if row[1] else []
                        if uris:
                            u = str(uris[0])
                            meta["workdir"] = u[7:] if u.startswith("file://") else u
                    except Exception:
                        pass
            except Exception:
                pass
            finally:
                if con_s is not None:
                    try:
                        con_s.close()
                    except Exception:
                        pass
        conv_db = root / "conversations" / f"{native_id}.db"
        if not conv_db.exists():
            return {**meta, "output": ""}
        con = None
        try:
            con = _sqlite_ro(conv_db)
            rows = con.execute("SELECT idx, step_type, step_payload FROM steps ORDER BY idx ASC").fetchall()
            for _, stype, payload in rows:
                if not payload:
                    continue
                if stype == 14:
                    texts = _pb_text(payload, (19, 2)) or _pb_text(payload, (19, 3, 1))
                    if texts:
                        user_txt = texts[0]
                        if not meta["title"]:
                            meta["title"] = _short_single_line(user_txt, 90)
                        if out_lines:
                            out_lines.append("")
                        out_lines.extend(_format_user_lines("> ", user_txt))
                        meta["message_count"] += 1
                elif stype == 132:
                    names = _pb_text(payload, (5, 4, 2))
                    args = _pb_text(payload, (5, 4, 3))
                    if names:
                        out_lines.append(_format_agy_tool(names[0], args[0] if args else ""))
                elif stype == 15:
                    resps = _pb_text(payload, (20, 8))
                    if resps:
                        if out_lines:
                            out_lines.append("")
                        out_lines.extend(_format_prefixed_prose("  ", resps[-1], "  "))
                        meta["message_count"] += 1
        except Exception:
            pass
        finally:
            if con is not None:
                try:
                    con.close()
                except Exception:
                    pass

    if lines and int(lines) > 0 and len(out_lines) > int(lines):
        out_lines = out_lines[-int(lines) :]
    return {**meta, "output": "\n".join(out_lines)}


def resolve_native_id(s):
    """Best-effort match between an optima session and its native CLI conversation UUID."""
    if s.get("native_id"):
        return s["native_id"]
    ag = s.get("agent")
    acc = s.get("account", "default")
    wd = os.path.realpath(s.get("workdir") or str(HOME))
    t0 = float(s.get("started_ts") or 0.0)
    t1 = float(s.get("ended") or time.time()) + 120.0
    try:
        if ag == "claude":
            candidates = _claude_sessions(acc)
        elif ag == "codex":
            candidates = _codex_sessions(acc)
        elif ag == "antigravity":
            candidates = _agy_sessions(acc)
        else:
            candidates = []
    except Exception:
        candidates = []
    best = None
    best_score = -1
    for c in candidates:
        cwd = os.path.realpath(c.get("workdir") or "")
        if cwd != wd:
            continue
        ts = float(c.get("updated_ts") or 0.0)
        if t0 and (ts < t0 - 30 or ts > t1 + 600):
            continue
        score = 100 - abs(ts - (s.get("ended") or t0)) / 60.0
        if score > best_score:
            best_score = score
            best = c["native_id"]
    if best:
        s["native_id"] = best
        save_state()
    return best


# ------------------------------------------------------------- folder trust
def _atomic_write(path, data):
    tmp = path.with_name(path.name + ".optima-tmp")
    tmp.write_text(data)
    try:
        os.chmod(tmp, path.stat().st_mode & 0o777)
    except OSError:
        os.chmod(tmp, 0o600)
    tmp.replace(path)


def trust_folder(agent, account, workdir):
    """Pre-trust workdir in the agent's own config so no trust prompt appears. Best effort, never fatal."""
    wd = str(workdir)
    env = account_env(agent, account)
    try:
        if agent == "claude":
            base = Path(env["CLAUDE_CONFIG_DIR"]) if env else HOME
            f = base / ".claude.json"
            d = json.loads(f.read_text()) if f.exists() else {}
            proj = d.setdefault("projects", {}).setdefault(wd, {})
            if proj.get("hasTrustDialogAccepted") is not True or not proj.get("hasCompletedProjectOnboarding"):
                proj["hasTrustDialogAccepted"] = True
                proj["hasCompletedProjectOnboarding"] = True
                base.mkdir(parents=True, exist_ok=True)
                _atomic_write(f, json.dumps(d, indent=2))
        elif agent == "codex":
            base = Path(env["CODEX_HOME"]) if env else HOME / ".codex"
            f = base / "config.toml"
            cur = f.read_text() if f.exists() else ""
            header = f'[projects."{wd}"]'
            if header not in cur:
                base.mkdir(parents=True, exist_ok=True)
                _atomic_write(f, cur.rstrip("\n") + f'\n\n{header}\ntrust_level = "trusted"\n') if f.exists() else \
                    f.write_text(f'{header}\ntrust_level = "trusted"\n')
        elif agent == "antigravity":
            base = Path(env["HOME"]) if env else HOME
            f = base / ".gemini" / "antigravity-cli" / "settings.json"
            d = json.loads(f.read_text()) if f.exists() else {}
            tw = d.setdefault("trustedWorkspaces", [])
            if wd not in tw:
                tw.append(wd)
                f.parent.mkdir(parents=True, exist_ok=True)
                _atomic_write(f, json.dumps(d, indent=2)) if f.exists() else f.write_text(json.dumps(d, indent=2))
    except Exception as e:
        print(f"trust_folder({agent}, {wd}) failed: {e}", flush=True)


# ---------------------------------------------------------------- questions
CHROME = re.compile(r"^[\s─━═\-_]+$|⏵⏵|shortcuts|context left|% left|esc to |Esc to |tokens|"
                    r"^\s*[✻✽✢·*●]\s+(Cogitated|Cooked|Worked|Brewed|Baked)|^\s*[❯›>]\s|^\s*[❯›>]$|done \d|bypass permissions")
DIALOG_HINT = re.compile(r"Enter to (select|confirm)|enter/esc confirm|enter continue|esc skip|Esc to cancel|↑/↓|\(y/n\)|\[y/N\]|\[Y/n\]|Press enter to", re.I)
OPTION = re.compile(r"^\s*([❯›>])?\s*(\d+)[.)]\s+(.*\S)\s*$")


def detect_question(txt, idle):
    lines = [l.rstrip() for l in txt.splitlines() if l.strip()]
    tail = lines[-18:]
    if not tail:
        return None
    marked = [m for m in (OPTION.match(l) for l in tail[-8:]) if m]
    menu = len(marked) >= 2 and any(m.group(1) for m in marked)   # numbered menu with a selection marker
    if menu or any(DIALOG_HINT.search(l) for l in tail[-10:]):
        opts, first = [], None
        for i, l in enumerate(tail):
            m = OPTION.match(l)
            if m:
                first = i if first is None else first
                opts.append({"n": int(m.group(2)), "label": m.group(3), "selected": bool(m.group(1))})
        if not opts:   # unnumbered menus: marker line plus the lines under it, up to the key-hint line
            mi = next((i for i, l in enumerate(tail) if re.match(r"^\s*[❯›>]\s+\S", l)
                       and not CHROME.search(l.replace(">", "", 1))), None)
            if mi is not None:
                first = mi
                for j in range(mi, len(tail)):
                    if DIALOG_HINT.search(tail[j]):
                        break
                    lab = re.sub(r"^\s*[❯›>]?\s*", "", tail[j]).strip()
                    opts.append({"n": len(opts) + 1, "label": lab, "selected": j == mi})
        prompt = " ".join(x.strip() for x in tail[max(0, (first if first is not None else len(tail) - 4) - 5):
                                                first if first is not None else len(tail)])
        prompt = re.split(r"[─━═]{3,}", prompt)[-1].strip() or prompt
        if opts or "?" in prompt or re.search(r"y/n|y/N|Y/n", " ".join(tail[-4:])):
            return {"kind": "dialog", "prompt": prompt[-400:], "options": opts}
        return None
    if idle:
        for l in reversed(tail):
            if CHROME.search(l):
                continue
            if l.strip().endswith("?"):
                return {"kind": "text", "prompt": l.strip()[-400:], "options": []}
            break
    return None


def select_option(sid, opts, idx):
    cur = next((i for i, o in enumerate(opts) if o["selected"]), 0)
    key = "Down" if idx > cur else "Up"
    for _ in range(abs(idx - cur)):
        tmux("send-keys", "-t", sid, key)
        time.sleep(0.15)
    tmux("send-keys", "-t", sid, "Enter")


def answer_question(s, q, answer):
    """Apply an answer to a pending question. Returns a description of what was done."""
    opts = q.get("options") or []
    if q["kind"] == "dialog" and opts:
        pick = None
        if answer.strip().isdigit():
            pick = next((i for i, o in enumerate(opts) if o["n"] == int(answer)), None)
        if pick is None:
            pick = next((i for i, o in enumerate(opts) if answer.strip().lower() in o["label"].lower()), None)
        if pick is not None:
            select_option(s["id"], opts, pick)
            return f"selected option {opts[pick]['n']}: {opts[pick]['label']}"
    if q["kind"] == "dialog" and not opts:
        tmux("send-keys", "-t", s["id"], answer if len(answer) == 1 else "Enter")
        if len(answer) == 1:
            tmux("send-keys", "-t", s["id"], "Enter")
        return f"sent {answer!r}"
    tmux_type(s["id"], answer)
    return f"typed {answer!r}"


def best_answer(q):
    opts = q.get("options") or []
    if q["kind"] == "dialog":
        if opts:
            # Prefer Skip for self-update popups instead of running an interactive installer.
            skip_opt = next((o for o in opts if o["label"].strip().lower() == "skip"
                             or o["label"].lower().startswith("skip until")), None)
            if skip_opt and any("update now" in o["label"].lower() for o in opts):
                return str(skip_opt["n"])
            bad = re.compile(r"\b(cancel|no|exit|deny|reject|quit|abort)\b", re.I)
            rec = next((o for o in opts if "recommend" in o["label"].lower()), None)
            sel = next((o for o in opts if o["selected"]), opts[0])
            # never auto-pick a cancel/exit default; take the first option that is not one
            o = rec or (sel if not bad.search(sel["label"]) else
                        next((x for x in opts if not bad.search(x["label"])), sel))
            return str(o["n"])
        return "Enter"
    return AUTO_ANSWER_TEXT


def question_tick(s, txt, idle, stable):
    qkey = None
    q = detect_question(txt, idle) if (idle or stable) else None
    if q:
        qkey = hashlib.md5((q["kind"] + q["prompt"]).encode()).hexdigest()[:12]
    cur = s.get("question")
    if not q or qkey in s.get("answered", []):
        if cur:
            s.pop("question", None)
        return
    if not cur or cur["key"] != qkey:
        now = time.time()
        timeout = s.get("question_timeout", QUESTION_TIMEOUT)
        # Known harmless startup dialogs (codex shared-daemon, update skip, model-retirement notice): answer at once
        known = any(
            "run without daemon" in o["label"].lower()
            or "use existing model" in o["label"].lower()
            or o["label"].strip().lower() == "skip"
            for o in q["options"]
        )
        s["question"] = {**q, "key": qkey, "asked_at": now,
                         "deadline": now + 2 if known else (now + timeout if timeout else None)}
        return
    cur.update(options=q["options"])
    if cur["deadline"] and time.time() >= cur["deadline"]:
        ans = best_answer(cur)
        done = answer_question(s, cur, ans)
        s.setdefault("auto_answers", []).append({"at": time.strftime("%H:%M:%S"), "question": cur["prompt"][-200:],
                                                 "did": done})
        s["auto_answers"] = s["auto_answers"][-20:]
        s["answered"] = (s.get("answered", []) + [qkey])[-50:]
        s.pop("question", None)
        save_state()


# --------------------------------------------------------------- sessions
def used_displays():
    used = set()
    x11 = Path("/tmp/.X11-unix")
    if x11.exists():
        for f in x11.iterdir():
            m = re.fullmatch(r"X(\d+)", f.name)
            if m:
                used.add(int(m.group(1)))
    for s in sessions.values():
        if s["status"] != "finished":
            used.add(s["display"])
    return used


def port_free(port):
    with socket.socket() as s:
        return s.connect_ex(("127.0.0.1", port)) != 0


def pane(name, lines=100):
    r = tmux("capture-pane", "-p", "-J", "-t", name, "-S", f"-{int(lines)}")
    if r.returncode != 0:
        return ""
    return "\n".join(r.stdout.rstrip().splitlines()[-int(lines):])


def tmux_type(name, text, enter=True):
    buf = f"optima-{uuid.uuid4().hex[:8]}"
    sh(TMUX + ["load-buffer", "-b", buf, "-"], input=text)
    tmux("paste-buffer", "-p", "-d", "-b", buf, "-t", name)
    if enter:
        time.sleep(0.4)
        tmux("send-keys", "-t", name, "Enter")


_ts = {"name": None, "ip": None}


def tailscale_info():
    """(MagicDNS name, IPv4) of this PC on the tailnet; (None, None) while Tailscale is down."""
    if _ts["ip"]:
        return _ts["name"], _ts["ip"]
    try:
        d = json.loads(sh(["tailscale", "status", "--json"], timeout=10).stdout)
        if d.get("BackendState") == "Running":
            ip4 = next(i for i in d["Self"]["TailscaleIPs"] if "." in i)
            _ts.update(name=d["Self"]["DNSName"].rstrip("."), ip=ip4)
    except Exception:
        pass
    return _ts["name"], _ts["ip"]


def novnc_url(s):
    name, _ = tailscale_info()
    if not name:
        return None
    return f"http://{name}:8766/vnc.html?autoconnect=1&resize=scale&path=websockify%3Ftoken%3D{s['vnc_token']}"


def public(s):
    d = {k: s[k] for k in ("id", "pc", "agent", "display", "workdir", "started", "status")}
    d["model"] = s.get("model")
    d["account"] = s.get("account", "default")
    d["novnc_url"] = novnc_url(s)
    if s.get("native_id"):
        d["native_id"] = s["native_id"]
    if s.get("resumed"):
        d["resumed"] = True
    if s.get("resumed_from"):
        d["resumed_from"] = s["resumed_from"]
    q = s.get("question")
    if q:
        d["pending_question"] = {"kind": q["kind"], "prompt": q["prompt"], "options": q["options"],
                                 "asked_seconds_ago": int(time.time() - q["asked_at"]),
                                 "auto_answer_in_seconds": max(0, int(q["deadline"] - time.time())) if q["deadline"] else None}
    if s.get("auto_answers"):
        d["auto_answers"] = s["auto_answers"][-5:]
    return d


def save_last_output(sid, txt=None):
    try:
        sd = SESS_DIR / sid
        if not sd.exists():
            return
        if txt is None:
            txt = pane(sid, 1000)
        if txt and txt.strip():
            _atomic_write(sd / "last_output.txt", txt)
    except Exception:
        pass


def _read_last_output(sid, lines=100):
    p = SESS_DIR / sid / "last_output.txt"
    if not p.exists():
        return ""
    try:
        rows = p.read_text(encoding="utf-8", errors="replace").splitlines()
        return "\n".join(rows[-int(lines):]) if lines else "\n".join(rows)
    except Exception:
        return ""


def _session_output_text(s, lines=100):
    n = max(1, int(lines or 100))
    if tmux_alive(s["id"]):
        txt = pane(s["id"], n)
        if txt.strip():
            return txt
    nid = s.get("native_id") or resolve_native_id(s)
    if nid:
        hist = extract_native_transcript(s["agent"], nid, s.get("account", "default"), lines=n).get("output", "")
        if hist.strip():
            return hist
    return _read_last_output(s["id"], n)


def refresh_status(s):
    if s["status"] == "finished":
        return
    if not tmux_alive(s["id"]) or (SESS_DIR / s["id"] / "exit").exists():
        st = live.get(s["id"])
        cached = (st or {}).get("text")
        if tmux_alive(s["id"]):
            save_last_output(s["id"], pane(s["id"], 1000) or cached)
        elif cached:
            save_last_output(s["id"], cached)
        s["status"] = "finished"
        s["ended"] = time.time()
        try:
            resolve_native_id(s)
        except Exception:
            pass
        save_state()
        return
    st = live.get(s["id"])
    s["status"] = "idle" if st and time.time() - st["changed"] > IDLE_AFTER else "running"


def poller():
    while True:
        time.sleep(2)
        with lock:
            items = [s for s in sessions.values() if s["status"] != "finished"]
        for s in items:
            try:
                txt = pane(s["id"], 200)
                h = hashlib.md5("\n".join(txt.splitlines()[-60:]).encode()).hexdigest()
                st = live.setdefault(s["id"], {"hash": None, "changed": time.time(), "text": ""})
                if txt.strip():
                    st["text"] = txt
                if st["hash"] != h:
                    st["hash"], st["changed"] = h, time.time()
                refresh_status(s)
                if s["status"] != "finished" and not s.get("login"):
                    since = time.time() - st["changed"]
                    question_tick(s, pane(s["id"], 40), since > IDLE_AFTER, since > 3)
            except Exception:
                pass


def bootstrap_claude(sid):
    """Accept startup dialogs, wait for the prompt, enable /rc, then send the first task."""
    try:
        taskfile = SESS_DIR / sid / "task.txt"
        deadline = time.time() + 60
        stable_since, last = None, None
        while time.time() < deadline:
            time.sleep(1.5)
            txt = pane(sid, 40)
            if re.search(r"Yes, I accept|Yes, I trust", txt) and re.search(r"No, exit", txt):
                tmux("send-keys", "-t", sid, "Down")     # default is "No, exit"
                time.sleep(0.3)
                tmux("send-keys", "-t", sid, "Enter")
                stable_since = None
                continue
            if txt and txt == last:
                stable_since = stable_since or time.time()
                if time.time() - stable_since > 3:
                    break
            else:
                stable_since = None
            last = txt
        tmux_type(sid, "/rc")
        time.sleep(6)
        txt = pane(sid, 40)
        if re.search(r"Enter to confirm|1\. Yes", txt):
            tmux("send-keys", "-t", sid, "Enter")
            time.sleep(4)
        task = taskfile.read_text()
        if task.strip():
            tmux_type(sid, task)
    except Exception as e:
        (SESS_DIR / sid / "bootstrap-error.txt").write_text(str(e))


def start_session(agent, task, workdir=None, model=None, account=None, qtimeout=None, login=False,
                  resume_id=None, continue_last=False, resumed_from=None):
    if agent not in ("claude", "codex", "antigravity"):
        raise ValueError("agent must be claude, codex or antigravity")
    wd = safe_path(workdir) if workdir else HOME
    wd.mkdir(parents=True, exist_ok=True)
    account = account or accounts.get(agent, {}).get("default", "default")
    if account not in accounts.get(agent, {}).get("accounts", ["default"]):
        raise ValueError(f"unknown {agent} account: {account}")
    clean_task = task or ""
    with lock:
        disp = DISPLAY_START
        used = used_displays()
        while disp in used or not port_free(5900 + disp):
            disp += 1
        sid = f"{PC}-{agent}-{uuid.uuid4().hex[:6]}"
        trust_folder(agent, account, wd)
        sd = SESS_DIR / sid
        sd.mkdir(parents=True, mode=0o700)
        (sd / "task.txt").write_text(clean_task)
        vtok = uuid.uuid4().hex + uuid.uuid4().hex
        VNC_TOKENS.mkdir(mode=0o700, exist_ok=True)
        (VNC_TOKENS / sid).write_text(f"{vtok}: 127.0.0.1:{5900 + disp}\n")
        xvnc = subprocess.Popen(
            ["Xvnc", f":{disp}", "-geometry", GEOMETRY, "-depth", "24", "-rfbport", str(5900 + disp),
             "-localhost", "-SecurityTypes", "None", "-AlwaysShared"],
            stdout=open(sd / "xvnc.log", "w"), stderr=subprocess.STDOUT, start_new_session=True)
        for _ in range(50):
            if Path(f"/tmp/.X11-unix/X{disp}").exists():
                break
            time.sleep(0.1)
        else:
            xvnc.kill()
            raise RuntimeError(f"Xvnc did not come up on :{disp}: {(sd / 'xvnc.log').read_text()[-300:]}")
        cmd = agent_command(agent, sd / "task.txt", model, login,
                            resume_id=resume_id, continue_last=continue_last, has_task=bool(clean_task.strip()))
        inner = (f'{cmd}; echo $? > {shlex.quote(str(sd / "exit"))}; '
                 'echo; echo "[agent exited]"; exec bash')
        r = tmux("new-session", "-d", "-s", sid, "-c", str(wd), "-x", "180", "-y", "55",
                 "-e", f"DISPLAY=:{disp}",
                 *[x for k, v in account_env(agent, account).items() for x in ("-e", f"{k}={v}")],
                 "bash", "-lc", inner)
        if r.returncode != 0:
            xvnc.kill()
            raise RuntimeError(f"tmux failed: {r.stderr}")
        xterm = subprocess.Popen(
            ["xterm", "-display", f":{disp}", "-geometry", "180x55+0+0", "-fa", "Monospace", "-fs", "10",
             "-T", sid, "-e", *TMUX[:3], "attach", "-t", sid],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, start_new_session=True)
        s = {"id": sid, "pc": PC, "agent": agent, "display": disp, "workdir": str(wd),
             "started": time.strftime("%Y-%m-%dT%H:%M:%S%z"), "started_ts": time.time(), "status": "running",
             "model": model or DEFAULT_MODELS[agent], "account": account, "login": login,
             "question_timeout": QUESTION_TIMEOUT if qtimeout is None else int(qtimeout),
             "xvnc_pid": xvnc.pid, "xterm_pid": xterm.pid, "vnc_token": vtok}
        if resume_id:
            s["native_id"] = resume_id
        if resume_id or continue_last or resumed_from:
            s["resumed"] = True
        if resumed_from:
            s["resumed_from"] = resumed_from
        sessions[sid] = s
        live[sid] = {"hash": None, "changed": time.time(), "text": ""}
        save_state()
    if agent == "claude" and not login:
        threading.Thread(target=bootstrap_claude, args=(sid,), daemon=True).start()
    return s


def resume_session(session_id=None, native_id=None, agent=None, continue_last=False,
                   task="", workdir=None, model=None, account=None, qtimeout=None):
    old = None
    if session_id and session_id in sessions:
        old = sessions[session_id]
        agent = agent or old["agent"]
        account = account or old.get("account", "default")
        workdir = workdir or old.get("workdir")
        model = model or old.get("model")
        qtimeout = old.get("question_timeout") if qtimeout is None else qtimeout
        if old["status"] != "finished" and tmux_alive(old["id"]) and not native_id and not continue_last:
            if (task or "").strip():
                tmux_type(old["id"], task.strip())
                live.setdefault(old["id"], {"hash": None, "changed": time.time(), "text": ""})["changed"] = time.time()
            return old, True
        native_id = native_id or resolve_native_id(old)
    elif session_id and not native_id and UUID_RE.fullmatch(session_id.strip()):
        native_id = session_id.strip()

    if not agent:
        raise ValueError("agent is required (claude, codex, or antigravity) when resuming without an existing gateway session_id")

    meta = None
    if native_id:
        matches = [r for r in discover_native_sessions(agent=agent, account=account, limit=200)
                   if r["native_id"] == native_id]
        if matches:
            meta = matches[0]
        else:
            tr = extract_native_transcript(agent, native_id, account or "default", lines=20)
            if tr.get("workdir"):
                meta = tr
    elif continue_last:
        found = discover_native_sessions(agent=agent, workdir=workdir, account=account, limit=1)
        if found:
            meta = found[0]
            native_id = native_id or None  # keep continue_last=True CLI flag, metadata still recorded

    if meta:
        workdir = workdir or meta.get("workdir")
        model = model or meta.get("model")
        account = account or meta.get("account")

    use_continue = bool(continue_last and not native_id)
    if not native_id and not use_continue:
        if old:
            # Fallback if an old gateway session crashed before creating a native record: carry context
            prev = _read_last_output(old["id"], 60)
            if prev.strip() and not (task or "").strip():
                task = "Continue the previous session work in this directory."
        else:
            raise ValueError("provide session_id, native_id, or continue_last=true")

    s = start_session(
        agent,
        task or "",
        workdir=workdir,
        model=model,
        account=account,
        qtimeout=qtimeout,
        resume_id=native_id,
        continue_last=use_continue,
        resumed_from=(old["id"] if old else native_id),
    )
    if meta and not s.get("native_id") and meta.get("native_id"):
        s["native_id"] = meta["native_id"]
        save_state()
    return s, False


def get_session(sid):
    s = sessions.get(sid)
    if not s:
        raise ValueError(f"unknown session: {sid}")
    return s


def end_session(sid):
    s = get_session(sid)
    if tmux_alive(sid):
        save_last_output(sid, pane(sid, 1000))
    else:
        cached = (live.get(sid) or {}).get("text")
        if cached:
            save_last_output(sid, cached)
    tmux("kill-session", "-t", sid)
    for key in ("xterm_pid", "xvnc_pid"):
        try:
            os.kill(s[key], 15)
        except Exception:
            pass
    try:
        (VNC_TOKENS / sid).unlink()
    except Exception:
        pass
    s["status"] = "finished"
    s["ended"] = time.time()
    try:
        resolve_native_id(s)
    except Exception:
        pass
    save_state()


def reattach():
    with lock:
        for s in sessions.values():
            if s["status"] == "finished":
                continue
            if tmux_alive(s["id"]) and pid_alive(s["xvnc_pid"]):
                live[s["id"]] = {"hash": None, "changed": time.time()}
                VNC_TOKENS.mkdir(mode=0o700, exist_ok=True)
                (VNC_TOKENS / s["id"]).write_text(f"{s['vnc_token']}: 127.0.0.1:{5900 + s['display']}\n")
            else:
                s["status"] = "finished"
                s["ended"] = time.time()
        save_state()


# ------------------------------------------------------------------ tools
def text(obj):
    return {"content": [{"type": "text", "text": obj if isinstance(obj, str) else json.dumps(obj, indent=2)}]}


def live_session(a):
    s = get_session(a["session_id"])
    if s["status"] == "finished" or not tmux_alive(s["id"]):
        raise ValueError("session is finished")
    return s


def t_list_pcs(a):
    mcp = tunnel_url("mcp")
    return text({"pcs": [{"name": PC, "hostname": socket.gethostname(),
                          "mcp_url": f"{mcp}/mcp" if mcp else None, "novnc_host": tunnel_url("novnc")}]})


def t_pc_info(a):
    return text({"pc": PC, "hostname": socket.gethostname(), "version": VERSION, "agents": agent_info()})


def t_start_session(a):
    return text(public(start_session(a.get("agent", ""), a.get("task", ""), a.get("workdir"), a.get("model"),
                                     a.get("account"), a.get("question_timeout"))))


def t_session_answer(a):
    s = live_session(a)
    q = s.get("question")
    if not q:
        tmux_type(s["id"], a["answer"])
        return text({"answered": True, "note": "no pending question detected; typed as a normal prompt"})
    did = answer_question(s, q, a["answer"])
    s["answered"] = (s.get("answered", []) + [q["key"]])[-50:]
    s.pop("question", None)
    save_state()
    return text({"answered": True, "did": did})


def t_account_list(a):
    out = {}
    for ag in DEFAULT_MODELS:
        out[ag] = {"default": accounts[ag]["default"],
                   "accounts": [{"name": n, "logged_in": account_logged_in(ag, n)} for n in accounts[ag]["accounts"]]}
    return text(out)


def t_account_add(a):
    ag, name = a["agent"], a["name"]
    if ag not in DEFAULT_MODELS:
        raise ValueError("agent must be claude, codex or antigravity")
    if not re.fullmatch(r"[a-z0-9_-]{1,30}", name) or name == "default":
        raise ValueError("name must be 1-30 chars of a-z 0-9 _ - and not 'default'")
    with lock:
        account_dir(ag, name).mkdir(parents=True, exist_ok=True, mode=0o700)
        if name not in accounts[ag]["accounts"]:
            accounts[ag]["accounts"].append(name)
            save_accounts()
    s = start_session(ag, "", None, None, name, 0, login=True)
    return text({"account": name, "login_session": public(s),
                 "next": "Read session_output for the login URL or code, finish the login in a browser "
                         "(or open novnc_url), paste any code back with session_send, then check account_list."})


def t_account_default(a):
    ag, name = a["agent"], a["name"]
    if name not in accounts.get(ag, {}).get("accounts", []):
        raise ValueError(f"unknown {ag} account: {name}")
    accounts[ag]["default"] = name
    save_accounts()
    return text({"agent": ag, "default": name})


def t_session_switch_account(a):
    """Start a fresh session for the same agent/workdir on another account, handing over the recent output."""
    old = get_session(a["session_id"])
    tail = pane(old["id"], 60) if tmux_alive(old["id"]) else ""
    task = a.get("task") or ("The previous session on another account stopped (usage limit or account switch). "
                             "Continue the same work in this directory. Recent output from that session:\n\n" + tail)
    s = start_session(old["agent"], task, old["workdir"], a.get("model") or old.get("model"), a["account"],
                      old.get("question_timeout"))
    if a.get("end_old", True) and old["status"] != "finished":
        end_session(old["id"])
    return text({"new_session": public(s), "old_session": old["id"], "old_ended": bool(a.get("end_old", True))})


def t_session_list(a):
    with lock:
        for s in sessions.values():
            refresh_status(s)
        return text({"sessions": [public(s) for s in sessions.values()]})


def t_session_status(a):
    s = get_session(a["session_id"])
    refresh_status(s)
    return text({"session": public(s), "last_output": _session_output_text(s, 40)})


def t_session_output(a):
    s = get_session(a["session_id"])
    refresh_status(s)
    return text(_session_output_text(s, int(a.get("lines", 100))))


def t_history_sessions(a):
    rows = discover_native_sessions(
        agent=a.get("agent"),
        query=a.get("query", ""),
        workdir=a.get("workdir"),
        account=a.get("account"),
        limit=int(a.get("limit") or 40),
    )
    return text({"sessions": rows})


def t_history_output(a):
    sid = a.get("session_id")
    nid = a.get("native_id")
    ag = a.get("agent")
    acc = a.get("account") or "default"
    lines = int(a.get("lines") or 300)
    if sid and sid in sessions:
        s = sessions[sid]
        ag = ag or s["agent"]
        acc = a.get("account") or s.get("account", "default")
        nid = nid or resolve_native_id(s)
        if not nid:
            return text({
                "agent": ag,
                "native_id": None,
                "session_id": sid,
                "workdir": s.get("workdir", ""),
                "title": "",
                "output": _read_last_output(sid, lines),
                "message_count": 0,
            })
    if not nid or not ag:
        raise ValueError("provide session_id or both agent and native_id")
    data = extract_native_transcript(ag, nid, account=acc, lines=lines)
    if sid:
        data["session_id"] = sid
    return text(data)


def t_resume_session(a):
    s, reused = resume_session(
        session_id=a.get("session_id"),
        native_id=a.get("native_id"),
        agent=a.get("agent"),
        continue_last=bool(a.get("continue_last", False)),
        task=a.get("task", ""),
        workdir=a.get("workdir"),
        model=a.get("model"),
        account=a.get("account"),
        qtimeout=a.get("question_timeout"),
    )
    out = public(s)
    out["reused_live"] = reused
    return text(out)


IMG_EXT = {".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg", ".gif": "image/gif", ".webp": "image/webp"}


def save_upload(s, rel, b64):
    if os.path.isabs(rel):
        raise ValueError("path must be relative to the session workdir")
    wd = Path(os.path.realpath(s["workdir"]))
    dest = Path(os.path.realpath(wd / rel))
    if dest != wd and wd not in dest.parents:
        raise ValueError("path escapes the session workdir")
    safe_path(str(dest))
    data = base64.b64decode(b64)
    if len(data) > MAX_UPLOAD:
        raise ValueError("file exceeds the 10 MB cap")
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_bytes(data)
    return dest, len(data)


def t_session_send(a):
    s = live_session(a)
    msg = a["text"]
    saved = []
    for f in a.get("files") or []:
        dest, n = save_upload(s, f["path"], f["content_base64"])
        saved.append(str(dest))
    if saved:
        msg += "\n\nAttached files (read them from these paths):\n" + "\n".join(f"- {p}" for p in saved)
    tmux_type(s["id"], msg)
    live.setdefault(s["id"], {"hash": None, "changed": time.time()})["changed"] = time.time()
    return text({"sent": True, "session_id": s["id"], "attached": saved})


def resolve_output(s, path):
    p = Path(os.path.expanduser(path))
    if not p.is_absolute():
        p = Path(s["workdir"]) / p
    return safe_path(str(p))


def t_session_files(a):
    """Files created or changed in the session workdir since the session started (newest first)."""
    s = get_session(a["session_id"])
    wd = Path(s["workdir"])
    since = a.get("since") or s.get("started_ts", 0)
    skip = {".git", "node_modules", "__pycache__", ".cache", ".venv", "venv"}
    rows = []
    for root, dirs, files in os.walk(wd):
        dirs[:] = [d for d in dirs if d not in skip and not d.startswith(".")]
        for f in files:
            fp = Path(root) / f
            try:
                st = fp.stat()
            except OSError:
                continue
            if st.st_mtime >= since and not f.startswith("."):
                rows.append({"path": str(fp.relative_to(wd)), "size": st.st_size, "modified": st.st_mtime,
                             "image": fp.suffix.lower() in IMG_EXT})
        if len(rows) > 2000:
            break
    rows.sort(key=lambda r: -r["modified"])
    return text({"workdir": str(wd), "files": rows[:200]})


def t_download_file(a):
    """Return a file (base64). Images are also returned as image content so clients can display them."""
    s = get_session(a["session_id"])
    p = resolve_output(s, a["path"])
    if not p.is_file():
        raise ValueError(f"not a file: {a['path']}")
    data = p.read_bytes()
    if len(data) > MAX_UPLOAD:
        raise ValueError(f"file is {len(data)} bytes; the cap is 10 MB")
    b64 = base64.b64encode(data).decode()
    meta = {"name": p.name, "path": str(p), "size": len(data)}
    mime = IMG_EXT.get(p.suffix.lower())
    if mime:
        return {"content": [{"type": "text", "text": json.dumps(meta)},
                            {"type": "image", "data": b64, "mimeType": mime}]}
    return {"content": [{"type": "text", "text": json.dumps({**meta, "content_base64": b64})}]}


def t_session_stop(a):
    s = live_session(a)
    refresh_status(s)
    if s["status"] == "idle":
        return text({"interrupted": False, "note": "agent already idle at its prompt", "status": "idle"})
    tmux("send-keys", "-t", s["id"], "C-c")
    last, since = None, None
    deadline = time.time() + 12
    while time.time() < deadline:
        time.sleep(1)
        cur = pane(s["id"], 40)
        if cur == last:
            since = since or time.time()
            if time.time() - since >= 2.5:
                break
        else:
            since = None
        last = cur
    live[s["id"]] = {"hash": None, "changed": time.time() - IDLE_AFTER - 1}
    return text({"interrupted": True, "session_alive": tmux_alive(s["id"]), "last_output": pane(s["id"], 15)})


def t_session_model(a):
    """Switch the model inside a running session via the agent's own /model command."""
    s = live_session(a)
    model = a.get("model", "").strip()
    tpl = SLASH[s["agent"]]["model"]
    if s["agent"] == "claude":
        if not model:
            raise ValueError("model is required for claude (for example haiku, sonnet, opus)")
        # Claude's /model also rewrites "model" in ~/.claude/settings.json; put the old value back
        # so a remote switch only affects this session, not the user's own default.
        cfg = HOME / ".claude" / "settings.json"
        try:
            before = json.loads(cfg.read_text()).get("model")
        except Exception:
            before = None
        tmux_type(s["id"], tpl.format(m=model))
        s["model"] = model
        save_state()
        time.sleep(3)
        try:
            d = json.loads(cfg.read_text())
            if before is not None and d.get("model") != before:
                d["model"] = before
                cfg.write_text(json.dumps(d, indent=2) + "\n")
        except Exception:
            pass
        return text({"sent": tpl.format(m=model), "output": pane(s["id"], 25),
                     "note": "global Claude default left unchanged"})
    # codex / antigravity open a picker: open it, return it, let the caller choose with session_send/keys
    tmux_type(s["id"], tpl)
    time.sleep(2.5)
    out = pane(s["id"], 30)
    if model:
        tmux_type(s["id"], model, enter=True)
        time.sleep(2.5)
        out = pane(s["id"], 30)
        s["model"] = model
        save_state()
    return text({"sent": tpl + (f" then {model}" if model else ""),
                 "note": "picker-based model switch; check the output and screenshot to confirm",
                 "output": out})


def t_session_usage(a):
    """Show usage/status by running the agent's own usage command, then close the dialog."""
    s = live_session(a)
    cmd = SLASH[s["agent"]]["usage"]
    tmux_type(s["id"], cmd)
    time.sleep(3.5)
    out = pane(s["id"], 45)
    if s["agent"] == "claude":
        tmux("send-keys", "-t", s["id"], "Escape")
    return text({"sent": cmd, "output": out})


def t_session_screenshot(a):
    s = get_session(a["session_id"])
    r = subprocess.run(["import", "-display", f":{s['display']}", "-window", "root", "png:-"],
                       capture_output=True, timeout=20)
    if r.returncode != 0 or not r.stdout:
        raise RuntimeError(f"screenshot failed: {r.stderr.decode()[:200]}")
    return {"content": [{"type": "image", "data": base64.b64encode(r.stdout).decode(), "mimeType": "image/png"}]}


def t_upload_file(a):
    dest, n = save_upload(get_session(a["session_id"]), a["path"], a["content_base64"])
    return text({"saved_path": str(dest), "size": n})


def _files_path(rel):
    p = (FILES_ROOT / str(rel).lstrip("/")).resolve()
    if p != FILES_ROOT and FILES_ROOT not in p.parents:
        raise ValueError("path escapes the file-server folder")
    return p


def t_import_file(a):
    """Copy a file from the file-server folder (~/optima-files) into the session workdir. No size cap."""
    s = get_session(a["session_id"])
    src = _files_path(a["files_path"])
    if not src.is_file():
        raise ValueError(f"not in the file server: {a['files_path']}")
    rel = a.get("path") or src.name
    if os.path.isabs(rel):
        raise ValueError("path must be relative to the session workdir")
    wd = Path(os.path.realpath(s["workdir"]))
    dest = Path(os.path.realpath(wd / rel))
    if dest != wd and wd not in dest.parents:
        raise ValueError("path escapes the session workdir")
    safe_path(str(dest))
    dest.parent.mkdir(parents=True, exist_ok=True)
    import shutil
    shutil.copyfile(src, dest)
    return text({"saved_path": str(dest), "size": dest.stat().st_size})


def t_export_file(a):
    """Copy a session file into the file-server folder (outbox/<session>/) so it can be fetched with no size cap."""
    s = get_session(a["session_id"])
    src = resolve_output(s, a["path"])
    if not src.is_file():
        raise ValueError(f"not a file: {a['path']}")
    rel = a.get("files_path") or f"outbox/{s['id']}/{src.name}"
    dest = _files_path(rel)
    dest.parent.mkdir(parents=True, exist_ok=True)
    import shutil
    shutil.copyfile(src, dest)
    h = hashlib.sha256()
    with open(dest, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return text({"files_path": str(dest.relative_to(FILES_ROOT)), "size": dest.stat().st_size, "sha256": h.hexdigest()})


def t_stop_session(a):
    end_session(a["session_id"])
    return text({"stopped": True, "session_id": a["session_id"]})


def t_read_file(a):
    data = safe_path(a["path"]).read_bytes()
    if len(data) > 2_000_000:
        raise ValueError("file larger than 2 MB; read it with run_shell")
    return text(data.decode("utf-8", "replace"))


def t_write_file(a):
    p = safe_path(a["path"])
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(a["content"])
    return text({"written": str(p), "size": len(a["content"].encode())})


def t_list_dir(a):
    p = safe_path(a.get("path", "~"))
    rows = []
    for e in sorted(p.iterdir()):
        try:
            rows.append({"name": e.name, "type": "dir" if e.is_dir() else "file", "size": e.lstat().st_size})
        except OSError:
            pass
    return text({"path": str(p), "entries": rows})


def t_run_shell(a):
    cwd = safe_path(a["cwd"]) if a.get("cwd") else HOME
    timeout = min(int(a.get("timeout", 60)), 600)
    try:
        r = subprocess.run(["bash", "-lc", a["command"]], capture_output=True, text=True, timeout=timeout, cwd=cwd)
        return text({"exit_code": r.returncode, "stdout": r.stdout[-20000:], "stderr": r.stderr[-8000:]})
    except subprocess.TimeoutExpired:
        raise RuntimeError(f"command timed out after {timeout}s")


# ----------------------------------------------------------- model listing
CLAUDE_CFG = HOME / ".claude.json"
# Catalog entries this ChatGPT account is known to reject (see DEFAULT_MODELS comment).
REJECTED_CODEX = {"gpt-6.1-terra": "rejected for this ChatGPT account (400 model_not_found)"}


def _models_codex():
    # codex's own catalog; hidden entries are internal routing models, not user-selectable
    cat = json.loads(sh(["codex", "debug", "models"], timeout=45).stdout)["models"]
    rows = []
    for m in cat:
        if m.get("visibility") != "list":
            continue
        row = {"id": m["slug"], "source": "live"}
        if m["slug"] in REJECTED_CODEX:
            row["notes"] = REJECTED_CODEX[m["slug"]]
        rows.append(row)
    return rows


def _models_agy():
    rows = []
    for line in sh(["agy", "models"], timeout=45).stdout.splitlines():
        if "\t" in line:                    # "<id>\t<label>"; skips the "Fetching..." header
            mid, label = line.split("\t", 1)
            rows.append({"id": mid.strip(), "source": "live", "notes": label.strip()})
    return rows


def _models_claude():
    # claude has no model-list command: aliases from `claude --help`, plus options cached in ~/.claude.json
    rows = [{"id": a, "source": "config", "notes": "alias; claude has no model-list command"}
            for a in ("haiku", "sonnet", "opus", "fable")]
    try:
        opts = json.loads(CLAUDE_CFG.read_text()).get("additionalModelOptionsCache") or []
        rows += [{"id": o["value"], "source": "config", "notes": f"cached option: {o.get('label', '')}"} for o in opts]
    except Exception:
        pass
    return rows


MODEL_PROBES = {"claude": _models_claude, "codex": _models_codex, "antigravity": _models_agy}


def list_models_for(agent):
    try:
        rows = MODEL_PROBES[agent]()
        if rows:
            return {"agent": agent, "models": rows}
        err = "probe returned no models"
    except Exception as e:
        err = f"{type(e).__name__}: {e}"
    # live probe failed: fall back to the server's configured default, labelled as config
    return {"agent": agent, "models": [{"id": DEFAULT_MODELS[agent], "source": "config",
                                        "notes": f"live probe failed ({err}); server default"}]}


def t_list_models(a):
    agent = (a.get("agent") or "").strip()
    if agent:
        if agent not in MODEL_PROBES:
            raise ValueError("agent must be claude, codex or antigravity")
        return text(list_models_for(agent))
    return text([list_models_for(g) for g in MODEL_PROBES])


def S(props, required=()):
    return {"type": "object", "properties": props, "required": list(required)}


STR = {"type": "string"}
SID = {"session_id": {"type": "string", "description": "Session id from start_session"}}
TOOLS = [
    ("list_pcs", "List the PCs behind this gateway (this one) with tunnel hostnames.", S({}), t_list_pcs),
    ("pc_info", "PC name, hostname, server version and agent availability.", S({}), t_pc_info),
    ("list_models", "Models each agent can use on this PC. codex and antigravity are probed live from their CLIs; "
     "claude has no list command, so its entries are config. Every model carries source: live or config.",
     S({"agent": {"type": "string", "enum": ["claude", "codex", "antigravity"], "description": "Omit for all three"}}),
     t_list_models),
    ("start_session", "Start a visible agent session (own VNC display + xterm + tmux). Claude runs with permissions bypassed.",
     S({"agent": {"type": "string", "enum": ["claude", "codex", "antigravity"]},
        "task": {"type": "string", "description": "First prompt"},
        "workdir": {"type": "string", "description": "Working directory inside home (default: home)"},
        "model": {"type": "string", "description": "Optional model (defaults: claude haiku, codex gpt-5.6-terra, antigravity gemini-3.8-flash-medium)"},
        "account": {"type": "string", "description": "Account name from account_list (default: the agent's default account)"},
        "question_timeout": {"type": "integer", "description": "Seconds before an unanswered agent question is auto-answered with 'do what's best' (default 60, 0 = never)"}},
       ["agent", "task"]), t_start_session),
    ("session_answer", "Answer the question an agent is waiting on (see pending_question in session_status). "
     "answer = option number/label for menus, or free text. Unanswered questions are auto-answered after the timeout.",
     S({**SID, "answer": STR}, ["session_id", "answer"]), t_session_answer),
    ("account_list", "List accounts per agent (claude/codex/antigravity), the default, and whether each is logged in.",
     S({}), t_account_list),
    ("account_add", "Add a named account and start a visible login session for it (login URL/code is in its output).",
     S({"agent": {"type": "string", "enum": ["claude", "codex", "antigravity"]}, "name": STR}, ["agent", "name"]),
     t_account_add),
    ("account_default", "Set which account new sessions use by default for an agent.",
     S({"agent": {"type": "string", "enum": ["claude", "codex", "antigravity"]}, "name": STR}, ["agent", "name"]),
     t_account_default),
    ("session_switch_account", "Continue a session's work on another account (e.g. usage ran out): starts a new "
     "session with the same agent/workdir and hands over recent output; ends the old one unless end_old=false.",
     S({**SID, "account": STR, "task": STR, "model": STR, "end_old": {"type": "boolean"}}, ["session_id", "account"]),
     t_session_switch_account),
    ("session_list", "List all sessions with status, display, workdir, start time.", S({}), t_session_list),
    ("session_status", "Session status plus the last 40 output lines (falls back to native/saved history when finished).", S(SID, ["session_id"]), t_session_status),
    ("session_output", "Recent output of the session from its tmux pane (falls back to native/saved history when finished).",
     S({**SID, "lines": {"type": "integer", "default": 100}}, ["session_id"]), t_session_output),
    ("history_sessions", "Search & list previous native agent sessions on this PC (claude, codex, antigravity), like /resume.",
     S({"agent": {"type": "string", "enum": ["claude", "codex", "antigravity"], "description": "Omit for all three"},
        "query": {"type": "string", "description": "Case-insensitive search text across title, preview, path, id"},
        "workdir": {"type": "string", "description": "Optional working directory filter"},
        "account": {"type": "string", "description": "Optional account name"},
        "limit": {"type": "integer", "default": 40}}),
     t_history_sessions),
    ("history_output", "Load full historical transcript for a previous native session (or finished gateway session).",
     S({"agent": {"type": "string", "enum": ["claude", "codex", "antigravity"]},
        "native_id": {"type": "string", "description": "Native session UUID from history_sessions"},
        "session_id": {"type": "string", "description": "Or gateway session_id"},
        "account": {"type": "string"},
        "lines": {"type": "integer", "default": 300}}),
     t_history_output),
    ("resume_session", "Resume a previous session natively (claude --resume / -c, codex resume / --last, agy --conversation / -c) in a visible tmux/VNC session.",
     S({"session_id": {"type": "string", "description": "Gateway session id or native UUID to resume"},
        "native_id": {"type": "string", "description": "Native session UUID from history_sessions"},
        "agent": {"type": "string", "enum": ["claude", "codex", "antigravity"], "description": "Required with native_id or continue_last"},
        "continue_last": {"type": "boolean", "description": "Continue most recent session (-c / --last) when native_id is omitted"},
        "task": {"type": "string", "description": "Optional follow-up prompt after resuming"},
        "workdir": {"type": "string", "description": "Working directory inside home"},
        "model": {"type": "string", "description": "Optional model override"},
        "account": {"type": "string", "description": "Optional account name"},
        "question_timeout": {"type": "integer", "description": "Seconds before unanswered dialogs auto-answer"}}),
     t_resume_session),
    ("session_send", "Type text plus Enter into the session (follow-up prompt). Optional files "
     "[{path, content_base64}] (images or any file, 10 MB each) are saved in the workdir and their paths added to the prompt.",
     S({**SID, "text": STR, "files": {"type": "array", "items": S({"path": STR, "content_base64": STR},
                                                                  ["path", "content_base64"])}},
       ["session_id", "text"]), t_session_send),
    ("session_files", "List files the agent created or changed in the session workdir since it started.",
     S({**SID, "since": {"type": "number", "description": "Unix time; default session start"}}, ["session_id"]),
     t_session_files),
    ("download_file", "Download a file (relative to the session workdir, or any path in home) as base64; "
     "images also come back as image content. Max 10 MB.",
     S({**SID, "path": STR}, ["session_id", "path"]), t_download_file),
    ("session_stop", "Interrupt the latest run (Ctrl-C) and leave the session alive.",
     S(SID, ["session_id"]), t_session_stop),
    ("session_model", "Switch the model in a running session (claude: /model <name>; codex/antigravity: picker).",
     S({**SID, "model": STR}, ["session_id"]), t_session_model),
    ("session_usage", "Show usage/status of the agent in a session (/usage or /status).",
     S(SID, ["session_id"]), t_session_usage),
    ("session_screenshot", "PNG screenshot of the session's VNC display.", S(SID, ["session_id"]), t_session_screenshot),
    ("upload_file", "Write a file (base64, max 10 MB) into the session workdir.",
     S({**SID, "path": {"type": "string", "description": "Relative to session workdir"}, "content_base64": STR},
       ["session_id", "path", "content_base64"]), t_upload_file),
    ("import_file", "Copy a file the client put on the file server (~/optima-files) into the session workdir (no size cap; "
     "use the tailnet file server for big files).",
     S({**SID, "files_path": STR, "path": {"type": "string", "description": "Destination relative to workdir (default: file name)"}},
       ["session_id", "files_path"]), t_import_file),
    ("export_file", "Copy a session file into the file server (outbox/<session>/) so the client can fetch it over the tailnet "
     "with no size cap; returns files_path, size and sha256.",
     S({**SID, "path": STR, "files_path": STR}, ["session_id", "path"]), t_export_file),
    ("stop_session", "End the whole session: agent, tmux, xterm and Xvnc.", S(SID, ["session_id"]), t_stop_session),
    ("read_file", "Read a text file inside the home directory.", S({"path": STR}, ["path"]), t_read_file),
    ("write_file", "Write a text file inside the home directory.",
     S({"path": STR, "content": STR}, ["path", "content"]), t_write_file),
    ("list_dir", "List a directory inside the home directory.", S({"path": STR}), t_list_dir),
    ("run_shell", "Run a bash command as this user (cwd inside home, timeout max 600 s).",
     S({"command": STR, "cwd": STR, "timeout": {"type": "integer"}}, ["command"]), t_run_shell),
]
TOOLMAP = {n: f for n, _, _, f in TOOLS}


# ------------------------------------------------------------------- http
def rpc(msg):
    mid, method, params = msg.get("id"), msg.get("method"), msg.get("params") or {}
    if mid is None:
        return None  # notification
    try:
        if method == "initialize":
            want = params.get("protocolVersion")
            res = {"protocolVersion": want if want in SUPPORTED else SUPPORTED[0],
                   "capabilities": {"tools": {"listChanged": False}},
                   "serverInfo": {"name": f"optima-mcp-{PC}", "version": VERSION}}
        elif method == "ping":
            res = {}
        elif method == "tools/list":
            res = {"tools": [{"name": n, "description": d, "inputSchema": sch} for n, d, sch, _ in TOOLS]}
        elif method == "tools/call":
            fn = TOOLMAP.get(params.get("name"))
            if not fn:
                return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32602, "message": "unknown tool"}}
            try:
                res = fn(params.get("arguments") or {})
            except Exception as e:
                res = {"isError": True, "content": [{"type": "text", "text": f"{type(e).__name__}: {e}"}]}
        else:
            return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32601, "message": f"method not found: {method}"}}
        return {"jsonrpc": "2.0", "id": mid, "result": res}
    except Exception as e:
        return {"jsonrpc": "2.0", "id": mid, "error": {"code": -32603, "message": str(e)}}


class H(BaseHTTPRequestHandler):
    protocol_version = "HTTP/1.1"

    def log_message(self, *a):
        pass

    def send(self, code, body=b"", ctype="application/json", extra=None):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(body)))
        for k, v in (extra or {}).items():
            self.send_header(k, v)
        self.end_headers()
        self.wfile.write(body)

    def authed(self):
        h = self.headers.get("Authorization", "")
        return h.startswith("Bearer ") and hmac.compare_digest(h[7:].strip(), TOKEN_FILE.read_text().strip())

    def do_GET(self):
        if self.path.split("?")[0] in ("/client.zip", f"/optima-mcp-client-{PC}.zip"):
            f = CFG / "public" / f"optima-mcp-client-{PC}.zip"      # contains no token; safe to serve openly
            if f.exists():
                return self.send(200, f.read_bytes(), "application/zip",
                                 {"Content-Disposition": f'attachment; filename="{f.name}"'})
            return self.send(404, b'{"error":"client zip not found"}')
        if self.path == "/healthz":
            return self.send(200, b"ok", "text/plain")
        if self.path.split("?")[0] == "/mcp":
            if not self.authed():
                return self.send(401, b'{"error":"unauthorized"}')
            return self.send(405, b'{"error":"no SSE stream; use POST"}', extra={"Allow": "POST"})
        self.send(404, b'{"error":"not found"}')

    def do_DELETE(self):
        if not self.authed():
            return self.send(401, b'{"error":"unauthorized"}')
        self.send(200, b"{}")

    def do_POST(self):
        if self.path.split("?")[0] != "/mcp":
            return self.send(404, b'{"error":"not found"}')
        if not self.authed():
            return self.send(401, b'{"error":"unauthorized"}', extra={"WWW-Authenticate": "Bearer"})
        n = int(self.headers.get("Content-Length") or 0)
        try:
            msg = json.loads(self.rfile.read(n) or b"{}")
        except Exception:
            return self.send(400, b'{"jsonrpc":"2.0","id":null,"error":{"code":-32700,"message":"parse error"}}')
        if isinstance(msg, list):
            out = [r for r in (rpc(m) for m in msg) if r]
            body = json.dumps(out).encode() if out else b""
        else:
            r = rpc(msg)
            body = json.dumps(r).encode() if r else b""
        if not body:
            return self.send(202)
        self.send(200, body)


def main():
    CFG.mkdir(parents=True, exist_ok=True)
    SESS_DIR.mkdir(exist_ok=True)
    if not TOKEN_FILE.exists():
        sys.exit(f"missing {TOKEN_FILE}")
    if not TMUX_CONF.exists():
        TMUX_CONF.write_text("set -g history-limit 20000\nset -g status off\nset -g mouse on\n")
    load_state()
    load_accounts()
    ACC_DIR.mkdir(exist_ok=True)
    reattach()
    threading.Thread(target=poller, daemon=True).start()
    def serve(addr):
        srv = ThreadingHTTPServer((addr, PORT), H)
        srv.daemon_threads = True
        print(f"optima-mcp {VERSION} for {PC} listening on {addr}:{PORT}", flush=True)
        srv.serve_forever()

    def serve_tailnet():                 # never 0.0.0.0: only the Tailscale address; retry until Tailscale is up
        while True:
            _, ip = tailscale_info()
            if ip:
                try:
                    return serve(ip)
                except OSError as e:
                    print(f"tailnet bind failed ({e}); retrying", flush=True)
                    _ts["ip"] = None
            time.sleep(5)

    threading.Thread(target=serve_tailnet, daemon=True).start()
    serve("127.0.0.1")


if __name__ == "__main__":
    main()
