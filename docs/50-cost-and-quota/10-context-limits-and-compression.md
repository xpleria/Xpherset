# Context limits and compression

classification: [ATTN-PUBLIC]

- **Scope:** How does Hermes manage a growing context?
- **Keywords:** context, limits, compression
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Hermes context compression](https://hermesagent.com/docs/developer-guide/context-compression-and-caching), read 2026-12-13; inventory I1, section 4.

Last verified on Hermes v1.0.2 (2026-12-13).

Hermes summarizes older conversation material; `compression.threshold_tokens` caps the calculated local trigger, not the model's advertised maximum context. Live config values, collected 2026-12-13 (I2), show compression enabled on all profiles with `threshold: 0.5`, `target_ratio: 0.2`, `protect_first_n: 3` and `protect_last_n: 20`.

Caps are 200000 tokens for orchestrator, office, lead engineer and researcher; 160000 for senior developer; 150000 for senior expert; and 80000 for junior developer. The owner's crew skill recommends one session per task and a handoff, rather than expecting compression to preserve every detail. Values are a snapshot; actual provider context limits depend on the route.
