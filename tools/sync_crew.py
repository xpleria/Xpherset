#!/usr/bin/env python3
"""Sync the live crew scripts into crew/ through the sanitiser.

The live <HERMES_HOME>/crew directory stays canonical. This tool copies an explicit
include list through tools/sanitize/sanitize.py into a staging folder, applies the
declared PATCHES (anchored edits that make the copy portable), compares with the
committed copies in crew/, and, unless --dry-run is given, writes the changes and runs
the public gate. It never reads addresses.json, logs, state, presence or backups.
"""
import argparse
import os
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SANITIZE = ROOT / 'tools' / 'sanitize' / 'sanitize.py'
STAGE = ROOT / '.local' / 'sync-stage'
DEST = ROOT / 'crew'

# Relative to <HERMES_HOME>/crew. Nothing else is ever copied.
INCLUDE = [
    'crew_presence.py',
    'crew_send.py',
    'crew_stalled.py',
    'crew_status.py',
    'install_crew_rules.py',
    'hook/HOOK.yaml',
    'hook/handler.py',
    'tests/run_all.py',
    'tests/test_handler.py',
    'tests/test_recheck.py',
    'tests/test_send_d.py',
    'tests/test_stalled.py',
    'tests/test_status.py',
    'tests/test_turn_format.py',
]

# Files that exist only in the repository (never synced, never removed).
REPO_ONLY = ['addresses.example.json', 'README.md']

PATCHES_FILE = Path(__file__).with_name('sync_crew_patches.py')


def load_patches():
    """path -> list of (anchor, replacement); anchors match sanitised text exactly once."""
    namespace = {}
    exec(compile(PATCHES_FILE.read_text(encoding='utf-8'), str(PATCHES_FILE), 'exec'), namespace)
    return namespace['PATCHES']


def default_home():
    env = os.environ.get('HERMES_HOME')
    if env:
        return Path(env)
    if os.name == 'nt':
        return Path(os.environ.get('LOCALAPPDATA', str(Path.home() / 'AppData' / 'Local'))) / 'hermes'
    return Path.home() / '.hermes'


# Files whose real bot/reviewer names are replaced from the local map's [names] table.
NAME_FILES = ['tests/test_stalled.py', 'tests/test_turn_format.py']


def load_names(map_path):
    """[names] from the local sanitise map: real name -> neutral replacement."""
    path = Path(map_path) if map_path else ROOT / '.local' / 'sanitize-map.toml'
    if not path.is_absolute():
        path = ROOT / path
    try:
        names = tomllib.loads(path.read_text(encoding='utf-8')).get('names')
    except (OSError, tomllib.TOMLDecodeError):
        names = None
    if not isinstance(names, dict) or not names or not all(k and isinstance(v, str) and v for k, v in names.items()):
        raise SystemExit('the sanitise map has no usable [names] table (real name = "neutral name"); '
                         'see tools/sanitize/sanitize-map.example.toml')
    return names


def stage_file(source, rel, map_path, patches, names):
    target = STAGE / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    command = [sys.executable, str(SANITIZE), '--src', str(source), '--dest', str(target)]
    if map_path:
        command += ['--map', str(map_path)]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if not target.exists():
        raise SystemExit(f'sanitise failed for {rel}: {result.stdout.strip()[-200:]}')
    text = target.read_text(encoding='utf-8')
    for anchor, replacement in patches.get(rel, []):
        if text.count(anchor) != 1:
            raise SystemExit(f'patch anchor for {rel} matched {text.count(anchor)} times: {anchor[:60]!r}')
        text = text.replace(anchor, replacement)
    if rel in NAME_FILES:
        for real, neutral in names.items():
            text = text.replace(real, neutral)
    target.write_text(text, encoding='utf-8', newline='\n')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--hermes-home', help='Hermes home (default: $HERMES_HOME, else the per-OS location)')
    parser.add_argument('--map', default=None, help='sanitise map (default: .local/sanitize-map.toml)')
    parser.add_argument('--dry-run', action='store_true', help='list changes; write nothing into crew/')
    args = parser.parse_args(argv)
    home = Path(args.hermes_home) if args.hermes_home else default_home()
    live = home / 'crew'
    if not live.is_dir():
        print('live crew directory not found')
        return 1
    patches = load_patches()
    names = load_names(args.map)
    if STAGE.exists():
        shutil.rmtree(STAGE)
    changes = []
    for rel in INCLUDE:
        source = live / rel
        if not source.is_file():
            print(f'missing in live copy: {rel}')
            return 1
        stage_file(source, rel, args.map, patches, names)
        staged = (STAGE / rel).read_text(encoding='utf-8')
        current = DEST / rel
        if not current.exists():
            changes.append(('new', rel))
        elif current.read_text(encoding='utf-8') != staged:
            changes.append(('changed', rel))
        else:
            changes.append(('same', rel))
    for state, rel in changes:
        print(f'{state:8} crew/{rel}')
    pending = [rel for state, rel in changes if state != 'same']
    if args.dry_run:
        print(f'dry run: {len(pending)} file(s) would be written; gate not run')
        shutil.rmtree(STAGE, ignore_errors=True)
        return 0
    for rel in pending:
        (DEST / rel).parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(STAGE / rel, DEST / rel)
    shutil.rmtree(STAGE, ignore_errors=True)
    paths = ['crew/' + rel for rel in INCLUDE]
    gate = subprocess.run([sys.executable, str(ROOT / 'tools' / 'sanitize' / 'check_public.py'), '--paths', *paths],
                          cwd=ROOT, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    print(gate.stdout.strip())
    return gate.returncode


if __name__ == '__main__':
    sys.exit(main())
