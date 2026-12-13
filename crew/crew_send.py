"""Send a crew message the one correct way.

    python3 <HERMES_HOME>/crew/crew_send.py \
        --from junior-developer --to orchestrator --type report \
        --ref "agent-docs/... @ branch abc1234" --reply "none" --body <file> [--project <name>] [--dry-run]

It looks the target up in addresses.json, puts the target bot's mention first, adds the
[CREW] header, posts into the TARGET's thread as the sender's own bot (hermes send), and
records the send in state/<from>.json (the crew-turn-end hook reads it). The body file
holds only the message text: no mention, no header.
"""
import argparse
import json
import os
import datetime
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

HERE = Path(os.environ["CREW_HOME"]) / "crew" if os.environ.get("CREW_HOME") else Path(__file__).resolve().parent
TYPES = {"task", "question", "answer", "report", "blocker", "ack", "status"}


def load_addresses():
    return json.loads((HERE / "addresses.json").read_text(encoding="utf-8"))


def resolve_role(addr, name):
    key = name.strip().lower()
    key = addr["aliases"].get(key, key)
    if key not in addr["roles"]:
        sys.exit(f"crew_send: unknown role '{name}'. Known: {', '.join(addr['roles'])} (or {', '.join(addr['aliases'])})")
    return key


def hermes_exe():
    exe = shutil.which("hermes")
    if exe:
        return exe
    fallback = Path.home() / "AppData/Local/hermes/hermes-agent/.hermes/bin/hermes"
    if fallback.exists():
        return str(fallback)
    sys.exit("crew_send: cannot find the hermes executable")


def recipient_state(target, thread):
    import crew_presence
    if crew_presence.background_jobs(HERE.parent, target, str(thread)):
        return 'active'
    try:
        data = json.loads((HERE / 'presence' / target / (str(thread) + '.json')).read_text(encoding='utf-8'))
        if isinstance(data, dict) and data.get('state') in ('busy', 'idle'):
            return 'idle' if data['state'] == 'idle' else 'active'
    except (OSError, ValueError, TypeError):
        pass
    try:
        import crew_stalled
        event = crew_stalled.turns(HERE / 'logs' / 'turn-end.log').get((target, str(thread)))
        return ('idle' if event[1] == 'end' else 'active') if event else 'unknown'
    except (OSError, ValueError, TypeError):
        return 'unknown'


def known_idle(target, thread):
    return recipient_state(target, thread) == 'idle'


def main(late=False):
    ap = argparse.ArgumentParser(description="Send a crew message into the target's thread.")
    ap.add_argument("--from", dest="sender", required=True, help="your profile, e.g. junior-developer")
    ap.add_argument("--to", dest="target", required=True, help="target role or name, e.g. orchestrator")
    ap.add_argument("--type", required=True, help="|".join(sorted(TYPES)))
    ap.add_argument("--ref", required=True, help="topic path @ branch commit")
    ap.add_argument("--reply", required=True, help='what you need back, or "none"')
    ap.add_argument("--body", required=True, help="file with the message text (no mention, no header)")
    ap.add_argument("--project", help="project key in addresses.json (default: the only one)")
    ap.add_argument("--thread", help="topic thread id overriding the role's default thread (e.g. a Chief of Staff topic thread)")
    ap.add_argument("--dry-run", action="store_true", help="print the message and target, send nothing")
    ap.add_argument("--if-active", action="store_true", help="skip recipients known to be idle")
    ap.add_argument("--recheck-after", type=float, default=0, help="delay before re-check, up to 120 seconds")
    a = ap.parse_args()
    if not 0 <= a.recheck_after <= 120:
        ap.error("--recheck-after must be between 0 and 120")

    addr = load_addresses()
    sender = resolve_role(addr, a.sender)
    target = resolve_role(addr, a.target)
    if sender == target:
        sys.exit("crew_send: sender and target are the same role")
    mtype = a.type.strip().lower()
    if mtype not in TYPES:
        sys.exit(f"crew_send: --type must be one of {sorted(TYPES)}")

    projects = addr["projects"]
    if a.project:
        if a.project not in projects:
            sys.exit(f"crew_send: unknown project '{a.project}'. Known: {', '.join(projects)}")
        project = a.project
    elif len(projects) == 1:
        project = next(iter(projects))
    else:
        sys.exit(f"crew_send: several projects; pass --project ({', '.join(projects)})")
    thread = a.thread or projects[project]["threads"].get(target)
    if not thread:
        sys.exit(f"crew_send: project '{project}' has no thread for role '{target}'")

    body = Path(a.body).read_text(encoding="utf-8-sig").strip()
    if not body:
        sys.exit("crew_send: body file is empty")
    if body.lstrip().startswith("<@") or body.lstrip().startswith("[CREW]"):
        sys.exit("crew_send: the body must not carry the mention or the [CREW] header; crew_send adds both")

    roles = addr["roles"]
    if a.if_active and not late and known_idle(target, thread):
        print(f"skipped {roles[target]['name']}: idle")
        if not a.dry_run:
            ts = time.time()
            entry = {'ts': ts, 'time': datetime.datetime.fromtimestamp(ts).astimezone().isoformat(),
                     'from': sender, 'to': target, 'type': 'skipped-idle', 'ref': a.ref,
                     'reply_needed': a.reply, 'project': project, 'thread': thread}
            log_dir = HERE / 'logs'
            log_dir.mkdir(parents=True, exist_ok=True)
            with (log_dir / 'sends.jsonl').open('a', encoding='utf-8') as log:
                log.write(json.dumps(entry, ensure_ascii=True) + '\n')
        return (target, thread, roles[target]["name"], a.recheck_after)
    text = (
        f"<@{roles[target]['bot']}> [CREW] From: {roles[sender]['title']} -> To: {roles[target]['title']}\n"
        f"Type: {mtype}\n"
        f"Ref: {a.ref}\n"
        f"Reply needed: {a.reply}\n\n"
        f"{body}\n"
    )

    if a.dry_run:
        print(f"[dry-run] to {roles[target]['name']} in thread {thread} as profile {sender}:\n{text}")
        return

    with tempfile.NamedTemporaryFile("w", encoding="utf-8", suffix=".txt", delete=False) as fh:
        fh.write(text)
        msg_path = fh.name
    cmd = [hermes_exe()]
    if sender != "default":
        cmd += ["-p", sender]
    cmd += ["send", "--to", f"discord:{thread}", "--file", msg_path, "--json"]
    proc = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace", stdin=subprocess.DEVNULL)
    out = (proc.stdout or "") + (proc.stderr or "")
    try:
        Path(msg_path).unlink()
    except OSError:
        pass
    if proc.returncode != 0:
        print(out.strip())
        sys.exit(f"crew_send: hermes send failed (exit {proc.returncode}); the message was NOT delivered")

    try:
        ts = time.time()
        entry = {"ts": ts, "time": datetime.datetime.fromtimestamp(ts).astimezone().isoformat(),
                 "from": sender, "to": target, "type": mtype, "ref": a.ref,
                 "reply_needed": a.reply, "project": project, "thread": thread}
        try:
            output_json = json.loads(proc.stdout or "")
            if isinstance(output_json, dict) and output_json.get("message_id") is not None:
                entry["message_id"] = output_json["message_id"]
        except (ValueError, TypeError):
            pass
        log_dir = HERE / "logs"
        log_dir.mkdir(parents=True, exist_ok=True)
        with (log_dir / "sends.jsonl").open("a", encoding="utf-8") as log:
            log.write(json.dumps(entry, ensure_ascii=True) + "\n")
    except Exception:
        pass

    state_dir = HERE / "state"
    state_dir.mkdir(exist_ok=True)
    (state_dir / f"{sender}.json").write_text(json.dumps({
        "last_sent": time.time(), "to": target, "type": mtype, "thread": thread, "project": project,
    }), encoding="utf-8")
    if late:
        ts = time.time()
        entry = {'ts': ts, 'time': datetime.datetime.fromtimestamp(ts).astimezone().isoformat(),
                 'from': sender, 'to': target, 'type': 'late-delivery', 'reason': late,
                 'ref': a.ref, 'reply_needed': a.reply, 'project': project, 'thread': thread}
        with (HERE / 'logs' / 'sends.jsonl').open('a', encoding='utf-8') as log:
            log.write(json.dumps(entry, ensure_ascii=True) + '\n')
        print(f"late delivery {roles[target]['name']}: " + ('became active' if late == 'active' else 'unknown'))
    print(f"crew_send: delivered to {roles[target]['name']} ({roles[target]['title']}) in thread {thread}.")
    print(out.strip())


def cli():
    original = sys.argv[:]
    index = next((i for i, arg in enumerate(original) if arg == '--to' or arg.startswith('--to=')), None)
    if index is None:
        return main()
    value = original[index + 1] if original[index] == '--to' and index + 1 < len(original) else original[index][5:]
    targets = value.split(',')
    failed = False
    skipped = []
    def set_target(target):
        sys.argv = original[:]
        if original[index] == '--to':
            sys.argv[index + 1] = target.strip()
        else:
            sys.argv[index] = '--to=' + target.strip()
    try:
        for target in targets:
            set_target(target)
            try:
                result = main()
                if result:
                    skipped.append((target, result))
            except SystemExit as exc:
                if exc.code not in (0, None):
                    if len(targets) == 1:
                        raise
                    print(f'crew_send: {target}: {exc.code}', file=sys.stderr)
                    failed = True
            except Exception as exc:
                if len(targets) == 1:
                    raise
                print(f'crew_send: {target}: {exc}', file=sys.stderr)
                failed = True
        if skipped:
            delay = skipped[0][1][3]
            if delay:
                time.sleep(delay)
            for target, (role, thread, name, _) in skipped:
                state = recipient_state(role, thread)
                if state == 'idle':
                    if '--dry-run' in original:
                        print(f'[dry-run] re-check {name}: still idle; no delivery')
                    continue
                if '--dry-run' in original:
                    print(f'[dry-run] late delivery {name}: ' + ('became active' if state == 'active' else 'unknown'))
                    continue
                set_target(target)
                try:
                    main(late=state)
                except SystemExit as exc:
                    if exc.code not in (0, None):
                        print(f'crew_send: {target}: {exc.code}', file=sys.stderr)
                        failed = True
                except Exception as exc:
                    print(f'crew_send: {target}: {exc}', file=sys.stderr)
                    failed = True
    finally:
        sys.argv = original
    if failed:
        raise SystemExit(1)


if __name__ == "__main__":
    cli()
