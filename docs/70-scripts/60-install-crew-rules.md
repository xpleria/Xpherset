# install_crew_rules.py

classification: [ATTN-PUBLIC]

- **Scope:** What does `crew/install_crew_rules.py` do, and how are its profile list and home configured?
- **Keywords:** install_crew_rules, SOUL.md, profiles, hook install
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `crew/install_crew_rules.py`; `tools/sync_crew_patches.py`.

Last verified on Hermes v1.0.2 (2026-12-13).

## Purpose

Idempotent installer for implementer profiles: adds the two always-on rule blocks to each profile's `SOUL.md` (with a backup file) and copies the hook files into the profile's `hooks/crew-turn-end/`. The rules are listed in [rules](../30-crew-communication/50-rules.md).

## Usage

```text
python3 crew/install_crew_rules.py --profiles <PROFILE> [<PROFILE> ...] [--hermes-home <DIR>]
```

Run it again after adding a profile or changing the hook; already-present rules are reported and left alone. A profile whose `SOUL.md` lacks the anchor line (the end of the authority rule) stops the script with an assertion: place the rules by hand there. Restart the gateway afterwards (hooks load at start; the owner picks the moment).

## Configuration

- `--profiles` (required): the implementer profile names.
- `--hermes-home`: else `$HERMES_HOME`, else the per-OS default.
- The installed delivery rule names the path of `crew_send.py` under that home.

## Differs from the live copy

The live script has the profile list and the home path as literals. The copy replaces both with the parameters above (applied by `tools/sync_crew_patches.py`); the rule texts are unchanged except that the `crew_send.py` path is taken from the home. A smoke run against a scratch home (rules added, then reported as present, hook files copied) is the only test; there is no committed test for this script: to verify.
