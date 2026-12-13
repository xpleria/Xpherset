#!/usr/bin/env python3
"""Copy and redact text into the repository, then run the public gate."""
import argparse
import re
import sys
import tomllib
from pathlib import Path

import check_public

ROOT = check_public.ROOT
RULES = {
    'discord-id': (re.compile(r'(?<!\d)\d{17,20}(?!\d)'), '<DISCORD_ID>'),
    'home': (re.compile(r'[A-Za-z]:[\\/]Users[\\/][^\\/\s]+', re.I), '<HOME>'),
    'email': (check_public.COMPILED['email'], '<EMAIL>'),
    'query-secret': (re.compile(r'([?&](?:key|token|api_key|apikey|access_token|secret|sig)=)[^&\s]{8,}', re.I), r'\1<REDACTED>'),
}


def forbidden(path):
    return check_public.forbidden(path) or path.name.lower() in ('config.yaml', 'state.db') or 'logs' in (part.lower() for part in path.parts)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--src', required=True)
    parser.add_argument('--dest', required=True)
    parser.add_argument('--map', default='.local/sanitize-map.toml')
    parser.add_argument('--dry-run', action='store_true')
    args = parser.parse_args()
    source = Path(args.src).resolve()
    dest = Path(args.dest).resolve()
    if not dest.is_relative_to(ROOT) or forbidden(source) or forbidden(dest):
        print('refused source or destination')
        return 1
    if not source.exists() or (source.is_dir() and dest.is_relative_to(source)):
        print('invalid source or overlapping destination')
        return 1
    map_path = Path(args.map)
    if not map_path.is_absolute():
        map_path = ROOT / map_path
    try:
        mapping = tomllib.loads(map_path.read_text(encoding='utf-8')) if map_path.exists() else {}
        replacements = mapping.get('replace', {})
        counts = {'literal': 0, **{key: 0 for key in RULES}}
        files = [source] if source.is_file() else sorted(p for p in source.rglob('*') if p.is_file())
        written = []
        for path in files:
            if '__pycache__' in path.parts:
                continue
            target = dest if source.is_file() else dest / path.relative_to(source)
            if forbidden(path) or forbidden(target) or path.is_symlink() or not target.resolve().is_relative_to(ROOT):
                print('refused forbidden path')
                return 1
            data = path.read_bytes()
            if b'\0' in data:
                continue
            try:
                text = data.decode('utf-8')
            except UnicodeDecodeError:
                continue
            for value, placeholder in replacements.items():
                if not value:
                    raise ValueError('empty replacement')
                counts['literal'] += text.count(value)
                text = text.replace(value, str(placeholder))
            for name, (pattern, replacement) in RULES.items():
                text, count = pattern.subn(replacement, text)
                counts[name] += count
            if not args.dry_run:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_text(text, encoding='utf-8', newline='\n')
                written.append(target)
        for name, count in counts.items():
            print(f'{name}: {count}')
        if args.dry_run:
            print('dry run: no files written; gate not run')
            return 0
        return check_public.check(written, root=ROOT)
    except (OSError, ValueError, tomllib.TOMLDecodeError):
        print('sanitise failed: invalid input or map')
        return 1


if __name__ == '__main__':
    sys.exit(main())
