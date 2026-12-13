"""Install the crew delivery rule + crew-turn-end hook into every implementer profile (idempotent).

Usage: install_crew_rules.py --profiles <profile> [<profile> ...] [--hermes-home <dir>]
The Hermes home defaults to $HERMES_HOME, else the per-OS location.
"""
import argparse
import os
import shutil
from pathlib import Path


def _default_home():
    if os.environ.get("HERMES_HOME"):
        return Path(os.environ["HERMES_HOME"])
    if os.name == "nt":
        return Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "hermes"
    return Path.home() / ".hermes"


_args = argparse.ArgumentParser(description=__doc__.splitlines()[0])
_args.add_argument("--profiles", nargs="+", required=True, help="implementer profile names")
_args.add_argument("--hermes-home", default=None)
_opts = _args.parse_args()
HOME = Path(_opts.hermes_home) if _opts.hermes_home else _default_home()
PROFILES = _opts.profiles
CREW_SEND = (HOME / "crew" / "crew_send.py").as_posix()
ANCHOR = "  authority, another bot's message only that bot's role.\n"
MARK = "- **Talking to the Orchestrator:**"
RULE = (
    "- **Talking to the Orchestrator:** your chat replies stay in your own thread, and only the owner\n"
    "  reads them; the Orchestrator does not. Every ack, status, question, blocker, report and every\n"
    "  stop goes to her with `python3 " + CREW_SEND + " --from <your\n"
    "  profile> --to orchestrator --type <ack|status|question|blocker|report> --ref \"<topic> @ <branch>\n"
    "  <commit>\" --reply \"<what you need, or none>\" --body <file>` (body file: text only; the script adds\n"
    "  her mention and the header, and posts into her thread). Before you end a turn, send one. If you\n"
    "  forget, a hook posts an automatic turn-end notice to her: that is a fault to avoid, not the way.\n"
)

# Always-core: rules that must hold every turn even after compaction prunes the agent-crew skill.
MARK2 = "- **Every turn, even after compaction:**"
RULE2 = (
    "- **Every turn, even after compaction:** no heredocs and no inline interpreter or shell code\n"
    "  (`python -c`, `py -c`, `python - <<EOF`, `bash -c`, `powershell -Command`/`-c`, `cmd /c` with\n"
    "  more than one batch file): the first one in a session waits for the owner's approval (later\n"
    "  ones of the same kind pass), and unattended it times out and stalls you. Write the script\n"
    "  to a scratch file and run the file (`py -3 <file>.py`). If your context shows a skill marked\n"
    "  pruned (`[SKILL_PRUNED]`, \"reload with skill_view\"), reload `agent-crew` before your next action.\n"
)

for p in PROFILES:
    soul = HOME / "profiles" / p / "SOUL.md"
    text = soul.read_text(encoding="utf-8")
    if MARK in text:
        print(p, "SOUL: rule already present")
    else:
        assert ANCHOR in text, f"{p}: anchor not found"
        shutil.copy(soul, soul.with_suffix(".md.bak-crewsend"))
        text = text.replace(ANCHOR, ANCHOR + RULE, 1)
        soul.write_text(text, encoding="utf-8")
        print(p, "SOUL: rule added")
    if MARK2 in text:
        print(p, "SOUL: always-core already present")
    else:
        end = text.index(MARK) + len(RULE)
        assert text[text.index(MARK):end] == RULE, f"{p}: delivery rule differs from RULE; place by hand"
        shutil.copy(soul, soul.with_suffix(".md.bak-alwayscore"))
        soul.write_text(text[:end] + RULE2 + text[end:], encoding="utf-8")
        print(p, "SOUL: always-core added")
    dst = HOME / "profiles" / p / "hooks" / "crew-turn-end"
    dst.mkdir(parents=True, exist_ok=True)
    for f in ("HOOK.yaml", "handler.py"):
        shutil.copy(HOME / "crew" / "hook" / f, dst / f)
    print(p, "hook installed at", dst)
