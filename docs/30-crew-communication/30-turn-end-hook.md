# Turn-end hook

classification: [ATTN-PUBLIC]

- **Scope:** What does the `crew-turn-end` hook do when an agent's turn ends, and what does it record?
- **Keywords:** hook, agent:start, agent:end, turn-end notice, presence, closing message, HOOK.yaml
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `<HERMES_HOME>/crew/hook/handler.py` and `hook/HOOK.yaml` (read as code); `<HERMES_HOME>/crew/install_crew_rules.py`; Hermes v1.0.2 source `gateway/hooks.py` (event names, per-profile registry); [Event Hooks](https://hermesagent.com/docs/user-guide/features/hooks).

Last verified on Hermes v1.0.2 (2026-12-13).

## Purpose

A crew rule says every stop ends with a crew message to the Orchestrator. A chat reply in the agent's own thread does not reach her (her bot ignores implementer threads, [Discord page](../10-setup/30-hermes-discord.md)). The hook is the safety net: when a turn in the agent's own project thread ends without a closing message, it posts an automatic notice into the Orchestrator's thread. The crew skill states the notice "means the agent broke the rule or its turn died".

## How it is wired

- `HOOK.yaml` declares the name `crew-turn-end` and two events: `agent:start` and `agent:end`. These hooks cover the normal inbound gateway turn path, not every agent run. Context includes platform, chat and thread IDs, session ID, up to 500 characters each of message and response, and the end model/provider ([start](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/run_turn_setup_guard.py#L130-L144); [end](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/run_turn_persistence.py#L299-L304)).
- The canonical copy is `<HERMES_HOME>/crew/hook/`. `install_crew_rules.py` copies `HOOK.yaml` and `handler.py` into each implementer profile's `hooks/crew-turn-end/`. The default profile (the Orchestrator) carries a copy for logging only: the handler returns early for the default profile.
- Hooks load at gateway start. A changed hook needs `hermes gateway restart`, at a moment the owner picks.
- The handler never raises into the gateway: errors are caught and logged to `logs/turn-end.log`.

## What it does

On `agent:start` it records presence (`busy`) and the start time of the session, and logs `start (<thread>) session=<id>`.

On `agent:end` it:

1. Writes presence (`idle`), best effort, independent of the rest.
2. **Skips non-Discord turns** (logs "skip non-Discord") and threads not in the address book's `threads` map (logs "skip unknown thread").
3. Computes a **failure reason** for the turn: an `error`/`exception`/`interrupted` field in the event, a failure status, text in the response like an API failure or usage limit (HTTP 429), or, as a last resort, matching error lines in the profile's `agent.log` for that session (read-only, last 200 lines). A reset time is added when found.
4. **Skips** a non-error turn that began with a message from the Orchestrator containing `Reply needed: none`, so acks cannot ping-pong.
5. Reads `state/<profile>.json` (written by `crew_send.py`). If the last send was to the Orchestrator, after the turn started, and its type is one of `report`, `status`, `blocker`, `answer`, `question`, `task`, **and there was no failure**, the turn counts as closed and no notice is sent. An `ack` does not close a turn. A failed turn notifies even when a closing message was sent.
6. Otherwise it posts a notice into the Orchestrator's thread of that project, as the implementer's own bot, on a background thread: `hermes -p <profile> send --to discord:<orchestrator thread> --file ... --quiet`. The notice carries the Orchestrator's mention, `Type: turn-end (automatic notice)`, a link to the agent's thread, the reason ("Turn ended on an error: ...", "Agent acked but sent no report/status/blocker (or other closing message).", or "Turn ended without a closing crew message.") and at most 15 lines of the already truncated response, quoted (`hook/handler.py:195–207`).

Not recorded: whether the closing message was **about** the right task or was any good. Only the type and timing are checked.

## Checks and logs

- `logs/turn-end.log` gets one line per start and end, with a result: `ok crew message (<type>)`, `notice queued: ...`, `skip ...`. `crew_stalled.py` and `crew_status.py` read this log ([status](40-status-presence-stalled.md)).
- A notice despite a delivered report is not diagnostic: a detected failure can notify even after a valid report, and absent or overwritten post-send state can prevent recognition. Raw `hermes send` is another possibility. Inspect the reason and state before attributing it (`hook/handler.py:178–210`; `crew_send.py:158–180`).
- Dry run: with `CREW_HOOK_DRYRUN=1` in the gateway's environment, notices are appended to `logs/turn-end-notices.txt` instead of being sent.

## Coverage and destination

Standalone scheduled agent execution and `/bg` bypass these hooks; script-only cron has no agent turn, and direct output delivery is not an inbound turn. A background-process completion injected and admitted as a normal Discord turn can reach the hooks if it reaches the finish path; completion alone is not a hook event. Bot Chat and room may separately admit work, but do not promise a Discord-only crew notice there. No live hook test was performed ([cron](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/cron/scheduler.py#L1853-L1900); [`/bg`](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/run_background.py#L81-L121); [injection](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/run_notifications.py#L897-L985)).

A notice requires the recognized project's `threads.default`; the handler skips without it. The default profile also skips notice delivery. Live address-book entries were not checked (`hook/handler.py:173–176,190–195`).
