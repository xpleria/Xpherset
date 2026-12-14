---
classification: [ATTN-PUBLIC]
name: agent-docs-progress-notes
description: "Use when documenting work in a project's agent-docs folder."
version: 1.1.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [documentation, progress, analysis, agent-docs, handoff]
    related_skills: [codebase-assessment]
---

# Agent-docs progress notes

Running analysis notes in a repository's `agent-docs/` folder: the analysis itself,
a build log, and an open-defect write-up, kept current while the code moves.

## Active lore for adopted forge workflows

Where the lifecycle is adopted, keep an active-lore file for each active forge topic. Record lessons as they arise and weave durable lessons into the relevant subject at checkpoints or on request. Mark woven items, and reconcile the remainder at closeout.

For parking an owner backlog in the horizon tier, recording later rulings on parked items, and stage approval versus forge-topic closure, see `references/owner-backlog-intake.md`.

## Implement the instruction as written; do not invent mechanism around it

Treat short requests as complete instructions. For example, adding a CSV export does not authorize changing the report layout.

When a short instruction is ambiguous about intent, **ask before building the whole
thing** — one question, then implement. Do not build the wrong reading and let a test
suite certify it: a suite written against an invented contract passes perfectly while the
requested behaviour is absent.

State the feature in one sentence before coding; if feedback indicates a mismatch, revisit that instruction rather than adding another layer.

## When to Use

- The user asks what progress exists, or whether work has been documented.
- A change is large enough that its reasoning will outlive the session.
- You work in a tree that another agent is changing concurrently.
- A feature is partly built and partly broken, and the split must be visible.
- **A staged implementation plan exists** (e.g., `Implementation-Plan.md` with checkboxes) and work progresses through its stages — update the tracker with evidence and the owner checkpoint for each stage; do not equate a stage with a commit unless that workflow explicitly requires it.
- **The user follows an owner-steered prototype workflow**: deliver one small visible slice, run only the smoke/build checks needed for the preview, deploy and verify it, then pause for visual feedback. Stage only when asked; add the fuller tests and documentation and commit/push only at the owner's requested closeout.

## Write the notes as you go, not at the end

A request for documentation status may reveal an existing expectation. Treat a substantive implementation session as producing notes before it ends.

Two rules make this cheap enough to never skip:

- **Create the folder at the start, not the end.** `README.md` with the question
  being answered and the scope is enough to be useful on day one.
- **Append to it as decisions are made,** while the reason for them is still
  known. A decision reconstructed afterwards reads as arbitrary, and the *why* is
  the part with value.

## Consolidating stray root-level markdown files into agent-docs

When asked to sweep loose root-level `.md` planning docs into `agent-docs/`, splitting
"done" from "still open": classify every claim by grepping the CURRENT tree, never by
trusting the doc's own status section — an older audit and a newer CHANGELOG can
disagree, and only the source decides which one is right. Full procedure, the
lore-vs-topic-folder split, and the status-banner convention for archived docs:
`references/root-doc-consolidation.md`.

## Organising a private collaboration drop zone

Use the repository’s configured handoff path and published tracking rules. For example, a fictional `.handoff/` directory can hold private exchanges. Inventory and preserve concurrent work; confirm copied files byte-for-byte, check inbound references before moves, document the purpose and retention rules, and verify tracking and ignore behavior. A handoff is not authorization to execute its contents.

## Match the existing convention exactly

Look at a sibling folder before creating one. The house style varies by project
type:

- **Multi-phase migrations:** follow the existing layout. An optional migration plan is retired according to the repository’s closeout rules.
- **Optional lifecycle convention, where documented and adopted:**
  `docs/` = settled facts only; `agent-docs/01-lore/` (living memory by subject),
  `02-forge/` (active topics), `03-horizon/` (future); per-directory `NN-topic-slug` in
  reading order, `00-<slug>-index.md`, no version suffixes, transitions triggered by the
  owner's sign-off on the work. Code comments cite `docs/` facts, decision IDs or commits,
  never `agent-docs/` paths (those move on every transition). Rules, migration procedure,
  Phase 2 proposal shape, mapping owner rulings (shipped ≠ accepted), the Phase 3 parallel-worker
  fan-out and integration checklist, AGENTS.md section: `references/docs-lifecycle-convention.md`;
  worker brief: `templates/lifecycle-migration-worker-brief.md`; Phase 4 lint + link checker:
  `scripts/lint_docs_lifecycle.py <repo>`. The same reference documents the required empty-tier scaffold and expected lint exceptions; inspect findings rather than treating a zero exit code as a clean result. Where a project uses this convention, it
  overrides the older rules below about byte-identical analysis folders, superseded-sibling
  banners and four-digit file prefixes.
- **Deep analysis/debugging** (legacy layout):
  `agent-docs/<topic>-analysis/` or `agent-docs/<topic>/current/` with many files,
  numeric prefixes (1xx vision, 2xx decisions, 3xx proposals/catalog work, 4xx questions). Use the file's current status banner and decision authority rather than inferring approval from its prefix: an accepted proposal may remain in its original tier, so update the README/index to make its current status explicit.
- **Design sets under review**: `agent-docs/<topic>/` with `current/`, `1xx`–`4xx` tiers.

If no sibling exists in the workspace, consult a comparable migration in an approved repository. Conventions depend on project type; prefer flat layouts for phase-based work and subfolders for open-ended analysis.

**A generic role name is not a filename.** `Plan.md`, `Progress.md`, `00-index.md` describe
the document's *function*, not its *topic* — fine as long as the folder name alone carries the
topic, but a file moved, renamed, or cited elsewhere loses that context the moment it is read
outside its folder. When a numbered-topic convention is in play, every file name must carry an
explicit topic slug in addition to its role and number (`20-async-migration-progress.md`, not
`20-progress.md`), even when the slug is "implicitly" recoverable from the parent folder name.
Apply this at creation time, not as a rename pass after the user points it out. Index files
follow the same rule: `00-<folder-slug>-index.md`, never a bare `00-index.md`.

**When reviewing a proposed convention, ground the answer in the repository.** Verify any claimed match with the existing docs tree, then recommend a resolution for each open point.

**When the owner approves recommendations as recommended, apply them as a batch, not as a new
clarification round.** Map each approved recommendation to the relevant decision authority and
artifacts; record separate decisions when they settle distinct questions, distinguish decided
principles from drafted/unapproved mechanisms, and reconcile the current indexes and always-read
agent instructions. Do not silently turn an approved direction into a detailed technical rule the
owner did not approve.

For specification conflicts or requested additions, use the project’s existing discrepancy ledger. Record the direction, affected authority, evidence, and unresolved reconciliation; distinguish proposed work from settled rules. Recheck interacting subsections and exceptions before marking a discrepancy resolved, and change authoritative rules only when authorized.

## Recording a whole-document coherence audit

For a repo-wide documentation audit, create a topic-specific review folder rather than placing unrelated findings in a narrower pacing or rule ledger. Put the scope, authority hierarchy, review status, verification limits, and link to a numbered open-findings ledger in its `README.md`. For each finding, cite the current `path:line`, classify it as contradiction, ambiguity, citation defect, or coverage gap, and record severity, evidence, status, and the next action; keep resolved findings and ruled-out historical text distinct from open items. Verify delegated audit claims against the current source before recording them—subagent summaries are leads, not evidence. Keep normative docs unchanged unless authorized, and distinguish document/link checks from tests or runtime behavior that were not performed.

For audits that span several dated snapshots, preserve each snapshot as historical evidence but scope its claims to the state and checks at that time. Update the current audit index, coverage/findings, progress, and journal on closeout; grep for `pending`, `unverified`, and similar status language and classify each hit as current or explicitly historical. After an independent review, record its verdict and execution limits, source-check each suggestion, and either resolve it or state why it remains non-blocking—do not copy reviewer wording into the status without reconciling it with current evidence.

Things that make these read as analysis rather than a changelog:

- **Ground-truth pointer.** Name the spec/doc the work is measured against.
- **The finding that shaped everything.** Lead with it, not with the file list.
  For example, a retry job sent one notification twice; lead with that finding.
- **Decisions with their reasons,** including the option rejected and why.
- **A status table** separating done from broken.
- **"Things a reviewer must not take on trust."** Name every unverified edit, every
  missing doc, every check not yet run. This is the most valuable section in the
  folder and the one most often omitted.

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

## Localise before documenting, and record what you ruled out

An open defect write-up should carry an evidence chain, not an opinion:

- the symptom with the exact numbers
- a differential result proving whether it is yours or pre-existing
- the census or trace that localises it, printed at the step where it first
  deviates
- an explicit **ruled out** list, each item with the evidence that excluded it
- If a user-reported defect cannot be independently reproduced or localized, state that directly; identify missing evidence (device/OS/browser/build, steps, logs) and mark cause and whether the change introduced it as unknown. If the owner later explicitly reports that a symptom no longer occurs, update the current status to **owner-reported no longer occurring; not independently reproduced**, preserve the earlier symptom as historical, and keep the cause unknown unless evidence establishes it; do not leave a stale open label or imply an independently verified fix. Keep failures reported from different execution contexts as separate symptoms unless a reproducer or discriminating evidence ties them together; if one error clears while another symptom remains, record both and do not assign a shared cause. The report establishes what the user observed, not which change caused it. Do not list a cause as ruled out without a discriminating check.
- the current state of any attempted fix, stated honestly

State the **next step**, and prefer asserting the underlying invariant over
patching the same function again. When two hypotheses have each failed to move
the number, that is evidence the search is in the wrong place — say so instead of
making a third edit.

## Maintain the configured backlog ledger

Use the project’s configured backlog location and lifecycle rules. Check each item against evidence before closing it. If the ledger is missing, inspect its history and references before deciding whether work was completed or the ledger was prematurely deleted. Restore only when authorized and compare raw bytes with the intended revision for byte identity; report a line-ending-normalized comparison separately as text equivalence. Repair affected links and avoid duplicating outstanding work across records.

## While two implementations of one interface exist, both must keep working

A fictional migration may have local and remote settings providers behind one interface. Keep each required implementation compatible with interface changes, test each concrete provider with realistic inputs, and test the actual wiring for both selections. Do not remove an implementation before the approved migration permits it.

For a fictional inventory-code migration, maintain one mapping and reconcile its lookup results against independent inventory totals by category.
- **A defect list is the fastest-rotting claim type** — see the audit section above: closed defects get
  the fix and the verification that closed them, in the same pass that fixes them.

## Do not describe code you have not read in this session

Every mechanism, constant name, and handler description in these notes must be
verified against the file. Recalling them from context produces confidently wrong
documentation — a named constant that does not exist, or a described flag that was
never implemented — and a reviewer who greps finds it immediately, which costs
more trust than having written nothing.

Grep for each identifier before it goes in the document. When a claim turns out to
be wrong, fix the sentence in place; do not append a correction.

**Reading the source is not the same as measuring it, and prose inherits the
difference whether or not you noticed it.** A file name is a claim: `main.tscn` may
be the game screen while `menu.tscn` is the menu, and a doc that names the wrong one
sends the next reader to the wrong tree. Resolve every scene-to-script and
label-to-file mapping by reading the scene's own `ext_resource` line, not by its
filename. Same for a row of a results table: a cell you inferred from a relation
you verified at two other rows is a derived claim, and it must be footnoted as one
rather than presented beside measured cells as though it were measured the same way.

**Re-verify each drafted claim against a fresh reading before the set is declared
done.** Writing a document is when a half-checked inference hardens into a table
that reads as verified, and the drafting pass is exactly where the energy to
re-check is lowest. Budget one pass over the drafted set specifically for
"did I measure this or reason my way to it?", and correct the sentence in place —
a mid-draft correction is free, while a published wrong number is a decision the
owner already made.

## Unverified work must be labelled, not folded into the summary

If an edit is in the tree but not shown to work, say that every time you state
status, and say what would confirm or remove it. Do not let a plausible-sounding
change ride on the strength of its comment. Equally, do not report a partial
session as finished work — split the status into what is verified done, what is
built but unproven, and what is broken.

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

## Adjudicating an external brief, point by point

When the input is someone *else's* proposal — a design advisor's report, a
consultant's recommendations, a vendor's spec — the deliverable is not a summary
and not a rewrite. It is a **verdict per point**: accepted, accepted with
modification, or declined, each with the reason and the file that governs it.
Number the verdicts as the source numbered them so the reader can check them
line by line against the original, and preserve the original verbatim in
`evidence/`.

**Read the whole evidence set before judging.** Read the complete review, the
complete authoritative source, and the complete artifact under review. Then
inspect accepted ADRs, requirements, or other governing decisions wherever an
item concerns an already-defined workflow; a review can miss a direct conflict
with project policy or call a settled behavior an open question. Compare each
claim against exact passages, not a remembered summary.

Separate four outcomes in the verdict: confirmed defect/conflict, valid gap or
owner decision, partly covered/overstated, and already settled elsewhere. State
what the source already specifies so a partial omission is not reported as a
complete absence. Cite the controlling sections and distinguish an owner choice
from a correction already compelled by existing authority. When the user asks
to document first, do not edit normative documents or turn recommendations into
decisions.

Keep a source-order verdict for traceability, but order the actionable ledger
by dependency: prerequisite rules or decisions first, then dependent flow and
presentation details. For each item record evidence, status, exact correction or
question, owner options where needed, and dependencies. Preserve all findings,
including those not accepted as stated; mark partial/overstated claims rather
than silently dropping them. Add directly relevant missed conflicts discovered
in the governing project record, and label them as additional findings.

When the owner asks to review one open point at a time, present exactly one
unresolved point per turn in the requested format; for document wording reviews,
use **Context**, exact **Before text**, and **Suggested text**. Re-read the live
passage before quoting it. If the point needs an owner decision, label the
proposal as such and show the viable alternative rather than implying approval.
Wait for the owner's response before advancing. If the owner supplies a complete
attachment or brief that explicitly settles the current point, treat it as the
answer: extract its constraints and deliverables, update only the authorized docs,
and verify them before asking the next unresolved question. Ask only about
material ambiguities, not to reconfirm what the brief already specifies. After
an answer, patch only the authorized document(s), read back the changed passage,
update the ledger/index status, and then present the next unresolved point. Do
not bundle dependent points or infer approval of them from the current point's
approval; retain any unresolved downstream consequence in the ledger.

**Measure before adjudicating.** For example, a claim that search is slow should be checked with representative queries and timings; report the measurements and whether they confirm or narrow the claim.

**The commonest real finding is that a recommendation is unexecutable as
written** — not wrong, but blocked by a fact already decided elsewhere in the
repo. Four shapes, each with a different resolution:

| Blocked by | Resolution |
| ---------- | ---------- |
| A decision already made and measured in a sibling analysis | Specify the *intent* inside the existing choice, point at the section that decided it, and **escalate the decision itself as an open question** rather than assuming or overriding it. |
| A project rule requiring an ask before a change (new dependency, new licence) | Do not make the change. Write the design to work either way and name the ask the owner has to make. |
| A capability the technology lacks (a glyph the vendored font does not have) | Redirect to the mechanism the project already has, and **verify the absence rather than assuming it** — read the font's own `cmap`, not the font's reputation. |
| A requirement the brief's own wireframe drops | Keep the requirement; state which of the brief's items had to be modified to keep it, and why. |

**Check the project's own record before accepting a suggestion that looks
novel.** An icon on a button, a second typeface, an extra screen — these are
frequently already considered and rejected on the record, and re-adding one
contradicts a documented decision rather than filling a gap. Grep the analysis
folders and the owning script's header comments before writing "add". Cite the
rejection so the item is not re-proposed a third time.

**When the user offers the alternative you did not check, treat it as a prompt to
measure, not as a correction to concede.** A coverage claim about *one* file is
not a claim about *every* option, and the alternative nobody mentioned is
usually the one a reader tries next. Go check it, name every candidate you ruled
out, and let the answer stand or fall on its own — it very often does stand, but
"no, and here is the search that shows why" is a different artefact from "no",
and only the first survives review. Record the **hit list**, not just the
conclusion: a reader who sees a negative coverage answer will reasonably ask
whether you checked the obvious fallback or stopped at the first file.

Then **fix the document in place** wherever the earlier reasoning implied an
option you had never actually examined — do not append a correction, because the
original sentence is the one that gets quoted back.

Distinguish **"preferred"** from **"only"** in the write-up. Once the
alternatives are genuinely exhausted, say the mechanism is the only route rather
than the tidiest one: a reader revisiting the decision needs to know whether the
options were weighed or overlooked, and the two words carry different
obligations.

**A brief’s stated constraints are binding.** Turn stylistic limits into measurable acceptance criteria and adjudicate dependent items accordingly.

**Escalate what is not yours to decide.** A brief's aesthetic or product claims
("make X the primary action") are inferences from labels, not measurements.
Specify a defensible default, mark it as a default, and give the open questions
their own section. Do not silently adopt an inferred product decision, and do not
bury the open questions in a footnote.

**Report the two things that are not the brief.** Lead with what measurement
changed relative to the brief, and with the one or two items that cannot be
executed as written. A report that opens by summarising the brief back to the
user has done nothing they could not do by reading it themselves.

## An analysis folder is a record of what was true; never rewrite it to claim your work

Treat a baseline report as a point-in-time record. Preserve its original findings and evidence rather than rewriting the past to claim later work; record subsequent status separately.

So when your work implements an analysis's recommendations, **write the progress
somewhere else** and leave the analysis byte-identical. (Under the lifecycle convention this
holds only while the topic is in forge; on the owner's acceptance the analysis is woven into
lore and shed, not archived verbatim.) The houses that have
this right already carry a tracker whose whole job is the join between the two —
a progress/status file with one row per analysis folder. That file is where the
"now closed, by this work" lives, and its status table is where a stale row in
*another* folder gets corrected (a finding your pass closed must not keep reading
as open).

The reasoning to record is the *rejected* option and why, not just what shipped.
When a recommendation was implemented one way and then deliberately changed —
a numerically valid fix that turned out to look wrong — that reversal is the
highest-value sentence in the whole document, because it is the only place the
next implementer can learn it. Record the numbers that made each option look
viable, and the property that disqualified it.

Where a genuine fork of *intent* was settled (not of mechanism), it also belongs
in the project's decision log if one exists, with the options and the reason.
That is a different artefact from the progress note: one records what happened
here, the other records what the project has decided.

## Answering "what's in agent-docs?" and finding another agent's inbox

A survey request is a question about whether work *exists*, not a file listing — read
each folder's `README.md` for its scope and its standing against its siblings, report
the numbered findings tables, and **grep for the identifiers the spec names before
calling anything current**. Same discipline when a user points at a collaboration file
another agent left: find it with `git status --short agent-docs/`, not by mining chat
history. Procedure and pitfalls: `references/surveying-existing-analysis.md`.

## When the baseline moves under you, re-verify before you commit

An analysis names a commit. If another author is working in the same tree, that
commit is superseded while you are still writing — so the baseline line goes
stale before you have done anything wrong, and every number you measured was
true of a commit that is no longer HEAD. Check for this the moment you are asked
whether your changes are the only ones, and again immediately before committing.

**"Only my paths are in the tree" and "my measurements still hold" are different
questions.** Answering the first does not answer the second, and the second is
the one a reader of the document depends on. Before committing an analysis of a
concurrently-changed tree:

- **Compare the recorded baseline against current HEAD** —
  `git log --oneline <baseline>..HEAD` and `git diff --stat <baseline>..HEAD`.
- **Diff every file you cite, not the ones you remember touching.**
  `git diff --name-only <baseline>..HEAD -- <each cited path>`. A file you never
  opened can still have moved, and "I didn't touch it" is not evidence.
- **Re-run the probe and diff its output against the recorded evidence.**
  Byte-identical means the numbers stand and you can say so. Anything else means a
  finding must be re-derived or withdrawn — never carried forward on the strength
  of having been true earlier.
- **Re-check every line number you quoted in a file that did move.** A cited
  `file:line` is a promise that the line still holds the claim. Re-grep each
  anchor and confirm it still names the same function or constant; a stale anchor
  is indistinguishable from a wrong one to the reader, and they will trust it.
- **Update the baseline line in your own document before committing.** Naming a
  superseded commit puts the error in the first screen a reader sees, which is the
  one place they are least likely to check it.

Then report which of the two you actually verified. "The tree is clean apart from
my paths" is a hygiene claim; "every cited file is unchanged and the probe
reproduces the evidence byte for byte" is a validity claim. Only the second means
the document can be relied on, and saying the first when you mean the second is
how a stale analysis gets treated as a current one.

## Commit only your own paths, and re-read the diff before pushing

Another agent may be working in the same tree. `git add -A` sweeps their
untracked work into your commit and makes it yours to unpick.

- **Stage explicit paths.** Then read the staged file list back and confirm every
  path is one you edited.
- **Splitting a mixed tree into per-phase commits: derive the shared-file set from the
  ORIGINAL `git status`, never from your own change list.** Your own list names only what *you*
  edited, so a file the earlier phase touched and you touched afterwards — a `.csproj` that
  gained `FrameworkReference`/`ProjectReference` entries for their new tests, a props file — gets
  attributed entirely to one side and the other commit ships without it. Walk every path in the
  original status and grep it for your own markers before assigning it a side.
- **Verify a split commit by building the COMMIT in a fresh worktree, not the working tree.**
  `git worktree add --detach <tmp> <sha>`, then build and test there. A green suite in the working
  tree proves nothing about the commit, because that tree still carries the other phase's changes;
  the failure mode is a commit that does not compile at all, usually surfacing as
  `CS0234 ... does not exist in the namespace` from a test project whose references went to the
  wrong commit. Amend before pushing, then re-run the check on the amended SHA — that re-run is
  what proves the amend fixed it. Remove the worktree afterwards, and keep byte backups of every
  split file until the second commit lands.
- **Untracked is not yours by default.** A directory you did not create stays
  untracked; mention it in the report so its author can land it deliberately.
- **A throwaway probe is either deleted or promoted — decide which, and say
  which.** If you keep a measurement tool as a standing gate, document in the notes
  *which* spec items it covers and which it does not, or it will be read
  as a finished gate. Its generated `.uid` sidecar goes with it.
- **Run a secrets check on the staged diff** before committing, not after pushing
  to a shared remote.
- **Confirm the push landed** by comparing the local and remote refs afterwards
  (`git rev-list --left-right --count`), and check the branch is a fast-forward
  with no divergence before you push at all.

### Handling an authorized clean-tree request

Classify each file before acting, preserve concurrent work, and obtain authorization before committing or removing another author’s work:

Classify notes, generated output and scratch scripts before acting. Preserve a collaborator’s draft as found and request authorization before staging, committing, changing or deleting it. For example, a fictional draft may depend on a scratch script: check references before proposing its removal. Ensure secrets are ignored and excluded from staging.

Verify at the end and say so: `git status --porcelain` empty, plus the ignored list
showing only build output, credentials, and capture artefacts. A tree that is clean
because you deleted a colleague's notes is not clean, and it reads as clean.

Temporary debug `print`s, throwaway probes, and generated `.uid` sidecars do not
survive into the delivered tree — remove them as part of the work, and mention
that you did. Leaving a debug print behind is the kind of thing a reviewer finds
before anything else.

Check for stale artefacts the same way: a scene whose `ext_resource` points at a script
that no longer exists survives as an untracked leftover and is committed by an
over-broad `git add`. Search `scenes/` and `project.godot` for the removed script's
path before deciding such a file is untracked.

## Propose tracking deliverable notes

Untracked deliverable notes are invisible to a clone. Propose tracking the relevant notes and excluding regenerable cache, but do not stage or commit deliverables or a collaborator’s notes without authorization. Preserve concurrent work and report unresolved disagreements.

- **Know whose branch you are pushing to, and say so plainly.** When you are asked to
  commit and push, check the branch's upstream and who owns its recent history first. A
  push onto a branch another implementer is working in lands your commit *on top of*
  theirs, which changes the shape of the shared history without changing either party's
  files. Report what the resulting history now looks like, and offer to relocate the
  commit to its own branch — that is the owner's call to make, not yours to assume
  either way.

## Size a plan's steps by what can be confirmed, and gate tests behind inspection

A plan whose steps are one-line-each cannot be checked by looking, so each one
ends in an assertion about code instead of an observation about the screen — and
the owner cannot tell whether a step worked until all of them do. **One step =
one visible change**, and the step is closed by the owner's eyes on the device,
not by a green suite.

Two corrections worth encoding, because they reshape the plan rather than
annotate it:

- **"Too small" is a real verdict on steps that compile but show nothing.** Five
  steps that each add an invisible slice of one subsystem are one step. Merge
  them; keep the sub-items as a checklist inside the merged step.
- **Tests come after visual inspection passes, not interleaved.** For anything
  whose correctness is a judgement — a dimming level, a panel's size, whether a
  tap target is reachable — a test written first encodes the author's guess and
  then defends it against the owner's correction. Sequence those steps last and
  say why in the plan, so the ordering reads as deliberate rather than
  forgotten.

Write acceptance checks as observable actions and responses. For interactive features, change an input and verify the corresponding output. Label missing capabilities as non-functional shells and disable unavailable controls.

## Staging is an owner-driven gate, not a batch you run at the end

Staging and committing are separate actions; follow explicit instructions for each. Where repository policy requires documentation to be staged before implementation, treat that as a gate.

Two rules follow:

- **Follow the repository’s staging policy.**
- **Stage on request, never opportunistically.** When told not to stage, leave the
  index untouched even mid-task — the point of the instruction is that the owner
  controls when a snapshot is taken. Report the deployed/staged state at the end of
  each phase so nothing is ambiguous about what is where.

After staging, **report the file list and what remains unstaged** rather than just
"staged". The unstaged remainder is the thing the owner needs to know about, and it
is often non-empty (throwaway probes, generated `.uid` sidecars for deleted scripts)
for reasons that are easy to miss.

**An explicit request to stage all changes covers the whole tree.** Another
author's in-flight work is *expected* to go into the index with yours — the owner asked for the
whole tree, not for your slice of it — so stage everything rather than guarding your own paths.
What the ask does not license is silence: report the split. Name which paths are yours, which
are the other author's, and, the part that is easy to miss, **which files carry both change
sets**. A file edited by two authors cannot be reverted for one of them without unpicking the
other, and that is the fact the owner needs before committing — a two-column file list hides it,
because a shared path looks identical to a solo one. Read the index back before reporting
(`git diff --cached --name-status`), not the `git add` output.

## Audit coverage against the index, not just the suite

A green suite answers "does the code work"; it does not answer "does anything pin the
behaviour I just staged". Those are different questions, and the second is the one asked
whenever staging is paired with a coverage demand. Run it as a pass over the **staged
file list**, not over the suite output:

- **Per staged file, name the test that asserts behaviour of *that* file.** A class whose
  behaviour is only touched incidentally by another file's assertions counts as uncovered
  for a new invariant — it had no test of its own, which is exactly why the invariant was
  free to break twice before anyone noticed.
- **Grep the test tree for the symbol, not just the outcome.** A signal that is emitted, a
  handler that is connected, a helper only ever called — each is invisible to a suite that
  asserts the *result* through a different door. Wiring and dispatch are the usual holes.
- **Close the gaps in the same pass, then re-run.** A coverage audit that only reports is
  half a job; the gaps it finds are almost always cheap.
- **Report the gaps you did not close, with the reason they cannot be closed here** — a
  browser-only bridge, a capability the host does not report. A coverage claim with no
  stated limits reads as complete.
- **Write the audit down as its own document:** one row per staged source file saying what
  changed and which test pins it, plus report→cause→test rows for the defects the change
  set exists to fix. That table is what a later session checks the claim against.

## Removing a temporary diagnostic: take its dead state and its citations with it

A readout, probe or debug print added to settle one question gets removed once it has — and
removal is a pass of its own, not a deletion.

- **Delete the state whose only reader it was.** A recorded descriptor, a cached
  measurement, a flag. Left behind, each reads as a live diagnostic and misleads the next
  session about what exists. Say in the report that you removed it: it is one step past the
  wording of a request that only named the visible output.
- **Repoint every document that names the removed symbol.** A field guide teaching how to
  build the readout, an open-issues entry claiming the question is "now instrumented
  in-game" — both become instructions to hunt for code that is gone. Grep the docs *and*
  the tests for each removed function name before declaring the removal done.
- **Keep the reasoning, drop the mechanism.** The trap the diagnostic existed to catch is
  usually a property of the system rather than of the tool, so the note survives as a rule
  with its numbers, behind one line saying the tool is gone and what to use instead.
- **Replace its tests with a test of its absence.** Deleting them is right; leaving nothing
  lets the diagnostic creep back. Assert that the surface it wrote to now carries only what
  it should, so a reappearance fails the suite instead of shipping.
- **Say where the numbers come from now.** When a host probe replaces an on-screen readout,
  the note must point at it, or the next reader re-derives the measurement from scratch.

## Report verification gaps in an authorized preview deployment

A staging/commit ask and a deploy ask are independent, and a build can reach the
owner's device carrying a defect introduced **after** the last green suite — most
often by a refactor that was never re-run. The suite being green refers to the
state at its last run, not to the working tree at deploy time.

So when the working tree has moved since the last verified run, either re-run, or
state plainly in the deploy note **which build is live, what it includes, and what
is not yet covered** — specifically any known-not-yet-tested defect. "Deployed and
staged" is not "deployed and verified", and the owner's next action is to test it
on hardware, so the untested thing must be named rather than left for them to find.

**Deploy the requested revision, not an unapproved substitute.** Identify deployable paths and verify the requested revision can run. If its smoke check fails, report the failure and obtain approval before deploying a different revision.

Verify the deployed artefact by reading it back, such as with a remote hash and live check. Follow the target’s production dependency build and exclude local secrets and environment files.

Keep the hash prefix and a one-line scope list in the report, so the next session
can tell whether a report the owner makes is about the build that was just
shipped or a stale one. A build whose only test coverage is a throwaway probe
since deleted should say so in the deploy note, not only in the plan's progress
table.

## A test that passes before the feature exists is not testing it

For a change whose whole point is behaviour, revert the source and confirm the
new tests go red. A green suite proves nothing about coverage; a test that
survives the revert was asserting something already true.

**Run that revert per claim, not once per change set.** A multi-line change usually has one
load-bearing line and several that only look like one, and the write-up attributes the
behaviour to whichever line you *assume* owns it. Delete each line you are about to name as
the mechanism and re-run: if everything stays green, that line is dead weight and your prose
is a **false claim of ownership**. Delete the line and fix the sentence in place rather than
keeping it as explicit intent. Cite a single-writer rule only if the project actually has one. Framework defaults can be the real mechanism; report the verification effort actually performed.

Two related traps:

- **An assertion that passes for the wrong reason.** A test asserting "the summary
  is visible" can pass while the summary is still rendered by the *old* widget
  and the new one is doing nothing. Assert the negative too — that the old path
  is **not** carrying it — or the test cannot tell success from a no-op.
- **An existing test that pins the old location.** When behaviour moves between
  widgets, the old test does not fail loudly; it fails confusingly, or passes
  while asserting an empty string. Update it to read from the new home and add the
  negative assertion in the same edit.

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

- Progressive disclosure: numbered files by dependency order (01-core → 09-separation)
- One concept per file, cross-linked not duplicated
- Glossary with canonical terms + deprecated rename table
- Explicit conflict status per decision (resolved / deferred / open)
- Design principles documented at the top of README

The agent-docs folder records conflicts; the docs folder records resolutions.

Under the lore/forge/horizon lifecycle convention the verbatim source is kept only while it backs
a live claim in an active topic; once the work is accepted its surviving content is woven into
lore/docs and the raw file is shed (git history keeps it).

## Sweeping stale open-item markers: check *who* answered, not just *that* they were answered

A reconciliation pass finds markers the current work has overtaken — `[OWNER]`, "awaiting approval",
"still open", a heading that lists questions already settled. Sweeping them is right. **Deciding that
each one is closed is the trap**, because the three cases look identical from the outside and only one
is a real answer.

| The marker | Closed how |
| --- | --- |
| Answered **by the owner's ruling** — stated, or a direct consequence of a decision already recorded | Strike it, cite the decision |
| Answered **by work in this session that was itself approved** | Strike it, cite the approval |
| **Never asked** — you think it is settled; nobody ruled on it | **Restore it and mark it proposed** |

The third case is easy to miss because the marker is *already labelled* as needing the owner, so
removing the label feels like tidying. But the label was correct: it was open, and closing it promoted
your inference to the owner's position with no trace.

**The tell is the sentence form.** `"They live in X"` is a decision. `"Proposed: X — flagged for
confirmation, this was my recommendation"` is the honest version. **If the replacement prose drops the
conditional and nobody ruled, that is the bug** — re-read the diff's added lines specifically for this,
because the surrounding edits are genuine and the eye slides over the one that is not.

Two more traps in the same sweep:

- **Recompute summary counts and labels** from the current state of every item; check both the marker list and the framing.

Run the sweep as a **classification before an edit**: list every marker, sort it into the three rows,
then patch. Editing first and asking afterwards is how a recommendation becomes a ruling.

## When the owner rules on a design set, reconcile it against the docs you already wrote

Recording the decisions is half the job. A design set you authored yourself is now partly **wrong in
the owner's direction**, and a later session reading it will inherit your version unless the
supersession is visible at the point of reading.

- **Mark each proposal file at the top**, not only in the decisions file. A bullet list of which
  sections lost and which decision won. A reader who opens the proposal before the decisions must
  not come away with a shape that was overruled.
- **List the differences, don't delete them.** A proposal whose tree lost to the owner's still records
  what you reasoned and why the alternative was worse; deleting it removes the only evidence that the
  option was considered.
- **Sweep counts and status labels across the whole set after every owner clarification.** A `README` index saying "10 decisions" or
  "PROPOSAL, partly superseded" is a stale claim the moment decision eleven lands; phase notes saying "awaiting approval" are equally stale when that approval is recorded elsewhere. Reconcile each status against the authoritative owner direction and the current plan, then grep for stale gates/status words across the README, plan, and progress tracker rather than assuming the clarification propagated.
- **A recommendation document is overtaken, not deleted.** When the thing it recommends is what
  happens, say so at the top and record what replaced it, keeping the original reasoning if it still
  justifies the *next* step.
- **When the owner's ruling narrows an open question, replace the question with the narrower
  remainder** and say which decision narrowed it. A question list that still shows the pre-ruling
  framing will be re-asked.

Then **offer a read-only comparison** — what the owner supplied versus what you held, which of your
positions were simply replaced (skip those) and which of theirs are still outstanding. This is the
cheapest possible audit of a design set, and it surfaces omissions that a decision-by-decision
check misses: the owner's own principle or diagram is easily left unrecorded while every numbered
answer lands correctly.

## Never let a "proposed decision" into the decisions file

Only decisions accepted through the repository’s documented approval process belong in the permanent decision record. Keep unapproved proposals separate so they cannot be cited as settled.

Give proposals their **own sibling tier**, and add the rule to the decisions file: a proposed decision
is not a decision; on approval it moves as the next D-number. Each proposal records what it becomes,
what it resolves and what it rules out, so promotion is a rename plus a cross-reference. Keep the
reasoning when it is promoted — a reader needs what the decision was *built on*.

**Implied is not approved.** A ruling often settles a pending proposal in substance without naming it.
Record it as "implied by D-0xx" and leave the approval outstanding, or formal approval quietly stops
meaning anything.

**A proposed decision number can be taken before promotion, causing a collision.** Check the next free number at promotion and verify uniqueness afterwards. Extract complete IDs according to the target ledger’s actual format before comparing duplicates; do not truncate IDs.

Record that the proposed ID was taken, assign the next free ID, and update affected references.

## An answered blocker list becomes a closed record, not a deleted file

Blocker lists are written to be acted on and then stop being true. When answers land, **rewrite the
file as a closed record**: cleared status, a table mapping each blocker to the decision that answered
it, and the per-blocker reasoning kept. Delete it and the reasoning for the value is gone; leave it
reading "awaiting approval" and the next session re-asks a settled question. Keep the rejected options
— a rejected option is the only evidence it was weighed.

Keep a "never blockers" section for what is **deliberately** open, so held-open items are not mistaken
for gaps to fill.

## Owner-deferred defects stay open with a deferral record

If the owner defers an unresolved defect, record the reason, the deployed build fingerprint, and the condition for reopening. Keep the defect open and distinguish deferral from resolution.

## Check an architecture rule against existing code before it becomes authority

A rule like "do not put X in world data" is unfalsifiable until applied to the code in front of you.
If it condemns existing code, either the rule is mis-scoped or the code violates it — worth knowing
before either becomes settled.

The usual failure is naming *fields* when the intent is a *category*. Re-scope so the same field is
caught by kind, which makes the rule checkable by assertion and the existing code visibly compliant
or not. When correcting a rule that is already a decision, keep the intent and tabulate old wording →
new wording → reason: the old wording is what other documents cite.

## Grep a repeated identifier once — repetition manufactures false authority

A name cited across several documents reads as thrice-confirmed. **One `grep -rln` disproves or
confirms all of them.** Do it before the name enters a new document, and record a disproven citation
as an explicit correction rather than silently fixing it — where the decision record is append-only by
convention, silence looks like the error never happened. Say plainly whether it changes the decision
or only its supporting evidence.

## When the owner draws a boundary you had named loosely, honour the wording

When a ruling clarifies a boundary, propagate it into affected documents. For a fictional notification, priority is a descriptor; color and emphasis are display treatments. Keep the descriptor distinct from its rendered value when consumers may interpret it differently.

When the owner's ruling adopts your proposal but reframes its boundary, record both the ruling and
where your original framing survives, so the next reader does not re-derive the old wording.

## Look for the seam that already exists before proposing one

Before proposing an abstraction, inspect its consumers. Fictional CSV and PDF exporters may share input but implement different transformations; common input is a reason to investigate, not proof that a shared abstraction already exists. State the evidence and any remaining gap.

## Rewriting your own in-session document: patch sections, not the file

Prefer targeted `patch` over full-file overwrite for substantial rewrites of anything you authored
this session — a document *or* a code file. Unrelated parts stay byte-identical, which matters when
other decisions cite them, and it avoids the whole-file guard and its workarounds entirely.

**Verify structure after any batch of section patches.** A patch whose anchor ends at a heading can
swallow the following heading and merge two sections; the document reads as fine and the numbering is
wrong. Grep the heading list (`grep -n "^## "`) after the batch and compare it against what you
intended — a duplicated or missing section is invisible in the prose.

**When a whole-file write is refused as stale**, do not bypass the safeguard by deleting, copying over or restoring the destination. Re-read and reconcile the current file, use a targeted patch, or stop for clarification. Preserve repository line endings and concurrent changes.

If a section list is cited elsewhere, verify the folder index afterwards.

Worked example and the label conventions for a reviewer-facing brief: `references/design-set-review-cycles.md`.

## When the deliverable goes out for repeated review rounds

A folder handed to an external reviewer over many rounds has failures the single-round
adjudication does not cover, because they are about the *sequence*: the reviewer is reading a
snapshot taken at an unknown moment, and your own verification claims age too. Before closing a
round as ready for hand-over, confirm the artefact was rebuilt after your last edit and contains
it — and confirm each edit by reading the changed line rather than by counting zero matches,
because a zero count is ambiguous between "fixed" and "no longer matches".

**A folder that accumulated versioned siblings must say which file to hand over, in the folder.**
(Lifecycle-convention projects avoid the problem instead: no `-v1`/`-superseded` siblings exist;
the current file is edited in place and git holds earlier rounds.)
In a fictional folder, `review-plan.md` is current and `review-plan-old.md` is superseded. Identify the current handoff in the README and banner every superseded file with its replacement and reason; check that the README’s counts and index are current.

See `references/multi-round-reviewer-handoff.md` for stale-artefact triage, count-versus-enumeration
checks, audit tables that include passing cases, and why scope stays the owner's call.

## Ask for the outstanding list, don't infer it from the decisions

The set of decisions that still need a ruling is rarely the set of questions still marked open.
Once an owner rules, the real blockers are usually **downstream consequences of their ruling that
they did not address** — the premise a decision implies but did not settle, the word left ambiguous,
the option their "or" hedged between. Re-derive that list by walking the decisions for
*consequences without answers*, and present it ordered by what blocks what, each with a
recommendation the owner can accept or reject in one line. Say plainly which of your earlier
positions the ruling did not settle, rather than letting them look resolved.

When presenting an open decision, put the decision brief in the active chat/thread —
not just in a document and not as a generic acknowledgement. For every item, state the decision,
project-specific context, viable options after checking all affected surfaces, and a recommendation.
Do not promote your recommendation to an owner decision; after their answer, record the ruling and
reconcile the affected plan/progress/journal entries.

## Approved recommendations require a change or a decision for every item

When recommendations are approved, implement each item or record a reasoned deferral. Walk the list item by item in the report.

- **Recheck before implementing.** For example, a fictional exporter may lack an agreed output format; document the evidence, affected consumer and conditions for resolving any deferral.
- **Say when measurement overturned your own recommendation, and name which one.** An item that slides
  from "I'll close this" to "deferred" with no sentence about it reads as forgotten work — and the
  reversal is the highest-value thing you learned in the pass.
- **A deferral is a decision with a shape**: its own heading, the evidence that says why now is the
  wrong moment, and what would close it. Group them where a reviewer looks for status, not buried in
  a prose paragraph.
- **Escalate decisions reserved for the owner.** A general deferral authorization does not permit deciding consequential matters on another party’s behalf.
- **Deferrals must name their consumer** and explain the missing dependency and what would unblock it.

## Auditing documentation against the tree: check every claim, and add a divergences section

Verify each factual documentation claim against the code, including these common stale claims:

| Claim type | How it goes stale | Check |
| --- | --- | --- |
| Status line ("design only", "nothing implemented") | written once at the start, never revisited | `grep -rn "not implemented\|nothing implemented\|not started" <docs>` |
| Named mechanism | the implementation found a different mechanism that works | grep the symbol the doc names; it must exist |
| `file:line` anchor | any edit above it | re-grep the anchor and confirm it names the same function |
| File/type of a resource | right path, wrong resource class | load it and read what it actually is |
| A **defect or symptom claim** | the defect gets fixed and the page keeps describing the bug | re-walk every defect entry against the code; mark each closed **with the fix and the verification that closed it** |

A defect list is the claim type that rots fastest, because fixing the defect is what makes the document
wrong — and the same pass that fixes one entry usually closes several. Update all three places in one go:
the defect/audit page (closed, with its evidence), the ledger of outstanding work (the entry *deleted*, since
its rule is that an entry goes when the work lands), and the progress log (what landed, and how it was
proved). Two failure modes to watch: a **fixed** defect left reading as open sends the next session to
re-diagnose working code, and a *page of defects with no closure column* cannot express the difference —
so give each entry a state (open / fixed-with-evidence / decided-not-a-defect), and when a finding turns out
to be an owner ruling rather than a bug, say so instead of striking it.

A mechanism claim is the dangerous one: the doc reads as considered design, and the wrong
mechanism in a design document is what a later implementer builds.

**Close out a phased prototype by auditing every acceptance criterion as its own claim.** Read the current scope and implementation; distinguish code present, test coverage, test execution, manual/visual evidence, and owner acceptance. Run the baseline suite, perform literal configuration-change procedures exactly as written, then restore the baseline setting. Before the completion report, run or confirm a full-suite result against the final worktree and retain the runner's actual summary (scripts, tests, passes, assertions, elapsed time where available). If that output was truncated, demoted, or conflicts with a status note, rerun rather than infer counts or repeat stale documentation; report verified execution separately from coverage, visual review, and owner acceptance. Keep configurability and performance as separate verdicts: a successful larger-size run can prove the configuration path works without establishing an acceptable performance ceiling; when budget-setting is deferred, record measured costs and state that they inform a later ceiling decision rather than silently treating the test threshold as owner-approved. If a full run times out, isolate the relevant tests to expose the failing assertion, but report the full-run result as unverified.

For stage closeout, check each acceptance criterion against current implementation and evidence; reconcile stale status, distinguish owner review from test results, and compare current deployable inputs with the verified release. Report whether any production artifact changed and whether deployment or acceptance remains pending.

For an approval-status or documentation-alignment request after a commit, audit the lifecycle tiers against the committed state before answering:

1. **Forge.**
   - The progress file names the commit SHA and subject, not "the next commit".
   - The plan reflects follow-up work and names all remaining gates.
   - Open questions are checked against every ruling given since their `Updated` date.
   - The defects file gains every defect found or fixed in the session, including flaky tests (open, not investigated).
2. **Lore.** Gains the durable lessons, each with a Src and a Check verified at HEAD.
3. **Grep** `working tree|uncommitted|not committed|next commit|awaiting owner` across agent-docs, and list the `Updated` dates older than the session.
4. **Answer** with all remaining gates, their owners and evidence, separating non-blocking backlog. Delegate fixes only if useful, within the repository’s actual ownership boundaries.

For **capability matrices**, derive rows from the scope's named behaviors, not from whatever features happen to be easiest to test. For each row, classify it as shared and exercised, environment-specific, or not applicable with a concrete scope/architecture reason; distinguish a behavior used by both environments with different semantics from genuinely shared implementation. Calculate any percentage from explicitly applicable rows and state the numerator and denominator. For every claim, cite the exact test/assertion or probe that demonstrates it; source tracing explains mechanism, but is not runtime evidence. Record uncovered behaviors as coverage gaps rather than allowing a passing broad suite to imply they are tested.

For **extension-change matrices**, execute each named extension scenario independently using disposable copies of resources where feasible. Hold other inputs constant, verify the modified identifier/resource was loaded, and confirm the observable generated output changed. Record the exact resource/configuration path, output evidence, production files changed (or none), and separate temporary probe/test-fixture changes from production changes. Mark source-traced scenarios as source-traced—not experimentally demonstrated—and avoid claiming general extensibility from one successful case. Do not implement abstractions just to improve matrix scores; preserve environment-specific seams when that is what the architecture actually has.

For manual extensibility criteria, answer each named extension path separately; identify concrete code couplings, and say "not demonstrated" rather than claiming impossible from one observed path. If using a temporary definition/resource as proof, assert that its new identifier was actually loaded and preserve which production paths changed separately from temporary probes before removing them. Do not implement abstractions just to make a manual criterion pass when scope forbids speculative generalization. For an accepted limitation with future implementation, identify the actual phase-scope artifact that should own the work; a review record alone is not an implementation home. If that phase is not scoped or authorized, record the recommended destination as a proposal, but do not create scope or imply approval. When the owner asks only to capture and commit a milestone despite an open defect, treat it as snapshot preservation: document the observation and verified checks, keep the defect open, and do not imply phase acceptance. When the owner explicitly accepts a phase despite unverified gates, record that acceptance as authoritative instead of leaving status pending; map every criterion to evidence and label each as passed, unverified, or accepted with a limitation. Keep unresolved defects open and never describe an unperformed check as passed. In either case, distinguish scope approval, owner acceptance of the phase, and authorization for the next phase; phase acceptance alone does not authorize later work. Reconcile stale status across the decision record, README, plan, progress tracker, and defect page, and point each to the closeout record.

**Do not silently rewrite the sections the divergence affects — add a numbered
divergences section and leave the decisions readable as decisions.** A design doc that
is edited to match the code has lost the record of *why*, which is the part with value.
The shape:

```
## N. Where the implementation departed from this design

**The implementation uses a different resource type.** The design anticipated another type. Reason for the difference: ...
```

Each entry names the affected section, the actual mechanism, and why the original approach did not survive.

**Say which is not verified in the same breath as the status.** A docs pass that
corrects status lines to "implemented" without adding "not confirmed on hardware"
converts an honest unknown into an implied one.

## Design docs that are also plans: a deferred feature needs evidence, not a checklist row

A plan's "deferred" table row reads as covered. It is not, and the gap it hides is
usually the implementation, not the decision. Record, in the feature's own section:

- **what is not there** — identify the missing behavior concretely;
- **what the current behavior therefore is** — explain its consequences;
- **the exact residual work**, so picking it up does not require re-deriving the design.

And mark the plan row as a *partial*, not a tick: a tests step whose whole premise is
"after visual inspection passes" cannot be ticked when no inspection has happened, however
many tests exist.

## Auditing a plan after owner feedback

When the owner asks for another audit after updating a plan, re-read the **current** plan and the directly governing companion documents (owner answers, proposal/open-questions file, README, progress tracker). Do not rely on the previous audit or assume the latest edit fixed every finding.

- Check each prior finding against the exact updated wording, then scan for new contradictions introduced by the update.
- Separate **scope approval from implementation authorization**: an approved scope or progress plan is not permission to edit code. A direction can be settled while execution remains unapproved; unknown parameter ranges may still require code inspection or owner review.
- Audit prerequisite ordering for cycles. If a task listed as pre-authorization requires implementation, visuals, or deployment, record the conflict and ask the owner to resolve the order; do not infer an exemption or begin work.
- Reconcile status claims across plan and progress tracker. If a phase prerequisite is now settled, remove stale “awaiting confirmation” language; if approval itself is still pending, keep that gate explicit.
- When the owner explicitly waives a verification item and gives a scope reason (for example, a prototype UI is not production-bound), record it as **waived by the owner**, preserve the reason, and remove it from the phase's pending gate. Do not describe waived evidence as performed or keep the phase open to enforce a check the owner has declined.
- Check whether an item is genuinely an open question or already answered by owner direction and represented in the plan. Mark answered items resolved at their source instead of leaving the next reader to re-ask them.
- For proposed interactive features, require observable input→output acceptance checks. If the backing capability is not established, explicitly scope a labeled, non-interactive shell and do not count navigation/static content as feature completion.
- Report only remaining discrepancies, prioritized by whether they block approval or implementation. If none remain, say the audit is clean; do not manufacture a finding from a merely unknown implementation detail.

## Answer “are you done?” with a check, not a summary

Verify the applicable claims independently: worktree and commit state, tests, and deployment. Do not claim checks that were not relevant or performed.

Then correct anything earlier in the session that the check contradicted. A verification that
quietly reverses two prior claims is worth more than a clean “yes”, and leaving the earlier
claim standing is how a user keeps trusting a number that was wrong.

**Downgrade every verification claim the moment a later check weakens it — do not let
earlier phrasing survive.** A round that ends "confirmed live" and a later round that
cannot reproduce it are not both accurate: the second result governs, and the report must
say so plainly, including when the weaker evidence was gathered earlier in the same
session. Carrying a stale "verified" forward is how a user ends up debugging a build you
told them was good.

State the confidence level of each claim in the same breath: a hash comparison proves the
live site serves that artefact; a render proves only the surface shown; driving the deployed UI
proves only the input path actually exercised. A main-menu render does not prove a later feature
flow, and reaching a subsequent phase does not prove an intervening result or dialog was displayed.
Capture each required transient state directly. For example, capture a fictional confirmation message while it is visible; if the normal browser is unavailable, an approved isolated browser may be used. Report only what was actually observed, and leave unperformed checks pending.
