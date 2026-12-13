# Repository layout

classification: [ATTN-PUBLIC]

- **Scope:** What is in the repository?
- **Keywords:** layout, docs, tools, workflow
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** repository tree.

`docs/` holds settled documentation. `tools/sanitize/` holds the Python sanitiser, public gate and tests; `tools/hooks/` holds the pre-push hook. `.github/workflows/` runs the tests and gate in CI. The root README explains the project boundary and publishing check.

`crew/` holds the synced, sanitised copies of the live crew scripts, their tests (`crew/tests/run_all.py`) and `addresses.example.json`; the live directory stays canonical and `tools/sync_crew.py` (with `tools/sync_crew_patches.py`) refreshes the copies through the sanitiser. `docs/70-scripts/` documents each script. CI also runs the crew tests. See [scripts](../70-scripts/00-scripts-index.md).
