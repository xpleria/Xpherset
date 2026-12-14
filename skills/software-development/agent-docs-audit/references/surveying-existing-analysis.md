# Surveying an existing agent-docs corpus

classification: [ATTN-PUBLIC]

Two situations this covers: a user asks what documentation already exists on a topic,
and a user points at a collaboration surface another agent left in the tree.

## Answering "what's in agent-docs, and is any of it real yet?"

A survey locates existing analysis on a topic and checks its current implementation status. Report each folder’s conclusions and whether its work has been implemented, not just a file listing.

1. **Enumerate the folders** (`search_files` for `*.md`, then a name filter for the
   topic) — a topic's analysis is often split across sibling folders with overlapping
   scope, and the relationship between them is stated only inside them.
2. **Read each `README.md` first.** It carries the scope line, the baseline commit, and
   the folder's own statement of its relationship to its siblings ("broader and not
   superseded", "this folder does that verification"). Two folders answering the same
   question at different depth is the normal case, and the README is the only place
   that says which wins.
3. **Read the defect/findings table, not the prose.** These documents end in a numbered
   table — one ID per row: finding, evidence, the rule it violates. That table is the
   report you owe the user, and its IDs are what let them trace a claim back.
4. **Cross-check implementation status before reporting anything as current.** Grep for
   the *identifiers the spec names* — the constant, the class, the helper signature —
   and read the one function the plan says to change. An analysis folder records a past
   tree; quoting it as the present state is the failure mode this step prevents. Report
   each folder as **analysis / partly implemented / implemented**, with the grep that
   settles it.

**Keep each source document's own finding IDs or section numbers.** An ID is the only handle the
user has for arguing with a claim or assigning it; a paraphrased bullet strips it. One
list per folder, headed by the folder — a merged list hides that two folders disagree.

**Say when a folder's baseline has been overtaken.** Analysis names a commit; the tree
has usually moved. That does not make the document wrong, but its numbers are *of that
commit*, and the user is entitled to know before relying on them.

## Finding where a concurrent agent left a surface for you

When a user says another agent works in the same tree and points at a collaboration
affordance — an inbox, a review file, a place they can write — do not go looking
through chat history for a link. Search the working tree first:
`git status --short agent-docs/` names every untracked and modified file another author
has added, and the affordance is almost always one of them, created minutes ago.

Then read the file before describing it: report its actual required shape (what fields a
note must carry), whether anything has been written in it yet, and whether it is tracked
in git. A collaboration file that is still **untracked** is invisible to a clone — say
so, because it is the thing most likely to be lost.

Start the search in the repository. Broaden it only when relevant evidence is elsewhere and accessible; use an available session index if needed to find another agent’s account.

Report the ownership fact when it is not obvious: if the file sits in a folder owned by a
*different* role than the agent that wrote it, say so plainly rather than presenting it
as a shared surface.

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

## Check an architecture rule against existing code before it becomes authority

A rule like "do not put X in world data" is unfalsifiable until applied to the code in front of you.
If it condemns existing code, either the rule is mis-scoped or the code violates it — worth knowing
before either becomes settled.

The usual failure is naming *fields* when the intent is a *category*. Re-scope so the same field is
caught by kind, which makes the rule checkable by assertion and the existing code visibly compliant
or not. When correcting a rule that is already a decision, keep the intent and tabulate old wording →
new wording → reason: the old wording is what other documents cite.

