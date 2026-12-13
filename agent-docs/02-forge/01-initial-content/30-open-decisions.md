# Initial content open decisions

classification: [ATTN-PUBLIC]

- **Scope:** Which choices require owner decisions before publication?
- **Keywords:** licence, public, names, scripts, skills, decisions
- **Status:** forge: active
- **Updated:** 2026-12-13
- **Sources:** owner requests of 2026-12-13, relayed by the Chief of Staff (message IDs kept out of the public repo).

## Decided

- **Licence: MIT.** Decided by the owner on 2026-12-13; `LICENSE` added.
- **Model constellations in scope:** Anthropic + ChatGPT + OpenRouter + Higgsfield + Tripo; Anthropic only; ChatGPT only; OpenRouter only. Decided by the owner on 2026-12-13. Role-to-model tables still need owner sign-off before they enter `docs/`.

## Open (asked by the Chief of Staff; do not assume)

2. **Public lifecycle.** Context: work tracking contains decision history; the gate blocks message IDs. Options: keep agent-docs public and sanitised, or publish only docs and code. Recommendation: keep it, gate it and paraphrase owner words; decide before going public.
3. **Names.** Context: identities may reveal personal setup. Options: role names only or names as an example crew. Recommendation: use roles in docs; an optional example page may show names, subject to approval.
4. **Script source.** Context: live scripts need maintainable packaging. Options: sanitised synced copies or Xpherset as canonical source for installation. Recommendation: copies first, revisit when packaging is stable.
5. **Skills scope.** Context: Hermes includes upstream skills. Options: ship only the owner's own skills or include upstream skills. Recommendation: confirm owner's-only scope.
