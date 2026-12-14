# Completeness gap analysis — what is still to be done

classification: [ATTN-PUBLIC]

The mode where the authoritative document is still a **rules/spec document**, the
instruction is still "write into a new analysis folder, do not modify existing
files", and the ask is *"what is to be done yet before this is a complete, well-made
thing?"* The verb is different from `spec-conformance-audit.md`, so the deliverable
is different too.

## Telling the modes apart

| Ask | Mode | Deliverable |
| --- | ---- | ----------- |
| "is this correct against the rules?" | conformance | verdict per spec section |
| "what's to be done yet for a complete, polished X?" | **this** | prioritised backlog, dependency-ordered |
| "how far along is it?" | progress measurement | weighted score + deltas |
| "which files does this doc change affect?" | impact analysis | bucketed file inventory |

The tell is the phrasing. *"to be done yet"*, *"for a complete X"*, *"with decent
polish Y"* means a backlog. The user is planning the next stretch of work and will
read your ordering as the recommendation — so the ordering is the deliverable, not
incidental.

## Order of work

1. **Receipt, then baseline.** `git status --short` before and after; the
   do-not-modify instruction makes the diff your proof. Run the suite once — a green
   suite over an incomplete implementation is a headline, and the numbers become the
   blind-spot figure you close with.
2. **Read the spec, then the code, and split findings by layer as you go.**
   Engine correctness / reachability / presentation / delivery. Do not defer the
   split to the writing stage — a defect found while reading the engine is
   naturally a defect in the engine, and reclassifying later loses the reasoning.
3. **Probe every claim, and run the system to completion.** An aggregate trace
   (a monotone series, a value that never changes) finds the worst defect faster
   than reading does.
4. **Sweep reachability per spec-mandated situation.** For each thing the spec says
   a player may do, ask whether *any* client can actually produce it. Count
   attempts across a full run rather than arguing.
5. **Write it as stages**, with Stage 0 for the decisions only a human can make.

## The layer split

Four layers, because they compete for different weeks and have different audiences.

| Layer | Question it answers | Who acts on it |
| ----- | ------------------- | ------------- |
| Engine correctness | does the spec's own logic produce the spec's outcome? | the implementer, first |
| Reachability / playability | can a person at the screen do what the spec says? | the implementer, after correctness |
| Polish | does it feel finished? | design / content, parallelisable |
| Delivery & modes | can it be shipped and are all required modes present? | release |

Keep **"wrong"** and **"absent"** apart even inside a layer. A deviation from the
spec is a defect; a spec requirement with no implementation at all is an absence.
Both can be blockers and they are fixed in completely different ways — one is a
repair, the other is new surface. Collapsing them makes the backlog unestimable.

## Reachability is a first-class axis

The most valuable thing a probe does in this mode is convert *unreachability* from
an argument into a count. Two sweeps carry most of the value:

**The forbidden-act sweep.** For a situation the spec defines as real and penalised,
attempt it everywhere it could occur and report the tally:

```
illegal-play attempts across a whole game: 1999 ; accepted: 0
  refused: 'the Baaz must be followed' x1999
```

One line establishes that an entire documented subsystem — here the penalty, the
challenge handler, the evidence projection, and the rules class that verifies it —
is unreachable, and that the correct verifier is checking an event that cannot
happen. A hundred lines of argument would not have been as convincing.

**The who-gets-the-turn sweep.** Across N seeds, record which seat actually performs
each spec-mandated role:

```
seed 1: pass_holder=3 -> actual turup_setter=1
out of 29 seeds, the human seat held the Turup right at least once in: 0
```

`0 / 29` locates a single wrong comparison instantly, and generalises: sweep every
role the spec assigns, not just the one you suspect.

## Backlog shape that works

- **Stage 0 — decisions.** What the spec cannot settle, with what each blocks.
  Estimate nothing; a question is a gate, not a task.
- **Stages 1..N — repairs, ordered by dependency, with per-item tests.** Name the
  test-case ID from the project's own test-plan document where one exists; that
  document is usually already the plan you are about to write, which reframes the
  work as an execution gap rather than a thinking gap.
- **Say which stages are independent** and can run in parallel. A pure
  severity-ordered list is unusable as a schedule.
- **Close with the blind spot**: the green suite's numbers, and which spec test
  cases are written down and unwritten.

## A decision that is really a contradiction

Some items are not ambiguity in the spec — they are a conflict between the spec and
another project document, and resolving them means editing a document, not the code.
Recognise the shape: the rules make an act a defined penalised situation, while an
architecture document requires the engine to refuse exactly that act. Present the
options (accept-and-flag / add an explicit variant action / accept the narrowing as
a documented rules change) and state which documents each option forces you to edit.
This belongs in Stage 0 even though it is the most severe item, because nothing
downstream of it can be finished.

## Pitfalls

- **Surprising results are more often the harness than the code.** Two shapes bit
  this session, both producing confident nonsense from a well-behaved system:
  seeding *every* seat as human means the routine that advances the machine has no
  automated actors to advance; and a driver loop whose stop condition fires on a
  counter reported the wrong hand as "the last hand". After any surprising value,
  ask whether the fixture could produce it, then re-run corrected and say in the
  report which runs were rewritten — a reader needs to know which numbers are
  trustworthy.
- **A green suite's assertion count is not coverage.** Pair it with the specific
  assertion that let each defect through, or the report reads as a contradiction of
  the implementer's own build.
- **Do not fold a spec silence into the defect list.** It is a decision for the
  user, listed separately, with the reading the code took.
- **Flag the trap inside each suggested repair.** The obvious fix for a
  threshold-ownership defect is often itself wrong under the spec — recording the
  role that *bears the burden* where the spec assigns it to whoever *placed* the
  item, which differ whenever the burden-holder may delegate. Say so in the
  finding, or the user ships the plausible wrong fix.
- **Honour declared exemptions, and declare them.** Where a governing instruction
  exempts pure presentation work from the "every change ships with a test" rule, the
  exemption is conditional on being stated. List which items it covers; keep
  platform requirements and new modes out of it.
- **Keep evidence, delete the probes.** Keep raw probe output as a committed
  `evidence/` file with a README saying how it was produced, so a future reader can
  re-run rather than re-derive. Delete the throwaway probe scripts, and confirm the
  working tree afterwards — on a repo with pre-existing staged work, the receipt is
  the only way to show you added nothing.
- **Untracked files at the repo root may not be yours.** Before tidying stray
  scripts or scratch files, check their timestamps and contents; another session's
  scratch is not yours to delete, and saying so is cheaper than being wrong.

## Measuring what is *left* against a spec (completeness, not conformance)

A neighbouring mode with a different verb. Conformance asks **"is this right?"**
and answers per spec section. This mode is asked as *"what is still to be done
before this is a complete, finished product?"* — same rules-doc-as-sole-authority
framing, usually the same "new analysis folder, do not modify existing files"
instruction, but the deliverable is a **prioritised backlog**, not a verdict.

The tell is the phrasing: "what is to be done yet", "what remains for a complete
X", "for a decent-polish Y". A user who wants a verdict asks to be told what is
wrong; a user who wants a backlog is planning the next several weeks of work and
will read your ordering as the recommendation.

1. **Split the answer by layer, because they have different urgencies and
   different audiences.** Engine correctness / reachability / polish / delivery.
   Merging them produces a list nobody can schedule. A one-line-wrong comparison
   in an orchestrator, an unhandled touch event, and a missing export preset are
   all "gaps" and none of them compete for the same week.
2. **Separate "wrong" from "absent".** A defect is a deviation from the spec; an
   absence is a thing the spec requires that does not exist at all. A missing
   declaration button and a scoring function called with `-1` are both blockers
   and they are fixed in completely different ways.
3. **Reachability is a first-class axis.** For each spec-mandated situation, ask
   whether any client, human or bot, can actually produce it. Count the attempts
   across a full run rather than reasoning about it — a sweep that tried every
   illegal play and reported `accepted: 0 / 1999` is worth ten paragraphs of
   argument, because it converts "I don't think this can happen" into a fact.
4. **Order the backlog by dependency, not severity, and say so.** Several severe
   items are cheap but blocked on an earlier decision; a mild item may be a
   one-line change that unblocks a stage. Present stages, name what each waits
   on, and note which stages are independent and can run in parallel — a
   severity-ordered list is unusable as a plan.
5. **Surface the decisions the spec cannot make for you, as Stage 0.** A question
   that needs a human ruling is not a task with an estimate; it is a gate. Put
   them first and mark what each one blocks, so the user can unblock the most
   work per minute spent thinking.
6. **Include what is *not* exempt.** Where a governing instruction exempts pure
   presentation work from the "every change ships with a test" rule, honour the
   exemption — and state which items it covers, because the exemption is
   conditional on being declared. A platform requirement is never exempt; a
   colour palette is.
7. **Reconcile the suite, then quantify the blind spot.** Name the assertion that
   let each defect through *and* list the spec's own test-case IDs that are
   written down but unwritten — a requirements doc already carrying the plan you
   are about to write is worth pointing at, so the user sees it is an execution
   gap rather than a thinking gap.

New defect classes this mode surfaces that a conformance pass often misses, and
the harness traps that produced them, are in
`references/completeness-gap-analysis.md`.
