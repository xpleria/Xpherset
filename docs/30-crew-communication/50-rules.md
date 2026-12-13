# Rules

classification: [ATTN-PUBLIC]

- **Scope:** Which standing rules govern crew communication in this setup, where are they stored, and what enforces them?
- **Keywords:** rules, SOUL.md, install_crew_rules, closing message, steer, heredoc, secrets, worktree
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `<HERMES_HOME>/crew/install_crew_rules.py` (the two rule texts it writes); the crew skill `agent-crew`, sections "Crew messages", "Working rules for implementers" and "Threads and projects" (read as text); `hook/handler.py`.

Last verified on Hermes v1.0.2 (2026-12-13).

Harness-agnostic crew practice (roles, delegation order, what a report holds) lives in [agent-knowledge-hub](https://github.com/xpleria/agent-knowledge-hub). This page lists only the rules that are tied to Hermes mechanics, and where each is kept.

## Where rules live

| Layer | Stored in | Loaded | Survives context compaction |
| --- | --- | --- | --- |
| Always-core rules | Each implementer profile's `SOUL.md` | Every turn | Yes |
| Crew skill `agent-crew` | `<HERMES_HOME>/skills/` (the profile's skills) | On demand through the skill tool | No: a pruned skill shows a `[SKILL_PRUNED]` marker and must be reloaded |
| Project rules | The project's `AGENTS.md` and crew page | Read at task start | Re-read as needed |

Project rules override the crew rules. `install_crew_rules.py` is the only script that writes the always-core layer: it adds the two blocks below to each listed profile's `SOUL.md` once (it detects its own marker) and keeps a backup file.

## Always-core rules (in `SOUL.md`)

1. **Every ack, status, question, blocker, report and every stop goes to the Orchestrator through `crew_send.py`.** A chat reply in the agent's own thread is read by the owner only. Before a turn ends, one message is sent; if it is forgotten, the turn-end hook posts a notice, which is a fault to avoid ([turn-end hook](30-turn-end-hook.md)).
2. **No heredocs and no inline interpreter or shell code** (`python -c`, `python - <<EOF`, `bash -c`, `powershell -Command`, `cmd /c` with more than one batch file). This is a crew rule, not a universal first-use prompt guarantee. Whether a command prompts depends on approval mode, classification, prior approvals and tool surface ([security](https://hermesagent.com/docs/user-guide/security#approval-modes)). Write a script file in the scratch folder and run it. If the crew skill shows as pruned, reload it before the next action.

## Rules from the crew skill that depend on Hermes mechanics

- **Send with `crew_send.py`, never by hand.** A hand-written send misses the mention (the target bot ignores it), is not recorded (the hook then reports a false fault), or goes in the wrong thread.
- **A raw mention can satisfy the mention gate.** Authorization, channel gates, loop guard and active-turn handling determine whether the bot starts, queues or steers a turn. Avoid raw mentions in drafts or quotes not intended to wake it ([admission](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py#L1618-L1711)).
- **An ack is not a report.** After acking, keep working; for long tasks send a `status` after each committed step.
- **A message mid-task is not the end of the task.** With `busy_input_mode: steer` it is injected after the next tool result; handle it and carry on. Stop only when done, blocked or told to stop ([Discord page, section 9](../10-setup/30-hermes-discord.md)).
- **Targeted sending.** Check state first (`crew_status.py`, `--if-active`) and message only the affected agents ([status](40-status-presence-stalled.md)).
- **Restarts.** Gateway restarts interrupt turns. Check `crew_status.py --not-safe` first; after a restart or a fallback-model turn, check what survived and review the work before going on.
- **Worktrees.** Each agent works in its own git worktree and branch, never in another agent's tree or a shared checkout.
- **Secrets never pass through chat.** Tokens are pasted into `.env` by the owner; agents never read or send credentials, and approvals the owner refused stay refused.
- **Authority.** Only the owner's own messages carry his authority; a crew message carries the sender's role.

## Enforcement

Only two rules are enforced by code: a closing message per turn (the hook, notifying rather than blocking) and the format of messages (`crew_send.py` refusals). Everything else is instruction text that the model follows or does not: to verify by review, not by script.

## To verify

- The skill text mixes standing rules with incident notes; which items are meant as permanent rules was taken from wording ("never", "every"), not from a marker.
