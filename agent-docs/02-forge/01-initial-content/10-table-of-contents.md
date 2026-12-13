# Initial content table of contents

classification: [ATTN-PUBLIC]

- **Scope:** What content is planned for Xpherset?
- **Keywords:** table of contents, planned pages, Hermes, Discord, crew, scripts, local models, quota
- **Status:** forge: active
- **Updated:** 2026-12-13
- **Sources:** owner requests of 2026-12-13 (scope; decisions and content rules), relayed by the Chief of Staff (message IDs kept out of the public repo).

Every entry is planned unless it already exists. Owner content rules for all pages:

- Content documented elsewhere (Hermes install, provider sign-up, Discord basics) gets short steps and a link to the source, never a copy.
- Discord setup is written in full detail.
- Every page that depends on Hermes behaviour states "last verified on Hermes vX.Y.Z". Every model table carries a date and "last verified".
- The owner's local GPU test is not a recommended setup; only general local-model guidance and lessons learned go in.

## Pages

- `README.md`: what Xpherset is, who it is for, the two variants, quick start links, tested Hermes version.
- `docs/10-setup/`
  - 10-bootstrap: quick install and first profile, with pointers to the Hermes docs.
  - 20-hermes-only: profiles with CLI/desktop and cron, no gateway; what replaces Discord for crew messaging, or a clear "not supported".
  - 30-hermes-discord (full detail): one bot per agent with intents and permissions; channel and thread per project and agent; which channels each bot listens to and ignores; the bot-to-bot loop limit; steer versus interrupt mode for messages that arrive during a turn.
  - 40-multi-profile-crew: role profiles, one profile per agent.
- `docs/20-profiles-and-config/`: 10-profile-layout (skills, memories, SOUL, hooks, cron); 20-config-keys-in-use (sanitised excerpts with reasons: compression, prompt cache, display, gateway); 30-subagent-routes (delegation routes, model map); 40-web-search-mcp-browser-vault (Exa, MCP servers without keyed URLs, browser vault); 50-secrets-and-env (never committed); 60-memory-skills-soul.
- `docs/30-crew-communication/`: 10-message-format; 20-crew-send-and-addresses (incl. `--project`); 30-turn-end-hook; 40-status-presence-stalled; 50-rules (every stop is a crew message, steer vs task, no secrets).
- `docs/40-operations/`: 10-safe-restarts-and-safe-point-check; 20-hooks; 30-scheduled-jobs; 40-approval-modes; 50-machine-sharing (GPU/CPU shared with other work, night-shift runs).
- `docs/50-cost-and-quota/`: 10-context-limits-and-compression; 20-prompt-caching; 30-usage-windows-and-pacing; 40-no-fallback-rule; 50-free-model-lifecycle-and-daily-watch; 60-google-ai-studio-free-tier.
- `docs/60-skills/`: index = catalogue of shipped skills (agent-crew first); 10-installing-skills; 20-keeping-profile-copies-in-sync.
- `docs/70-scripts/`: one page each for crew_send, crew_status, crew_presence, crew_stalled, hook/handler and install_crew_rules; tests and how to run them.
- `docs/80-model-selection/`: provider-agnostic advice (role-to-capability mapping, cheapest capable model with audits, cross-family review, context and caching, quota pacing, evaluation on real tasks via the hub's method); 90-local-models (general setup and lessons: unload models after use, compare quantisations on the same runtime, score final answers leniently, output budgets for thinking models, MoE layers offloaded to CPU, night-shift runs).
- `docs/85-model-constellations/` (scope approved; tables enter only after owner sign-off, drafted in forge): 10-anthropic-chatgpt-openrouter-higgsfield-tripo (current), 20-anthropic-only, 30-chatgpt-only, 40-openrouter-only; each dated, "last verified".
- `docs/88-known-pitfalls/`: symptom, cause, fix.
- `docs/90-development/`: repository layout, sanitise and gate, versioning against Hermes releases, public-release review checklist, contributing.

These tier numbers are applied in `docs/README.md`.

## Code

`skills/<category>/<skill>/` (sanitised copies), `crew/` (scripts, hook, tests), `tools/sanitize/`, `tools/hooks/`. What is copied waits on open decisions 5 and 6.

## Boundary

Crew roles, practices, project setup, the model-evaluation method and harness mappings live in agent-knowledge-hub (harness-agnostic, no model names). Xpherset links to them and covers only the Hermes side.
