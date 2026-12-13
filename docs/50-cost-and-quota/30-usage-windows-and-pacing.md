# Usage windows and pacing

classification: [ATTN-PUBLIC]

- **Scope:** How should work be paced against provider quotas?
- **Keywords:** quota, usage, rate limits, pacing
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Gemini rate limits](https://ai.google.dev/gemini-api/docs/rate-limits), read 2026-12-13; live setup inventory I1, section 3.

Last verified on Hermes v1.0.2 (2026-12-13).

The owner's crew skill says to check `hermes usage` before dispatching heavy work, plan it for the start of the relevant five-hour window, and have agents finish a bounded subtask and pause before it runs out. It notes separate provider quotas and warns that a weekly reset does not reset a five-hour window. A single exhausted account reading may not describe every credential available to a pool; check with the owner rather than assuming.

Assign the cheapest capable route per step, preserve priority work and resume after the actual reset. One-shot script reminders can notify agents without an extra model turn. The owner's office skill assigns long, non-urgent machine-heavy work to the 00:00–07:00 night window with a hard stop and morning report; this is a machine-sharing arrangement, not a universal provider quota window. Effective account quotas and reset times are **to verify**. See [Google limits](60-google-ai-studio-free-tier.md).
