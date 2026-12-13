import importlib.util
import json
import os
import shutil
import tempfile
import threading
import time
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
REAL = Path(os.environ.get('CREW_ADDRESSES') or HERE.parent / 'addresses.example.json')
home = Path(tempfile.mkdtemp(prefix='test-home-', dir=HERE))
(home / 'crew' / 'state').mkdir(parents=True)
shutil.copyfile(REAL, home / 'crew' / 'addresses.json')
addr = json.loads(REAL.read_text(encoding='utf-8'))
profile, thread = next((p, str(t)) for proj in addr['projects'].values() for p, t in proj.get('threads', {}).items() if p != 'default' and t and proj['threads'].get('default') and p in addr['roles'])
os.environ.update(CREW_HOOK_PROFILE=profile, CREW_HOOK_HOME=str(home), CREW_HOOK_DRYRUN='1')
spec = importlib.util.spec_from_file_location('crew_hook_test', HERE.parent / 'hook' / 'handler.py')
hook = importlib.util.module_from_spec(spec)
spec.loader.exec_module(hook)
notices = home / 'crew/logs/turn-end-notices.txt'
state = home / 'crew/state' / (profile + '.json')
log = home / 'profiles' / profile / 'logs/agent.log'
log.parent.mkdir(parents=True)

def run(name, sent=None, expected=False, message='', platform='discord', thread_id=thread, response='', error_log=False, extra=None, contains=None):
    before = notices.read_text(encoding='utf-8') if notices.exists() else ''
    sid = 'test-' + name
    ctx = dict(platform=platform, thread_id=thread_id, session_id=sid, message=message, response=response)
    if extra:
        ctx.update(extra)
    hook.handle('agent:start', ctx)
    state.write_text(json.dumps({'to': 'default', 'type': sent, 'last_sent': time.time()}), encoding='utf-8')
    if error_log:
        time.sleep(0.01)
        stamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S,%f')[:23]
        with log.open('a', encoding='utf-8') as f:
            f.write(f"{stamp} WARNING [{sid}] agent.conversation_loop: Retrying error: {{'resets_at': 1797039146}}\n")
            f.write(f'{stamp} ERROR [{sid}] agent.conversation_loop: API call failed after 3 retries. HTTP 429: The usage limit has been reached\n')
    hook.handle('agent:end', ctx)
    for t in list(threading.enumerate()):
        if t.name == 'crew-turn-end':
            t.join(3)
    after = notices.read_text(encoding='utf-8') if notices.exists() else ''
    new = after[len(before):]
    assert bool(new) == expected, (name, new)
    if contains:
        assert contains.lower() in new.lower(), (name, new)
    logs = (home / 'crew/logs/turn-end.log').read_text(encoding='utf-8')
    assert f'start ({thread_id}) session={sid}' in logs and f'session={sid}' in logs.split('end:')[-1], name
    print('PASS', name)

run('a-report', sent='report')
run('b-ack', sent='ack', expected=True, contains='acked but sent no report/status/blocker')
run('c-nothing', expected=True)
run('d-orch-ack', message='[CREW] From: Orchestrator\nReply needed: none')
run('e-429-log', sent='report', expected=True, error_log=True, contains='HTTP 429')
assert 'reset ' in notices.read_text(encoding='utf-8')
run('f-non-discord', platform='telegram')
run('g-unknown-thread', thread_id='unknown-thread')
run('h-error-overrides-ack', message='[CREW] From: Orchestrator\nReply needed: none', extra={'interrupted': True}, expected=True, contains='interrupted')
run('i-response-error', sent='report', response='API call failed: HTTP 429', expected=True, contains='HTTP 429')
print('All 9 tests passed.')

from unittest.mock import patch
ctx = dict(platform='discord', thread_id=thread, session_id='presence-test',
           message='[CREW] From: Orchestrator\nRef: topic @ branch\n')
presence = home / 'crew/presence' / profile / (thread + '.json')
with patch.object(hook.os, 'replace', wraps=hook.os.replace) as replace:
    hook.handle('agent:start', ctx)
    assert replace.call_count == 1
    source, dest = replace.call_args.args
    assert Path(source).parent == Path(dest).parent
    assert Path(dest) == presence
record = json.loads(presence.read_text(encoding='utf-8'))
assert record['state'] == 'busy' and record['turn_ended'] is None
assert record['last_task_ref'] == 'topic @ branch'
ctx['message'] = ''
hook.handle('agent:end', ctx)
record2 = json.loads(presence.read_text(encoding='utf-8'))
assert record2['state'] == 'idle' and record2['turn_ended']
assert record2['turn_started'] == record['turn_started']
assert record2['last_task_ref'] == 'topic @ branch'
hook.handle('agent:start', dict(ctx, thread_id='unknown-presence'))
assert not (presence.parent / 'unknown-presence.json').exists()
old_profile = hook.PROFILE
hook.PROFILE = 'default'
default_thread = next(p['threads']['default'] for p in addr['projects'].values() if p['threads'].get('default'))
hook.handle('agent:start', dict(ctx, thread_id=default_thread))
default_presence = home / 'crew/presence/default' / (default_thread + '.json')
assert json.loads(default_presence.read_text(encoding='utf-8'))['state'] == 'busy'
hook.handle('agent:end', dict(ctx, thread_id=default_thread))
assert json.loads(default_presence.read_text(encoding='utf-8'))['state'] == 'idle'
hook.PROFILE = old_profile
print('PASS presence busy, idle, ref, unknown, default, atomic replace')
old_profile = hook.PROFILE
hook.PROFILE = 'chief-of-staff'
shared = next(str(t) for p in addr['projects'].values() for who, t in p['threads'].items()
              if who == hook.PROFILE and sum(str(q['threads'].get(who)) == str(t) for q in addr['projects'].values()) > 1)
hook.handle('agent:start', dict(ctx, thread_id=shared))
shared_path = home / 'crew/presence/chief-of-staff' / (shared + '.json')
shared_record = json.loads(shared_path.read_text(encoding='utf-8'))
assert shared_record['project'] is None
assert set(shared_record['projects']) == {name for name, p in addr['projects'].items() if p['threads'].get('chief-of-staff') == shared}
hook.PROFILE = old_profile
print('PASS shared thread lists all projects and null project')
