# Provider-agnostic model selection

classification: [ATTN-PUBLIC]

- **Scope:** How should models be matched to work?
- **Keywords:** role, capability, evaluation, review, quota
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** owner content rules, 2026-12-13; [hub measurement practice](https://github.com/xpleria/agent-knowledge-hub/blob/main/practices/measurement-and-probes.md); [Hermes caching](https://hermesagent.com/docs/developer-guide/context-compression-and-caching).

Last verified on Hermes v1.0.2 (2026-12-13).

Sources: owner's crew skill; owner's office skill; [hub measurement practice](https://github.com/xpleria/agent-knowledge-hub/blob/main/practices/measurement-and-probes.md). These are selection principles, not an approved role-to-model constellation.

## Decompose before choosing

Start with the task's real acceptance criteria, risk and dependencies. Separate mechanical work with an exact answer from research, visual assessment, implementation and architecture. A small route is useful for counts, renames, inventories or a known script when the result can be checked cheaply. It is not automatically suitable for a fact-finding assignment simply because it is inexpensive. A coding route is useful for a written specification, limited files and a testable result; keep decisions about system boundaries, concurrency, determinism and owner commitments with the accountable role.

Give every delegate the actual specification at spawn: named files, exact scope, constraints, what must not change, the done-check and the expected report. A general goal without the specification invites guesses and a costly steering round. Independent work can run in parallel when writers have separate worktrees and do not contend for shared files. The cost of review, integration and failure belongs in the comparison, not just the input-token price.

## Match capabilities to evidence

Choose the cheapest route that can pass the actual task, rather than the cheapest available route. Test a new candidate on representative work with known answers: tool use, retrieval, coding, visual reading or long-context recall as applicable. A model's large advertised context does not guarantee accurate retrieval throughout it. Ask a large-input route for pointers and check the relevant passages yourself. Source factual claims, recompute figures and distinguish evidence from plausible prose. A route strong at specified code and screenshots may still be weak on deep cross-module reasoning or facts it cannot look up.

Use a different model family for independent review when that provides a useful second perspective, but do not mistake independence for correctness. Review the diff, execute the stated checks, and compare claims against the actual code or data. Choose audit grain by risk: one subtask at a time for core changes, related groups for a feature, or a batch for mechanical work. If a route fails a task twice, escalate or take it on directly. Verify a delegated claim that work landed against the relevant repository state before repeating it.

## Consider quota, cache and safety

Check the real account's usage windows before dispatch. Different providers can draw on different quotas; weekly and short-window limits need not reset together. A low token price can still be a poor choice if it increases retries, loses a stable prompt cache or consumes scarce capacity needed by higher-priority work. Keep system prompts and toolsets stable during a session and use explicit handoffs between tasks. Avoid silent fallback when a chosen route is unavailable; wait for reset or make an explicit routing decision.

Free offers and privacy terms change. Check eligibility, limits, logging and whether tools are supported before sending data; never send secrets to a free route. Adopt a candidate only after a known-answer smoke test and owner decision where appropriate. Watch it for changes and replace or remove it when it stops being free. Treat scouting output as unreviewed claims until its sources and key figures have been checked. Local candidates require the same discipline, plus resource booking and cleanup; see [local models](90-local-models.md).
