---
classification: [ATTN-PUBLIC]
name: proven-techniques-first
description: "Use before optimizing. Survey proven techniques first."
version: 1.0.0
metadata:
  hermes:
    tags: [optimization, performance, research, techniques, survey, rendering, lod, algorithms, simulation, workflow]
---

# Proven techniques first

Before optimizing or solving a problem that others have solved before (simulation cost,
rendering, LOD, crowds, pathfinding, memory, load times, networking, build times, an algorithm),
find the techniques that already exist, pick the ones that fit, and only then experiment.
Trial and error starts from a shortlist of proven methods, never from a blank page.

## When to use

- A measured bottleneck or a budget that is not met (frame time, simulation step, memory, size).
- A design problem with a known literature: LOD and impostors, instancing, spatial indexing,
  job assignment, flow fields, agent simulation at scale, streaming, compression.
- Before the second attempt at any fix that did not work the first time.

Not for: a one-line bug, or a problem whose only fix is obvious from the measurement.

## Roles

Use a researcher for breadth and an independent reviewer for fit where available. The task owner frames the problem, runs experiments, and records the result.

## 1 Frame the problem (write it down, half a page)

- **What is slow or wrong, measured:** profile first. Name the hotspot with numbers (phase times,
  frame-time breakdown, memory by owner), the scale it must reach and the budget.
- **What must not change (constraints):** correctness and determinism (state hashes, golden runs);
  **meaning and plausibility of the result**: a simulation must still behave like what it
  models (representative outcomes retain their intended meaning);
  visual targets; platform, engine version and module rules; licences.
- **What may change:** precision, update frequency, approximations, data layout, which work is
  done lazily or spread over frames, with the limits the owner accepts.
- **Out of scope** and the **stop rule** ("good enough" number).

## 2 Survey: gather evidence before ranking

The researcher verifies findings and owns the synthesis; delegate source location or extraction as appropriate, but verify claims. Give each subagent the scope, constraints, and output shape (including a destination only if it should write).

For a read-only comparison with another project, record the inspected revision; trace the active entry point through settings, implementation, and consumers, then read the release or test record. Classify each method as implemented, implemented with limits, planned, or not found. Distinguish your code inspection, the project's recorded checks, and any tests you actually ran. Do not launch, build, import, or run project probes when the brief is read-only.

For outside precedents, open the primary talk, paper, or versioned engine docs and cite the relevant section or slide. Label each named example as shipped use, engine capability, extension or prototype, benchmark on a game's data, or related implementation; a shared algorithm family is not evidence that a title shipped the exact method. Keep what the source demonstrates separate from what you recommend transferring. Ask for breadth, not judgement:

- Every known technique family for this class of problem, from: engine documentation and talks
  (GDC, Unreal Fest, SIGGRAPH), papers, well-known open-source engines and games, books, and
  postmortems. Include the obvious and the exotic.
- Per technique: name, one-line idea, typical gain and where it is reported, what it costs
  (complexity, memory, precision, latency), known failure modes, one or two sources (URL).
- Output: one table of 15-40 techniques, grouped by family, plus the sources list. No ranking.

## 3 Fit: which suit best (reviewer)

Give the reviewer the problem statement, the survey table and access to the code. It:

- Rejects techniques that break a constraint, with the reason in one line.
- Scores the rest against: match to the measured hotspot, expected gain at the target scale,
  effect on meaning/realism, determinism, implementation cost in this codebase, risk, and how
  testable the change is.
- Returns a shortlist of 2-4, each with: the expected gain (with its basis), the concrete change
  in this codebase (files, data layout), how to measure it, and what could make it fail.
- Names combinations that stack and ones that exclude each other.
- Asks for an honest combined outcome: does the shortlist reach the budget, and if not, which
  workloads miss it and need a ruling from the coordinator or owner.

The reviewer's result is a draft: check each claim your plan rests on against the code and the
decision records (applicable constraints and time units, whether savings are
measured or estimated) before relaying or recording it, and say in the file's header what was
checked and corrected.

## 4 Experiments: trial and error on the shortlist only

- For research-only work, stop at a proposed A/B: state the baseline, variants, controls, visual checks, and measurements. Separate estimates from runtime results; do not turn an evidence gap into permission to run.
- Baseline first, on the same machine state, measured twice.
- One technique per experiment, behind a switch where possible; keep the correctness witness
  (hash, golden, tests) green or change it only on purpose with a recorded reason.
- Measure at the target scale, not only small cases. Check the meaning constraint explicitly
  (a sample of outcomes, a histogram, a screenshot), not only the speed.
- Exact rewrites (results bit for bit the same) come before approximations: they need no
  ruling and keep the witness as the proof. Commit each step alone, gated on the witness.
- Track absolute cost per step from a table built by script over every step's log, not only
  the target ratio: a step can pass the ratio and still be slower (keep it only for a stated
  reason, e.g. a correctness fix).
- Before blaming a step for a noisy result, run that measurement alone several times; steady
  alone but failing in the full suite means state left by earlier tests, not the code.
- Stop at the stop rule. Keep the winner; remove losers or leave them off behind the switch.
- An experiment that does not move the cost (exact, but no gain) means the hypothesis about where
  the time goes was wrong: profile the hot part's sub-parts (time each kind of work alone at both
  sizes, and all of them together) before the next experiment, instead of trying another guess.
  A whole that costs more than the sum of its parts points at the step that combines them (a
  sort or grouping of everything), not at any part.
- A cap or bound that drops work (events omitted or candidates not considered) is a meaning change:
  report omitted count and fraction at each size beside the timing. A stable observed fraction does not prove a bound on absolute loss.

## 5 Record

- In the task's decisions file: the problem statement, the shortlist with reasons, the
  experiments with numbers, the choice and why. Copy the survey and fit files from scratch into
  authorized project location or the handoff, with provenance, caveats, and verification.
- Record results and linked evidence in the existing decision or task record, or in the handoff if none exists.
- For a research-only handoff, use the requested destination and length. Give each method a source or code locator, implementation status, fit and prerequisites; identify recommendations and estimates as inference. Keep proposals out of the decisions register.
- For rendering surveys, see [Rendering and placement](references/rendering-and-placement.md) for geometry, materials, terrain, distance representations, asset sourcing, animated assemblies, and lighting look-development.

## Pitfalls

- Optimizing a phase the profile does not show as hot.
- Approximations that change behaviour the player can see (fewer agents considered, coarser
  ticks) accepted for speed without checking meaning: report them as a design change to the
  owner instead.
- A survey that only lists what the agent already knew: ask for sources per technique.
- Experiments run on a busy machine compared against an old table: re-measure the baseline in
  the same hour.
- A scaling test whose parameters saturate at the small size (a search reach wider than the small
  test world) measures the rule, not the loop: check each such parameter against the test
  sizes, set it below the small size in the test (record why), never loosen the test's bound.
- "Spread the work over frames/ticks" proposed without arithmetic: divide the cost by the per-frame
  budget and compare with the ticks available per step before offering it; when the slices needed
  exceed the ticks, it cannot close the gap alone and must be paired with a real reduction.
