# R2 — Model constellations

classification: [ATTN-PUBLIC]

> **Draft, not a recommendation.** These tables are proposals awaiting owner sign-off (open: media-service plans and rights). Model names, plans and prices are a dated snapshot.

- **Scope:** How could four provider combinations cover the same crew roles?
- **Keywords:** model selection, crew, Anthropic, ChatGPT, OpenRouter, media, quota
- **Status:** forge: active — proposal; owner sign-off required before adoption or publication as settled guidance
- **Updated:** 2026-12-13
- **Sources:** Public vendor catalogs, plan, pricing and routing docs; current assignments from the crew role record, and account and policy details from the owner’s answers relayed on 2026-12-13. No account audit.

Last verified on Hermes v1.0.2 for the local version reference. Provider availability and pricing were checked in public sources, not exercised through Hermes. The fit column in each table is a routing judgment, not a benchmark. “Only” means the crew's model inference, not equivalent image/video/3D services. No automatic cross-provider fallback is proposed.

## How to read the quota/cost column

- **Claude Max (5×):** The owner confirms subscription login, with no API-key billing. Claude publishes 5× Pro usage in both the rolling five-hour and weekly windows, shared across its native surfaces; usage varies by model and task, not a fixed message count [2]. On those surfaces, Fable can use up to half of included weekly usage and draws down that same allowance faster than other Claude models [3].
- **Hermes OAuth caveat:** Hermes's current provider docs say its native Anthropic OAuth integration requires purchased extra-usage credits on top of Max and draws from those rather than the included Max allowance [5]. That is the integration's published billing behavior, not a measurement of which counter this setup used. The Max windows are native plan allowances, not guaranteed Hermes quotas. Separately offered Claude Platform credits are not part of this subscription-login setup [4].
- **ChatGPT Plus:** The owner confirms access to Luna, Terra, Sol and Astra across versions (for this setup, not a claim about every app or account). The model revisions in the tables are listed in the public Codex catalog [6]. Figures marked “Plus estimate” are OpenAI's estimates of local Codex messages per five-hour period, not fixed limits or Hermes quotas; local messages and cloud chats share the allowance and weekly limits may also apply [7]. Hermes documents ChatGPT OAuth without specifying exact quota accounting for Hermes traffic [5].
- **OpenRouter:** Prices are USD per million input/output tokens at listed standard endpoints; cache and endpoint terms may differ. Paid models have no OpenRouter plan-wide rate cap, but provider limits, burst protection and available credit apply. The stated credit purchase fees are 5.5% Standard and 8% Business. Free variants share 20 requests/minute and 50/day, or 1,000/day after the stated $10 credit purchase threshold; failed attempts count [8][9].
- **OpenRouter region/data policy:** None is set for this setup, per the owner. The OpenRouter routes in tables 1 and 4 carry no setup-specific data-residency, provider data-collection or zero-data-retention guarantee. Default eligible endpoints and their terms apply; pinning a model does not pin the upstream host. Use these routes only for inputs cleared for that routing [23][24].

## 1. Anthropic + ChatGPT + OpenRouter + Higgsfield + Tripo — current mapping

**Table date: 2026-12-13 · last verified 2026-12-13** (public listings and role record; subscription login, Plus access and OpenRouter policy status are owner-confirmed, not account telemetry).

| Role | Model / route | Why | Quota / cost note |
| --- | --- | --- | --- |
| Orchestrator | Claude Opus 5.5 / Anthropic | Allocate work and verify cross-role decisions. | Max 5×: shared five-hour and weekly windows; Hermes OAuth caveat above [1][2][5]. |
| Senior Expert | Claude Fable 5.2 / Anthropic | On call for novel pipelines and problems that survived earlier attempts. | Reserve for escalations; native Max Fable share is up to half the weekly allowance; Hermes OAuth caveat above [1][3][5]. |
| Lead Engineer | Claude Opus 5.5 / Anthropic | Own architecture and high-risk system changes. | Max 5×: shared windows; budget deep runs together with other roles on the same account [1][2][5]. |
| Senior Developer | Claude Sonnet 5.5 / Anthropic | Build features and tests from a written spec. | Max 5×: shared five-hour and weekly windows; no separate role quota [1][2][5]. |
| Researcher | GPT-6.2 Sol / ChatGPT Codex | Triangulate sources and draft evidence-linked notes. | Included on the confirmed Plus setup; shares allowance with Codex workers; Plus estimate 17–180 [6][7]. |
| Junior Developer | Claude Haiku 5.5 / Anthropic | Execute bounded chores with a clear check. | Max 5×: shared windows; keep runs bounded [1][2][5]. |
| Intern | Claude Haiku 5.5 / Anthropic | Count, inventory and transform mechanically. | Max 5×: shared windows; batch deterministic work locally when possible [1][2][5]. |
| Librarian | GPT-6 Luna / ChatGPT Codex | Return pointers from bulky logs or documents; caller verifies. | Plus estimate 350–3,000; shared usage [6][7]. |
| Engineer | GPT-6.1 Terra / ChatGPT Codex | Specified code, scripts, tests and visual checks. | Plus estimate 35–285; shared usage [6][7]. |
| Reviewer | GPT-6.2 Sol / ChatGPT Codex | Review Anthropic-authored work from another model family. | Plus estimate 17–180; same model as Researcher, so not independent by family for that role [6][7]. |
| Analyst | Claude Sonnet 5.5 / Anthropic | Investigate named modules and audit decisions against evidence. | Max 5×: shared five-hour and weekly windows; cap investigation scope [1][2][5]. |
| Scouring / large-context | Meta Muse Ember 1.1 (free) / OpenRouter | Locate strings and record references in large inputs; no final factual judgments. | Listed at $0 with 1M context; shared free caps [8][9][10]. No region/data policy set; cleared inputs only [23][24]. |

**Separate asset services** (not additional crew roles):

- **Higgsfield — plan/rights unconfirmed.** Used for image/video generation and editing, such as visual references and motion studies [18]. Public U.S. Starter example: 270 credits/month at $19/month; web-only free/unlimited generations do not carry to MCP/CLI [19][22]. This does not establish the active plan or rights.
- **Tripo — plan/rights unconfirmed.** Used to turn images or text into 3D meshes for downstream review and cleanup [20]. Public Studio Free example: 200 monthly credits shared with MCP, public models and non-commercial use [21]. This does not establish the active plan or rights.

## 2. Anthropic only — proposal

**Table date: 2026-12-13 · last verified 2026-12-13** (Claude model catalog and Max plan terms; subscription-login basis confirmed by the owner). All 12 roles use Claude Max (5×); budget the shared native five-hour and weekly windows per account [1][2]. The same Hermes OAuth caveat applies to every row below [5].

| Role | Model | Why | Usage note (Claude Max 5×, native plan allowances) |
| --- | --- | --- | --- |
| Orchestrator | Claude Opus 5.5 | Plan, route and verify long work. | Shared five-hour and weekly windows; pace dispatch with the remaining allowance [1][2]. |
| Senior Expert | Claude Fable 5.2 | Reserve the specialist route for exceptional work. | Up to half of native weekly allowance for Fable; it draws faster, so reserve it for escalations [1][3]. |
| Lead Engineer | Claude Opus 5.5 | Work on architecture and subtle failure modes. | Shared windows; cap deep runs [1][2]. |
| Senior Developer | Claude Sonnet 5.5 | Main implementation route for specified features. | Shared windows; keep feature passes bounded [1][2]. |
| Researcher | Claude Sonnet 5.5 | Check sources at passage level without using the expert route. | Shared windows; limit each pass to the sources needed [1][2]. |
| Junior Developer | Claude Haiku 5.5 | Run narrowly specified chores. | Shared windows; keep jobs small and checkable [1][2]. |
| Intern | Claude Haiku 5.5 | Cheap sorting and extraction with fixed checks. | Shared windows; batch mechanical work locally when possible [1][2]. |
| Librarian | Claude Haiku 5.5 | Extract pointers from bulky inputs, not conclusions. | Shared windows; catalog lists 1M context, not a quota entitlement [1][2]. |
| Engineer | Claude Sonnet 5.5 | Build and test from written contracts. | Shared windows; group implementation and checks by task [1][2]. |
| Reviewer | Claude Opus 5.5 | Review Sonnet/Haiku work in a separate session; not cross-family. | Shared windows; use human review for independent checks of high-risk Opus work [1][2]. |
| Analyst | Claude Sonnet 5.5 | Trace named dependencies and summarize findings. | Shared windows; start with a bounded investigation [1][2]. |
| Scouring / large-context | Claude Haiku 5.5 | Scan before handing selected evidence to a stronger route. | Shared windows; catalog lists 1M context, not a reason to fill it [1][2]. |

## 3. ChatGPT only — proposal

**Table date: 2026-12-13 · last verified 2026-12-13** (owner-confirmed ChatGPT Plus access to Luna, Terra, Sol and Astra across versions; published Codex catalog and estimates [6][7]). This uses ChatGPT OAuth into Codex, not separate OpenAI Platform API billing [5].

| Role | Model | Why | Quota / cost note (Plus estimate, not a Hermes quota) |
| --- | --- | --- | --- |
| Orchestrator | GPT-6.2 Sol | Plan and verify work without using the expert route for every turn. | 17–180 per five hours [6][7]. |
| Senior Expert | GPT-6.3 Astra | Escalate unresolved cross-system work. | 18–150 per five hours; manage cost on long jobs [6][7]. |
| Lead Engineer | GPT-6.2 Sol | Main route for deeper engineering and cross-module understanding. | 17–180 per five hours [6][7]. |
| Senior Developer | GPT-6.1 Terra | Implement a written spec with clear integration checks. | 35–285 per five hours [6][7]. |
| Researcher | GPT-6.2 Sol | Cross-check multiple sources and track uncertainty. | 17–180 per five hours; shares allowance with engineering and review [6][7]. |
| Junior Developer | GPT-6 Luna | Handle bounded repetitive tasks with objective checks. | 350–3,000 per five hours [6][7]. |
| Intern | GPT-6 Luna | Run inventories and mechanical extraction. | 350–3,000 per five hours [6][7]. |
| Librarian | GPT-6 Luna | Pull pointers from large inputs after checking the effective context. | 350–3,000 per five hours; chunk if the active route is smaller [6][7]. |
| Engineer | GPT-6.1 Terra | Run specified implementation, tests and visual checks. | 35–285 per five hours [6][7]. |
| Reviewer | GPT-6.3 Astra | Review Sol/Terra output from a separate session; not cross-family. | 18–150 per five hours; reserve for consequential reviews [6][7]. |
| Analyst | GPT-6.2 Sol | Investigate trade-offs and dependency chains from bounded briefs. | 17–180 per five hours [6][7]. |
| Scouring / large-context | GPT-6 Luna | Use chunks and return only relevant offsets or passages. | 350–3,000 per five hours; no claim about Hermes' effective Luna context [6][7]. |

## 4. OpenRouter only — proposal

**Table date: 2026-12-13 · last verified 2026-12-13** (public OpenRouter listings; owner confirms no region or data policy is set). This consolidates billing, not model families. Pinning a named model does not constrain provider-side handling or residency. The OpenRouter policy limitation above applies to all 12 rows; use only cleared inputs [23][24].

| Role | Model | Why | Quota / cost note (USD/MTok in/out) |
| --- | --- | --- | --- |
| Orchestrator | Claude Opus 5.5 | Plan and review long coordinated jobs. | $4/$20 [12]. |
| Senior Expert | Claude Fable 5.2 | Reserve high-cost reasoning for work other routes could not close. | $8/$40 [15]. |
| Lead Engineer | Claude Opus 5.5 | Keep architecture and risky changes on a deeper route. | $4/$20 [12]. |
| Senior Developer | Claude Sonnet 5.5 | Implement features to spec without the Opus rate. | $2/$10 [13]. |
| Researcher | GPT-6.2 Sol | Keep source verification on a different family from the core engineering route. | $2/$10 [11]. |
| Junior Developer | Claude Haiku 5.5 | Use a low-cost model for exact, verifiable jobs. | $0.10/$0.50 [14]. |
| Intern | GPT-6 Luna | Inexpensive bounded chores and extraction. | $0.10/$0.50 [17]. |
| Librarian | GPT-6 Luna | Return source offsets and quotes, not document-level conclusions. | $0.10/$0.50 [17]. |
| Engineer | GPT-6.1 Terra | Implement and test narrowly scoped tasks; keep output auditable. | $1/$5 [16]. |
| Reviewer | GPT-6.2 Sol | Supply cross-family review for Claude-authored code, not for OpenAI-authored code. | $2/$10; assign independent human review where this is the same family [11]. |
| Analyst | Claude Sonnet 5.5 | Investigate constrained cross-file questions before escalating. | $2/$10 [13]. |
| Scouring / large-context | Meta Muse Ember 1.1 (free) | Bulk pointer finding only, so free-tier volatility need not stall core work. | $0, shared free caps; 1M listed context; exclude data whose routing has not been approved [8][9][10]. |

## Decision and handoff

Keep constellation 1 as the documented baseline. If single-billing is the goal, trial constellation 4 first: it preserves cross-family review for Claude-authored work but does not preserve the account quotas of the current setup. For any proposed swap, compare the cost and time of a completed, audited task rather than the list price alone. No provider change or spend is authorized by this draft.

### Open item before sign-off

- **Higgsfield and Tripo — plan/rights unconfirmed.** Confirm the active plans and rights for the intended asset workflows, including privacy and commercial use. This is the only remaining blocker.

## Sources

[1] https://platform.claude.com/docs/en/about-claude/models/overview
[2] https://claude.com/pricing
[3] https://support.claude.com/en/articles/15424964-claude-fable-models-on-your-plan
[4] https://support.claude.com/en/articles/17154008-monthly-api-credits-for-max-ultra-and-team-plans
[5] https://hermesagent.com/docs/integrations/providers
[6] https://developers.openai.com/codex/models
[7] https://developers.openai.com/codex/pricing
[8] https://openrouter.ai/pricing
[9] https://openrouter.ai/docs/api/reference/limits
[10] https://openrouter.ai/meta/muse-ember-1.1:free
[11] https://openrouter.ai/openai/gpt-6.2-sol
[12] https://openrouter.ai/anthropic/claude-opus-5.5
[13] https://openrouter.ai/anthropic/claude-sonnet-5.5
[14] https://openrouter.ai/anthropic/claude-haiku-5.5
[15] https://openrouter.ai/anthropic/claude-fable-5.2
[16] https://openrouter.ai/openai/gpt-6.1-terra
[17] https://openrouter.ai/openai/gpt-6-luna
[18] https://higgsfield.ai
[19] https://higgsfield.ai/pricing
[20] https://tripo3d.ai
[21] https://www.tripo3d.ai/pricing
[22] https://higgsfield.ai/pricing.md
[23] https://openrouter.ai/docs/guides/routing/provider-selection
[24] https://openrouter.ai/docs/guides/privacy/data-collection
