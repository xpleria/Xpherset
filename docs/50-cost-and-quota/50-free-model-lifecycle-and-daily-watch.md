# Free-model lifecycle and daily watch

classification: [ATTN-PUBLIC]

- **Scope:** How is free-model availability monitored?
- **Keywords:** free models, availability, watch, quota
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** live setup inventory I1, section 3, 2026-12-13; [Gemini pricing](https://ai.google.dev/gemini-api/docs/pricing).

Last verified on Hermes v1.0.2 (2026-12-13).

The owner's office skill keeps a permanent paid route, but a temporary free route stays only while free. Before adoption, check the provider listing, tool calling, quality against the intended task, free terms, rate limits and data handling. Do not send secrets to a free route. Document strengths and limitations, obtain the owner's decision where routes overlap, then test with a known-answer task in an isolated session. A planned successor is recorded, not silently activated.

I1 records an enabled daily `no_agent` watch. The office skill describes its script: fetch a provider's model list, identify entries marked free or priced at zero for input and output, compare additions and removals with a saved baseline, and alert if the current temporary route is no longer free. An isolated free-model research pass checks new candidates, other providers and changed terms for sufficiently capable tool-calling models or notable creative offerings. It can intentionally emit no notification on no change. A script failure can still trigger error handling or delivery; the inventory did not establish the script or effective failure delivery ([scheduled tasks](https://hermesagent.com/docs/user-guide/features/cron); I1). Baseline before scheduling and independently verify claims and figures before acting.

If the route stops being free, propose a free replacement of at least comparable quality or remove it; do not automatically move to a paid substitute. Offer terms and current watch results are **to verify** before use.
