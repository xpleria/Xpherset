# Known pitfalls

classification: [ATTN-PUBLIC]

- **Scope:** Which sourced pitfalls can affect this setup?
- **Keywords:** cache, delegation, hooks, concurrency, tests
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Hermes context and caching](https://hermesagent.com/docs/developer-guide/context-compression-and-caching); [hub one-writer practice](https://github.com/xpleria/agent-knowledge-hub/blob/main/practices/one-writer-per-tree.md); live setup inventory I1, section 6.

Last verified on Hermes v1.0.2 (2026-12-13).

| Symptom | Cause | Fix | Source |
| --- | --- | --- | --- |
| Expected prompt cache hit is lost. | Prefix changed on a supported route. | Keep the stable prefix stable; check route-specific caching. | [Hermes caching](https://hermesagent.com/docs/developer-guide/context-compression-and-caching#prompt-caching-anthropic) |
| Changes and commits become tangled. | Two agents write one working tree. | One writer per tree; use separate worktrees. | [Hub practice](https://github.com/xpleria/agent-knowledge-hub/blob/main/practices/one-writer-per-tree.md) |
| Crew report does not wake the recipient. | Bot intake requires a mention or the loop guard suppresses an exchange. | Send through the crew delivery tool and check the guard settings and delivery evidence. | Owner's crew skill; I1 |
| Acknowledged task goes silent. | An acknowledgement is not a completion report; a turn may stop or hit quota. | Check activity and quota, use the stall watchdog, and request status or escalate. | Owner's crew skill |
| Restart loses a waiting job. | Gateway restart kills background jobs, even those behind a gate. | Inventory jobs first; relaunch and verify after the restart. | Owner's office skill |
| Hook change appears ineffective. | Hooks load at gateway startup. | Coordinate a safe restart, then distinguish loaded from observed working. | Owner's crew skill |
| Config change affects the wrong profile. | The active profile determines the configuration target. | Explicitly select the intended profile and verify the target; back up before changes. | Owner's office skill |
| Scheduled long job stops after an hour. | One hour is the upstream default script timeout, unless overridden; the effective value here is unverified. | Check job failure and effective timeout; consider bounded execution and a completion marker. | [Timeout resolver](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/cron/scheduler_script.py#L68-L83); I1/I2 |
| A delegate reports work landed when it has not. | A self-report was not checked against repository state. | Verify the commit, status and diff before relaying. | [Hub recall](https://github.com/xpleria/agent-knowledge-hub/blob/main/recall/10-subagent-claimed-landed-without-evidence.md) |
| Local model benchmark wrongly marks an explained answer wrong. | Exact-string scoring ignores a correct final answer with explanation. | Score the final answer, inspect failures and increase difficulty when easy tests saturate. | Owner's office skill |
