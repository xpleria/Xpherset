"""Read crew send and turn logs; never send or modify state.

CREW_HOME, if set, is the Hermes home containing crew/. Without it the
script expects to be installed in crew/ alongside crew_send.py.
A new task supersedes the previous open task for the same member/project.
A missing or pre-task turn record is inconclusive (waiting), not stalled.
"""
import argparse
import datetime as dt
import json
import os
from pathlib import Path
import re
import sys
import time

CREW = Path(os.environ['CREW_HOME']) / 'crew' if os.environ.get('CREW_HOME') else Path(__file__).resolve().parent
# Matches both the old hook lines ("... (<thread>)") and the new ones ("... (<thread>) session=<id>").
TURN = re.compile(r'^(\d{4}-\d\d-\d\d \d\d:\d\d:\d\d) (\S+) (.*) \(([^()]*)\)(?: session=\S*)?\s*$')
CLOSING = {'report', 'status', 'blocker', 'answer', 'question'}


def turns(path):
    result = {}
    if not path.exists():
        return result
    for line in path.read_text(encoding='utf-8').splitlines():
        match = TURN.match(line)
        if not match:
            continue
        stamp, member, event, thread = match.groups()
        try:
            ts = dt.datetime.strptime(stamp, '%Y-%m-%d %H:%M:%S').timestamp()
        except ValueError:
            continue
        key = (member, thread)
        # Equal-second lines retain their file order.
        if key not in result or ts >= result[key][0]:
            result[key] = (ts, 'start' if event.strip() == 'start' else 'end')
    return result


def find_open(records):
    active = {}
    for record in sorted(records, key=lambda x: x['ts']):
        sender, target, kind = record['from'], record['to'], record['type']
        project = record.get('project')
        if sender == 'default' and target != 'default' and kind == 'task':
            active[(project, target)] = {'task': record, 'last': None}
        elif target == 'default' and sender != 'default':
            key = (project, sender)
            if key not in active:
                continue
            if kind in CLOSING:
                del active[key]
            elif kind == 'ack':
                active[key]['last'] = record
    return active


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-minutes', type=float, default=60)
    parser.add_argument('--project')
    parser.add_argument('--all', action='store_true', help='also show working and waiting tasks')
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    if args.check_minutes < 0:
        parser.error('--check-minutes must be non-negative')
    path = CREW / 'logs' / 'sends.jsonl'
    if not path.exists() or path.stat().st_size == 0:
        print('[]' if args.json else 'No sends log yet (no sends recorded).')
        return 0
    try:
        with path.open(encoding='utf-8') as f:
            records = [json.loads(line) for line in f if line.strip()]
        active = find_open(records)
        events = turns(CREW / 'logs' / 'turn-end.log')
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f'crew_stalled: cannot read logs: {exc}', file=sys.stderr)
        return 1
    now = time.time()
    rows = []
    stalled = False
    for (project, member), value in active.items():
        if args.project and project != args.project:
            continue
        task, last = value['task'], value['last']
        age = max(0, now - max(task['ts'], last['ts'] if last else task['ts']))
        event = events.get((member, str(task.get('thread', ''))))
        if event and event[0] >= task['ts'] and event[1] == 'start':
            state = 'working'
        elif event and event[0] >= task['ts'] and event[1] == 'end' and age > args.check_minutes * 60:
            state = 'STALLED'
        else:
            state = 'waiting'
        stalled |= state == 'STALLED'
        if state == 'STALLED' or args.all:
            rows.append({'project': project, 'member': member, 'ref': task.get('ref'),
                         'task_time': dt.datetime.fromtimestamp(task['ts']).astimezone().isoformat(),
                         'last_member_message': None if last is None else {
                             'type': last['type'], 'time': dt.datetime.fromtimestamp(last['ts']).astimezone().isoformat()},
                         'state': state, 'age_minutes': round(age / 60, 1)})
    if args.json:
        print(json.dumps(rows, ensure_ascii=False))
    else:
        for row in rows:
            last = row['last_member_message']
            message = f"{last['type']} {last['time']}" if last else 'none'
            print(f"{row['project']} | {row['member']} | {row['ref'] or '-'} | {row['task_time']} | {message} | {row['state']} | {row['age_minutes']:.1f} min")
    return 2 if stalled else 0


if __name__ == '__main__':
    sys.exit(main())
