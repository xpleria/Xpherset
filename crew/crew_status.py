"""Read-only crew session status; no messages are sent.

Optional addresses.json per-project worktrees format:
  "worktrees": {"default": ["D:/path/to/tree"], "researcher": ["D:/other/tree"]}
When absent, repository roots are mapped by channel from discord-projects.yaml;
all discovered but unattributed trees are listed on a project worktrees row.
CREW_HOME selects the Hermes home. CREW_PROJECT_MAP may select a test map.
"""
import argparse
import contextlib
import datetime as dt
import io
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path
import crew_presence
import crew_stalled

HOME = Path(os.environ.get('CREW_HOME') or os.environ.get('HERMES_HOME') or (Path(os.environ.get('LOCALAPPDATA') or Path.home()) / 'hermes' if os.name == 'nt' else Path.home() / '.hermes'))
MAP = Path(os.environ.get('CREW_PROJECT_MAP') or HOME / 'discord-projects.yaml')


def project_roots(path):
    result = {}
    channel = None
    try:
        lines = path.read_text(encoding='utf-8-sig').splitlines()
    except OSError:
        return result
    in_channels = False
    for line in lines:
        if line == 'channels:':
            in_channels = True
            continue
        if not in_channels:
            continue
        match = re.match(r'^  ["\']?(\d+)["\']?:\s*$', line)
        if match:
            channel = match.group(1)
            result.setdefault(channel, [])
        match = re.match(r'^\s{8}path:\s*(.*?)\s*$', line)
        if match and channel:
            result[channel].append(match.group(1).strip('"\''))
    return result


def git(path, *args):
    env = dict(os.environ, GIT_OPTIONAL_LOCKS='0', GIT_TERMINAL_PROMPT='0')
    try:
        p = subprocess.run(['git', '-C', str(path), *args], stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           text=True, encoding='utf-8', errors='replace', timeout=3, env=env, stdin=subprocess.DEVNULL)
        return p.stdout if p.returncode == 0 else None
    except (OSError, subprocess.TimeoutExpired):
        return None


def worktrees(path):
    output = git(path, 'worktree', 'list', '--porcelain')
    if output is None:
        return None
    return [line[9:] for line in output.splitlines() if line.startswith('worktree ')]


def git_state(path):
    output = git(path, 'status', '--porcelain=v2', '--branch', '--untracked-files=all')
    if output is None:
        return {'error': 'git status failed', 'dirty': False, 'ahead': 0, 'untracked': 0}
    lines = output.splitlines()
    ahead = next((int(m.group(1)) for line in lines if (m := re.match(r'# branch.ab \+(\d+)', line))), 0)
    return {'dirty': any(line.startswith(('1 ', '2 ', 'u ')) for line in lines),
            'ahead': ahead, 'untracked': sum(line.startswith('? ') for line in lines),
            'upstream': any(line.startswith('# branch.upstream ') for line in lines)}


def process_list():
    # Windows exposes command line but not another process's working directory through CIM.
    if os.name == 'nt':
        cmd = ['powershell', '-NoProfile', '-NonInteractive', '-Command',
               'Get-CimInstance Win32_Process | Select-Object ProcessId,CommandLine | ConvertTo-Json -Compress']
    else:
        cmd = ['ps', '-eo', 'pid=,args=']
    try:
        p = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=6)
        if p.returncode:
            return None
        if os.name == 'nt':
            data = json.loads(p.stdout or '[]')
            if isinstance(data, dict):
                data = [data]
            return [{'pid': item.get('ProcessId'), 'command': item.get('CommandLine') or '', 'cwd': ''} for item in data]
        return [{'pid': int(parts[0]), 'command': parts[1] if len(parts) > 1 else '', 'cwd': ''}
                for line in p.stdout.splitlines() if (parts := line.strip().split(None, 1)) and parts[0].isdigit()]
    except (OSError, ValueError, subprocess.TimeoutExpired):
        return None


def process_for(path, processes):
    needle = str(path).replace('\\', '/').rstrip('/').lower()
    return [p for p in (processes or []) if needle in (str(p.get('command', '')) + ' ' + str(p.get('cwd', ''))).replace('\\', '/').lower()]


def gateway_events(home, profile):
    path = crew_presence.profile_home(home, profile) / 'logs/gateway.log'
    events = {}
    try:
        with path.open(encoding='utf-8', errors='replace') as fh:
            for line in fh:
                match = re.search(r'(inbound message|response ready): platform=discord .*?chat=(\d+)(?:\s|$)', line)
                if not match:
                    continue
                try:
                    stamp = dt.datetime.strptime(line[:23], '%Y-%m-%d %H:%M:%S,%f').timestamp()
                except ValueError:
                    continue
                events[match.group(2)] = (stamp, 'start' if match.group(1) == 'inbound message' else 'end')
    except OSError:
        pass
    return events


def stalled_tasks(crew):
    stream = io.StringIO()
    old = sys.argv, crew_stalled.CREW
    try:
        sys.argv = ['crew_stalled', '--json']
        crew_stalled.CREW = crew
        with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(io.StringIO()):
            code = crew_stalled.main()
        if code not in (0, 2):
            return None
        return {(r['project'], r['member']) for r in json.loads(stream.getvalue())}
    except (ValueError, KeyError, TypeError):
        return None
    finally:
        sys.argv, crew_stalled.CREW = old


def presence_event(crew, profile, thread, turns, gateways):
    try:
        p = json.loads((crew / 'presence' / profile / (thread + '.json')).read_text(encoding='utf-8'))
        state = p.get('state')
        if state in ('busy', 'idle'):
            text = p.get('turn_started' if state == 'busy' else 'turn_ended')
            stamp = dt.datetime.fromisoformat(text).timestamp() if text else None
            return (stamp, 'start' if state == 'busy' else 'end')
    except (OSError, ValueError, TypeError):
        pass
    return turns.get((profile, thread)) or gateways.get(profile, {}).get(thread)


def collect(home, addresses, project_filter=None, profile_filter=None, not_safe=False, processes=None, map_path=None):
    map_path = map_path or MAP
    crew = Path(home) / 'crew'
    turns = crew_stalled.turns(crew / 'logs/turn-end.log')
    stalled = stalled_tasks(crew)
    roots = project_roots(map_path)
    profiles = {profile for project in addresses['projects'].values() for profile in project.get('threads', {})}
    gateways = {profile: gateway_events(home, profile) for profile in profiles}
    if processes is None:
        processes = process_list()
        if processes is not None:
            # CIM lacks cwd; supplement it from the Hermes process checkpoints.
            for profile in profiles:
                checkpoint = crew_presence.profile_home(home, profile) / 'processes.json'
                try:
                    records = json.loads(checkpoint.read_text(encoding='utf-8-sig'))
                    for record in records:
                        if isinstance(record, dict) and record.get('cwd') and crew_presence.pid_alive(record.get('pid')):
                            processes.append({'pid': record['pid'], 'command': record.get('command') or '', 'cwd': record['cwd']})
                except (OSError, ValueError, TypeError):
                    pass
    cache = {}
    rows = []
    now = time.time()
    for key, project in addresses['projects'].items():
        if project_filter and key != project_filter:
            continue
        explicit = project.get('worktrees') or {}
        all_paths = []
        roots_for_project = roots.get(str(project.get('channel')), [])
        root_error = not roots_for_project and not explicit
        for root in roots_for_project:
            found = worktrees(root)
            if found is None:
                root_error = True
            else:
                all_paths.extend(found)
        assigned = {str(p).replace('\\', '/').lower().rstrip('/') for paths in explicit.values() for p in paths}
        unassigned = [p for p in dict.fromkeys(all_paths) if p.replace('\\', '/').lower().rstrip('/') not in assigned]
        def details(paths):
            result = []
            jobs = []
            for path in paths:
                if path not in cache:
                    cache[path] = git_state(path)
                result.append({'path': path, **cache[path]})
                jobs.extend(process_for(path, processes))
            return result, jobs
        for profile, thread in project.get('threads', {}).items():
            if profile_filter and profile != profile_filter:
                continue
            thread = str(thread)
            trees, jobs = details(explicit.get(profile, []))
            waking = crew_presence.background_jobs(home, profile, thread)
            event = presence_event(crew, profile, thread, turns, gateways)
            errors = any(t.get('error') for t in trees) or processes is None or stalled is None or any(w['kind'] == 'unknown' for w in waking)
            if event and event[1] == 'start':
                state = 'busy?' if event[0] and now - event[0] > 10800 else 'busy'
            elif jobs or any(w['kind'] != 'unknown' for w in waking):
                state = 'job'
            elif any(t['dirty'] or t['ahead'] for t in trees):
                state = 'unsaved'
            elif stalled is not None and (key, profile) in stalled:
                state = 'stalled'
            elif not event or errors:
                state = 'unknown'
            else:
                state = 'safe'
            row = {'project': key, 'profile': profile, 'thread': thread, 'state': state,
                   'worktrees': trees, 'processes': jobs, 'waking': waking}
            if not not_safe or state != 'safe':
                rows.append(row)
        # Unassigned paths belong to the project, not to an arbitrary agent.
        if not profile_filter and (unassigned or root_error):
            trees, jobs = details(unassigned)
            error = root_error or processes is None or any(t.get('error') for t in trees)
            state = 'job' if jobs else 'unsaved' if any(t['dirty'] or t['ahead'] for t in trees) else 'unknown' if error else 'safe'
            row = {'project': key, 'profile': 'project worktrees', 'thread': '', 'state': state,
                   'worktrees': trees, 'processes': jobs, 'waking': [], 'discovery_error': root_error}
            if not not_safe or state != 'safe':
                rows.append(row)
    return rows


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--project')
    parser.add_argument('--profile')
    parser.add_argument('--not-safe', action='store_true')
    parser.add_argument('--json', action='store_true')
    parser.add_argument('--save')
    parser.add_argument('--diff-from')
    args = parser.parse_args(argv)
    try:
        addresses = json.loads((HOME / 'crew/addresses.json').read_text(encoding='utf-8-sig'))
        rows = collect(HOME, addresses, args.project, args.profile, False if args.save or args.diff_from else args.not_safe)
        key = lambda r: (r['project'], r['profile'], str(r['thread']))
        old = None
        if args.diff_from:
            snapshot = json.loads(Path(args.diff_from).read_text(encoding='utf-8'))
            if not isinstance(snapshot, list) or any(not isinstance(r, dict) or not all(k in r for k in ('project', 'profile', 'thread', 'state')) for r in snapshot):
                raise ValueError('invalid snapshot')
            old = {key(r): r['state'] for r in snapshot
                   if (not args.project or r['project'] == args.project)
                   and (not args.profile or r['profile'] == args.profile)}
        if args.save:
            Path(args.save).write_text(json.dumps([{k: r[k] for k in ('project', 'profile', 'thread', 'state')} for r in rows], indent=2) + '\n', encoding='utf-8')
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print('crew_status: ' + str(exc), file=sys.stderr)
        return 1
    if old is not None:
        current = {key(r): r['state'] for r in rows}
        changes = [{'project': k[0], 'profile': k[1], 'thread': k[2], 'old': old.get(k, 'unknown'), 'new': current.get(k, 'unknown')} for k in sorted(old.keys() | current.keys()) if old.get(k, 'unknown') != current.get(k, 'unknown')]
        if args.json:
            print(json.dumps(changes, ensure_ascii=True))
        else:
            for c in changes:
                print(f"{c['project']} {c['profile']} {c['thread']}: {c['old']} -> {c['new']}")
        return int(any(c['old'] == 'safe' and c['new'] != 'safe' for c in changes))
    if args.json:
        print(json.dumps(rows, ensure_ascii=True))
    else:
        for r in rows:
            parts = []
            for t in r['worktrees']:
                parts.append(f"{t['path']} dirty={int(t['dirty'])} ahead={t['ahead']} untracked={t['untracked']}" + (' ERROR' if t.get('error') else ''))
            for p in r['processes']:
                parts.append(f"pid={p['pid']} {p['command'][:100]}")
            for p in r['waking']:
                if p['kind'] == 'process':
                    parts.append(f"pid={p['pid']} {p['command'][:100]}")
                elif p['kind'] == 'delegation':
                    parts.append(f"delegation={p['id']} {p['state']}")
                else:
                    parts.append(p['reason'])
            if r.get('discovery_error'):
                parts.append('worktree discovery failed')
            print(f"{r['project']:<24} {r['profile']:<19} {r['thread']:<20} {r['state']:<8} {'; '.join(parts)}")
    return int(any(r['state'] != 'safe' for r in rows))


if __name__ == '__main__':
    sys.exit(main())
