# agent-docs

classification: [ATTN-PUBLIC]

- **Scope:** What does the work-lifecycle tree hold, and how does an agent move through it?
- **Keywords:** lore, forge, horizon, chronicle, lifecycle, sign-off
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Documentation conventions](../docs/README.md#documentation-conventions); agent-knowledge-hub project-setup transitions and sign-off rules.

This tree tracks work and lessons. Settled facts live in [docs](../docs/README.md).

| Stage | What it holds |
| --- | --- |
| [Lore](01-lore/00-lore-index.md) | Living lessons from finished or cancelled work. |
| [Forge](02-forge/00-forge-index.md) | Active work, one topic per workstream. |
| [Horizon](03-horizon/00-horizon-index.md) | Future work not yet committed. |
| [Chronicle](04-chronicle/00-chronicle-index.md) | Thin register of closed topics, sign-off, destinations and commit range. |

Before a task check forge for a relevant topic. Status lives in each topic's progress file; active lessons live in its active-lore file. Only owner sign-off moves work: commencement creates a forge topic, acceptance weaves facts to docs and lessons to lore and writes a chronicle entry, partial acceptance weaves only the accepted part, deferral moves the remainder to horizon, and cancellation preserves relevant lessons and writes a chronicle entry. Record sign-offs and transition in the same session. Tests do not constitute owner acceptance. No executable code or generated sidecars belong here. Shared conventions are in the linked docs page.
