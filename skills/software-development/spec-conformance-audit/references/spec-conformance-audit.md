# Full spec-conformance audit

classification: [ATTN-PUBLIC]

The mode where the authoritative document is a **rules/spec document** and the ask
is "verify ALL implementation against it and document it". Unlike the migration
and plan-claim modes there is no diff to read: the deliverable is a section-by-section
verdict over the whole tree, and a new analysis folder.

Distinguish it from the neighbouring modes: no diff exists (rules validation), the
spec is normative rather than a status claim (doc review), and the answer is a
compliance matrix rather than a go/no-go (plan gates).

## Order of work

1. **Take the tree receipt before anything else.** `git status --short`,
   `git branch --show-current`, `git log --oneline -5`. The ask will almost always
   include "do not modify any existing files", so the receipt is your proof. Write
   only into the folder the user names.
2. **Run the suite first.** Its result is a finding in itself. A fully green suite
   over a broken implementation is the most important sentence in the report.
3. **Read the spec end to end, then the code, grouped by the spec's own sections.**
   Build the compliance matrix as you go — do not reconstruct it afterwards from
   memory, or the sections you found no defect in get dropped.
4. **Probe every claim you intend to report.** See `change-validation-by-probe.md`
   for the general pattern; the Godot recipe is below.
5. **Run the system to completion.** An aggregate trace is often the fastest route
   to the *most severe* defect, because a broken derivation shows up as a monotone
   series rather than a single wrong value.
6. **Write the artifact set**: `README.md` (method, scope, headline, what is
   correct), `findings.md` (each defect with rule citation + `file:line` + probe
   output), `coverage.md` (the matrix), `rules-ambiguities.md` (where the spec does
   not decide).

## The deliverable shape that works

- **Lead with the verdict and the severity counts**, then a per-round-type or
  per-subsystem status table, then the proof of the worst finding inline.
- **Give every finding an ID** (`C-1`, `H-2`, `M-3`, `L-1`) referenced from the
  coverage matrix, so the matrix stays one line per section.
- **Cite the spec section for the rule and `file:line` for the code**, then the
  observed probe output that establishes it. A defect with no probe output is a
  hypothesis; label it as one.
- **Include a "defects ruled out" table.** Areas that looked wrong and were not
  (often because a small pure function is correct and only its *caller* is wrong)
  are valuable: they stop the user re-auditing them, and the pattern — *the domain
  layer is sound, the defects are concentrated in one orchestrator file* — is often
  the most actionable thing in the report.
- **Include a "why the suite is green" section** naming the specific assertion in
  each test file that let a defect through. Without this the report reads as a
  contradiction of the implementer's own green build.
- **Close with a repair order** and apply the audited project’s documented regression-test policy.

## Renderer-output evidence at discrete samples

For a fictional narrow mask, map requested coordinates through production rounding and clamping to texel centers. Check samples inside and on both sides, then connect source, semantic value and rendered output at the same effective coordinate. Verify vector geometry separately and state when visual review was not performed.

## Spec-conformance rules that generalise

- Reject out-of-range indices rather than returning a valid domain value. Check actual call-site arguments: a fictional `quota(ownerId)` must not receive an invalid identifier.
- Distinguish total job limits from per-event limits; they are separate predicates.
- Verify a workflow yields at every required approval state, and does not auto-select a user decision.
- Separate ambiguity from a confirmed spec violation. In delegation, check whether the acting reviewer rather than the assigned reviewer owns the decision; flag repair traps.

## Godot / GDScript probe recipe

Use an isolated project checkout and an authorized scratch probe; Godot may write imports or sidecars into the project.

A fictional minimal probe, adapted to the repository's actual fixture and imports:

```gdscript
extends SceneTree

func _initialize() -> void:
    var fixture := {"status": "pending"}
    print("status=", fixture["status"])
    quit()
```

Resolve Godot on PATH or configure its executable path. For example, run `godot --headless --path "<isolated-project>" --script "<absolute-scratch-probe.gd>"`, using native paths appropriate to the host.

GDScript traps that cost a probe run each:

- **A `const` may not shadow a native class name.** `const OS := preload(...)`
  fails with *"The member OS shadows a native class"*; rename the constant to a neutral name such as `ExampleProbeScript`.
- Untyped array access can require an explicit type annotation. A fictional transition probe should exercise the target state directly and verify fixture preconditions.
- Inspect the repository runner to verify whether it includes a parse sweep; do not assume it does.

## Probe-authoring discipline

Probe fixtures can produce false positives: invalid input may trigger a guard before the target path, and setup may reset a counter before observation. Verify fixture preconditions and counter timing, rerun, and record ruled-out claims.

## Verifying a whole implementation against its rules/spec document

A distinct mode: no diff, no plan, no status claim — the user names a **rules
document as the sole authority** and asks to verify *all* implementation against
it and document the result, usually in a new analysis folder, with "do not modify
any existing files".

1. **Receipt first, then run the suite.** The do-not-modify instruction makes the
   before/after `git status --short` your proof. A fully green suite over a broken
   implementation is itself a headline finding.
2. **Walk the spec section by section, building the compliance matrix as you go.**
   Reconstructing it afterwards drops the sections where you found nothing.
3. **Probe every claim you report**, and **run the system to completion** — an
   aggregate trace (a monotone debt series, a dealer that never rotates) locates
   the most severe defect faster than reading does.
4. **Ship four artifacts**: `README.md` (method, scope, verdict, what is correct),
   `findings.md` (ID'd defects: spec citation + `file:line` + probe output),
   `coverage.md` (the matrix, one line per section), `rules-ambiguities.md` (where
   the spec does not decide).
5. **Reconcile the green suite explicitly** — name the assertion in each test file
   that let a defect through, or the report reads as a contradiction of the
   implementer's own build.
6. **Include a "defects ruled out" table.** It stops re-audits and often yields the
   report's most actionable line: the domain layer is sound and the defects are
   concentrated in one orchestrator.
7. **Keep "spec does not decide" out of the defect list.** List the readings, say
   which the code took, ask. Also flag the trap in each suggested fix — the obvious
   repair is often itself wrong under the spec.

High-yield classes in a rules engine: a sentinel value (`-1`, array length, `""`)
that a function handles by falling through to a real default; a rules-layer
function called with the wrong argument; an end-of-round predicate reused as a
per-event trigger, which makes the mode unwinnable; a state machine that
auto-drains its own advance loop, so every window the spec opens for human input
is unreachable; and a card the machine plays on a player's behalf.

Godot/GDScript probe invocation, fixture discipline, full deliverable shape, and
world-coordinate-to-rendered-texel evidence checks are in
`references/spec-conformance-audit.md`.
