# Memory, skills and SOUL

classification: [ATTN-PUBLIC]

- **Scope:** Where do persistent profile guidance and capabilities fit?
- **Keywords:** memory, skills, soul, profile
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Hermes profiles](https://hermesagent.com/docs/user-guide/profiles); live setup inventory I1, sections 2 and 4.

Last verified on Hermes v1.0.2 (2026-12-13).

Profiles isolate memory and configuration. I1 inventories profile skill directories and the `memory` and `skills` key families; skill provenance is a heuristic, not established authorship. `SOUL.md` lives in the active profile home, not the project directory, and occupies the system-prompt identity slot. Project context is separate: its file-selection order and the owner's instruction-following rule are distinct from prompt order. Start a new session to cleanly pick up edits. Sources: [personality](https://hermesagent.com/docs/user-guide/features/personality), [profiles](https://hermesagent.com/docs/user-guide/profiles), [prompt builder](https://github.com/NousResearch/hermes-agent/blob/v1.0.2/agent/prompt_builder.py#L1794-L1805).
