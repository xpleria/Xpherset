# Document-set layout

classification: [ATTN-PUBLIC]

Concrete layout for a design set produced by the `design-before-implementation` skill. The
status-by-prefix scheme is the mechanism that keeps a proposal from reading as a decision; the
`current/` subfolder is what keeps a baseline finding from reading as a requirement.

## Layout

```text
agent-docs/<topic>-design/
├── README.md              index + the status table + reading order
├── current/               CURRENT STATE — the pre-existing assessment, re-scoped
│   ├── 010-what-exists.md
│   ├── 020-how-it-works.md
│   ├── 030-what-is-not-good.md      (defects — the file most at risk of being misread)
│   └── 070-method.md
├── 100-target-vision.md    TARGET VISION
├── 200-decisions.md        DECISIONS — the only authority
├── 300-<proposal>.md       PROPOSALS (architecture, and any second proposal)
├── 310-<proposal>.md
├── 400-open-questions.md   OPEN QUESTIONS
├── 500-recommended-first-step.md    RECOMMENDATION
```

Seven documents plus a baseline. Resist adding an eighth until the owner picks one up and asks for
depth on it.

## Status by prefix, not by prose

The number *is* the status. A reader scanning the tree sees `310-` and knows before reading that it
is a proposal — which is what stops a later session from building on it. Put the status in the H1 as
well (`**Status: PROPOSAL.**`) for anyone opening one file directly.

Two-digit groups per kind, so the numbering has room: `3xx` proposals, `4xx` questions, `5xx`
recommendation.

## What belongs in each document

### README

- The five-way status table (kind → prefix → meaning → file).
- A one-paragraph summary of the system today, and one of the direction.
- **Reading order**, branched by reader: new to the work → here; working on the current system →
  `current/` only; resuming after a break → decisions log first.
- House rules, including "a proposal is not a decision".
- Cross-references to sibling `agent-docs/` folders, with an explicit note on which one governs
  when two overlap.
- Measured numbers table, so the baseline's key figures survive where they are cited most.

The "working on the current system: `current/` only" line matters. The `1xx`–`5xx` documents
describe a *different* system, and an implementer who reads them for guidance on today's code will
be misled.

### `current/` scope note

Every baseline file gets a short scope block, immediately under its status line:

> **Scope:** these findings describe the current component, not requirements for the target system. See the relevant decision record.

This is the highest-value single line in the set. A future session starting work reads the defect
list, not the decisions log, so the guard has to live on the defect list too.

### 200-decisions

- A preamble stating that **only** what the owner said is a decision — a recommendation, a doc's
  phrasing, or an implementation that happens to embody something is not.
- Rules for the file: each entry records what it rules out; superseding is recorded, never edited
  away.
- Numbered entries `D-00N`, each: date, what, why, **rules out**, where recorded.
- Include the brief's prohibitions as numbered entries. An absolute "do not implement yet" needs to
  be enforceable, or a later session reads the finished design set as licence to act.
- Where a conclusion is reached rather than stated by the owner, mark it provisional and name what
  would settle it.

### 400-open-questions

Tiers ordered by what they unblock, not by topic:

1. The few that change the architecture.
2. Those needed before implementation starts.
3. Those needed eventually, not yet blocking.

Each entry: the question, why it blocks, what depends on the answer, the options as a table, and a
recommendation **only where one is defensible** — say "no recommendation" where there is not.

Close with what is deliberately *not* on the list and why, including items that belong in a sibling
folder.

### 500-recommended-first-step

A design step, never an implementation step. Structure that works:

- The recommendation, concretely enough to act on.
- Why this one — with the ordering *argument*, not a list.
- What it produces, and what it deliberately does not decide.
- A short table of later steps, explicitly marked as showing sequence, not permission.

## Reorganising a flat assessment

A set usually starts flat — every document carrying the same status, because there was only one
phase of work. When the second phase arrives:

1. **Move the existing files into `current/`.** Do not rewrite their content; add the scope note
   and update cross-references.
2. **Rename references, not just move files.** Sibling-relative references (`050`, `070-method.md`)
   usually keep working after a move, so grep for them and check each — a reference that resolves
   inside the new folder is fine, one that now points across the boundary needs a `../`.
3. **Keep the existing numbering** inside `current/`. Renaming a file whose number other documents
   cite creates churn for no gain, and the number now means "assessment note" rather than "status".
4. **Add the status lines** to every file in the new set, top to bottom, in one pass.

## Two failure shapes to check for before finishing

- **A proposal reading as a decision.** Grep the set for the word "decided" and check each hit has a
  decision-log entry behind it. High-confidence prose plus a `3xx` prefix should be sufficient
  defence; if a proposal needs a hedge paragraph to be safe, it might belong in `400` instead.
- **A baseline defect reading as a requirement.** For each `current/` defect file, confirm both the
  scope note is present *and* the decisions log names the trap concretely, with the example a future
  reader would actually misread.

## Design document template (proven structure)

A useful design document structure:

1. **Current State (Verified)** — measured inventory of what exists
2. **Target Vision** — from plan/owner direction, with boundary section
3. **Design Decisions Required** — options with recommendation marked
4. **Proposed Implementation** — code-level detail, helper functions, integration point
5. **Acceptance Checks** — from plan, with verification method
6. **Open Questions** — for owner, prioritized by what they unblock
7. **Next Step (Recommendation)** — smallest prototype that exercises full state matrix
8. **Boundary** — explicit out-of-scope list

This structure lets the owner approve/reject specific decisions without reading implementation code.
