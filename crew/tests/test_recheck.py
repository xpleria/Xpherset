import contextlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import crew_send
import crew_stalled
import crew_status

class Recheck(unittest.TestCase):
    def test_scenarios(self):
        for second, dry, failed, expected in [('active',False,False,1),('idle',False,False,0),('unknown',False,False,1),('active',True,False,0),('active',False,True,1)]:
            with self.subTest(second=second,dry=dry,failed=failed), contextlib.nullcontext(tempfile.mkdtemp(dir=Path(__file__).parent)) as temp:
                root=Path(temp); crew=root/'crew'; crew.mkdir()
                roles={n:{'name':n,'title':n,'bot':n} for n in ('default','a')}
                (crew/'addresses.json').write_text(json.dumps({'aliases':{},'roles':roles,'projects':{'p':{'threads':{'a':'1'}}}}))
                body=root/'body'; body.write_text('hello')
                args=['send','--from','default','--to','a','--type','task','--ref','r','--reply','none','--body',str(body),'--if-active'] + (['--dry-run'] if dry else [])
                proc=SimpleNamespace(stdout='{}',stderr='failure',returncode=int(failed))
                with patch.object(crew_send,'HERE',crew), patch.object(sys,'argv',args), patch.object(crew_send,'recipient_state',side_effect=['idle',second]), patch.object(Path,'unlink'), patch.object(crew_send,'hermes_exe',return_value='stub'), patch.object(crew_send.subprocess,'run',return_value=proc) as run, contextlib.redirect_stdout(io.StringIO()) as out, contextlib.redirect_stderr(io.StringIO()):
                    if failed:
                        with self.assertRaises(SystemExit) as exc: crew_send.cli()
                        self.assertEqual(exc.exception.code,1)
                    else: crew_send.cli()
                    self.assertEqual(run.call_count,expected)
                    if second != 'idle' and not failed:
                        self.assertIn('late delivery a:',out.getvalue())
                if not dry:
                    records=[json.loads(line) for line in (crew/'logs/sends.jsonl').read_text().splitlines()]
                    self.assertEqual(records[0]['type'],'skipped-idle')
                    if expected and not failed:
                        self.assertEqual([r['type'] for r in records],['skipped-idle','task','late-delivery'])
                        self.assertEqual(records[-1]['reason'],second)
                        self.assertIn(('p','a'),crew_stalled.find_open(records))
                    else: self.assertEqual(crew_stalled.find_open(records),{})
    def test_delivered_not_rechecked(self):
        with contextlib.nullcontext(tempfile.mkdtemp(dir=Path(__file__).parent)) as temp:
            root=Path(temp); crew=root/'crew';crew.mkdir();body=root/'body';body.write_text('hi')
            roles={n:{'name':n,'title':n,'bot':n} for n in ('default','a')}
            (crew/'addresses.json').write_text(json.dumps({'aliases':{},'roles':roles,'projects':{'p':{'threads':{'a':'1'}}}}))
            args=['send','--from','default','--to','a','--type','task','--ref','r','--reply','none','--body',str(body),'--if-active']
            with patch.object(crew_send,'HERE',crew),patch.object(sys,'argv',args),patch.object(crew_send,'recipient_state',side_effect=['active','idle']) as state,patch.object(Path,'unlink'), patch.object(crew_send,'hermes_exe',return_value='stub'),patch.object(crew_send.subprocess,'run',return_value=SimpleNamespace(stdout='{}',stderr='',returncode=0)) as run,contextlib.redirect_stdout(io.StringIO()):
                crew_send.cli(); self.assertEqual(state.call_count,1);self.assertEqual(run.call_count,1)
    def test_status_snapshot(self):
        with contextlib.nullcontext(tempfile.mkdtemp(dir=Path(__file__).parent)) as temp:
            root=Path(temp);(root/'crew').mkdir();(root/'crew/addresses.json').write_text('{}'); snapshot=root/'snap.json'
            def row(state): return {'project':'p','profile':'a','thread':'1','state':state,'worktrees':[],'processes':[],'waking':[]}
            with patch.object(crew_status,'HOME',root),patch.object(crew_status,'collect',side_effect=[[row('safe')],[row('busy')],[row('safe')]]),contextlib.redirect_stdout(io.StringIO()) as out:
                self.assertEqual(crew_status.main(['--save',str(snapshot)]),0)
                self.assertEqual(crew_status.main(['--diff-from',str(snapshot)]),1)
                self.assertIn('safe -> busy',out.getvalue())
                self.assertEqual(crew_status.main(['--diff-from',str(snapshot)]),0)

if __name__=='__main__': unittest.main()
