# Public-release review (2026-12-13)

classification: [ATTN-PUBLIC]

- **Scope:** What did the public-release review find before the repository went public?
- **Keywords:** public release, review, gate, history, squash, identifiers, licence
- **Status:** forge: done (review recorded; visibility switch by the Chief of Staff after an independent check)
- **Updated:** 2026-12-13
- **Sources:** [public-release review checklist](../../../docs/90-development/40-public-release-review.md); owner go to go public (2026-12-13).

Reviewed by the Orchestrator, item by item, against `docs/90-development/40-public-release-review.md`.

## Before the visibility switch

1. **Gate on every tracked file, with the local denylist:** pass. Every markdown file declares exactly `[ATTN-PUBLIC]`. The denylist was extended during the review (see item 3).
2. **History scan:** pass. The history was squashed into one fresh initial commit with the owner's go, so the six accepted old-blob findings no longer exist and `tools/sanitize/history-allowlist.txt` is empty. `--history` reports 0 findings, 0 accepted; commit identity is a noreply address. No secret was ever committed, so nothing needs rotating.
3. **Human read for identifiers the gate cannot recognise:** one finding, fixed. The live-setup inventory named the owner's private projects (in the channel listing and in project-specific skill names). They are now placeholders (`PROJECT_A` … `PROJECT_I`, `project-b-...`), and the names were added to the local denylist and the CI secret so they cannot return. No screenshots or quoted chat messages are in the repository. Model names, providers and public vendor links are public information and stay.
4. **Open owner decisions on public material:** answered for everything shipped (work-tracking folder public in sanitised form; role names, not bot names; scripts as synced copies; only the owner's own skills). The skill list itself is not yet confirmed, so no skills are shipped; the README marks this as in progress.
5. **LICENSE:** present, MIT, as the owner decided.
6. **"Last verified" lines:** present on every Hermes-dependent page. Not applicable to the README index and the development pages that describe this repository's own tooling (`docs/README.md`, `docs/90-development/00`, `10`, `20`, `50`).
7. **Owner sign-off:** the owner's go to make the repository public (2026-12-13), with the Chief of Staff checking the result independently before switching the visibility.

## Content state at release

- Complete: setup, profiles and config, crew communication, operations, cost and quota, model selection, crew scripts, known pitfalls, development.
- In progress, marked in the README: skills (waiting on the confirmed skill list) and the model-constellation tables (drafts in forge, labelled "Draft, not a recommendation"; open item: media-service plans and rights).

## Before each public push (standing)

The pre-push hook runs the gate and `--history`; CI runs the same with the denylist secret, plus unit and crew tests.
