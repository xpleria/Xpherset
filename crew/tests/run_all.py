"""Run every live crew test from any cwd. Usage: py <crew>/tests/run_all.py
Puts <crew> on sys.path (the tests import crew_send, crew_status, ... as modules),
runs each test file, then removes the temp homes the tests leave behind."""
import os
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CREW = HERE.parent
env = dict(os.environ, PYTHONPATH=str(CREW), PYTHONDONTWRITEBYTECODE="1")
failed = []
for t in sorted(HERE.glob("test_*.py")):
    r = subprocess.run([sys.executable, str(t)], cwd=str(CREW), env=env, capture_output=True, text=True)
    last = (r.stdout + r.stderr).strip().splitlines()[-1:] or ["(no output)"]
    print(f"{'ok  ' if r.returncode == 0 else 'FAIL'} {t.name}: {last[0][:120]}")
    if r.returncode:
        failed.append(t.name)
for pat in ("fake-*", "tmp*", "test-home-*", "send-test-*", "status-fixture-*"):
    for p in HERE.glob(pat):
        if p.is_dir():
            shutil.rmtree(p, ignore_errors=True)
print("ALL PASS" if not failed else f"FAILED: {', '.join(failed)}")
sys.exit(1 if failed else 0)
