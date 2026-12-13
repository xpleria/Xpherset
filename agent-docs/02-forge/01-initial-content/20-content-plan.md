# Initial content plan

classification: [ATTN-PUBLIC]

- **Scope:** How is initial content assigned and verified?
- **Keywords:** content, plan, research, development, audit
- **Status:** forge: active
- **Updated:** 2026-12-13
- **Sources:** owner requests of 2026-12-13, relayed by the Chief of Staff (message IDs kept out of the public repo).

All work stays in forge until the Orchestrator has audited it; model tables also need owner sign-off.

## Wave 1 (parallel; no open decision needed)

- **I1 Inventory**, Junior Developer: per profile, the skills, scripts, hooks, cron jobs and config key names in use (never values), the Hermes version, and the Discord bindings as structure with placeholders. Output: a sanitised evidence page in this topic.
- **R1 Hermes facts**, Researcher: link targets in the [Hermes docs](https://hermesagent.com/docs) for install, hooks, cron, approval modes, steer/interrupt, MCP, browser vault and web search; Discord bot intents and permissions; Google AI Studio free tier. Each with source and date.
- **R2 Constellations**, Researcher: role-to-model tables for the four constellations, dated, in a separate forge topic `02-model-constellations`; waits for owner sign-off.
- **O1 Tiers and checklists**, Orchestrator: apply the TOC tiers to `docs/README.md`; versioning page; public-release review checklist.

## Wave 2 (after I1 and R1)

- **D1** Discord setup (full detail), Hermes-only variant, crew communication: Senior Developer.
- **D2** Operations, cost and quota, local models, known pitfalls, profiles and config: Engineer subagent (OpenAI quota) drafts; Orchestrator audits.
- **D3** Fact-check of every page: Researcher.

## Wave 3 (after open decisions 5 and 6)

- **P1** Script packaging (`crew/`, env-configurable home, tests): Senior Developer.
- **P2** Skill copies through `sanitize.py` and the catalogue: Junior Developer.

Throughout: Orchestrator briefs, audits, runs the gate before every push, carries owner decisions and merges.

Acceptance checks: inventories are verified, each copy is sanitised and gated, pages are fact-checked and audited, and owner-gated content receives explicit sign-off before publication.
