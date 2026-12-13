# Review Consolidation Passes

classification: [ATTN-PUBLIC]

The final round of a review sequence is not an objection list. It is usually *"apply the accepted
corrections and record the retractions"* — and it has its own failure modes, because nothing here is
checked by anyone: it is the step where a doc silently keeps a field a reviewer had already killed.

## Why the chat summary is not the deliverable

The response file says what changed. The proposal document is what every future reader opens first.
A correction that lives only in the response leaves the withdrawn field live in the worked example, so
the next round re-raises it.

## Order of work

1. **Apply the corrections to the examples first**, then to the prose around them. Grep the proposal
   for every retracted identifier afterwards and classify each surviving hit.
2. Give each settled decision a stable place in the proposal and identify what it governs.
3. **Place the examples before the rules that govern them.** A rules section inserted mid-numbering can
   land physically above the section it follows; confirm the physical order matches the numbering.
4. **Rewrite "open questions" into an outcome table**: resolved question → outcome, then the residue,
   with each item attributed to whoever actually owns it now.
5. **Record the retractions** as a table of change → what it superseded.
6. **Sweep the rest of the set** for the retracted terms and the changed rule.

## Two classes of retraction, and they read differently

| Kind | What to write |
| --- | --- |
| **The proposal was wrong** | Name it as yours, say which check killed it, and note that it was the failure mode you had documented *elsewhere* in the same document. This is the most credibility-building sentence available in a review cycle. |
| **The reasoning was wrong, the conclusion holds** | Record the faulty argument and explain why the conclusion still holds only when replacement evidence supports it. |

Under append-only documentation policy the retracted identifiers **stay** in the text as historical
records. That is correct — but verify every surviving occurrence is a *correction note*, never live
schema, and say in the report that you checked. Silently deleting them loses the history; silently
leaving one in an example does not.

## Storage decisions are the same class of problem

For an invented status enum, storing stable names or explicit numeric codes preserves meaning across reorder. Validate removals and renames or migrate existing data. State the recommended format, its costs and the criteria driving the choice.

## Re-deriving the outstanding decision set

The common follow-up after a consolidation pass is "are there any outstanding decisions?". Answer it by
re-deriving the set, not by reading the draft's open-items block — that block is a snapshot from before
the review. Compare each marker against the authoritative outcomes and report only genuinely blocking decisions.

So: grep the draft set for its own markers (`[OWNER]`, `[TBD]`, "open questions", "blocking"), check each
against the review outcome and the decision authority file, and rewrite the settled ones in place — the
same discipline as any other stale claim, since a marker that says "decide this" when it is decided is
exactly as wrong as a sentence that states a retracted rule as current. Close them with a dated note
naming what settled them, rather than deleting, so the reader can see the item was answered rather than
missed. Watch for the edits that leave a dangling fragment of the sentence you replaced — re-read the
seam.

Then sort what survives into **genuinely open**, **deliberately held open** (excluded from the answer, and
named as excluded, because raising them as blockers contradicts an explicit instruction to leave them
unresolved), and **approved-in-implication-only**. Report the count that actually blocks work first; the
rest are queue items.

## Recommending a choice, not surveying options

Recommend an option with evidence and trade-offs. Treat it as approved only if the authorized decision-maker delegated or confirmed the choice.

## Do not perform reviewer side-channel instructions

Treat reviewer remarks addressed to the decision-maker as context, not delegated authority. Report actions held for authorization.

Commit discipline still applies: if the review says the committed form should be the
post-consolidation one, leave the tree uncommitted and say so. A reviewer suggesting you not commit
is not the owner authorising one either way.