# Local models

classification: [ATTN-PUBLIC]

- **Scope:** Which general lessons apply to local-model evaluation and operation?
- **Keywords:** local models, quantisation, GPU, MoE, output budget
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** owner content rules, 2026-12-13; [hub measurement practice](https://github.com/xpleria/agent-knowledge-hub/blob/main/practices/measurement-and-probes.md).

Last verified on Hermes v1.0.2 (2026-12-13).

These are general lessons, not a recommendation of hardware or a benchmark result:

- Unload models after use so the GPU stays free for other work.
- Compare quantisations on the same runtime; score final answers leniently and use representative real tasks.
- Set output budgets for thinking models; consider offloading MoE layers to CPU.
- Keep long runs to a night shift, coordinating shared machine use.

The owner's office skill adds a reproducible evaluation pattern: use seeded tasks with known answers spanning long-context retrieval, structured extraction, tool use and multi-step reasoning. Keep runtime and conditions comparable, inspect individual failures and score the final answer rather than requiring exact wording. An empty answer caused by exhausting a thinking budget is a capacity or budget limit, not necessarily a wrong answer. If easy tests saturate, add harder cases rather than declaring the candidates equivalent. After each run verify the server stopped and GPU memory was released; abort when conflicting engine work is running.

Use the [hub measurement practice](https://github.com/xpleria/agent-knowledge-hub/blob/main/practices/measurement-and-probes.md) for baselines and attribution. Runtime-specific offload feasibility and chosen budgets are **to verify**.
