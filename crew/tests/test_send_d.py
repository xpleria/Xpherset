import contextlib
import io
import json
import sys
import tempfile
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import crew_send
import crew_stalled

root = Path(tempfile.mkdtemp(prefix='send-test-', dir=Path(__file__).parent))
tempfile.tempdir = str(root)
crew = root / 'crew'
crew.mkdir()
crew_send.HERE = crew
addr = {'aliases': {}, 'roles': {n: {'name': n, 'title': n, 'bot': n} for n in ('default', 'a', 'b', 'c')},
        'projects': {'p': {'threads': {'default': '0', 'a': '1', 'b': '2', 'c': '3'}}}}
(crew / 'addresses.json').write_text(json.dumps(addr))
body = root / 'body.txt'
body.write_text('hello')
base = ['crew_send.py', '--from', 'default', '--to', 'a,b,c', '--type', 'task', '--ref', 'ref', '--reply', 'none', '--body', str(body), '--project', 'p']
(crew / 'presence' / 'a').mkdir(parents=True)
(crew / 'presence' / 'a' / '1.json').write_text('{"state":"idle"}')
(crew / 'presence' / 'b').mkdir(parents=True)
(crew / 'presence' / 'b' / '2.json').write_text('{"state":"busy"}')
output = io.StringIO()
with patch.object(sys, 'argv', base + ['--if-active']), patch.object(crew_send, 'hermes_exe', return_value='stub'), patch.object(crew_send.subprocess, 'run', return_value=SimpleNamespace(stdout='{"message_id":"x"}', stderr='', returncode=0)) as run, patch.object(Path, 'unlink'), contextlib.redirect_stdout(output):
    crew_send.cli()
assert run.call_count == 2
records = [json.loads(x) for x in (crew / 'logs/sends.jsonl').read_text().splitlines()]
assert [r['type'] for r in records] == ['skipped-idle', 'task', 'task']
assert set(crew_stalled.find_open(records)) == {('p', 'b'), ('p', 'c')}
assert 'skipped a: idle' in output.getvalue()
assert json.loads((crew / 'state/default.json').read_text())['to'] == 'c'
print('PASS multi-recipient, presence idle/busy/unknown, log and state; skipped ignored')
(crew / 'logs/turn-end.log').write_text('2026-01-01 01:00:00 c end: ok (3) session=x\n')
assert crew_send.known_idle('c', '3')
assert not crew_send.known_idle('b', '2')
print('PASS turn log fallback and presence priority')
with patch.object(sys, 'argv', base), patch.object(crew_send, 'hermes_exe', return_value='stub'), patch.object(crew_send.subprocess, 'run', side_effect=[SimpleNamespace(stdout='', stderr='bad', returncode=1), SimpleNamespace(stdout='{}', stderr='', returncode=0), SimpleNamespace(stdout='{}', stderr='', returncode=0)]) as run, patch.object(Path, 'unlink'), contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
    try:
        crew_send.cli()
        raise AssertionError('failure must exit nonzero')
    except SystemExit as exc:
        assert exc.code == 1
    assert run.call_count == 3
print('PASS partial delivery failure yields nonzero and continues')
profile_home = root / 'profiles/a'
profile_home.mkdir(parents=True)
(profile_home / 'processes.json').write_text(json.dumps([{'pid': __import__('os').getpid(), 'command': 'fixture job', 'notify_on_complete': True, 'watcher_thread_id': '1'}]))
single = base[:]
single[single.index('--to') + 1] = 'a'
with patch.object(sys, 'argv', single + ['--if-active']), patch.object(crew_send, 'hermes_exe', return_value='stub'), patch.object(crew_send.subprocess, 'run', return_value=SimpleNamespace(stdout='{}', stderr='', returncode=0)) as run, patch.object(Path, 'unlink'), contextlib.redirect_stdout(io.StringIO()):
    crew_send.cli()
assert run.call_count == 1
print('PASS idle recipient with waking background job is delivered (stub)')
