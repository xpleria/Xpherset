# Subagent routes

classification: [ATTN-PUBLIC]

- **Scope:** How does Hermes select delegation routes?
- **Keywords:** delegation, model map, routes, plugin
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Hermes delegation](https://hermesagent.com/docs/user-guide/features/delegation); live setup inventory I1, sections 3–4, 2026-12-13.

Last verified on Hermes v1.0.2 (2026-12-13).

By default delegation inherits the parent model unless overridden. The advanced-delegation plugin adds named `model_map` routes; available labels are a snapshot, not proof an existing session reloaded them. Sources: live config values, collected 2026-12-13 (I2); owner's crew skill; owner's office skill.

| Label | Intended work |
| --- | --- |
| Intern | Mechanical, specified, checkable chores, not research. |
| Librarian | Large inputs turned into pointers for the caller to check. |
| Engineer | Specified code, tests, scripts, visual checks and documentation drafts. |
| Reviewer | Independent review of diffs and plans. |
| Full-Stack Developer | Judgement across engine, data and UI. |
| Analyst | Design fit, bounded investigations and close-out audits. |
| Ember | Temporary free-model scouting; independently verify its findings. |

I2 lists all seven for orchestrator, office and lead engineer; senior expert has six, missing Analyst; senior developer lacks Full-Stack Developer and Analyst; junior developer has Intern, Librarian and Ember; researcher has Librarian, Engineer and Ember. The older crew-skill availability table differs; use the live list for availability.
