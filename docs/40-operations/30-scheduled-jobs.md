# Scheduled jobs

classification: [ATTN-PUBLIC]

- **Scope:** What job types does the inventory show?
- **Keywords:** cron, scheduler, no_agent, jobs
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Hermes scheduled tasks](https://hermesagent.com/docs/user-guide/features/cron); live setup inventory I1, section 3, 2026-12-13.

Last verified on Hermes v1.0.2 (2026-12-13).

Hermes cron supports recurring and one-time agent runs and script-only `no_agent` jobs. I1 is a dated inventory, not a claim that every job remains enabled. It records one-shot reminders, stall checks and resume-after-reset notices; an enabled daily free-model watch; and one-shot overnight benchmark and report jobs.

According to the owner's office skill, the watch compares availability and reports material changes; see [lifecycle](../50-cost-and-quota/50-free-model-lifecycle-and-daily-watch.md). Night runs reserve shared resources, stop before the morning deadline and have a separate report job. One hour is the upstream default pre-run script timeout, including `no_agent`; environment or `cron.script_timeout_seconds` can override it, and the effective timeout here was not established. Detachment, bounded execution, completion markers and separate checks are operational choices, not unconditional Hermes requirements ([default](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/cron/scheduler.py#L1359-L1366); [override](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/cron/scheduler_script.py#L68-L83)). A missing marker is not a successful run. Gateway restarts can kill jobs; relaunch and verify as needed.
