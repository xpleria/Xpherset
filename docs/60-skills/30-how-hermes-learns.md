# How Hermes learns skills

classification: [ATTN-PUBLIC]

- **Scope:** When does Hermes create or change skills by itself, what stops it from damaging them, and what does it not check?
- **Keywords:** skills, learning, background review, skill_manage, curator, ledger, creation_nudge_interval
- **Status:** current (fact-check by the Researcher pending)
- **Updated:** 2026-12-14
- **Sources:** Hermes v1.0.2 source: `agent/agent_init.py` (`_apply_agent_section`), `agent/turn_iteration_prep.py`, `agent/review_signals.py`, `agent/background_review.py`, `tools/skill_manager_tool.py`, `tools/skill_manager_guards.py`, `tools/skill_ledger.py`, `agent/curator.py`, `hermes_cli/config_defaults.py`, `cli-config.yaml.example`.

Last verified: Hermes v1.0.2 source, 2026-12-14. Items marked "unverified" were not found in the source.

## What triggers learning

- **Counter:** the agent counts tool-calling iterations while the `skill_manage` tool is available (`agent/turn_iteration_prep.py`, `_iters_since_skill`). When the count reaches `skills.creation_nudge_interval` (0 turns it off), a review is due (`agent/review_signals.py`).
- **Value:** the shipped example configuration sets `creation_nudge_interval: 15` (`cli-config.yaml.example`, section Skills). The built-in fallback when the key is absent is 10 (`agent/agent_init.py`, `_apply_agent_section`), and `hermes_cli/config_defaults.py` has no entry for it. So the effective default depends on whether the configuration was created from the example (15) or the key is missing (10). The value in force is whatever the profile's `config.yaml` says.
- **Review fork:** the review runs in a background fork of the agent: it replays a snapshot of the conversation, inherits the parent's provider, model and credentials, and may write memory and skills through a restricted tool whitelist (`agent/background_review.py`, module docstring). It can be disabled with `auxiliary.background_review.enabled: false` or routed to another model (Hermes docs: `user-guide/features/memory.md`, section on background review). The main conversation is not touched.

## Hard limits (enforced in code)

- **Size:** a skill's `SKILL.md` is limited to 100,000 characters (`MAX_SKILL_CONTENT_CHARS`) and each supporting file to 1 MiB (`MAX_SKILL_FILE_BYTES`) in `tools/skill_manager_tool.py`. The description may be up to 1,024 characters (`MAX_DESCRIPTION_LENGTH`). The skill index shows only the first 60 characters by default (`skills.index_desc_limit`, range 60 to 1,024).
- **Read before write:** a background review fork must have read the exact skill before it patches, edits or removes a file of it (`_background_review_read_before_write_guard`, `tools/skill_manager_guards.py`).
- **Security scan:** after a write, the skill is scanned, and a finding that was not there before blocks the write. The scan is always on for the review fork and opt-in for foreground writes (`_scan_required`, `_security_scan_skill`, `_introduced_findings`). That a script loading `.env` or reading provider keys counts as a finding is unverified here (the scanner rules are in `tools/skills_guard.py` and `tools/skills_guard_credentials.py`, not read in full).
- **Lock and pin:** a locked skill refuses every mutating `skill_manage` action except `create`, for foreground, review and curator alike (`_locked_guard`). A pin blocks deletion only; patches and edits stay allowed (`_pinned_guard`).
- **Deletion:** the review fork may delete only curator-managed skills (created by an agent). It refuses pinned, external-folder, protected built-in, hub-installed and bundled skills, and skills not marked as agent-created (`_background_review_delete_guard`). The curator itself archives to `skills/.archive/` and does not delete (`agent/curator.py`, docstring: "never delete, only archive").
- **Ledger and rollback:** every skill change by any actor appends one entry with before and after file contents to `skills/.curator_ledger.jsonl` (file contents stored under `.curator_backups/blobs/`); a single edit can be rolled back (`tools/skill_ledger.py`, `rollback_entry`). The ledger is capped by `skills.ledger_max_bytes`, 5 MB by default. It is telemetry: if writing it fails, the change still stands.

## Soft rules (the prompt asks, nothing enforces)

Save durable lessons, not one-off tasks. Patch a skill that turns out wrong or outdated. Fold new material into an existing skill rather than duplicate it. Avoid piling up one-off references. These come from the review prompt (`agent/background_review.py`); the exact wording was not compared line by line (unverified).

## Freshness

No mechanism checks a skill's content against reality (unverified as a negative: no such check was found). A skill is corrected only when an agent uses it, finds it wrong, and a later review patches it.

## Bloat

- **Curator:** it runs when the agent has been idle at least `curator.min_idle_hours` (2) and the last run is older than `curator.interval_hours` (168, that is every 7 days). It marks an unused skill stale after `stale_after_days` (14) and archives it after `archive_after_days` (30). It manages only agent-created skills; bundled ones only with `curator.prune_builtins`, and hub-installed and external ones never (`hermes_cli/config_defaults.py`, `curator`; `agent/curator.py`, `get_interval_hours`, `maybe_run_curator`; `tools/skill_usage.py`).
- **Consolidation:** merging overlapping skills with an LLM pass is `curator.consolidate`, off by default (`False`). `hermes curator run --consolidate` overrides it once.
- **No growth limit:** below the 100,000-character cap nothing limits a skill's size. Skills of well over a thousand lines (for example a deploy skill of about 1,500 lines) are possible, and they cost context every time they are loaded. This is why the [shared library](20-shared-skill-library.md) sets a house budget of about 400 lines.
