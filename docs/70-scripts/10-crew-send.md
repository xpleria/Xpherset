# crew_send.py

classification: [ATTN-PUBLIC]

- **Scope:** What is `crew/crew_send.py` for, how is it called and configured, and how does the copy differ from the live script?
- **Keywords:** crew_send, send, address book, dry-run, if-active
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `crew/crew_send.py` (header and `argparse` definition); tests `crew/tests/test_send_d.py`, `test_recheck.py`.

Last verified on Hermes v1.0.2 (2026-12-13).

## Purpose

Sends one crew message into another role's thread, as the sender's own bot, through `hermes send`, and records the send for the hook and the status scripts. The message format, resolution steps, `--if-active` states and recheck are described in [message format](../30-crew-communication/10-message-format.md) and [crew_send and addresses](../30-crew-communication/20-crew-send-and-addresses.md).

## Usage

```text
python3 crew/crew_send.py --from <PROFILE> --to <ROLE> --type <TYPE> --ref "<topic> @ <branch> <commit>" \
  --reply "<need or none>" --body <FILE> [--project <PROJECT>] [--thread <ID>] [--dry-run] [--if-active] [--recheck-after <SECONDS>]
```

`--dry-run` prints the target, thread and text and sends nothing. `--to` accepts a comma-separated list.

## Configuration

- `addresses.json` next to the script, or under `$CREW_HOME/crew/` when `CREW_HOME` is set. The shape is `crew/addresses.example.json`; the real file is never committed.
- `hermes` must be on `PATH` (the script resolves the executable itself).
- Writes `logs/sends.jsonl` and `state/<sender>.json` beside the address book.

## Differs from the live copy

Nothing in this script is edited by the sync: the copy is the live code, sanitised (home path in the usage docstring becomes `<HERMES_HOME>`).
