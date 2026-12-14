# Weighted progress measurement of an in-flight feature

classification: [ATTN-PUBLIC]

For when the user asks **"how far along is it?"** about work another agent is actively
writing. The deliverable is a number they can check, not a verdict on the code.

This is a different tool from `in-flight-implementation-inspection.md`, which answers
*is it correct*. The two conflict on one point and it matters: **do not run the test
suite here.** The tree is moving, the results describe a snapshot that no longer
exists, and a red test pulls you into a defect report nobody asked for. Read the code
and the modification times.

## 1. Anchor to the spec's own completion criteria

A percentage is meaningless without a denominator. Take the denominator from the
project's own documents, never from your own sense of how big the work looks:

- the **acceptance list** at the end of the requirements doc ("a build satisfies this
  document when: …") — usually the tightest available statement of "done"
- the **implementation order** in the README, which the repo treats as a priority queue
- the **definition of done** in the governing instruction file
- the **ADRs**, for scope that is explicitly in or out

Cite requirement IDs; for example, `REQ-042` might require exporting a complete report.

## 2. Weight by inverseness and blocking, never by lines

The number of lines in a component says nothing about its share of the work. What
matters is how hard it is to add later and how much sits downstream of it:

| Weight driver | Effect |
|---|---|
| Hard to retrofit (structural guarantees, public contracts) | High |
| Many components depend on it | High |
| Large but repetitive, low-risk (UI, layout, plumbing) | Low |
| Small but blocking the definition of done | High |

Fictional example:

| Component | Weight | Reason |
|---|---:|---|
| Domain | 30% | Shared foundation |
| Processing | 35% | Critical behavior |
| Integration | 15% | External boundary |
| Interface | 20% | User access |

State the bias explicitly in the output: **weight toward what is hard to retrofit, not
what is hard to write.** That sentence is the analysis; the table is the arithmetic.

## 3. Triage findings by position in the dependency graph

Mid-flight code is *expected* to be inconsistent, so report only what is actionable:

- **Flag now** — a defect in a foundational derivation (roles, identity, ordering)
  that every later layer will bake in. These are cheap to fix before the dependents
  exist and expensive after.
- **Do not flag** — ordinary incompleteness in the file being typed right now.
- **Always flag** — a stub whose docstring describes behaviour its body does not
  implement, even when no test is red. Diff each docstring claim against the body; the
  gap is usually the most useful thing you can hand back.

If the user says they are withholding a finding from the implementer, say so in your
report and carry it as still open. Silence should read as restraint, not oversight.

## 4. Freshness: snapshot, then diff

`mtime` plus line count gives a cheap change detector that works even when files are
untracked. On Windows/Git-bash, pair a `find -printf` mtime listing with
`git status --short` — the status form also reveals whether the tree has been **staged**,
which is a signal in its own right (see §8):

```bash
find scripts tests -name "*.gd" -printf "%TY-%Tm-%Td %TH:%TM %6s %p\n" | sort
git status --short          # `A`/`M` in the first column = staged, not just untracked
```

On the first pass, report the full picture. Afterwards, **offer delta tracking** — "I'll
report only what changed since this snapshot" — which the user usually accepts because it
is cheaper for them too. Re-verify a delta item by reading the new file; never report a
change you inferred from a timestamp alone.

## 5. Output shape

Use a portable Markdown table by default, or standalone HTML when appropriate. Use `::preview` and host-specific CSS variables only when supported by the host. Include the headline, weights and rationale, one tile or row per actual scored component, progress since the prior snapshot, and open work.

## 6. Close with the remaining distance, not a summary

Name what stands between the current figure and the anchored definition of done — two
or three items, each with the requirement it blocks. Offer the delta-tracking option.
State plainly that you modified nothing.

## 7. Iterative measurement: build the artifact set on the first pass

When the user asks *"how's it going?"* they usually intend to ask again. Re-deriving the
weighting from scratch each time produces numbers that drift for reasons the reader
cannot see, and it wastes the pass. Establish a **durable, write-scoped artifact set on
the first measurement** and diff against it thereafter.

Ask for an authorized folder if none is specified. A possible artifact layout:

```
<agent-docs>/progress-analysis/
  README.md              # scope, ground rules, measurement history table
  methodology.md         # the weights, the scoring scale, and their justification
  snapshot-<time>.md     # one per measurement
  open-issues.md         # triaged defect log, severities, file:line
  changelog.md           # what moved between snapshots
```

Two rules that make this work:

- **Stay inside the folder authorized by the current user.**
- **The methodology file is the important one.** It pins the weights, the scoring scale,
  and — crucially — a *stated weakness of the measure*. A percentage that compresses six
  independent judgements is the least interesting output; the component table is the
  result and the number is a trend convenience. Write that down so the next snapshot
  inherits an honest frame instead of an unexplained figure.

### Re-scoring rules

| Component state | Score |
|---|---|
| Written, connected on both sides, tested or testable through the public interface | 100% |
| Connected on one side, or connected but still carrying placeholders | 50–90% |
| Type or structure exists, no behaviour | 10–50% |
| Absent, or an empty directory with only `.gitkeep` | 0% |

A pre-created directory wired into the runner config is a *stated intention*, not partial
credit — scoring it above zero inflates every number in the set.

An adapter that cannot be delivered separately may be scored within its parent; separately score UI display and controls when their progress diverges.

## 8. Re-measuring: what changes when you come back

A documentation correction does not close an implementation finding. Reassess the code and keep the finding open until evidence shows it is fixed.

Check whether tests discriminate the fix: compare a derived `current_assignee()` against an independently computed expectation rather than itself.

**Label what has not moved.** An item unchanged across two or more windows is a *queue*,
not a live fire. Mark it `UNCHANGED` with the window it was first seen. The implementer
is working front to back and not revisiting earlier findings is the expected pattern;
without the label, a stale item is indistinguishable from a fresh one and the user
triages both as urgent.

**The unrun caveat grows with the tree.** When you do not execute the suite, state
the unexercised volume (lines of engine, lines of new tests, a rewritten file) rather than a
generic "untested". Once two rounds of work have gone unexercised it is no longer a
footnote — it is the largest open risk in the branch, of *unknown* size, and should be
named that way. Being unable to verify is not the same as being clean: say "unverified",
never "passing".

**When the tree becomes committable, the same caveat changes category.** If you see
everything staged (`git add`) or a commit land, the unrun suite stops being a footnote
and becomes the thing blocking. The unexercised set now includes the fixes you were
holding, so a commit on that basis ships unverified corrections. Say plainly that you
cannot establish the suite is green and would not commit on the strength of the analysis.

## 9. A finding closing is the highest-value window you will get

When a held finding is fixed, the report changes shape: the finding moves from the
defect log into the changelog as **closed**, with the evidence that closed it. Two things
are worth reporting, and the second is the one people miss.

**The shape of the fix, not just the fact of it.** A one-expression correction and a
fix wrapped in a regression test are not the same deliverable. Look for:

- a docstring or comment that *names the failure it prevents* — this stops the next
  reader reintroducing the bug, and is the mark of someone who understood the defect
  rather than patched a symptom
- a test that **fails on the old code**, and not one that merely passes on the new

Check that the accompanying test fails on the old algorithm and passes on the corrected one; a derived accessor alone can reanchor silently.

**The same standard then applies to everything still open.** If a held defect is later
fixed, a test that fails without the fix is the bar — not one that passes with it.

## 10. Read what changed, including what you never flagged

Delta tracking is not only a diff against your own issue log. Re-read the files you
flagged *and* scan for fixes with no corresponding entry in your log — the implementer
will find things your analysis missed, and those are often the most valuable thing in
the window. Report them under their own heading ("fixed without fanfare") rather than
folding them into the changelog, so the reader sees that your analysis was incomplete
in a specific, checkable way.

A batch iterator may skip a record only for particular input orders. Exercise varied orderings and report evidence that the defect was reachable and removed.

Use issue history to identify persistent patterns and propose a focused pass; the user decides whether to schedule it.

### …when the ask is *how far along*, not *is it correct*

A distinct question, and a distinct tool. **"How's the implementation going?" asks for
a measurement; only "is it right?" asks for a verdict.** Mixing them wastes the run and
misreads the tree:

- **Do not run the suite** when the deliverable is a progress figure and the user has
  said the tree is moving. The tests describe a tree that changed since you started, and
  a red test invites a defect report nobody asked for. Read the code and the timestamps.
- **Do not report in-flight bugs as bugs.** Code that is mid-write is *expected* to be
  inconsistent. Separate findings into (a) genuine defects sitting *underneath* work
  still to be built, because everything above will inherit them, and (b) ordinary
  work-in-progress, which is not news. Say which is which; do not lead with (b).
- **A percentage needs a denominator the user did not have.** "68% done" is noise until
  it is measured against the spec's own completion criteria — the acceptance list in the
  requirements doc, the implementation order in the README, the definition-of-done in
  the governing instruction file. Anchor to those, quote the requirement IDs, and the
  number becomes checkable rather than a vibe.
- **Weight by inverseness and blocking, never by lines of code.** A large engine nobody
  can reach is worth less than a small module that makes it reachable. Give each
  component a weight, show the weight and the reason in the output, and let the reasons
  be the argument — the weighting *is* the analysis.
- **Present the scoreboard as a rendered widget** (an HTML file plus a `::preview`
  directive) with component tiles, a weighted table, and a red/amber/green per row.
  A prose list of percentages is materially harder to act on.
- **On a fast-moving tree, offer delta tracking.** After the first full pass, offer to
  report only what changed since that snapshot rather than re-reading everything; the
  user accepts this because it is cheaper for them as well as for you.
- **Respect an explicit instruction not to interrupt the implementer.** If the user
  withholds a finding ("don't flag this yet, they're mid-flight"), record it as still
  open in your own report and carry it forward. Say that you are holding it, so the
  silence reads as restraint rather than oversight.
- **Expect to be asked again, and make the second pass cheap.** *"How's it going?"* is
  usually the first of a series. Build a durable, write-scoped artifact set on the first
  measurement — methodology, per-snapshot notes, a triaged issue log, a changelog — and
  diff against it. Re-deriving the weights each time yields numbers that drift for
  reasons the reader cannot see. Ask where you may write, or take a private notebook
  directory and say so; never write analysis into the project's own docs tree.
- **A held finding can escalate because of what got fixed around it.** When the
  implementer corrects the *documentation* for a defect you are holding and leaves the
  code alone, the item reads as settled — the doc is right, the reasoning is sound, and
  the code is quietly still wrong. Report the change in character, not just the line
  count, and say whose reasoning was correct.
- **State the unexercised volume, not "untested".** Lines of engine, lines of new tests,
  a rewritten file. After two unexercised rounds it is the largest open risk in the
  branch, of unknown size. Say "unverified" — never "passing" — and never let an
  unrun suite read as a clean one.
- **A component already at 100% cannot show movement, so a small delta can hide the
  most important window.** A fix to a foundational derivation lands inside a component
  you already scored full, and the number barely moves. If a window contains a closed
  high-severity finding or a latent-defect fix, say so in the headline and show the
  per-component `was → now` columns so a reader can see the score is flat while the
  content changed. Do not let "+3" stand as the summary of a window that closed the
  project's worst bug.
- **Re-read the files you flagged, and look for fixes you never flagged.** Delta
  tracking means reading what changed, which includes defects that were never in your
  issue log because no test could reach them. Those are often the most valuable
  finding of the window — a fix with no corresponding entry in your own log tells you
  the implementer reasoned past your analysis, which is worth reporting explicitly.

The weighting method, the component tables, the scoring scale, the delta-snapshot
recipe, and the artifact-set layout are in
`references/weighted-progress-measurement.md`.
