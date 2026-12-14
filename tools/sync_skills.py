#!/usr/bin/env python3
"""Sync owner skills from the live Hermes home into skills/ through the sanitiser.

The merged shared library is canonical where it has the skill: <library>/<category>/<name>/
(--library, default LIBRARY_DEFAULT below, relative to the Hermes home). A skill the library
does not hold comes from the live profile folder named in SKILLS, as before. For each entry in
SKILLS (name, source role, live category, shipped category) every file of the skill directory
is copied through
tools/sanitize/sanitize.py into a staging folder, then transformed in this order:
the local map's [skill_names] and [names] tables (real name -> neutral text), the named
patches in tools/skill_patches/*.py (an anchor must match as declared, or the sync
stops), and the classification line. The result is compared with skills/; unless
--dry-run is given the changes are written and the public gate runs.

Never copied: __pycache__, *.pyc, logs, state, hidden files, anything the gate forbids.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SANITIZE = ROOT / 'tools' / 'sanitize' / 'sanitize.py'
STAGE_BASE = ROOT / '.local' / 'skills-stage'
DEST = ROOT / 'skills'
PATCHES_DIR = Path(__file__).with_name('skill_patches')
CLASSIFICATION = 'classification: [ATTN-PUBLIC]'
POINTER_ANCHOR = re.compile(r'((?<![\w/.-])references/[\w.-]+\.md)#[\w-]+')
SKIP_PARTS = {'__pycache__', 'logs', 'state', '.git', '.archive'}
SKIP_SUFFIX = {'.pyc', '.pyo', '.log', '.env', '.pem', '.key', '.db', '.sqlite'}
SKIP_NAMES = {'auth.json', 'config.yaml', '.env', '.DS_Store', 'MERGE-NOTES.md'}
# Where the merged library lives, relative to the Hermes home. After the skills cutover this
# becomes ('crew-skills',): a one-line change.
LIBRARY_DEFAULT = ('crew-skills',)

# (name, source role, live category folder ('' = skills root), shipped category)
# Source role = the profile whose copy is the most recently modified one; 'default' is the
# default profile (<HERMES_HOME>/skills), others are <HERMES_HOME>/profiles/<role>/skills.
SKILLS = [
    ('agent-crew', 'default', 'autonomous-ai-agents', 'autonomous-ai-agents'),
    ('chief-of-staff-office', 'chief-of-staff', 'productivity', 'productivity'),
    ('orchestrated-handoff-completion', 'default', 'software-development', 'software-development'),
    ('orchestrator-roadmap-planning', 'default', 'software-development', 'software-development'),
    ('design-decision-intake', 'default', 'software-development', 'software-development'),
    ('owner-idea-capture', 'default', 'software-development', 'software-development'),
    ('technical-plan-review', 'default', 'software-development', 'software-development'),
    ('design-before-implementation', 'default', 'software-development', 'software-development'),
    ('derived-spec-documentation', 'senior-developer', 'software-development', 'software-development'),
    ('agent-docs-progress-notes', 'default', 'software-development', 'software-development'),
    ('agent-docs-owner-decisions', 'default', 'software-development', 'software-development'),
    ('agent-docs-audit', 'default', 'software-development', 'software-development'),
    ('agent-docs-review-rounds', 'default', 'software-development', 'software-development'),
    ('agent-docs-layout-convention', 'default', 'software-development', 'software-development'),
    ('reading-sources-for-model-docs', 'researcher', 'research', 'research'),
    ('git-push-and-verify', 'default', 'software-development', 'software-development'),
    ('git-push-rejected-auth', 'default', 'software-development', 'software-development'),
    ('git-ci-verification', 'default', 'software-development', 'software-development'),
    ('git-branches-and-prs', 'default', 'software-development', 'software-development'),
    ('git-remote-setup-migration', 'default', 'software-development', 'software-development'),
    ('safe-code-revert', 'default', 'software-development', 'software-development'),
    ('project-wide-rename', 'default', 'software-development', 'software-development'),
    ('proven-techniques-first', 'researcher', 'software-development', 'software-development'),
    ('codebase-assessment', 'default', 'software-development', 'software-development'),
    ('plan-and-fix-verification', 'default', 'software-development', 'software-development'),
    ('spec-conformance-audit', 'default', 'software-development', 'software-development'),
    ('implementation-progress-check', 'default', 'software-development', 'software-development'),
    ('semver-release-prep', 'senior-developer', 'software-development', 'software-development'),
    ('docs-hub-alignment-migration', 'default', 'software-development', 'software-development'),
    ('docs-new-project-bootstrap', 'default', 'software-development', 'software-development'),
    ('forge-topic-landing-handoff', 'default', 'software-development', 'software-development'),
    ('owner-led-prototype-phases', 'default', 'software-development', 'software-development'),
]
# Skills left out after the human read: name -> reason (docs/60-skills lists the same).
FLAGGED = {
    'legacy-app-documentation': 'owner decision 2026-12-13: not shipped',
    'legacy-site-replacement': "prescribes one site's schema, admin panel, hosting and approval workflow; a generic rewrite is a separate task",
}
# Single files left out of otherwise shipped skills: '<skill>/<file>' -> reason.
EXCLUDED_FILES = {
    'agent-crew/references/subagent-routes.md': "one exact model-to-role assignment of the owner's account",
    'orchestrator-roadmap-planning/references/game-projects.md': 'mechanics, approval rules and crew setup of private game projects',
    'orchestrated-handoff-completion/references/raster-to-svg-icon.md': 'geometry and asset pipeline of one emblem',
    'orchestrated-handoff-completion/references/web-ui-redesign-implementation.md': 'one game UI redesign and its local test rig',
    'agent-docs-progress-notes/references/ci4-staged-development.md': "one rewrite's legacy API, database, content model and FTP deployment",
    'spec-conformance-audit/references/external-source-adapter-inventory.md': 'private migration details recur throughout',
}


def default_home():
    env = os.environ.get('HERMES_HOME')
    if env:
        return Path(env)
    if os.name == 'nt':
        return Path(os.environ.get('LOCALAPPDATA') or Path.home()) / 'hermes'
    return Path.home() / '.hermes'


def load_patches():
    """Merge PATCHES (and EXCLUDE: '<skill>/<file>' -> reason) from every tools/skill_patches/*.py."""
    merged = {}
    for path in sorted(PATCHES_DIR.glob('*.py')):
        namespace = {}
        exec(compile(path.read_text(encoding='utf-8'), str(path), 'exec'), namespace)
        EXCLUDED_FILES.update(namespace.get('EXCLUDE', {}))
        for key, entries in namespace.get('PATCHES', {}).items():
            if key in merged:
                raise SystemExit(f'duplicate patch key {key} in {path.name}')
            merged[key] = entries
    return merged


def load_names(map_path):
    """Real text -> neutral text from [skill_names] and [names]; longest keys first."""
    path = Path(map_path) if map_path else ROOT / '.local' / 'sanitize-map.toml'
    if not path.is_absolute():
        path = ROOT / path
    try:
        data = tomllib.loads(path.read_text(encoding='utf-8'))
    except (OSError, tomllib.TOMLDecodeError):
        data = {}
    merged = {}
    tables = [data.get('names'), data.get('skill_names')]
    extra = path.parent / 'skill-names'
    if extra.is_dir():
        for part in sorted(extra.glob('*.toml')):
            tables.append(tomllib.loads(part.read_text(encoding='utf-8')).get('skill_names'))
    for entry in tables:
        if isinstance(entry, dict):
            merged.update({k: v for k, v in entry.items() if k and isinstance(v, str) and v})
    if not merged:
        raise SystemExit('the sanitise map has no usable [names] table (real name = "neutral name"); '
                         'see tools/sanitize/sanitize-map.example.toml')
    return dict(sorted(merged.items(), key=lambda kv: -len(kv[0])))


def source_dir(home, role, category, name):
    base = home / 'skills' if role == 'default' else home / 'profiles' / role / 'skills'
    return base / category / name if category else base / name


def library_dir(library, category, name):
    """<library>/<category>/<name> when the merged library holds that skill, else None."""
    if library is None:
        return None
    candidate = Path(library) / category / name
    return candidate if (candidate / 'SKILL.md').is_file() else None


def skill_files(directory):
    found = []
    for path in sorted(directory.rglob('*')):
        relative = path.relative_to(directory)
        if not path.is_file() or SKIP_PARTS & set(relative.parts):
            continue
        if f'{directory.name}/{relative.as_posix()}' in EXCLUDED_FILES:
            continue
        if path.suffix.lower() in SKIP_SUFFIX or path.name in SKIP_NAMES or path.name.startswith('.'):
            continue
        found.append(relative.as_posix())
    return found


def add_classification(text, relative):
    """Return text with exactly one ATTN-PUBLIC classification line in the gate's reading window."""
    if re.search(r'(?m)^classification:\s*\[', text):
        raise SystemExit(f'{relative}: source already has a classification line; review the transform')
    lines = text.split('\n')
    if lines and lines[0].strip() == '---':
        lines.insert(1, CLASSIFICATION)
        return '\n'.join(lines)
    for index, line in enumerate(lines[:20]):
        if line.startswith('# '):
            lines[index + 1:index + 1] = ['', CLASSIFICATION]
            return '\n'.join(lines)
    return CLASSIFICATION + '\n\n' + text


def apply_patches(text, entries, relative):
    """Entry forms (every anchor must match exactly the expected number of times, or the sync stops):
    (anchor, replacement)                  literal text, once
    (anchor, replacement, count)           literal text, count times
    ('SPAN', start, end, replacement)      from the first start text through the next end text (inclusive);
                                           start must be unique. Lets a patch drop a passage without quoting it.
    ('RE', pattern, replacement, count)    regular expression (re.DOTALL off), count matches
    """
    for entry in entries:
        kind = entry[0]
        if kind == 'SPAN' and len(entry) == 4:
            _, start, end, replacement = entry
            if text.count(start) != 1:
                raise SystemExit(f'SPAN start for {relative} matched {text.count(start)} times: {start[:60]!r}')
            begin = text.index(start)
            stop = text.find(end, begin + len(start))
            if stop < 0:
                raise SystemExit(f'SPAN end for {relative} not found after start: {end[:60]!r}')
            text = text[:begin] + replacement + text[stop + len(end):]
        elif kind == 'RE':
            _, pattern, replacement, wanted = entry
            found = len(re.findall(pattern, text))
            if found != wanted:
                raise SystemExit(f'RE patch for {relative} matched {found} times (expected {wanted}): {pattern[:60]!r}')
            text = re.sub(pattern, lambda m, r=replacement: r, text)
        else:
            anchor, replacement = entry[0], entry[1]
            wanted = entry[2] if len(entry) > 2 else 1
            found = text.count(anchor)
            if found != wanted:
                raise SystemExit(f'patch anchor for {relative} matched {found} times (expected {wanted}): {anchor[:60]!r}')
            text = text.replace(anchor, replacement)
    return text


def transform(text, relative, names, patches):
    for real, neutral in names.items():
        text = text.replace(real, neutral)
    text = apply_patches(text, patches.get(relative, []), relative)
    # Read-pointers name the file only: heading slugs change when a public patch rewrites a heading.
    text = POINTER_ANCHOR.sub(r'\1', text)
    if relative.endswith('.md'):
        text = add_classification(text, relative)
    return text


def stage_file(source, target, map_path):
    target.parent.mkdir(parents=True, exist_ok=True)
    command = [sys.executable, str(SANITIZE), '--src', str(source), '--dest', str(target)]
    if map_path:
        command += ['--map', str(map_path)]
    result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    if not target.exists():
        raise SystemExit(f'sanitise failed for {source.name}: {result.stdout.strip()[-200:]}')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--hermes-home', help='Hermes home (default: $HERMES_HOME, else the per-OS location)')
    parser.add_argument('--library', default=None, help='merged skill library (default: <hermes-home>/' + '/'.join(LIBRARY_DEFAULT) + '); skills it lacks come from the live profile folders')
    parser.add_argument('--no-library', action='store_true', help='ignore the library; use the live profile folders only')
    parser.add_argument('--map', default=None, help='sanitise map (default: .local/sanitize-map.toml)')
    parser.add_argument('--dry-run', action='store_true', help='list changes; write nothing into skills/')
    parser.add_argument('--only', action='append', help='sync only this skill name (repeatable)')
    parser.add_argument('--stage-only', action='store_true', help='leave the staged result in .local/skills-stage[-<skill>]')
    args = parser.parse_args(argv)
    home = Path(args.hermes_home) if args.hermes_home else default_home()
    library = None if args.no_library else (Path(args.library) if args.library else home.joinpath(*LIBRARY_DEFAULT))
    patches = load_patches()
    names = load_names(args.map)
    stage = STAGE_BASE if not args.only else STAGE_BASE.with_name(STAGE_BASE.name + '-' + '+'.join(args.only))
    if stage.exists():
        shutil.rmtree(stage)
    changes = []
    shipped = []
    sources = {}
    for name, role, live_category, category in SKILLS:
        if args.only and name not in args.only:
            continue
        directory = library_dir(library, live_category, name)
        origin = 'library'
        if directory is None:
            directory = source_dir(home, role, live_category, name)
            origin = role
        if not (directory / 'SKILL.md').is_file():
            print(f'missing in live copy: {role}/{live_category}/{name}')
            return 1
        sources[name] = origin
        for relative in skill_files(directory):
            target = stage / category / name / relative
            stage_file(directory / relative, target, args.map)
            try:
                text = target.read_text(encoding='utf-8')
            except UnicodeDecodeError:
                continue
            patch_key = f'{name}/{relative}'
            target.write_text(transform(text, patch_key, names, patches), encoding='utf-8', newline='\n')
            rel = f'{category}/{name}/{relative}'
            shipped.append(rel)
            current = DEST / rel
            if not current.exists():
                changes.append(('new', rel))
            elif current.read_text(encoding='utf-8') != target.read_text(encoding='utf-8'):
                changes.append(('changed', rel))
            else:
                changes.append(('same', rel))
    # Files in skills/ for synced skills that no longer exist live.
    for name, role, live_category, category in SKILLS:
        if args.only and name not in args.only:
            continue
        folder = DEST / category / name
        if folder.is_dir():
            for path in sorted(folder.rglob('*')):
                rel = path.relative_to(DEST).as_posix()
                if path.is_file() and rel not in shipped:
                    changes.append(('stale', rel))
    for state, rel in changes:
        print(f'{state:8} skills/{rel}')
    for name in sources:
        print(f'source   {name}: {sources[name]}')
    pending = [(s, r) for s, r in changes if s != 'same']
    if args.dry_run or args.stage_only:
        print(f'{"dry run" if args.dry_run else "staged"}: {len(pending)} file(s) differ; gate not run')
        if args.dry_run:
            shutil.rmtree(stage, ignore_errors=True)
        return 0
    for state, rel in pending:
        if state == 'stale':
            (DEST / rel).unlink()
        else:
            (DEST / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(stage / rel, DEST / rel)
    shutil.rmtree(stage, ignore_errors=True)
    gate = subprocess.run([sys.executable, str(ROOT / 'tools' / 'sanitize' / 'check_public.py'), '--paths',
                           *['skills/' + r for s, r in changes if s != 'stale']],
                          cwd=ROOT, capture_output=True, text=True, stdin=subprocess.DEVNULL)
    print(gate.stdout.strip())
    return gate.returncode


if __name__ == '__main__':
    sys.exit(main())
