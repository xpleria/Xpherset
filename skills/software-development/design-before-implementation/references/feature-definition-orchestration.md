# Orchestrated, technology-agnostic feature definition

classification: [ATTN-PUBLIC]

Use when the owner supplies a rough feature list and wants the features defined and documented
(not built), technology-free, extensible, autonomously, ending in a PR. The list is usually
input to analyse, not the specification.

## Order of work

1. **Read the project's scaffold and the hub first** (docs/agent-docs layout, forge/horizon rules,
   commit-granularity, git rules). Branch from the fetched remote default with `--no-track`.
2. **Fan out read-only analysts in parallel**, each writing one report file in scratch:
   (a) feature-list analysis: per-bullet meaning, contradictions, gaps, overlaps against any owner
   brief, canonical terms, extensibility mechanisms, a decision list (context, options, recommended
   first); (b) hub-vs-project gap analysis (what hub knowledge the project lacks, scaffold defects,
   where the new docs live, a page-shape checklist for briefs). Read both reports yourself.
3. **Write one settled-decisions file in scratch** (placement decisions, every proposed decision with
   the applied option, overrides of the analyst where it was inconsistent, ID schemes). Every writer
   brief points at it; briefs then stay short and consistent.
4. **Place the drafts by lifecycle, not by convenience.** Unaccepted feature definitions are a forge
   topic (commenced by the owner's commission, drafting only), never `docs/`; the acceptance weave
   into `docs/02-requirements/` is listed as a pending docs update. Owner questions become a
   PROPOSED-decisions register with the recommendation applied in the draft and flagged
   "awaiting owner". Apply defaults only when an explicit delegation policy permits them.
5. **Writers one at a time, about 3-4 commits per run, one page per commit.** Order: hub-knowledge
   alignment, topic scaffold + verbatim source + register, conventions/terms/settings/extension
   points (they define IDs and templates), then area pages, then the remaining areas.
6. **Independent review before the owner sees it:** two read-only reviewers in parallel, one
   mechanical (ledger vs sections both ways, template fields, Given/When/Then, technology words,
   links, header blocks, ID usage), one semantic (each source bullet vs requirement, contradictions
   across pages, scenario walk-throughs, extensibility test with hypothetical features, over-reach).
   Findings in the review-adjudication format (point, severity, verdict, anchor, alternative).
7. **Fix runs by concern, not by finding number** (visibility rules, conventions, settings, and extension points), each ending with the checker; a final page records every finding's
   disposition (fixed / adjusted / needs owner / rejected with reason, plus sha).

## Design choices that made the set extensible

- Stable IDs per feature (`F-<AREA>-NN`), settings (`S-*`), extension points (`X-*`), turn-end
  triggers; proposal ids (`Q-NN`) kept separate from requirement ids and from later permanent
  decision IDs. A ledger maps every source bullet to at least one ID.
- Behaviour is written as rules (MUST/SHOULD/MAY) over named settings and extension points with
  defaults; defaults live in ONE registry and feature pages link to it. Invariants (secrecy,
  authority owns rules) are the only non-variable rules.
- Rigidity test: add a hypothetical feature and check whether existing rules remain valid; introduce an extension point where needed without changing default behaviour.
- One home for each cross-cutting rule (per-role visibility matrix, terms, turn-end list); other
  pages link, never restate.

## Pitfalls

- Reconcile conflicting analyst recommendations in the decision record and flag overrides before writing.
- Technology words leak through ordinary nouns (`canvas`, `server`, `client`, `clock`). Brief an
  explicit word list and a search before every commit; rename the page and keys when the noun itself
  is technical.
- Counts quoted in briefs are self-reports (a reported count may be incorrect). Make the first writer
  count and report; correct the brief files afterwards.
- A writer that pipes the link checker into the commit command (`checker | tail && git commit`) masks a
  failing checker and commits a broken link. Brief: run the checker alone, read `problems: 0`, commit
  in a separate call. Forbid `--amend` in briefs (an unpushed amend was needed to repair it).
- Writers invent behaviour to fill gaps (such as a missing visibility rule). Require each
  invented rule to be listed in the report and recorded as a proposed decision with options.
- Reviewer reports can quote stale lines or propose fixes that do not fit; the fixing writer
  re-reads the current line and reports "adjusted" where it chose a different fix.
- A reviewer may overwrite-refuse its own report path and write a `-corrected` file; read the file it
  names in its result.
- Resolve conflicts between source wording and binding decisions in the register; preserve the binding direction and record the disposition.

## Orchestrating a feature definition for a project with no code yet (merged from docs-hub-alignment-migration)

The sections above are the generic order of work. The text below is the docs-hub flow variant for a project
with no code yet, merged here from `docs-hub-alignment-migration`; the two cover the same topic and are kept side by side.

### Defining features for a project with no code yet

A commissioned feature definition (owner's feature list, technology-agnostic, extensible, branch + PR) passes
the same gate as a migration: read-only analyses, one settled-decisions file, chained single-writer runs, a
forge topic with proposed decisions applied as recommended. Sequence, placement rules and the extensibility
mechanisms to draft: `references/feature-definition-orchestration.md`.

### Orchestrating a technology-agnostic feature definition

1. Read the owner brief, project docs and relevant hub lifecycle, delegation and owner
   quotation practices. Run independent read-only analyses of the feature list and hub
   alignment. Identify ambiguities, contradictions and proposed placement.
2. Present decisions with context, options and recommendations. Record actual owner
   answers in a shared decisions file; proposals and recommended defaults remain
   unaccepted until the owner explicitly accepts them.
3. Assign one writer per tree at a time. Establish conventions and a forge topic before
   drafting pages in dependency order. Keep the owner source intact and trace each item
   to the draft; do not invent owner-provided values or acceptance.
4. Review mechanical conformance and semantic fidelity independently. Verify findings
   against their cited sources, correct confirmed issues, and record their disposition.
   The orchestrator handles protected files after required approval.
5. On explicit acceptance, plan the transition to accepted docs, map proposed to permanent
   decisions and update citations. Verify indexes, links, status and sign-off references.
   Commit, push or open a review request only when separately authorized.

For extensible requirements, identify stable feature identifiers, settings and defaults,
constraints, extension points, dependencies, visibility and examples. Label hypothetical
values as proposals. Verify that new features can be added without violating invariants.
