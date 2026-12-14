# Xpherset documentation

classification: [ATTN-PUBLIC]

- **Scope:** What settled facts and conventions govern Xpherset documentation?
- **Keywords:** Hermes, setup, documentation, conventions, public, tiers
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** repository layout; agent-knowledge-hub project-setup conventions.

This tree documents the Hermes-specific setup. Normative facts say what must be true and change by owner decision; descriptive facts say what is true now and are corrected when reality changes.

## Boundary with agent-knowledge-hub

Xpherset covers Hermes-specific profiles, config, gateway and Discord, crew messaging scripts, skills and model constellations. The [agent-knowledge-hub](https://github.com/xpleria/agent-knowledge-hub) covers harness-agnostic, project-invariant crew roles, practices and project setup. Xpherset links to it and never copies it; a sibling clone is `../agent-knowledge-hub`.

## Tiers

Higher tiers govern lower ones; planned tiers have no folder yet.

| Tier | Purpose | Exists |
| --- | --- | --- |
| [10-setup](10-setup/00-setup-index.md) | Bootstrap (pointers), Hermes only, Hermes + Discord (full detail), multi-profile crew | yes |
| [20-profiles-and-config](20-profiles-and-config/00-profiles-and-config-index.md) | Profile layout, config keys in use, subagent routes, web search, MCP, browser vault, secrets, memory | yes |
| [30-crew-communication](30-crew-communication/00-crew-communication-index.md) | Message format, crew_send and addresses, turn-end hook, watchdogs, rules | yes |
| [40-operations](40-operations/00-operations-index.md) | Safe restarts and safe-point check, hooks, scheduled jobs, approval modes, machine sharing | yes |
| [50-cost-and-quota](50-cost-and-quota/00-cost-and-quota-index.md) | Context limits, prompt caching, usage windows, no-fallback rule, free-model lifecycle, free tiers | yes |
| [60-skills](60-skills/00-skills-index.md) | Catalogue of shipped skills, the shared skill library, how Hermes learns skills | yes |
| [70-scripts](70-scripts/00-scripts-index.md) | One page per crew script; tests | yes |
| [80-model-selection](80-model-selection/00-model-selection-index.md) | Provider-agnostic advice; local models (general guidance and lessons) | yes |
| 85-model-constellations | Role-to-model tables, only after owner sign-off | planned |
| [88-known-pitfalls](88-known-pitfalls/00-known-pitfalls-index.md) | Symptom, cause, fix | yes |
| [90-development](90-development/00-development-index.md) | Repository layout, sanitise and gate, versioning, public-release review | yes |

## Documentation conventions

These conventions apply to both trees. `docs/` holds settled facts; the work lifecycle lives separately. Docs never links into the work tree; links in the other direction are allowed. Code cites settled facts, decisions or commits, not work-tracking paths. Neither tree holds executable code or generated sidecars.

Names use lowercase hyphenated `NN-topic-slug.md` or folders; conventional root files are exceptions. Slugs identify the topic and are unique within each tree without their number; avoid dates, versions and status in names. Numbers express local reading order; reserve 00 for indexes and 99 for evidence, leave gaps, and never reuse permanent decision IDs.

Each tree root has a README; each other folder has a `00-<slug>-index.md` with summary, reading guide and one linked row per child. Every page has title, Scope, Keywords, Status, Updated and Sources; lifecycle indexes also have Sign-off. Status is `current`, `lore`, `forge: active`, `forge: paused`, `forge: blocked`, `horizon: idea`, `horizon: deferred` or `chronicle`, as appropriate. Dates use YYYY-MM-DD. Update indexes with their children.

| Trigger | Action |
| --- | --- |
| Different questions or kinds, or about 300 lines | Split by question or kind. |
| Three or more parts read together, or parts need evidence | Promote to folder. |
| More than about 12 numbered entries | Group related siblings; decision folders are exempt. |
| At most one content file in a folder | Collapse it. |
| Two files always read together total under about 150 lines | Merge them. |

Evidence belongs in indexed `99-<topic>-evidence/` folders; helpers belong in tools. Verify facts and citations against code and tests. Relative links must resolve.

Overrides: none except the public-repository rule: use placeholders, no IDs or secrets, and run the public gate before every push.
