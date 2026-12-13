# Setup index

classification: [ATTN-PUBLIC]

- **Scope:** Which setup pages exist, and which one applies to which variant?
- **Keywords:** setup, bootstrap, Hermes only, Discord, multi-profile, crew
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** the pages below.

Last verified on Hermes v1.0.2 (2026-12-13).

Xpherset documents two variants of one setup. **Hermes only** runs profiles from the CLI or desktop app with scheduled jobs and no messaging gateway. **Hermes + Discord** adds the messaging gateway, one Discord bot per agent and the crew messaging scripts. Crew roles and practice are harness-agnostic and live in [agent-knowledge-hub](https://github.com/xpleria/agent-knowledge-hub); these pages cover only the Hermes side.

## Reading guide

Read the bootstrap first. A single-agent setup stops after the first profile. A crew on Discord reads the Discord page, then the multi-profile page, then [crew communication](../30-crew-communication/00-crew-communication-index.md). A crew without Discord reads the Hermes-only page, which also states what is not supported.

| Page | Question |
| --- | --- |
| [10-bootstrap.md](10-bootstrap.md) | What are the first steps, and where are they documented? |
| [20-hermes-only.md](20-hermes-only.md) | What works without a gateway, and what replaces Discord for crew messaging? |
| [30-hermes-discord.md](30-hermes-discord.md) | How is a Discord server set up for a crew, in full detail? |
| [40-multi-profile-crew.md](40-multi-profile-crew.md) | How do profiles map to roles, bots and threads? |
