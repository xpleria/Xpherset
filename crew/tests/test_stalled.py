import contextlib
import datetime as dt
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import unittest
import uuid
from unittest import mock

ROOT = Path(__file__).resolve().parent


class CrewTests(unittest.TestCase):
    def setUp(self):
        self.home = ROOT / ('fake-' + uuid.uuid4().hex)
        self.logs = self.home / 'crew' / 'logs'
        self.logs.mkdir(parents=True)
        self.now = time.time()
        self.env = dict(os.environ, CREW_HOME=str(self.home), PYTHONDONTWRITEBYTECODE='1')

    def send_record(self, sender, target, kind, minutes, project='a', thread='123', ref='topic'):
        return {'ts': self.now - minutes * 60, 'time': 'unused', 'from': sender, 'to': target,
                'type': kind, 'ref': ref, 'reply_needed': 'none', 'project': project, 'thread': thread}

    def records(self, *records):
        (self.logs / 'sends.jsonl').write_text(''.join(json.dumps(r) + '\n' for r in records), encoding='utf-8')

    def turn(self, minutes, kind='end', thread='123'):
        stamp = dt.datetime.fromtimestamp(self.now - minutes * 60).strftime('%Y-%m-%d %H:%M:%S')
        text = f'{stamp} researcher ' + (f'start ({thread})' if kind == 'start' else f'ok: crew message (ack) sent this turn ({thread})') + '\n'
        with (self.logs / 'turn-end.log').open('a', encoding='utf-8') as f:
            f.write(text)

    def check(self, *args):
        return subprocess.run([sys.executable, str(ROOT.parent / 'crew_stalled.py'), *args], env=self.env,
                              capture_output=True, text=True, encoding='utf-8')

    def task_ack(self, minutes=90, project='a', thread='123'):
        return (self.send_record('default', 'researcher', 'task', minutes + 1, project, thread),
                self.send_record('researcher', 'default', 'ack', minutes, project, '999'))

    def test_stalled_after_end(self):
        self.records(*self.task_ack()); self.turn(89)
        p = self.check('--json')
        self.assertEqual(p.returncode, 2, p.stderr)
        self.assertEqual(json.loads(p.stdout)[0]['state'], 'STALLED')

    def test_report_closes(self):
        self.records(*self.task_ack(), self.send_record('researcher', 'default', 'report', 80))
        p = self.check('--all', '--json'); self.assertEqual(json.loads(p.stdout), [])

    def test_later_start_working(self):
        self.records(*self.task_ack()); self.turn(80); self.turn(70, 'start')
        p = self.check('--all', '--json'); self.assertEqual(json.loads(p.stdout)[0]['state'], 'working')
        self.assertEqual(p.returncode, 0)

    def test_waiting_and_override(self):
        self.records(*self.task_ack(20)); self.turn(19)
        p = self.check('--all', '--json'); self.assertEqual(json.loads(p.stdout)[0]['state'], 'waiting')
        self.assertEqual(p.returncode, 0)
        p = self.check('--check-minutes', '10', '--json'); self.assertEqual(p.returncode, 2)

    def test_projects_are_isolated(self):
        self.records(*self.task_ack(project='a'), *self.task_ack(project='b', thread='456'),
                     self.send_record('researcher', 'default', 'report', 80, 'a'))
        self.turn(70, thread='456')
        p = self.check('--all', '--json'); self.assertEqual([x['project'] for x in json.loads(p.stdout)], ['b'])
        p = self.check('--project', 'a', '--json'); self.assertEqual(json.loads(p.stdout), [])

    def test_empty(self):
        p = self.check(); self.assertEqual(p.returncode, 0); self.assertIn('no sends', p.stdout.lower())

    def test_stubbed_delivery_and_dry_run(self):
        crew = self.home / 'crew'; crew.mkdir(exist_ok=True)
        (crew / 'addresses.json').write_text(json.dumps({'aliases': {}, 'roles': {
            'default': {'name':'OrchestratorBot','title':'Orchestrator','bot':'1'},
            'researcher': {'name':'ResearcherBot','title':'Researcher','bot':'2'}},
            'projects': {'a': {'threads': {'researcher':'123'}}}}), encoding='utf-8')
        body = self.home / 'body.txt'; body.write_text('Hello', encoding='utf-8')
        args = ['crew_send.py', '--from', 'default', '--to', 'researcher', '--type', 'task',
                '--ref', 'ref', '--reply', 'yes', '--body', str(body)]
        p = subprocess.run([sys.executable, str(ROOT.parent / 'crew_send.py'), *args[1:], '--dry-run'],
                           env=self.env, capture_output=True, text=True, encoding='utf-8')
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertEqual(p.stdout, '[dry-run] to ResearcherBot in thread 123 as profile default:\n<@2> [CREW] From: Orchestrator -> To: Researcher\nType: task\nRef: ref\nReply needed: yes\n\nHello\n\n')
        self.assertFalse((self.logs / 'sends.jsonl').exists())
        with mock.patch.dict(os.environ, self.env), mock.patch.object(sys, 'argv', args):
            spec = importlib.util.spec_from_file_location('crew_send_test', ROOT.parent / 'crew_send.py')
            module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
            result = subprocess.CompletedProcess([], 0, stdout='{"message_id": "42"}', stderr='')
            with mock.patch.object(module, 'hermes_exe', return_value='stub'), mock.patch.object(module.subprocess, 'run', return_value=result), mock.patch.object(module.tempfile, 'tempdir', str(self.home)), mock.patch.object(Path, 'unlink'), contextlib.redirect_stdout(io.StringIO()):
                module.main()
        record = json.loads((self.logs / 'sends.jsonl').read_text(encoding='utf-8'))
        self.assertEqual((record['from'], record['to'], record['type'], record['ref'], record['message_id']), ('default','researcher','task','ref','42'))


if __name__ == '__main__':
    unittest.main()
