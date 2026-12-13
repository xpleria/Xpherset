# Message format

classification: [ATTN-PUBLIC]

- **Scope:** What is the exact shape of a crew message, and what do the types mean?
- **Keywords:** CREW header, mention, Type, Ref, Reply needed, task, report, blocker, ack, status
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** `<HERMES_HOME>/crew/crew_send.py` (message construction, `TYPES`); `hook/handler.py` (`CLOSING_TYPES`); `crew_stalled.py` (`CLOSING`); the crew skill's "Crew messages" section.

Last verified on Hermes v1.0.2 (2026-12-13).

## Shape

`crew_send.py` builds every message from five parts. The sender writes only the body.

```text
<@TARGET_BOT_ID> [CREW] From: <sender title> -> To: <target title>
Type: <type>
Ref: <topic> @ <branch> <commit>
Reply needed: <what the sender needs back, or "none">

<body text>
```

- **Mention first.** The target's literal mention leads the text. The mention is normally required on this route, but a tagged debounce continuation is an exception; a mention alone does not ensure admission ([Discord admission](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/plugins/platforms/discord/adapter.py#L1618-L1674)). The script adds it, so nobody types one by hand.
- **Titles, not names.** The header carries the role titles from the address book (for example `Senior Developer`), not the bot's display name.
- **Ref** names the topic and the branch and commit it concerns, so a reply can be matched to a task. The turn-end and status scripts read the `Ref:` line from incoming messages.
- **Reply needed** states what the sender expects back, or `none`.
- **Body.** The script refuses a body that starts with `<@` or `[CREW]`, and an empty body. The substance of a message lives in the repository; the body is short.

## Types

`crew_send.py` accepts seven `--type` values and rejects others:

| Type | Use (from the crew skill) |
| --- | --- |
| `task` | The Orchestrator assigns work. |
| `question` | A decision or fact is needed. |
| `answer` | Reply to a question. |
| `report` | Work is done: commits, evidence, open items. |
| `blocker` | Work cannot go on without a decision or fact. |
| `ack` | The task was received. Not a report. |
| `status` | Progress during a long task. |

The scripts treat the types differently:

- The turn-end hook counts `report`, `status`, `blocker`, `answer`, `question` and `task` as closing a turn; `ack` does not (`handler.py`).
- `crew_stalled.py` counts `report`, `status`, `blocker`, `answer` and `question` from an implementer to the Orchestrator as closing that implementer's open task; a `task` from the Orchestrator opens one; an `ack` is recorded as the last sign of life (`find_open`).

## Delivery

- The message goes into the **target's** thread, posted by the **sender's** own bot (`hermes -p <sender> send --to discord:<thread> ...`).
- The script knows only that `hermes send` exited 0. Whether the target started a turn is not checked by `crew_send.py`: to verify with the status scripts ([status, presence, stalled](40-status-presence-stalled.md)).
- One message per target: `--to a,b` sends the same message to several roles in turn and continues when one fails; the exit code is 1 if any failed.

## Authority

A crew message carries the sender's role only. The owner's own messages carry his authority; a decision relayed by an agent cites the owner's message. This is the crew skill's rule, not something the scripts check.
