"""Anchored edits applied by tools/sync_crew.py after sanitising.

Each entry is (anchor, replacement). Anchors are the sanitised text (placeholders, never
real values) and must match exactly once or the sync stops. Every edit here is a
documented difference from the live copy (docs/70-scripts).
"""

_HOME_DEFAULT = (
    "Path(os.environ.get('CREW_HOME') or os.environ.get('HERMES_HOME') or "
    "(Path(os.environ.get('LOCALAPPDATA') or Path.home()) / 'hermes' if os.name == 'nt' else Path.home() / '.hermes'))"
)

PATCHES = {
    'crew_status.py': [
        ("HOME = Path(os.environ.get('CREW_HOME', '<HERMES_HOME>'))\n",
         "HOME = " + _HOME_DEFAULT + "\n"),
        ("MAP = Path(os.environ.get('CREW_PROJECT_MAP', '<WORKSPACE>/discord-projects.yaml'))\n",
         "MAP = Path(os.environ.get('CREW_PROJECT_MAP') or HOME / 'discord-projects.yaml')\n"),
    ],
    'install_crew_rules.py': [
        ('"""Install the crew delivery rule + crew-turn-end hook into every implementer profile (idempotent)."""\n'
         'import shutil\nfrom pathlib import Path\n\n'
         'HOME = Path("<HERMES_HOME>")\n'
         'PROFILES = ["senior-expert", "lead-engineer", "senior-developer", "researcher", "junior-developer"]\n',
         '"""Install the crew delivery rule + crew-turn-end hook into every implementer profile (idempotent).\n\n'
         'Usage: install_crew_rules.py --profiles <profile> [<profile> ...] [--hermes-home <dir>]\n'
         'The Hermes home defaults to $HERMES_HOME, else the per-OS location.\n"""\n'
         'import argparse\nimport os\nimport shutil\nfrom pathlib import Path\n\n\n'
         'def _default_home():\n'
         '    if os.environ.get("HERMES_HOME"):\n'
         '        return Path(os.environ["HERMES_HOME"])\n'
         '    if os.name == "nt":\n'
         '        return Path(os.environ.get("LOCALAPPDATA") or Path.home()) / "hermes"\n'
         '    return Path.home() / ".hermes"\n\n\n'
         '_args = argparse.ArgumentParser(description=__doc__.splitlines()[0])\n'
         '_args.add_argument("--profiles", nargs="+", required=True, help="implementer profile names")\n'
         '_args.add_argument("--hermes-home", default=None)\n'
         '_opts = _args.parse_args()\n'
         'HOME = Path(_opts.hermes_home) if _opts.hermes_home else _default_home()\n'
         'PROFILES = _opts.profiles\n'
         'CREW_SEND = (HOME / "crew" / "crew_send.py").as_posix()\n'),
        ('"  stop goes to her with `python3 <HERMES_HOME>/crew/crew_send.py --from <your\\n"',
         '"  stop goes to her with `python3 " + CREW_SEND + " --from <your\\n"'),
    ],
    'tests/test_handler.py': [
        ("REAL = Path('<HERMES_HOME>/crew/addresses.json')\n",
         "REAL = Path(os.environ.get('CREW_ADDRESSES') or HERE.parent / 'addresses.example.json')\n"),
    ],
}
# Bot and reviewer names in the two test files are replaced from the local map's [names]
# table (real name -> neutral name) by tools/sync_crew.py; no real name is written here.
