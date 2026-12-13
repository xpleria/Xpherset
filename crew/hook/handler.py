"""crew-turn-end: tell the Orchestrator whenever an implementer's turn ends without a crew message to her.

Installed per implementer profile at <hermes home>/profiles/<profile>/hooks/crew-turn-end/.
Canonical copy: <hermes home>/crew/hook/. Reads <hermes home>/crew/addresses.json and the send
record crew_send.py writes to <hermes home>/crew/state/<profile>.json.

Fires for Discord turns in the profile's own project thread. A report, status,
blocker, answer, question or task sent to the Orchestrator closes the turn; an
ack does not. Failed turns notify even when a closing message was sent. An
Orchestrator message with "Reply needed: none" skips only non-error turns.
"""
import json
import os
import re
from collections import deque
from datetime import datetime
import shutil
import subprocess
import tempfile
import threading
import time
from pathlib import Path

_HANDLER = Path(__file__).resolve()
# Installed at <home>/profiles/<profile>/hooks/crew-turn-end/ (implementers) or at
# <home>/hooks/crew-turn-end/ (the default profile, the Orchestrator).
if _HANDLER.parents[3].name == "profiles":
    _PROFILE_GUESS, _HOME_GUESS = _HANDLER.parents[2].name, _HANDLER.parents[4]
else:
    _PROFILE_GUESS, _HOME_GUESS = "default", _HANDLER.parents[2]
PROFILE = os.environ.get("CREW_HOOK_PROFILE") or _PROFILE_GUESS
HERMES_HOME = Path(os.environ.get("CREW_HOOK_HOME") or _HOME_GUESS)
CREW = HERMES_HOME / "crew"
CLOSING_TYPES = {"report", "status", "blocker", "answer", "question", "task"}
_starts: dict = {}


def _log(line: str) -> None:
    try:
        (CREW / "logs").mkdir(parents=True, exist_ok=True)
        with open(CREW / "logs" / "turn-end.log", "a", encoding="utf-8") as fh:
            fh.write(f"{time.strftime('%Y-%m-%d %H:%M:%S')} {PROFILE} {line}\n")
    except OSError:
        pass


def _project_for(addr: dict, thread: str):
    for key, proj in addr.get("projects", {}).items():
        if proj.get("threads", {}).get(PROFILE) == thread:
            return key, proj
    return None, None


def _presence(event_type: str, context: dict, thread: str, sid: str) -> None:
    """Best-effort atomic presence update, isolated from the notice path."""
    try:
        if 'discord' not in str(context.get('platform', '')).lower():
            return
        addr = json.loads((CREW / 'addresses.json').read_text(encoding='utf-8'))
        projects = [key for key, candidate in addr.get('projects', {}).items()
                    if str(candidate.get('threads', {}).get(PROFILE, '')) == thread]
        if not projects or not re.fullmatch(r'[A-Za-z0-9_-]+', thread):
            return
        project = projects[0] if len(projects) == 1 else None
        directory = CREW / 'presence' / PROFILE
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / (thread + '.json')
        try:
            previous = json.loads(path.read_text(encoding='utf-8'))
        except (OSError, ValueError):
            previous = {}
        now = datetime.now().astimezone().isoformat()
        message = str(context.get('message') or '')
        match = re.search(r'(?m)^Ref:\s*(.*?)\s*$', message) if '[CREW]' in message else None
        started = event_type == 'agent:start'
        record = {'profile': PROFILE, 'thread': thread, 'project': project,
                  'state': 'busy' if started else 'idle',
                  'turn_started': now if started else previous.get('turn_started'),
                  'turn_ended': None if started else now, 'session_id': sid,
                  'last_task_ref': match.group(1) if match else previous.get('last_task_ref'),
                  'updated': now}
        if len(projects) > 1:
            record['projects'] = projects
        with tempfile.NamedTemporaryFile('w', encoding='utf-8', dir=directory,
                                         prefix=thread + '.', suffix='.tmp', delete=False) as fh:
            json.dump(record, fh)
            temp = fh.name
        os.replace(temp, path)
    except Exception:
        pass


def _hermes_exe() -> str:
    return shutil.which("hermes") or str(HERMES_HOME / "hermes-agent/.hermes/bin/hermes")


def _send(thread: str, text: str) -> None:
    try:
        if os.environ.get("CREW_HOOK_DRYRUN") == "1":
            (CREW / "logs").mkdir(parents=True, exist_ok=True)
            with open(CREW / "logs" / "turn-end-notices.txt", "a", encoding="utf-8") as fh:
                fh.write(f"--- {thread} ---\n{text}\n")
            _log(f"notice dry-run to {thread}")
            return
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".txt", delete=False) as fh:
            fh.write(text)
            path = fh.name
        proc = subprocess.run([_hermes_exe(), "-p", PROFILE, "send", "--to", f"discord:{thread}", "--file", path, "--quiet"],
                              capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=120)
        Path(path).unlink(missing_ok=True)
        _log(f"notice sent to {thread}: exit {proc.returncode} {(proc.stderr or '').strip()[:300]}")
    except Exception as exc:  # never break the gateway
        _log(f"notice FAILED: {exc!r}")


def _failure(context: dict, started: float, sid: str) -> str:
    # The gateway exposes response, but not agent_result.error, to this hook.
    for key in ("error", "exception", "interrupted"):
        if context.get(key):
            return f"{key}: {context[key]}"
    for key in ("status", "finish_reason"):
        value = str(context.get(key) or "")
        if value.lower() in {"error", "failed", "failure", "interrupted", "cancelled", "canceled"}:
            return f"{key}: {value}"
    response = str(context.get("response") or "")
    if re.search(r"(?i)(?:api call failed|usage limit (?:has been )?reached|HTTP 429|turn (?:was |ended )?(?:interrupted|failed)|error code:\s*429)", response):
        return response.strip().replace("\n", " ")[:500]
    if not context.get("session_id"):
        return ""
    log = HERMES_HOME / "profiles" / PROFILE / "logs" / "agent.log"
    try:
        with log.open(encoding="utf-8", errors="replace") as fh:
            lines = list(deque(fh, maxlen=200))
    except OSError:
        return ""
    matching = []
    for line in lines:
        if f"[{sid}]" not in line:
            continue
        try:
            stamp = datetime.strptime(line[:23], "%Y-%m-%d %H:%M:%S,%f").timestamp()
        except ValueError:
            continue
        if started - 0.001 <= stamp <= time.time() + 1:
            matching.append(line.strip())
    terminal = [line for line in matching if re.search(
        r"(?i)(?:ERROR .*API call failed after|ERROR .*API (?:call )?(?:failed|error)|turn (?:was |ended )?(?:interrupted|failed)|agent (?:was )?interrupted)", line)]
    if not terminal:
        return ""
    reason = terminal[-1].split("agent.conversation_loop:", 1)[-1].strip()[:400]
    resets = re.findall(r"['\"]?resets_at['\"]?\s*[:=]\s*['\"]?(\d{10})", "\n".join(matching))
    if resets:
        reason += " (reset " + datetime.fromtimestamp(int(resets[-1])).astimezone().isoformat(timespec="seconds") + ")"
    return reason


def handle(event_type: str, context: dict) -> None:
    try:
        thread = str(context.get("thread_id") or context.get("chat_id") or "")
        sid = str(context.get("session_id") or thread)
        if event_type in ("agent:start", "agent:end"):
            _presence(event_type, context, thread, sid)
        if event_type == "agent:start":
            _starts[sid] = time.time()
            _log(f"start ({thread}) session={sid}")
            return
        if event_type != "agent:end":
            return
        started = _starts.pop(sid, time.time() - 3600)
        if "discord" not in str(context.get("platform", "")).lower():
            _log(f"end: skip non-Discord ({thread}) session={sid}")
            return
        addr = json.loads((CREW / "addresses.json").read_text(encoding="utf-8"))
        project, proj = _project_for(addr, thread)
        if not proj:
            _log(f"end: skip unknown thread ({thread}) session={sid}")
            return
        failure = _failure(context, started, sid)
        incoming = str(context.get("message") or "")
        if not failure and "[CREW] From: Orchestrator" in incoming and "Reply needed: none" in incoming:
            _log(f"end: skip Orchestrator reply-needed none ({thread}) session={sid}")
            return
        state_file = CREW / "state" / f"{PROFILE}.json"
        state = json.loads(state_file.read_text(encoding="utf-8")) if state_file.exists() else {}
        sent = state.get("to") == "default" and float(state.get("last_sent", 0)) >= started
        kind = str(state.get("type") or "").lower()
        if not failure and sent and kind in CLOSING_TYPES:
            _log(f"end: ok crew message ({kind}) sent this turn ({thread}) session={sid}")
            return
        orch_thread = proj["threads"].get("default")
        if not orch_thread or PROFILE == "default":
            _log(f"end: skip no Orchestrator destination ({thread}) session={sid}")
            return
        roles = addr["roles"]
        me, orch = roles.get(PROFILE, {}), roles["default"]
        reply = str(context.get("response") or "").strip() or "(no text reply)"
        quoted = "\n".join("> " + ln for ln in reply.splitlines()[:15])
        link = f"https://discord.com/channels/{addr.get('guild', '')}/{thread}"
        reason = (f"Turn ended on an error: {failure}" if failure else
                  "Agent acked but sent no report/status/blocker (or other closing message)." if sent and kind == "ack" else
                  "Turn ended without a closing crew message.")
        text = (
            f"<@{orch['bot']}> [CREW] From: {me.get('title', PROFILE)} -> To: Orchestrator\n"
            f"Type: turn-end (automatic notice)\n"
            f"Ref: {me.get('name', PROFILE)}'s thread {link}\n"
            f"Reply needed: check the thread\n\n"
            f"{reason}\nLast reply (start):\n{quoted}\n"
        )
        threading.Thread(target=_send, args=(orch_thread, text), name="crew-turn-end", daemon=True).start()
        _log(f"end: notice queued: {'error' if failure else 'ack only' if sent and kind == 'ack' else 'no closing message'} ({thread}) session={sid}")
    except Exception as exc:
        _log(f"{event_type} handler error: {exc!r}")
