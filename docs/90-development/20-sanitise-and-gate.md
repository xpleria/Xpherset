# Sanitise and public gate

classification: [ATTN-PUBLIC]

- **Scope:** How are copies sanitised and files checked before publication?
- **Keywords:** sanitise, gate, denylist, allowlist, hook, tests
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `tools/sanitize/sanitize.py`, `tools/sanitize/check_public.py`, `tools/sanitize/install_hook.py`, `tools/hooks/pre-push`.

Run `python tools/sanitize/check_public.py` before every push. The gate examines Git cached and non-ignored untracked files, skips binary and non-UTF-8 contents, and checks prohibited names even for binary files. It reports masked matches and rejects snowflakes, token shapes, secret URL query values, non-noreply email addresses and local paths. `--paths` restricts the check to named repository files. A local `.local/sanitize-map.toml` can add literal deny values in `[deny]`. Allowlist entries in `tools/sanitize/allowlist.txt` are `path:regex  # justification` and match the detected value.

Every scanned Markdown file must have exactly one `classification: [ATTN-PUBLIC]` line in its first 20 lines, before the first second-level heading. A leading YAML front-matter block also works. Missing, unknown, multiple or non-public labels fail; body examples do not count.

`python tools/sanitize/check_public.py --history` runs on every push and in CI; it scans unique blobs on every ref, forbidden names and author/committer emails. History mode does not enforce classification because older commits predate labels. It reports masked content findings with the blob hash, honours `tools/sanitize/history-allowlist.txt` (blob:line:rule entries, stale entries fail) and requires noreply commit identities. The denylist also reads the `XPHERSET_DENYLIST` environment variable (CI secret). See [information classification](50-information-classification.md).

Run `python tools/sanitize/sanitize.py --src <source> --dest <destination>` to copy text into the repository. An optional `--map` specifies a TOML file with `[replace]` literals; the default is the local map. It then replaces numeric IDs, Windows user homes, emails and sensitive URL query values, reports counts and gates the written files. `--dry-run` writes nothing and does not run the gate. Forbidden names and logs are refused, caches skipped; binaries are skipped. The sanitiser is not a substitute for review: it does not automatically redact all token shapes.

Install the pre-push hook with `python tools/sanitize/install_hook.py`; it sets Git's `core.hooksPath` for this repository. Run tests with `python -m unittest discover -s tools/sanitize/tests -v`. The workflow runs both tests and the gate on pushes and pull requests.
