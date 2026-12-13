# Profile layout

classification: [ATTN-PUBLIC]

- **Scope:** How does this setup separate Hermes profiles?
- **Keywords:** profiles, isolation, skills, hooks, cron
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Hermes profiles](https://hermesagent.com/docs/user-guide/profiles); live setup inventory I1, 2026-12-13.

Last verified on Hermes v1.0.2 (2026-12-13).

Profiles isolate configuration, memory and session state. The inventoried setup has a default profile and named role profiles. Named profile skills are under `<HERMES_HOME>/profiles/<PROFILE>/skills/`; hooks, cron and plugins are profile-scoped in the inventory. See [profiles](https://hermesagent.com/docs/user-guide/profiles) for layout and commands, and [memory and skills](60-memory-skills-soul.md) for their purposes.
