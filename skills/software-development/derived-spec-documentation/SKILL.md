---
classification: [ATTN-PUBLIC]
name: derived-spec-documentation
description: "Use when authoring derived docs. Preserve source authority."
version: 1.1.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [documentation, specifications, requirements, traceability, technical-writing]
    category: software-development
---

# Derived Specification Documentation

Writing a documentation tree where **one authoritative source is the root and every other
document is a translation of it** — a rules document, a protocol RFC, a safety standard, a
customer contract. The failure mode is not bad prose; it is a tier that quietly asserts
something the source never said, or cites a section that does not exist. Both are invisible to
a reader who trusts the tree, and both are cheap to prevent mechanically.

## When to Use

- A repo has an authoritative source doc plus empty placeholder tiers to fill
  (requirements / architecture / development / testing, or equivalents).
- "Write all pending documentation", "fill in the placeholders", "finish the docs".
- Any task where documents translate, summarize, or organize an authoritative source — including a single outline or pacing document that must stay rule-faithful.

For a focused outline or user-bounded review, read only the documents the user authorizes; do not inspect adjacent docs or expand into a repo-wide documentation exercise unless they authorize it. Treat explicit read/change boundaries as hard limits. Avoid validators that inspect outside that scope; verify only the authorized files and report likely dependent work as unverified follow-up, not as completed.

For decision records or code-backed API documentation, use the appropriate workflow instead.

## Core Rules

1. **Every substantive statement cites its source.** A requirement without a section
   reference cannot be checked against the source later, and uncheckable statements are
   indistinguishable from invented ones. For a multi-field product/session schema, the
   requirement owns the field set; cite the authority for the meanings, ordering, and privacy
   constraints of those fields rather than implying one rule section defines the whole schema.
2. **Never resolve a source ambiguity on the user's behalf.** If the source is genuinely
   unclear, list it in an explicit "open questions" section, name who owns the answer, and
   **defer every downstream artifact that depends on it** — including tests. A test written
   against a guess makes the guess look decided, which is worse than the gap. Once the owner
   explicitly answers, treat that direction as settled authority, synchronize dependent documents,
   and do not keep the issue open or re-ask merely because older text conflicts.
3. **A translation tier states what, not how.** Requirements describe observable behaviour;
   architecture describes structure. A requirement that names a class or an enum belongs in
   the wrong tier and will drift when the design changes.
4. **Absences are requirements too.** A deliberately-unsupported feature gets an explicit
   "not supported, and here is why" entry. Otherwise a reader cannot tell a decision from an
   oversight, and someone eventually builds it.
4a. **Separate user-facing availability from platform capability.** If the owner requires a
   control on every supported platform, state that availability and placement directly; API or
   device limits may inform how the choice takes effect, but must not silently hide the control.
   Mark mechanism notes as non-normative when they are not part of the product contract.
4b. **A permitted action is not a required one.** Treat automation as a proposed behavior change; verify choice, timing, disclosure, and outcomes before any explicitly authorized edit.
4c. **Placement test for a rules-doc addition: rule, sequencing, or interpretation.** Keep in the rules source only what defines legality, outcomes or scoring. Move to the pacing/choreography doc what the player is offered, in what order and when (a sequence that follows from two existing rules is presentation, not a rule). Move to the interpretation/trap log what only records how a rule was misread. Flag a rules sentence that reads as an obligation where the rules say "may", and one that lists one route to an outcome while omitting others the rules also allow (check every sibling section, and explicit availability windows, before accepting it). A one-line cross-pointer that repeats a rule where it was historically misread is acceptable; say so rather than deleting it.
4d. **Before recommending removal of owner-approved wording, search for the approval.** Read the commit message and the interpretation/decision log for "approved" statements covering that text. If one exists, say that the recommendation overrides it and record the new owner decision in the log; do not present the deletion as a plain cleanup.
5. **ID discipline.** Give every requirement a stable ID, define each ID **exactly once**, and
   reference IDs rather than restating content. Never renumber — retire an ID instead, so old
   references stay meaningful.
5a. **Keep derivation links one-way.** Before splitting a long source document, draw the
   authority graph and assign each concept an owning tier. A ground-truth flow may define
   choreography and its relative timing terms; requirements own non-rule product obligations;
   architecture maps both to implementation. Never make ground truth refer upward to an
   architecture table for its vocabulary or fallback behavior — that reverses the dependency
   and makes the source impossible to read on its own. Keep phase-local cues in the flow and
   derive the consolidated input table from them, rather than moving their authority downward.
5b. **Keep test-layer scope and maturity explicit.** Before adding scenarios, map each
   relevant requirement to existing cases and trace every distinct trigger/outcome branch;
   do not assume adjacent scenarios cover a missing branch. Cover absent and below-threshold
   inputs separately when both are required, and assert complete enumerated outputs where a
   requirement specifies fields. For session, ownership, timer, history-delivery, or protocol
   scenarios, define the needed coordinator, deterministic clock, and in-memory
   message/client-view harness in both the testing strategy and scenario section. Distinguish
   this from a live socket or rendered UI test; an engine action alone cannot prove room
   cleanup or delivery order. Label test-directory trees as current or planned consistently
   across development, structure, strategy, and scenario docs; do not present a future
   directory as existing. Mark an unbuilt harness and its scenarios as planned, not as
   existing tests or implementation.
   5c. **For field-driven requirements, test consumers as well as the field provider.** A query that returns correct values does not prove that downstream assignment, semantic output, or rendering preserves a field-derived region. Use controlled inputs to make a boundary cross a computational cell's interior and a partition seam; compare the same world coordinates under supported partitions/sizes; and assert that generated/rendered output can preserve multiple regions within one cell when required. Keep the tests representation-neutral, but do not accept a single cell-level label as evidence of cell-independent boundaries.
   6. **Three-document separation for generative systems.** When the source covers **what exists**,
   **how it is derived**, and **how the work is organised**, translate into three tiers:
   **Model** (properties, invariants, extensibility), **Pipeline** (stages, dependencies,
   resolution), **Architecture** (partitioning, scheduling, caching). Each tier links to the
   others; the Model is stable, the others evolve.
7. **Terminology reconciliation is a translation step.** When the source redefines core terms,
   produce a mapping document: old term → new term with evidence, the one ambiguous exception,
   and "no architecture changes" statement. Link from glossary and all affected tiers. In a
   human-readable rules source, prefer natural-language game terms over UI labels or internal
   notation (for example, "second set" rather than "set (2)") unless the label is itself an
   established term. For an owner-directed wording change, search every occurrence in the
   authorized source—including summaries, tables, and glossary entries—replace consistently,
   then search again for the old form; leave other documents untouched when the owner limits scope.

## Procedure

### 1. Read the source completely, and inventory what exists

Read the authoritative source **end to end before writing anything**. Then inventory the
target tree only within the user's authorized scope: which permitted files are real, which are
empty placeholders, and which are one-line stubs. Do not inspect adjacent documents unless
they are within that scope or the user authorizes the broader review.

For a factual asset catalogue, describe every in-scope asset, own or external, using the project's entry schema. Keep approval, library holding, on-disk import, and actual use separate; none proves the next. Describe what each asset shows well enough to select it without opening it. Record unknowns in the relevant fields, keep plans out of the catalogue, and leave publication to the assigned reviewer when the task is draft-only. Follow [asset catalogue verification](references/asset-catalogues.md) for the read-only workflow.

Build the **valid section inventory** from the source's actual headings — this is the
vocabulary you are allowed to cite from:

```python
valid = {m.group(1).rstrip('.') for m in re.finditer(r'^#{1,3} ([\d.]+)', source, re.M)}
```

### 2. Handle empty placeholders safely

Confirm the placeholder is empty, then use an authorized in-place edit. If a write guard refuses the edit, stop and report it; never bypass the guard by deleting or replacing the file.

### 3. Write in dependency order, not alphabetically

Order by **what each document consumes**: the source, then requirements, then architecture,
then development, then testing. A tier that is read top-down must never meet a concept before
it is defined. Writing alphabetically means writing testing before the requirements it cites.

Within a document, group by concern and keep the source's ordering, so a reader with the source open can follow along.

When a research handoff feeds a fixed data contract, read the controlling plan section at the named revision before drafting the proposal (`git show <rev>:<path>` for a versioned plan). List the existing fields, identity and reference rules, and validation boundaries. Propose controlled tag values and optional fields within that shape, not a replacement schema. Distinguish research provenance, runtime eligibility, and owner acceptance; keep extra metadata outside a strict reader until approved. Treat the handoff as documentation, not permission to change game data or code.

For an outline-first document, separate the high-level outline from detailed sections. Establish consistent heading numbering before filling sections, and renumber the outline, headings, and cross-references together when sections merge or split. Keep unapproved sections as placeholders; develop one requested section at a time, and add its detail only after the owner approves it.

For pacing specifications and player-flow reviews, load `references/pacing-workflow.md` for detailed choreography, boundary, and lifecycle checks.

Keep source authority and feature layers distinct. For pacing policies, player-facing features, and propagation through affected branches, follow `references/pacing-workflow.md` in addition to the general ambiguity and approval gates above.

For owner-led reviews, handle one review point at a time and use the requested response structure. When asked for context and before/after text, quote the exact current text, explain the live consequence with relevant stakes and transactions, and show a concrete proposed replacement. For penalty/stake changes, enumerate distinct outcomes and direct exceptions first; compare amounts at every affected stake and state whether each penalty replaces or stacks with the ordinary transaction. Apply only the owner's approved scope—for example, changing one outcome does not automatically change a separate outcome—then synchronize each rule, table, quick summary, pacing reference, and superseded follow-up note. Label formulas as proposals, do not edit normative docs until the owner approves, and list every reference that must be synchronized. For a readability finding about section order, reorder narration without changing transitions: lead with the primary outcome flow, then state persistent decision/Continue windows and their boundaries, followed by interruption and exception handling. Make explicit when an option remains available during earlier phases. Before proposing generic transition or cleanup wording, enumerate the distinct trigger cases and state boundaries (for example, setup cancellation versus mid-round invalidation); only claim one passage covers multiple cases if it explicitly handles each case's live state, such as completed work, pending work, participant state, or hidden data. When both cancellation and invalidation appear in history, give them distinct status values and reasons; do not combine them parenthetically or use them interchangeably. For card-stack collection, distinguish the order of groups from the internal order of each group, and preserve any owner-specified state invariant independently of the animation. If coverage depends on reader inference, make it explicit or split the paths. After approval, update the authoritative rule and all affected derived artifacts together only when the user has authorized that scope. Use the impact checklist—requirements, architecture/state, UI, tests/scenarios, implementation notes, glossary, pacing, indexes, and summaries—within the authorized scope; when the user limits files, do not read or edit beyond them, and report dependent artifacts left unverified instead of broadening the task. Treat delegated audits and older reports as leads, not authority: re-check each claim against the current file before editing. Preserve dated evidence verbatim; add supersession/current-status notes to its index and to any standalone file readers may treat as current. Before claiming repository-wide coherence or staging a complete review, search for superseded terms, section references, and outcomes across all affected artifacts. Update only authorized files; do not let an index claim a protected or unverified file was updated; report any remaining conflicting documents by path and substance rather than calling the wider set coherent. Honor any explicit inspection boundary—for example, do not read existing code or pacing scripts the owner says are to be replaced; ground the review in authoritative documents and accepted decisions instead. When code is outside scope, constrain `search_files` to the authorized documentation directory and `*.md` files rather than searching from the repository root, because broad searches can surface code before results can be filtered. Do not bundle dependent points or infer approval of them from the current point's approval; retain any unresolved downstream consequence in the ledger.

When a correction changes a core rule, reread the complete current authoritative source and the affected derived document before revising; prior drafts and review notes are not the source of truth. For successive owner clarifications, treat the latest explicit statement as authoritative over earlier paraphrases and drafts. Before editing a multi-condition outcome, write a compact condition-to-outcome matrix covering every trigger and result; use it to revise the complete affected rule and pacing blocks, not only the clause just mentioned. Then search the authorized files for wording from superseded branches and reread every hit before finalizing. Separate explicit owner decisions from your inferences and unresolved details. For interruption/challenge rules, define the stop-play boundary, inspection scope, outcomes for one-team, no-team, and both-team violations, and the aftermath. Do not carry forward target-specific, first-request-wins, or Continue-order behavior unless the source or owner explicitly specifies it. For any exception that interrupts or replaces a normal flow, trace each branch separately: direct path versus challenge, each adjudication outcome, whether the ordinary transaction is suppressed, applicable penalty/surplus handling, preserved state, history, redeal, rotation, and game-over checks. Mirror those branches in requirements and tests; do not collapse a special penalty into the ordinary round transaction unless the source explicitly requires both.

When an owner corrects a draft, revise the original section in place instead of appending an update or repeating obsolete wording. Before finalizing, verify heading numbering, section order, relative links, and the resulting text in the target document.

### Owner-directed phase-scope proposal revisions

Use this sequence when an owner asks to finalize or revise a proposed phase scope against decisions, a roadmap, and an evidence review:

1. **Re-establish authority and edit boundaries.** Read the current decision records, target proposal, and roadmap/status documents before editing. Snapshot Git status and inspect the target's existing worktree state; preserve unrelated edits and artifacts. Change only the files the owner authorized.
2. **Classify each claim before drafting.** Separate settled authority, owner-provided recommendations, proposed scope behavior awaiting approval, implementation-authorization details, and explicit exclusions. Cite settled decisions and do not amend their records unless asked. Preserve an owner's requested status precisely: a recommended value is not an approved decision, but do not leave it as an unresolved blank when the owner asked for a recommendation to be presented for review.
3. **Write testable behavior without inventing parameters.** For selection policies, separate invariants shared across modes from mode-specific determinism/continuity contracts; distinguish policy form from thresholds, priorities, and algorithms. State condition-to-outcome behavior, inclusive-boundary/overlap handling, no-match, unavailable, invalid, and error semantics, and prohibit silent success fallbacks. Do not invent thresholds, priorities, tie-break details, numerical parameters, or field resolutions; when a later explicit owner instruction settles a provisional choice, replace the candidate in place, propagate the exact rule to acceptance criteria and approval-gate text, and remove stale open-question wording. For field-derived behavior, require controlled world-space acceptance evidence across supported partitions, including boundaries inside cells and across seams, and verify semantic/rendering consumers can preserve multiple regions within a cell; sampling tests alone are insufficient. Treat a specified snapshot lifetime as a scope contract when specified, and enumerate all output-affecting inputs it must cover.
4. **Keep approval gates explicit.** Distinguish settled requirements from the decisions still needed for scope approval; defer provider algorithms, representation, typed APIs, and other implementation details only when the approved observable behavior remains testable. After an owner decision, rebuild the remaining-gate list from current authority and verify every deferred value still permits controlled acceptance tests; do not carry forward an answered question or defer a detail that changes an expected outcome. State separately that scope approval, implementation authorization, and acceptance are distinct gates. A proposal may be ready for owner approval without being approved, and never authorizes implementation or implies acceptance.
5. **Verify only within scope.** Re-read the complete resulting proposal and review each patch hunk. Check decision references, local/cross-document links and section citations, heading sequence, tables, obsolete outcome names, gate consistency, and alignment with the authorized roadmap/status documents. Do not run tests, prototypes, or benchmarks when the task forbids them. If the target is untracked, Git's normal diff omits its contents: review the patch-tool diffs and full resulting file, and report its untracked status rather than claiming a tracked diff was inspected. In the concise completion report, give the modified paths, remaining owner gates, contradictions or unresolved questions, verification performed, and explicit no-implementation/test/benchmark status.

### 4. Cite sections you have actually verified exist

Before writing `§8.4`, confirm `8.4` is a real heading. **Numbered lists inside a section are
not subsections** — a source with `## 8. Processing` and a numbered `1.`–`8.` list has no `§8.4`,
and citing one invents a structure the source does not have. Cite the section plus the list
item: `§8, steps 4–8`. The verification script catches this class of error; run it rather than
trusting your recall of the headings.

### 5. Make deferral structural, not a footnote

When source ambiguities block work, give them a home:

- a numbered "open questions" section in the tier that discovered them, each naming the
  ambiguous requirement, **why it is ambiguous in the source's own terms**, and who answers it;
- a matching "deferred, not written" table in the testing tier listing exactly which cases are
  blocked by which question;
- a pointer from the tier that must not guess (often agent instructions) telling the reader
  to stop and ask rather than resolve it in code.

The blocked artifacts must be **named**, not just described — a reader who can see which four
test cases are missing can go get the answer; one who only sees "some cases are deferred" will
fill the gap themselves.

### 6. Verify mechanically, then fix, then re-verify

Run `scripts/verify_docs.py` (see References) only when repository-wide validation is within the authorized scope. For a user-limited review, do not run a validator that reads outside that scope; verify citations, links, and edits only within the authorized files and report the narrower verification. When the broader run is authorized, triage every finding against the relevant source before editing. It checks relative links, source-section citations, ID definition/gap/duplicate integrity, and dangling ID references; its citation scan assumes one authority and can misclassify local, cross-document, or historical references. For each citation warning, identify the actual target first: correct invalid citations; make valid local/cross-document references explicit with the document name and section; describe superseded section numbers as historical/pre-amendment while retaining their number, rather than presenting them as current citations. Do not drop or change a valid citation solely to silence the checker. Resolve each warning, then rerun and report any remaining genuine tool limitation.

**Expect to find real defects on the first run.** This pass is not ceremony — on a tree this
size it reliably finds invented section refs, IDs that were defined in a table and therefore
not greppable as definitions, and references to IDs that were never defined. Run it, fix, run
it again.

### Read-only cross-document coherence reviews

When asked to review owner-authored documentation changes without editing:

1. Snapshot `git status --short --branch` and inspect `git diff HEAD -- <authorized-doc-scope>`
   so staged changes are included; do not rely on the unstaged diff alone. Keep the repository
   read-only throughout the review.
2. Extract the changed claims, then search the authorized tree for each current outcome, its
   superseded wording, negative requirements/prohibitions, examples, summaries, and section
   references. Read the matching passages across the authority chain: source and decisions,
   requirements, architecture, testing/development guidance, and indexes. A changed-file-only
   review misses unchanged bans and examples that still encode the old behavior.
3. Classify each hit as current, explicitly historical, compatible because its scope is narrower,
   or a conflict/gap. Do not assume a new requirement overrides a broader existing rule unless
   its exception and precedence are explicit. For new features, check privacy boundaries,
   persistence/room lifetime, architecture ownership, test coverage, and index entries as well
   as direct functional wording. On revalidation, assign every prior finding a fixed/partial/still-open
   status against the current text, then search for residual wording in decision indexes, summaries,
   protocol flows, and test tables; a corrected requirements paragraph does not update those copies
   automatically. When the user explicitly asks for all docs under a tree, inventory and audit every Markdown file across tiers, including indexes and supplementary/history docs—not only concept-matched files. Parallelize by tier if useful, then reconcile overlap and manually verify each finding.
4. Report concrete findings with `path:line` and the conflicting behavior; distinguish definite
   contradictions from unresolved timing/precedence gaps, and briefly state which parts of the
   change are sound. Run link/structure checks only within authorized scope; treat single-source
   citation-checker warnings as leads and manually verify local, cross-document, and historical
   references before calling them errors.

### Code-backed release-note fact checks

- Inventory the in-scope bullets by file line, split compound bullets into claims, and give one verdict per bullet. Treat a contradicted qualifier as false even when the headline is right; supply replacement text and cite each decisive runtime branch.
- Follow player-facing claims through UI, transport (including dependency short-circuits), and domain logic. A server rejection reason or a registry default is not proof that the screen displays it or that a user can set it. Check exact counting units, edge conditions, and effective settings rather than trusting names or comments.
- Count shipped data from its executable source, and test absolute claims such as “never repeats” against reachable settings and fallback branches, not just the default path.

### Expert reference vs project docs: two folders, one source

Keep the owner-supplied spec **verbatim in `agent-docs/`** as the immutable source of record.
Create the **project-adapted, RAG-optimised version in `docs/`** with:

- Progressive disclosure: numbered files by dependency order (source → derived pages)
- One concept per file, cross-linked not duplicated
- Glossary with canonical terms + deprecated rename table
- Explicit conflict status per decision (resolved / deferred / open)
- Design principles documented at the top of README

The agent-docs folder records conflicts and may preserve owner-supplied reviews, dated audits, or raw evidence; the docs folder records current resolutions. Keep immutable evidence verbatim, and place supersession notes in its index and in standalone current-facing files rather than silently rewriting an old snapshot as if it measured today's rules or implementation.

**Working-notes lifecycle inside `agent-docs/`.** When the working tree itself needs structure
(not just a flat plan/progress pair), split it into three numbered, always-topic-foldered tiers:
a history tier (finished/superseded work, kept verbatim for provenance), an active tier (current
in-flight topics, each with its own plan+progress), and a backlog tier (future work not yet
staged, index-only, no plan). A topic graduates history-ward only when **woven into** the matching
(or a new) topic subfolder there — never dropped in as a flat file next to the others, or the
history tier stops being navigable as its own topic hierarchy. Record the promotion in the active
tier's own index and the root status table in the same change.

### Systematic Discrepancy Analysis: Design Decisions vs Model

When a project's decision set (authority: the authoritative decision register) must be reconciled against a new
model document, produce a **discrepancies document** that classifies every divergence:

| Symbol | Meaning |
| ------ | ------- |
| 🔴 **Critical** | Contradiction affecting implementation or architecture |
| 🟡 **Significant** | Divergent mental model; needs alignment before implementation |
| 🟢 **Terminological** | Same concept, different words — causes confusion if not unified |
| 🔵 **Scope** | One set addresses something the other doesn't |
| ⚪ **Resolved** | Already addressed by owner decision |

**Structure of the discrepancies document:**
1. **Legend** explaining the classification
2. **What the model confirms** — decisions that align, so nobody re-litigates them
3. **Critical/Significant discrepancies** with evidence from both sources
4. **What's missing in each** — concepts present in one but not the other
5. **Summary table** of what must be resolved before implementation
6. **Recommended next steps** with clear ownership

**Key principle:** The discrepancies document records *what conflicts*, not *what you think should win*. The owner decides; the document makes the conflict visible and traceable to specific decisions.

### Three-document separation for generative systems

When the source covers **what exists**, **how it is derived**, and **how the work is organised**, translate into three tiers:
**Model** (properties, invariants, extensibility), **Pipeline** (stages, dependencies,
resolution), **Architecture** (partitioning, scheduling, caching). Each tier links to the
others; the Model is stable, the others evolve.

### Terminology reconciliation is a translation step

When the source redefines core terms, produce a mapping document: old term → new term with evidence, the one ambiguous exception,
and "no architecture changes" statement. Link from glossary and all affected tiers.

### Evaluating a named commit's change to a doc

Confirm the files and commit the user names exist and that the commit touches them (`git show --stat=200 <sha> | grep`, `git ls-files | grep`). A merge commit may touch neither, and doc filenames get renumbered across tiers. If they do not match, ask which file/commit is meant rather than guessing. Then diff the file itself (`git show <sha> -- <path>`) and read the whole target doc plus its sibling tier before judging placement.

### Delegating a commit/push of doc edits

Give the subagent the exact old/new strings, a new branch name cut from the stated base (`git switch -c`), and a hard safety clause: snapshot `git status --porcelain` first; stage only the named paths; never use reset/restore/clean/stash/`add -A`/`commit -a`; compare status before and after; report `git show HEAD`. Then verify the diff yourself.

### 7. Report inferences and check for foreign work

State plainly which content is yours and which conclusions you inferred. Then check
`git status` for files you did not create — a long docs session often shares a tree with work
in progress, and untracked source files may contradict the layout you just documented. Name
them in the report rather than silently documenting around them or staging them.

## Pitfalls

- **Repository agent-instruction files may have a separate protected-write gate.** Get explicit owner approval for the exact proposed wording before editing; chat approval may not satisfy the file-level gate. If that gate times out or refuses the write, stop and report the file unchanged—never retry through another write tool or path.
- **A write guard may reject an empty placeholder.** Stop and report the refusal; do not delete or replace the file to bypass it.
- **Citing a list item as a subsection.** See step 4. This is the single most common invented
  fact in a derived tree, because it feels like the natural way to cite.
- **IDs defined in a table are not definitions.** A requirement ID that appears only as a table
  cell is invisible to any grep for the definition pattern, so a completeness check reports it
  as missing and a later session may redefine it. Define IDs in a form the check can see.
- **Duplicate-heading checks also catch intentional repeated labels in logs.** Inserting content
  next to an existing `## Consequences` can make a document look like it has two consequence
  lists; chronological notes may also reuse labels such as `Verification`. Search heading counts
  per file, add a short topic/phase suffix to repeated labels without deleting historical content,
  check for inbound heading-anchor links before renaming, then rerun duplicate-heading and link checks.
- **Bulk line-number-stripping edits.** A script that reads a file, strips the reader's
  `N|` prefixes, replaces a string, and writes it back **silently no-ops on CRLF files** — and
  a prefix regex that misfires writes the numbers into the document. Prefer `patch` for
  surgical edits, and verify by grepping for the removed text rather than trusting a success
  line.
- **Writing a run command that does not exist yet.** If the doc must reference a tool command
  that will be recorded later, write an explicit `TBD` with a note not to invent it. A
  plausible-looking invented command is more damaging than a visible gap.
- **Silently adopting numbers the user did not state.** When a threshold, timeout, or cap was
  chosen by you to complete a document, flag it in the report. A wrong number is invisible to
  the next reader unless you say you chose it.

## Verification

- Every source citation resolves to a real heading or explicitly-labelled list item in its named source; local and historical references are classified rather than forced through a single-source checker.
- Every requirement ID is defined exactly once, with no gaps and no duplicates, and every
  reference elsewhere resolves to a definition.
- No document is empty; no file in the target tree is still a stub.
- Every relative link in the tree resolves to an existing file.
- Every source ambiguity found is recorded, assigned, and has its dependent artifacts listed
  as deferred.
- Deliberate absences are written as requirements with reasons.
- `git status` reviewed, and any file the agent did not create is named in the report. When asked to stage documentation, add only reviewed, authorized paths; preserve pre-existing staged files and do not include protected files by directory broadening.
- **Terminology reconciliation completeness:** after a rename pass, grep the entire target
  tree for the old term — zero matches confirms the rename is complete. Any remaining
  matches must be classified as genuine exceptions (e.g., quoted historical usage) and
  documented in the mapping file.

## References

- `references/executable-doc-audits.md` — replay and verify CLI and template examples against production source.
- `references/asset-catalogues.md` — read-only evidence and verification workflow for factual asset catalogues.

- `scripts/verify_docs.py` — integrity checker for a derived doc tree: broken relative links,
  unresolvable source-section citations, ID gaps/duplicates/dangling references, empty files,
  duplicated headings. Run it, fix findings, run it again.
