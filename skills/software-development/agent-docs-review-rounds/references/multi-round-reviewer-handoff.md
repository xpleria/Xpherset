# Multi-round reviewer handoff

classification: [ATTN-PUBLIC]

Depth for a deliverable that goes to an external reviewer over **many rounds** — a plan under
adjudication, an analysis folder, a design set handed over for checking. Distinct from the
single-round adjudication in `SKILL.md`, because the failures here are about *the sequence*:
what the reviewer holds, what you believe you sent, and what your own verification claims.

## The artefact is a snapshot, and it goes stale on its own

A reviewer who receives the work as a zip, tarball, export, or pasted excerpt is reading a
**snapshot taken at an unknown moment**. Every "you missed X" in a later round may instead mean
"X was fixed after the snapshot was made". Nothing in the exchange tells you which.

So when a reviewer reports that nothing changed:

1. **Treat timestamps and archive listings as clues, not proof.** Inspect the archive and compare the actual delivered member with the intended source by bytes or hash before claiming which copy is stale.
2. **Establish which side is stale first.** An unverified "I already fixed that" costs the round:
   the reviewer's evidence (byte-identical archives) then outranks your claim, and you have to
   retract your own.
3. **Ask which copy they are reading** before re-editing. Re-applying a fix that already landed is
   how a correct file gets broken by the fix itself.
4. **Rebuild the artefact after the last edit in every round.** Verify the reviewer receives the current snapshot.

## Verify edits by reading the line, not by counting matches

The costliest verification error in a long review is treating a zero match count as proof an edit
landed. A grep returns 0 both when the phrase is genuinely gone **and** when you rewrote the
surrounding sentence so the phrase no longer exists to match. Those demand opposite responses, and
reading 0 as "fixed" is how a residue survives several consecutive rounds while each reports clean.

The same idea usually lives in two places — the implementation and its summary, the applier and the
guard. Verifying each with its own pattern and confirming only one leaves the other unchecked while
the count looks green.

- Confirm an edit by **quoting the changed line and reading it**: `sed -n '<line>p'`, or grep with
  `-A`/`-B` so context prints.
- Reserve bare counts for enumerating a set you have already established (how many failures, how
  many cases) — never for confirming wording changed.
- After a batch of edits, grep for a distinctive marker from **each** intended change rather than
  trusting a tool's success return.

## A count is a claim about a list that must be present

A summary asserting a quantity is a claim about
an enumeration living elsewhere in the document. Editing the numeral alone leaves the document
asserting a count it does not deliver, and the reader cannot reconcile them except by hunting for
the missing item.

When a count changes, **read what it enumerates** and make the enumeration match — the list, the
table rows, the sentence's own clauses. A revision header is derived from the round history, so a
round that adds an entry updates the table first and the header second.

## An audit table listing only failures cannot be audited

Show the **passing** cases alongside the failing ones, each with its own pass/fail flag and counts.
Derive counts from the enumerated cases. Attribute probe details to the correct summary and distinguish untested cases from failures.

## A multi-version folder must name its current file, or the owner cannot hand it over

For example, a fictional folder may contain current `review-plan.md` and prior `review-plan-old.md`. Identify the current handoff explicitly; an older coherent plan can otherwise mislead its reader.

Make the folder answer the question itself:

- **Open the current README with a READ FIRST block** naming the one file to hand over, and
  stating what each superseded version wrongly recommends — not merely that it is superseded. A
  reader who opens the wrong file then learns why it was wrong before acting on it.
- **Banner every superseded file**, including prior READMEs, and name its replacement.
- **Keep a banner off the current file.** Marking everything "superseded" trains the reader to
  skim past the marker, which defeats it. Verify the marking by listing the folder and confirming
  exactly the superseded files carry one.
- **Sweep the current README for its own staleness in the same pass.** Fixing "which file do I
  hand over" surfaces stale round counts, a description of the plan from several revisions ago, and
  an index missing files added since — all of which were written before the question was asked. A
  README that answers the handoff question correctly while misdescribing the plan it indexes is
  still a misleading entry point.

The test: someone who has never seen the folder, and has only the question *"which of these do I
send?"*, can answer it from the folder alone.

## Preserved rounds are a deliverable, and they need a rule for what they assert

Keeping one adjudication file per round is right — it is how a reader sees a decision was
deliberate — but each must state its own standing, because a later round's file is read as current:

- Say what is **measured** versus what is **argued**. A claim the review downgraded stays visible
  with a marker saying it is unverified, rather than being deleted; deleting it invites re-deriving
  it next session.
- Supersede by **renaming to a round number**, and after any rename or git-index recovery print the
  first lines of every version to confirm each header matches its filename. Rename chains are where
  content and filename silently diverge.
- A retraction belongs in the **original** file as well as the new one, so a reader who opens the
  superseded file does not act on a decision you later withdrew.

## Don't decide scope or priority on the owner's behalf

A reviewer asking "is X in scope?" is a question for the owner. Put it to them with the evidence
tabulated; do not answer it in the plan. Writing "IN SCOPE, owner assigned" invents an owner and
converts a question into a fact nobody agreed to — and if a later round catches it, that is a
retraction of a decision you had no authority to make, which costs more than the silence would have.

Offer a recommendation as an observation ("this is in the shipped build; here is what it costs")
and let the owner assign it. When a decision you did make is retracted, strike it in place rather
than only noting the retraction downstream — and strike the **rationale** too, since an unsupported
reasoning survives the retraction and keeps steering the next reader.

## Verify that a reviewer's confirmation is about the current artefact

Before reporting handover, verify the actual delivered member against the intended source by content or hash after the last edit. Timestamps and archive listings are clues, not proof that the correct content was delivered.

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

