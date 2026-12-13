# Hooks

classification: [ATTN-PUBLIC]

- **Scope:** What lifecycle hooks were inventoried?
- **Keywords:** hooks, lifecycle, trusted code
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Hermes hooks](https://hermesagent.com/docs/user-guide/features/hooks); live setup inventory I1, section 3.

Last verified on Hermes v1.0.2 (2026-12-13).

Gateway hooks load trusted code and are distinct from plugins. I1 records `crew-turn-end` on `agent:start` and `agent:end` for the default profile and five implementers; the office profile had no hooks. The owner's crew skill describes how it records turn boundaries and checks for a closing crew message during the implementer's own project-thread turn. If missing, it notifies the orchestrator; an acknowledgement alone is not a closing report. A detected failed turn can notify despite a recorded closing message; no-reply requests are excepted on non-error turns. Notification still requires the hook to fire, a registered Discord thread, an Orchestrator destination and successful delivery; some paths return before end-hook emission (`hook/handler.py:157–212`; [turn path](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/gateway/run_turn.py#L229-L248)). The default profile's hook logs only.

This safety net does not replace a report or stalled-task watchdog: a turn that never ends cleanly may not fire it. Review trusted code before installation. Hooks load at startup; follow the [restart procedure](10-safe-restarts-and-safe-point-check.md).
