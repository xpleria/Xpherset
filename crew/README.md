# crew/

classification: [ATTN-PUBLIC]

- **Scope:** What is in the crew/ folder and how is it kept in sync with the live setup?
- **Keywords:** crew scripts, sync, tests, addresses example
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [scripts docs](../docs/70-scripts/00-scripts-index.md); `tools/sync_crew.py`.

Sanitised, synced copies of the live crew scripts. The live `<HERMES_HOME>/crew/` directory stays canonical: do not edit these files by hand, change the live copy and run `python tools/sync_crew.py`. The only repository-only files are this README and `addresses.example.json` (structure, placeholders, used by the tests). Documentation: `docs/70-scripts/`.

Run the tests: `python crew/tests/run_all.py`.
