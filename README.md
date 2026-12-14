# Xpherset

classification: [ATTN-PUBLIC]

Xpherset documents a working Hermes Agent setup so that others can rebuild it: profiles and their configuration, crew communication between agents, how crew roles and models are chosen, and the scripts in use. It covers two variants: Hermes + Discord, and Hermes only. Checked against Hermes v1.0.2.

## Status

Public since 2026-12-13. Last verified: Hermes v1.0.2 source, 2026-12-14.

Complete (settled documentation in [docs/](docs/README.md)):
- Setup: bootstrap, Hermes only, Hermes + Discord in detail, multi-profile crew.
- Profiles and config, crew communication, operations, cost and quota, model selection (provider-agnostic advice and general local-model lessons), known pitfalls.
- Crew scripts: sanitised copies in [crew/](crew/README.md) with tests, synced from a live setup by `tools/sync_crew.py`; documented in [docs/70-scripts](docs/70-scripts/00-scripts-index.md).
- Development: repository layout, sanitise and gate, versioning, public-release review, information classification.
- Skills: 18 sanitised copies of the owner's own skills in [skills/](skills/README.md), synced from a live setup by `tools/sync_skills.py`; documented in [docs/60-skills](docs/60-skills/00-skills-index.md), including the [shared skill library](docs/60-skills/20-shared-skill-library.md) and [how Hermes learns skills](docs/60-skills/30-how-hermes-learns.md).

In progress:
- **Skills re-sync**: the shipped copies are re-synced from the merged shared library after the live cutover (pending).
- **Model constellations**: four role-to-model tables exist as **drafts** in [agent-docs/02-forge/02-model-constellations](agent-docs/02-forge/02-model-constellations/00-model-constellations-index.md). They are proposals, not recommendations, and move to `docs/85-model-constellations` only after owner sign-off (open item: media-service plans and rights).

The work lifecycle (forge topics, evidence pages, progress) lives in [agent-docs/](agent-docs/README.md).

## Repository map

- [docs/](docs/README.md): settled documentation.
- [agent-docs/](agent-docs/README.md): work lifecycle, drafts and evidence.
- [crew/](crew/README.md): synced crew scripts and tests (`python crew/tests/run_all.py`).
- `tools/`: sanitiser, public gate, crew sync.

Harness-agnostic crew roles and practices belong in the [agent-knowledge-hub](https://github.com/xpleria/agent-knowledge-hub); this repository links to it rather than duplicating it.

## Contributing

Repository classification: ATTN-PUBLIC

- Only `ATTN-PUBLIC` content belongs here. Every markdown document carries `classification: [ATTN-PUBLIC]` under its title; unlabelled material counts as `ATTN-PROTECTED`. Secret values are never written anywhere, and a reference is classified by what it reveals: use placeholders such as `<HERMES_HOME>`, never real paths, hosts or IDs. Details: [information classification](docs/90-development/50-information-classification.md).
- Every page has a header block (Scope, Keywords, Status, Updated, Sources) and every folder an index; Hermes-dependent pages say which Hermes version they were last verified on.
- Install the pre-push hook once per clone: `python tools/sanitize/install_hook.py`. It runs `python tools/sanitize/check_public.py` and `--history`; both must pass. Open a pull request; CI runs the same gate, the unit tests and the crew tests.

Licence: [MIT](LICENSE).
