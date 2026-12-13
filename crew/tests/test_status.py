import contextlib
import datetime as dt
import io
import json
import os
import sqlite3
import subprocess
import sys
import time
import unittest
import uuid
from pathlib import Path
from unittest.mock import patch
import crew_presence
import crew_send
import crew_status

ROOT = Path(__file__).parent / ('status-fixture-' + uuid.uuid4().hex)
HOME = ROOT / 'home'
CREW = HOME / 'crew'
(CREW / 'logs').mkdir(parents=True)
MAP = ROOT / 'map.yaml'
MAP.write_text('channels:\n', encoding='utf-8')
ENV = dict(os.environ, GIT_CONFIG_NOSYSTEM='1', GIT_TERMINAL_PROMPT='0', GIT_OPTIONAL_LOCKS='0')

def git(path, *args):
    p = subprocess.run(['git', '-C', str(path), '-c', 'user.name=Fixture', '-c', 'user.email=<EMAIL>', *args], env=ENV, capture_output=True, text=True)
    if p.returncode:
        raise AssertionError((args, p.stdout, p.stderr))
    return p.stdout.strip()

def repo(name):
    path = ROOT / name
    path.mkdir()
    git(path, 'init', '-q', '-b', 'main')
    (path / 'tracked.txt').write_text('one')
    git(path, 'add', 'tracked.txt')
    git(path, 'commit', '-qm', 'fixture')
    return path

CLEAN = repo('clean')
DIRTY = repo('dirty')
(DIRTY / 'tracked.txt').write_text('dirty')
(DIRTY / 'untracked.txt').write_text('extra')
AHEAD = repo('ahead')
BARE = ROOT / 'remote.git'
BARE.mkdir()
git(BARE, 'init', '--bare', '-q')
git(AHEAD, 'remote', 'add', 'origin', str(BARE))
git(BARE, 'fetch', '-q', str(AHEAD), 'HEAD:refs/heads/main')
git(AHEAD, 'fetch', '-q', 'origin', 'main:refs/remotes/origin/main')
git(AHEAD, 'config', 'branch.main.remote', 'origin')
git(AHEAD, 'config', 'branch.main.merge', 'refs/heads/main')
(AHEAD / 'tracked.txt').write_text('two')
git(AHEAD, 'add', 'tracked.txt')
git(AHEAD, 'commit', '-qm', 'fixture unpushed')

PROFILES = ['busy', 'old', 'job', 'dirty', 'ahead', 'stalled', 'unknown', 'safe', 'wake', 'dead', 'other']
THREADS = {p: str(1000+i) for i, p in enumerate(PROFILES)}
ADDR = {'projects': {'p': {'channel': '99', 'threads': THREADS,
    'worktrees': {'dirty': [str(DIRTY)], 'ahead': [str(AHEAD)], 'safe': [str(CLEAN)], 'job': [str(CLEAN)]}}}}
(CREW / 'addresses.json').write_text(json.dumps(ADDR), encoding='utf-8')
now = time.time()
for profile in PROFILES:
    if profile == 'unknown':
        continue
    directory = CREW / 'presence' / profile
    directory.mkdir(parents=True)
    started = now - (4*3600 if profile == 'old' else 60)
    state = 'busy' if profile in ('busy', 'old') else 'idle'
    (directory / (THREADS[profile] + '.json')).write_text(json.dumps({'state': state,
       'turn_started': dt.datetime.fromtimestamp(started).astimezone().isoformat(),
       'turn_ended': dt.datetime.now().astimezone().isoformat()}))
# crew_stalled only considers turn log, not presence.
task_time = now - 7200
(CREW / 'logs/sends.jsonl').write_text(json.dumps({'ts': task_time, 'from':'default', 'to':'stalled', 'type':'task', 'project':'p', 'thread':THREADS['stalled']}) + '\n')
stamp = dt.datetime.fromtimestamp(now - 3600).strftime('%Y-%m-%d %H:%M:%S')
(CREW / 'logs/turn-end.log').write_text(f"{stamp} stalled end: done ({THREADS['stalled']}) session=x\n")
for profile in ('wake','dead','other'):
    folder = HOME / 'profiles' / profile
    folder.mkdir(parents=True)
    pid = 99999999 if profile == 'dead' else os.getpid()
    thread = '555555' if profile == 'other' else THREADS[profile]
    (folder / 'processes.json').write_text(json.dumps([{'pid':pid, 'command':'build test', 'notify_on_complete':True, 'watcher_thread_id':thread}]))
PROCESSES = [{'pid':12345, 'command':'builder ' + str(CLEAN), 'cwd':''}]

class StatusTests(unittest.TestCase):
    def rows(self, **kw):
        return crew_status.collect(HOME, ADDR, processes=kw.pop('processes', PROCESSES), map_path=MAP, **kw)
    def state(self, profile):
        return next(r['state'] for r in self.rows() if r['profile'] == profile)
    def test_busy(self): self.assertEqual(self.state('busy'), 'busy')
    def test_busy_old(self): self.assertEqual(self.state('old'), 'busy?')
    def test_job(self): self.assertEqual(self.state('job'), 'job')
    def test_dirty_and_untracked(self):
        self.assertEqual(self.state('dirty'), 'unsaved')
        self.assertEqual(crew_status.git_state(DIRTY)['untracked'], 1)
    def test_ahead(self):
        self.assertEqual(self.state('ahead'), 'unsaved')
        self.assertEqual(crew_status.git_state(AHEAD)['ahead'], 1)
    def test_stalled(self): self.assertEqual(self.state('stalled'), 'stalled')
    def test_unknown(self): self.assertEqual(self.state('unknown'), 'unknown')
    def test_safe(self):
        (CLEAN / 'untracked.txt').write_text('not dirty')
        row = self.rows(processes=[], profile_filter='safe')[0]
        self.assertEqual(row['state'], 'safe')
        self.assertEqual(row['worktrees'][0]['untracked'], 1)
    def test_waking_job(self):
        self.assertEqual(self.state('wake'), 'job')
        with patch.object(crew_send, 'HERE', CREW):
            self.assertFalse(crew_send.known_idle('wake', THREADS['wake']))
    def test_dead_and_other_thread(self):
        self.assertEqual(self.state('dead'), 'safe')
        self.assertEqual(self.state('other'), 'safe')
        with patch.object(crew_send, 'HERE', CREW):
            self.assertTrue(crew_send.known_idle('dead', THREADS['dead']))
            self.assertTrue(crew_send.known_idle('other', THREADS['other']))
    def test_delegation(self):
        root = HOME / 'profiles/safe'
        root.mkdir(parents=True, exist_ok=True)
        db = sqlite3.connect(root / 'state.db')
        db.execute('create table async_delegations (delegation_id, origin_session, parent_session_id, state, delivery_state)')
        db.execute('insert into async_delegations values (?, ?, ?, ?, ?)', ('d', 'discord:thread:' + THREADS['safe'], '', 'running', 'pending'))
        db.commit(); db.close()
        self.assertEqual(self.rows(processes=[], profile_filter='safe')[0]['state'], 'job')
        db = sqlite3.connect(root / 'state.db')
        db.execute("update async_delegations set state='completed', delivery_state='delivered'")
        db.commit(); db.close()
    def test_gateway_raw_id_fallback(self):
        folder = HOME / 'profiles/gateway/logs'
        folder.mkdir(parents=True, exist_ok=True)
        folder.joinpath('gateway.log').write_text('2026-01-01 01:00:00,000 INFO gateway.run: inbound message: platform=discord user=x chat=8002 msg=x\n')
        addr = {'projects': {'p': {'threads': {'gateway':'8002'}, 'worktrees': {'gateway': []}}}}
        self.assertEqual(crew_status.collect(HOME, addr, processes=[], map_path=MAP)[0]['state'], 'busy?')
    def test_project_worktrees_discovery(self):
        map_path = ROOT / 'discovery.yaml'
        map_path.write_text('channels:\n  "99":\n    projects:\n      - name: fixture\n        path: ' + str(CLEAN).replace('\\\\', '/') + '\n')
        address = {'projects': {'p': {'channel':'99', 'threads':{}}}}
        rows = crew_status.collect(HOME, address, processes=[], map_path=map_path)
        self.assertEqual(rows[0]['profile'], 'project worktrees')
        self.assertEqual(rows[0]['state'], 'safe')
    def test_filters_and_exit(self):
        self.assertEqual(self.rows(project_filter='missing'), [])
        self.assertEqual(len(self.rows(profile_filter='busy')), 1)
        self.assertTrue(all(r['state'] != 'safe' for r in self.rows(not_safe=True)))
        with patch.object(crew_status, 'HOME', HOME), patch.object(crew_status, 'MAP', MAP), patch.object(crew_status, 'process_list', return_value=[]), contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(crew_status.main(['--project','p','--profile','busy','--json']), 1)
            self.assertEqual(json.loads(out.getvalue())[0]['state'], 'busy')
        with patch.object(crew_status, 'HOME', HOME), patch.object(crew_status, 'MAP', MAP), patch.object(crew_status, 'process_list', return_value=[]), contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(crew_status.main(['--project','missing']), 0)

if __name__ == '__main__':
    unittest.main(verbosity=2)
