# Crew communication

classification: [ATTN-PUBLIC]

- **Scope:** Which pages describe how Hermes crew agents message each other on Discord, and what do the crew scripts do?
- **Keywords:** crew, message, crew_send, hook, status, stalled, presence, rules
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** the pages below; live scripts in `<HERMES_HOME>/crew/`.

Last verified on Hermes v1.0.2 (2026-12-13).

These pages describe the **Hermes implementation** of crew messaging: a set of scripts in `<HERMES_HOME>/crew/` that sends messages through Discord. The roles themselves, who delegates to whom and what a good report contains are harness-agnostic and belong in [agent-knowledge-hub](https://github.com/xpleria/agent-knowledge-hub); they are linked, not copied. Setup of the bots, threads and loop guard these scripts rely on is in [Hermes + Discord](../10-setup/30-hermes-discord.md). Without Discord none of these scripts work: see [Hermes only](../10-setup/20-hermes-only.md).

Every statement is read from the scripts (file named in each page). The scripts are not part of Hermes; they are local files of one installation. Anything the code does not show is marked "to verify".

| Page | Question |
| --- | --- |
| [10-message-format.md](10-message-format.md) | What does a crew message look like, and which types exist? |
| [20-crew-send-and-addresses.md](20-crew-send-and-addresses.md) | How is a message sent, and what does the address book hold? |
| [30-turn-end-hook.md](30-turn-end-hook.md) | What happens when an agent ends a turn without reporting? |
| [40-status-presence-stalled.md](40-status-presence-stalled.md) | How do the scripts tell busy, idle and stalled apart? |
| [50-rules.md](50-rules.md) | Which rules do agents follow, and where are they stored? |
