# Safe restarts and safe-point check

classification: [ATTN-PUBLIC]

- **Scope:** What must be checked before restarting shared agent services?
- **Keywords:** restart, safe point, active runs
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [hub one-writer practice](https://github.com/xpleria/agent-knowledge-hub/blob/main/practices/one-writer-per-tree.md); owner content rules, 2026-12-13.

Last verified on Hermes v1.0.2 (2026-12-13).

Sources: owner's crew skill; owner's office skill; Hermes skill. A gateway restart can kill background jobs, even those waiting on a gate. Hook changes require a restart; the owner chooses the moment.

1. Check without waking everyone: run `python <HERMES_HOME>/crew/crew_status.py --not-safe`. Its signals distinguish busy turns, background jobs, unsaved work and unknown state. Check recent thread activity, relevant processes and worktree status when needed; silence alone does not establish idleness. Status is a snapshot and can miss processes.
2. Save a snapshot with `crew_status.py --save <SNAPSHOT>`. Ask affected busy, job or unsaved sessions for a safe point, explicitly requesting a yes/no reply; identify work to preserve and jobs to relaunch. Resolve unknown or stalled states rather than treating them as safe.
3. After replies run `crew_status.py --diff-from <SNAPSHOT>` and ask any session that left safe. Repeat immediately before the go. Proceed only when affected sessions acknowledge safe and the comparison is clean.
4. Ask the owner to send `/restart` in gateway chat. Owner-initiated restart is the crew rule, not a demonstrated technical inability for an agent to request one. The CLI documents `hermes gateway restart`, and `/restart` is an in-chat request path ([gateway commands](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/slash_commands.py); [messaging](https://hermesagent.com/docs/user-guide/messaging)).
5. Announce completion to affected owners. Inspect processes and job output, relaunch jobs that did not survive and verify they run. Confirm a changed hook is loaded; distinguish loaded from observed working in a real turn.
