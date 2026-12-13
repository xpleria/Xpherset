# Prompt caching

classification: [ATTN-PUBLIC]

- **Scope:** How does prompt caching relate to Hermes routes?
- **Keywords:** prompt, cache, prefix, TTL
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** [Hermes prompt caching](https://hermesagent.com/docs/developer-guide/context-compression-and-caching#prompt-caching-anthropic), read 2026-12-13.

Last verified on Hermes v1.0.2 (2026-12-13).

Live config values, collected 2026-12-13 (I2), show `prompt_caching.cache_ttl: 1h` in six profiles and unset in the researcher profile. Unset is not evidence that the researcher uses one hour. On supported routes a longer cache can preserve a reusable prefix across pauses and reduce repeated input processing; cost and support depend on the provider.

Hermes adds explicit Anthropic prefix-cache markers on supported Claude routes; other providers may use different caching mechanisms without Hermes adding those markers ([Anthropic prompt caching](https://hermesagent.com/docs/developer-guide/context-compression-and-caching#prompt-caching-anthropic)). Changing the system prompt, toolsets, skills or prior context can lose a cache hit, so the owner's crew skill places such changes between sessions. `auto`, `5m` and `1h` are documented choices; do not assume all routes cache alike.
