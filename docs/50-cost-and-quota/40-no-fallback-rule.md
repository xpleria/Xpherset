# No-fallback rule

classification: [ATTN-PUBLIC]

- **Scope:** What should happen when a chosen route is unavailable?
- **Keywords:** fallback, quota, routing, cost
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** owner content rules, 2026-12-13; live setup inventory I1, section 4.

Last verified on Hermes v1.0.2 (2026-12-13).

Live config values, collected 2026-12-13 (I2), show `fallback_providers` as an empty list in all seven profiles. The owner's crew skill says to wait for the reset when a provider limit is reached, rather than silently substitute a different model or provider. Surface failures and seek an explicit routing decision if work cannot wait. This protects quota and model choices; an empty configured list does not prove that every independent tool or provider has no internal retry.
