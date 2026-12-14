# Decisions and open items

classification: [ATTN-PUBLIC]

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

## When the owner draws a boundary you had named loosely, honour the wording

When a ruling clarifies a boundary, propagate it into affected documents. For a fictional notification, priority is a descriptor; color and emphasis are display treatments. Keep the descriptor distinct from its rendered value when consumers may interpret it differently.

When the owner's ruling adopts your proposal but reframes its boundary, record both the ruling and
where your original framing survives, so the next reader does not re-derive the old wording.

