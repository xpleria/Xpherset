# Design-before-implementation pitfalls

classification: [ATTN-PUBLIC]

## Pitfalls

- **Baseline findings silently becoming requirements.** The most damaging failure available here. A
  defect in the current component is a fact about that component; if the new vision may not contain
  that component, the defect is not a requirement for the new system. Put this in a numbered decision
  with the concrete trap spelled out, and give the baseline file its own scope note — a future
  session reads the defect list, not the decision log, when it starts work.

- **Escalating a doc/code disagreement instead of resolving it.** If documentation describes
  something the code lacks, the default hypothesis is that the code is the corrected state and the
  doc is stale — especially when the missing thing looks like a rejected experiment. Determine which
  reading is current intent *before* writing it up as an open question. "I am not sure which is right"
  spends the owner's attention on a question they can usually answer in one line, and framing it as
  a pending decision when the owner considers it settled makes your documents look unsure about
  facts you had verified.

- **Reversing an earlier rejection instead of suspending it.** When a new goal invalidates the
  *premise* of a recorded negative result, the conclusion never got a fair test. Record it as
  **suspended pending question N**, with the premise named. Overturning it silently loses the
  reasoning; carrying it forward unchanged is now wrong. Suspended is the accurate state, and it
  keeps the negative result from being re-proposed as if it were new.

- **Editing a past entry in an append-only log.** When a log declares itself append-only, a
  correction is a **new follow-up entry** that points back at the superseded one. Editing the old
  entry destroys the record that the experiment was tried — which is the only reason a reader can
  tell "tried and reverted" from "decided".

- **Creating one speculative document per layer, feature or subsystem.** The brief for this work
  almost always says not to. One vision document, one decisions log, one architecture proposal, one
  transfer analysis, one questions list, one recommendation. Depth goes into whichever of those the
  owner picks up; a directory of `NNN-<subsystem>.md` files that nobody has agreed to is a framework
  in document form.

- **Confidently proposing a composition while quietly ignoring the "do not over-design"
  instruction.** Where an owner's stated direction is sound but has an obvious cheaper form, give
  the cheaper form **as a proposal with the reason stated**, and flag which of the owner's stated
  sub-components it collapses. They can reject it in a line; they cannot reject what they cannot see.

- **Implementing before design approval.** Writing a design doc with multiple options and then building
  the "recommended" one before the owner reviews it is the same failure as not writing the doc.
  The design doc is a *proposal*, not a decision. Wait for explicit "approve Option A" or "go ahead"
  before writing production code. An implementation started before approval may miss canonical design requirements.

- **Treating a gate as a rejection.** "Not now, pending X" is a gate. Record the gate so a later
  session knows what reopens it. Recorded as rejected, it gets re-litigated with no memory of why.

- **Letting an approved proposal leave its own file marked pending.** When the owner approves some
  proposals and not others, the approved ones become decisions and leave the proposal tier. Grep the
  whole set for the old status and update each site — the recommendation document, the questions list,
  the README count, and the owner's own earlier summary. A file that still says "awaiting approval"
  about a settled item is the most-cited stale line in the set.

- **Rewriting a plan's steps to match what was actually built.** Once a phase lands, the plan's step list
  describes history, not the build. Append an as-implemented record naming each deviation and its reason
  (and mark the baseline pages it invalidates with a dated status note) instead of editing the steps into
  agreement — the deviations are the part a later reader cannot reconstruct. See
  `references/staged-implementation-workflow.md`.

- **Promoting a proposal to a decision on inference.** Approval of two items in a batch is approval of
  those two, not of the rest, and an item the approved ones *imply* (for example, a delivery schedule when only a report format was approved) is still not
  approved. Record it as implied-and-uncontested, not as decided. The owner's approval covered what
  they read, and inferring the rest re-introduces exactly the failure this skill exists to prevent.

- **Recreating a file the guard blocks instead of adapting.** A `write_file` refusal on a file you
  authored this session is usually a guard requiring a fresh read, not a signal that the content is
  wrong. Re-read, then either merge or convert the change into targeted `patch` calls. Do not delete
  and recreate — that trades a guard for a real risk of losing unmerged content.

- **A new topic with nowhere to record its decision.** A design set usually lands in a repository that
  already has a decisions authority — and that authority is scoped to *its* topic, so a proposal about a
  different subject does not belong in it. Create the topic's own folder (`NN-topic-slug/`) and put the
  status on the page, but do not silently invent a second decisions log: make "where is a decision for
  this topic recorded?" one of the open questions, with a recommendation, and keep the proposal's status
  on the page meanwhile. Two rules travel with the new folder: a **proposal** must never be filed in the
  tree's ledger of decided-but-undone work, and the tree's own index/conventions page must be updated —
  its folder table, its reading order, and its statement of what may live where — or the next reader
  finds a folder that appears to violate the conventions it was written to follow.

- **Writing a doc set into a tree with CRLF line endings.** `write_file` emits LF, and a `patch` into
  an existing CRLF file leaves the inserted lines LF while the rest stays CRLF — mixed endings that a
  later diff or editor flags as a whole-file change. Check first (`file <path>` reports "with CRLF line
  terminators") and normalise the files you touched afterwards (`perl -i -pe 's/(?<!\r)\n\z/\r\n/'`
  on each path). Match the neighbours rather than your own default; a quiet mixed-EOL commit is the kind
  of noise that makes a reviewer distrust the content.

Apply these decision-authoring rules: separating
the owner's choice from inference, sweeping a set for stale status, superseding without deleting, and
anchor edits to the unique decision ID and heading, then review the resulting diff.
