"""Read-only evidence of background work routed to a crew session."""
import ctypes
import json
import os
import re
import sqlite3
from pathlib import Path


def profile_home(home, profile):
    return Path(home) if profile == 'default' else Path(home) / 'profiles' / profile


def pid_alive(pid):
    try:
        pid = int(pid)
        if pid <= 0:
            return False
        if os.name == 'nt':
            kernel = ctypes.WinDLL('kernel32', use_last_error=True)
            kernel.OpenProcess.argtypes = [ctypes.c_ulong, ctypes.c_int, ctypes.c_ulong]
            kernel.OpenProcess.restype = ctypes.c_void_p
            kernel.CloseHandle.argtypes = [ctypes.c_void_p]
            kernel.GetExitCodeProcess.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_ulong)]
            handle = kernel.OpenProcess(0x1000, False, pid)
            if not handle:
                return ctypes.get_last_error() == 5  # access denied: conservatively alive
            code = ctypes.c_ulong()
            try:
                return not kernel.GetExitCodeProcess(handle, ctypes.byref(code)) or code.value == 259
            finally:
                kernel.CloseHandle(handle)
        os.kill(pid, 0)
        return True
    except PermissionError:
        return True
    except (OSError, ValueError, TypeError, OverflowError):
        return False


def contains_thread(value, thread):
    # Match the complete identifier, not a prefix of another Discord ID.
    return bool(re.search(r'(?<!\d)' + re.escape(str(thread)) + r'(?!\d)', str(value or '')))


def background_jobs(home, profile, thread, alive=pid_alive):
    root = profile_home(home, profile)
    found = []
    session_id = ''
    try:
        record = json.loads((Path(home) / 'crew' / 'presence' / profile / (str(thread) + '.json')).read_text(encoding='utf-8'))
        session_id = str(record.get('session_id') or '')
    except (OSError, ValueError, TypeError):
        pass
    if not session_id:
        try:
            with (Path(home) / 'crew/logs/turn-end.log').open(encoding='utf-8', errors='replace') as fh:
                for line in fh:
                    match = re.match(r'^\S+ \S+ (\S+) .* \(([^()]*)\) session=(\S+)', line)
                    if match and match.group(1) == profile and match.group(2) == str(thread):
                        session_id = match.group(3)
        except OSError:
            pass
    checkpoint = root / 'processes.json'
    try:
        entries = json.loads(checkpoint.read_text(encoding='utf-8-sig'))
        if not isinstance(entries, list):
            raise ValueError('invalid checkpoint')
        for entry in entries if isinstance(entries, list) else []:
            if not isinstance(entry, dict):
                continue
            if not (entry.get('notify_on_complete') or entry.get('watch_patterns') or entry.get('heartbeat_seconds')):
                continue
            if not any(contains_thread(entry.get(k), thread) for k in ('watcher_thread_id', 'watcher_chat_id', 'session_key')):
                continue
            if entry.get('pid_scope', 'host') not in ('host', None, ''):
                continue
            if alive(entry.get('pid')):
                found.append({'kind': 'process', 'pid': entry.get('pid'), 'command': str(entry.get('command') or '')})
    except FileNotFoundError:
        pass
    except (OSError, ValueError, TypeError):
        found.append({'kind': 'unknown', 'reason': 'cannot read process checkpoint'})
    # Ledger includes running delegations and undelivered completions. Read only
    # metadata: do not read task/result text or invoke the mutating replay path.
    db = root / 'state.db'
    if db.exists():
        try:
            uri = db.resolve().as_uri() + '?mode=ro'
            with sqlite3.connect(uri, uri=True, timeout=1) as con:
                rows = con.execute("SELECT delegation_id, origin_session, parent_session_id, state, delivery_state FROM async_delegations WHERE state IN ('running','stalling','finalizing') OR delivery_state IN ('pending','claimed')").fetchall()
                for delegation, origin, parent, state, delivery in rows:
                    if contains_thread(origin, thread) or contains_thread(parent, thread) or (session_id and session_id == parent):
                        found.append({'kind': 'delegation', 'id': delegation, 'state': state, 'delivery_state': delivery})
        except sqlite3.Error as exc:
            if 'no such table' not in str(exc).lower():
                found.append({'kind': 'unknown', 'reason': 'cannot read delegation ledger'})
    return found
