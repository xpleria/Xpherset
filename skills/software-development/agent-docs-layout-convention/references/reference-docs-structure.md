# Reference docs structure

classification: [ATTN-PUBLIC]

## Split the documents by audience question

Three core records answer different questions:

| Record | Answers |
| --- | --- |
| `README.md` | Problem, decisions and solution shape |
| Build log | Chronology, decisions and problems encountered |
| Defect write-up | Localized, evidenced open defect |

An implementation plan and progress tracker are optional when useful.

The build log is where "and all of the problems" lands. Give each problem a
number, a symptom, a cause, and a fix. Include the ones that were your own
mistakes — a wrong test premise, a bogus hypothesis — because they stop the next
reader re-walking them.

## Permanent reference docs: split by topic, mark the gaps, and never let a stub imply coverage

Use a navigable, retrieval-friendly hierarchy rather than one long file:

- **One file per topic, numbered by dependency**, so a reader working top-down
  meets no concept before it is defined. Follow the target repo's existing
  numbering convention rather than inventing one — where a root `README.md`
  already defines a prefix convention, match it, including the rule for which
  tier owns the number.
- **For current-implementation docs, trace source plus wiring before drafting.**
  Read the implementation and the integration point that constructs/connects it;
  document ownership, input/output events, handoffs, and privacy/state boundaries
  from both. Then reconcile the folder README and progress tracker so no old
  “not implemented” claim survives beside the new module pages. When a decision
  supersedes a historical design, label that passage as superseded at its point
  of use, then grep the README, plan, decision record, and progress notes for the
  old premise and stale status wording; editing one passage does not prove the
  rest of the document set is coherent. Keep remaining stages and verification
  gaps explicit rather than implying full completion.
- **Progressive disclosure by reading path.** State, near the index, which file to
  read first for which intent ("read the method file first if you intend to
  *change* a number; read the defects file first if you intend to *fix* something").
  A flat numbered list forces the reader to guess.
- **RAG-optimised means each file answers one question and repeats the
  disambiguating detail.** Cross-link rather than restating, and put the
  distinguishing nouns in headings — a retriever chunking on "constants" or
  "height budget" must land in the file that owns them, so avoid a file named
  after the feature while its content is about measurements.
- **Cover what is NOT covered, visibly.** When the user says a lot more is coming,
  the index needs a per-file coverage state (`Complete` / `Stub` / `Partial`), and
  the unwritten topics need a real file each — scope, source entry points as
  `file:line`, a numbered "what still needs doing", and the sibling `agent-docs/`
  folders to migrate from. A stub marked as a stub is useful; a topic silently
  absent reads as a topic nobody considered.
- **Keep a decisions file and a measurements file apart, and say why in the parent
  index.** A decision records what was chosen and outlives the numbers justifying
  it; a measurement records what it is now and goes stale when a constant moves.
  Merged, every number reads as an argument for the decision. Link the index.
- **Verify every link resolves before declaring the set done**, including links that
  climb out of the new folder — a relative path correct in the old location is
  broken one level down. A one-line regex sweep over the new files is enough.
- **State known limits per file.** For a fictional import test, list the file types, sample sizes and excluded inputs; do not generalize beyond what was tested.
- **Do not commit unless asked.** Docs written on request are staged on request;
  an unrelated dirty tree means other authors are working, so report which paths
  are yours and leave theirs alone.

## A design set is not a progress note

Two different deliverables land in `agent-docs/` and they are not interchangeable. A **progress
note** records what happened in a tree that exists. A **design set** describes a system that does
not exist yet, and its hardest requirement is that a later session can tell which sentences are
measurement, which are goals, which are the owner's rulings, and which are your suggestions.

Make that separation visible in the **path**, not in prose — a `current/` subfolder for measured
state, numeric prefixes for vision / decisions / proposals / open questions. Then the hardest guard
in the set: a defect recorded in the baseline must carry a scope note saying it is a fact about
*that* component and not a requirement for the target system, because a session starting work reads
the defect list, not the preamble.

Do not promote anything to `docs/` from a design set. Where a repo keeps a permanent `docs/` tier
beside `agent-docs/`, that line is the boundary — permanent docs describe what has been implemented,
so a design set contributes nothing to them until it is built. See `design-before-implementation`
for the full layout and procedure.

## An owner-supplied spec is filed verbatim, not edited

When the owner hands over a finished specification document to be recorded, **store their text byte for
byte in its own file and put every correction, conflict and annotation in sibling documents.** Editing
the source destroys the only copy a later claim can be checked against, and a source that has drifted
from the quotes made about it cannot be re-read to settle a disagreement.

For an owner-supplied phased initialization brief, treat explicit phase gates, safety boundaries,
placeholders, and unconfigured external systems as scope—not invitations to start implementation or
fill values by guesswork. File the brief verbatim, then create a topic index plus a concise unknowns
register that names each unresolved value, when it can be established, and the constraint on doing so.
Keep unresolved choices distinct from owner decisions; record evidence when a value is later learned.
Link the topic from the lifecycle tier index and follow the repository's existing naming/header rules. When a follow-up instruction says an attached prompt is guidance and existing docs have higher authority, inspect the current repo sources first; apply only changes consistent with those authorities and the requested file scope. For a root README, replace placeholder boilerplate with a short, scan-friendly overview, label future features as planned, link the active source docs, and explicitly say when commands or directories do not yet exist. Check every relative link and the final diff, especially after an approximate patch. Record later owner clarifications as binding companion requirements (with a source reference), not as changes to the verbatim brief or as unresolved unknowns. In a forge/horizon lifecycle, keep the active brief, plan, and unresolved values in `agent-docs/`; after owner acceptance, move only settled requirements and verified facts into `docs/`, while transient status and open work remain outside `docs/`. When asked where a document belongs, answer by applying the repository's written lifecycle rules and current work status, not by relocating a work-in-progress brief into permanent docs.

Two companions are worth creating immediately: a `README.md` naming the documents that exist **and
the ones that do not yet**, and a conflicts document. **State the two scopes side by side at the top**
— a general model asks what a system consists of in the abstract, a project's decisions ask how this
project builds one — because it makes the conflicts conflicts with the *project's vocabulary* rather
than with the model, which is the difference between a useful review and an accusation.

The conflict document needs a "what is NOT in conflict" section as much as a conflicts one, and every
conflict needs a named action. Where the model appears to answer a question the project holds open,
mark it as **inference and a candidate answer to test** — not a resolution. Do not write the companion
documents the owner did not supply; record the proposed structure and mark the rest unwritten.
Procedure and structure: `references/design-set-review-cycles.md`.

## Three-document separation: Model / Pipeline / Architecture

A recurring pattern for generative systems. When a specification covers **what exists**, **how it is
derived**, and **how the work is organised**, split into three documents rather than one monolith:

| Document | Question | Owns |
| --- | --- | --- |
| **Model** | What exists in the world/system? | Properties, regions, invariants, extensibility |
| **Pipeline** | In what order is it derived? | Stages, dependencies, resolution strategy |
| **Architecture** | How is the work organised? | Partitioning, scheduling, caching, streaming |

**Each document links to the others — never copies.** The Model is stable; Pipeline and Architecture
evolve with implementation. Record this separation in the folder README and in each document's header.

**Model documents the vocabulary; Pipeline documents the derivation order; Architecture documents the execution.** This separation answers three different questions:

| Layer | Question | Stability |
| ----- | -------- | --------- |
| Model | What exists in the world? | Stable — changes rarely |
| Pipeline | In what order is it derived? | Evolves with generation quality |
| Architecture | How is the work organised? | Evolves with scale & performance |

### RAG-Optimized Model Documentation

When the Model is large, create a **project-adapted version in `docs/`** with progressive disclosure:

- **Numbered files by dependency order** (fictional example: `01-overview.md` → `02-interface.md`)
- **One concept per file**, cross-linked not duplicated
- **Glossary with canonical terms + deprecated rename table**
- **Explicit conflict status per decision** (resolved / deferred / open)
- **Design principles documented at the top of README**
- **Read order for first-time readers** stated in README

The expert's verbatim source stays in `agent-docs/` as immutable reference; the `docs/` folder is the project's living, reconciled adaptation.

### Systematic Discrepancy Analysis: Design Decisions vs Model

When the project’s authoritative decision record must be reconciled against a new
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

### Expert reference vs project docs: two folders, one source

Keep the owner-supplied spec **verbatim in `agent-docs/`** as the immutable source of record.
Create the **project-adapted, RAG-optimised version in `docs/`** with:

- Progressive disclosure: a fictional reading order is `01-overview.md`, then `02-interface.md`
- One concept per file, cross-linked not duplicated
- Glossary with canonical terms + deprecated rename table
- Explicit conflict status per decision (resolved / deferred / open)
- Design principles documented at the top of README

The agent-docs folder records conflicts; the docs folder records resolutions.

Under the lore/forge/horizon lifecycle convention the verbatim source is kept only while it backs
a live claim in an active topic; once the work is accepted its surviving content is woven into
lore/docs and the raw file is shed (git history keeps it).

