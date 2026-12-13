"""Review test: the checker must parse the NEW hook log lines (with session=)."""
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import crew_stalled  # noqa: E402

lines = [
    "2026-12-12 01:20:00 researcher start (111) session=20261212_005514_3a8ebd19",
    "2026-12-12 01:35:13 researcher end: notice queued: error (111) session=20261212_005514_3a8ebd19",
    "2026-12-12 02:00:00 lead-engineer start (222) session=x",
    "2026-12-12 01:00:00 lead-engineer end: ok crew message (report) sent this turn (222) session=x",
    "2026-12-12 00:59:00 senior-developer ok: crew message (ack) sent this turn (333)",
    "2026-12-12 00:59:01 senior-developer notice sent to 999: exit 0 ",
]
with tempfile.TemporaryDirectory() as d:
    p = Path(d) / "turn-end.log"
    p.write_text("\n".join(lines) + "\n", encoding="utf-8")
    t = crew_stalled.turns(p)
assert t[("researcher", "111")][1] == "end", t
assert t[("lead-engineer", "222")][1] == "start", t
assert t[("senior-developer", "333")][1] == "end", t
assert ("senior-developer", "999") not in t, t
print("PASS new-format parsing", t)
