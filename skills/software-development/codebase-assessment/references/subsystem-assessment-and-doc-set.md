# Assessing one subsystem and shipping a documentation set

classification: [ATTN-PUBLIC]

Document how a subsystem works and which improvements are justified. Write notes only in the authorized folder; leave source and unrelated files unchanged.

This is not `references/spec-conformance-audit.md` (rules doc as authority) and not
`references/completeness-gap-analysis.md` (backlog against a spec). Here the project has no spec
for the subsystem yet — often the point of the assessment is that the spec does not exist.

## Order of work

1. **Receipt, then the suite.** `git status --short`, `git branch --show-current`, `git log --oneline -12`.
   Source and unrelated files must remain unchanged; requested notes are the explicit write exception.
2. **Run the project's own test command before reading a line of the subsystem.** A green suite over
   a broken subsystem is your headline, and it is the frame for everything after.
3. **Inventory first: files, sizes, and who calls whom.** Table of every file with lines and role, plus
   an ASCII data-flow diagram. Do not start judging before you can draw the flow — the diagram is
   what exposes the duplicate generator, the unused field, and the read-only layer.
4. **Walk the implementation in execution order**, not file order, and mark every order dependency the
   source comments claim is load-bearing. Verify each claim by reading the call sites.
5. **Write throwaway probes and measure.** See the recipe below. Every number that appears in the docs
   comes from a probe run, not from reading.
6. **Render the thing and look at it.** If the subsystem has a visual output, capture it and hand it
   to a vision pass with no prior context. This finds whole defect classes that assertions cannot see.
7. **Cross-check the project's own iteration/decision log symbol by symbol.** See pitfall 59 in [the main skill](../SKILL.md).
8. **Write the notes**, then write the method note last — it is the one that has to cite every command.

## Probe recipe (Godot / GDScript)

Write probes in authorized scratch space. Use fresh reads or targeted patches for edits. Resolve Godot from PATH or ask for its location; repository helpers are optional. Pass an explicit native absolute path to the probe.
- **Headless is for probes, not for captures.** `save_png` under `--headless` yields no image; a
  capture needs a real renderer and a frame-count argument.
- **GDScript format-string traps, both silent-ish.** `"%d | %d" % [one_value]` prints
  `String formatting error: not enough arguments` and continues — build the line with
  `PackedStringArray` + `" | ".join(parts)` instead. And a ternary needs both arms
  (`x if c else y`); the one-line `x if c` form is a parse error that aborts the whole script.
- **Two failure modes the probe itself can cause**, both of which look like findings: reading a
  counter after the setup routine that resets it, and testing a property whose fixture never
  exercises the branch. When a surprising result appears, ask whether the harness could have produced
  it before believing the code.

Choose measures from the subsystem invariants. For example, compare aggregate job counts and verify conservation across several inputs.

## Documentation set shape

Fictional layout for an authorized notes folder, with each document readable on its own:

| File | Contents |
| --- | --- |
| `README.md` | Scope, contents and headline findings |
| `01-inventory.md` | Files, roles and data flow |
| `02-operation.md` | Execution walkthrough and properties to preserve |
| `03-findings.md` | Defects by severity and evidence type |
| `04-recommendations.md` | Improvements, costs and design decisions |
| `05-method.md` | Commands, probes and evidence boundaries |

Two practices make the deliverable actionable:

- **Label every claim Verified / Read / Render.** A reader must be able to tell what a command proved
  from what you concluded by reading. Quote the probe output inline; do not summarise it.
- Report measured costs against their actual budget. Name unnecessary frameworks and separate new design decisions from implementation improvements.

Close the whole thing with a sequenced list where each step is independently shippable and none of
them forecloses an undecided design question — and say which step is the first one that opens a door
rather than closing a leak, and what it should wait for.

## Cross-link, do not merge

Add reciprocal pointers to related notes only when both documents are within the authorized write scope.

## Assessing one subsystem and shipping a documentation set

Another distinct verb: **"see how X works, what files exist, what's not good, what can be improved /
optimised / generalised / added — write the documentation in agent-docs."** No diff, no rules doc, no
status claim, and usually **no spec for the subsystem yet** — often establishing that is the point.
The deliverable is a folder of notes in the project's own agent-docs area, and the code is left
exactly as found (receipt before and after, as everywhere).

1. **Inventory before judging.** File table with line counts and roles, plus an ASCII data-flow
   diagram. The diagram is what exposes the duplicate generator, the field nobody reads, and the
   layer with no consumers — none of which are visible file-by-file.
2. **Walk the implementation in execution order**, not file order, and verify each claimed
   order-dependency against its call sites.
3. **Measure, don't estimate.** Throwaway probes, written outside the repo, run against the real
   subsystem. Every number in the notes comes from probe output quoted inline.
4. **Label every claim Verified / Read / Render** so the reader can tell what a command proved from
   what you concluded by reading.
5. **Ship a "what is *not* wrong, measured" section**, and a "deliberately not proposed" section.
   When the brief says "without being an overkill", arguing *against* frameworks is part of the
   deliverable, not a hedge.

Note shape, the Godot/GDScript probe recipe (including the native-path, format-string and
one-armed-ternary traps that each produce a silently empty result), and the closing sequence are in
`references/subsystem-assessment-and-doc-set.md`.

**When the same owner then asks to evolve that subsystem into something bigger** — "we are going to
turn the map generator into a world generator, design the direction first, don't implement yet" —
this assessment becomes the `current/` baseline of a design set rather than the whole deliverable.
That is a different mode with a different deliverable: `design-before-implementation` covers the
status-by-prefix layout, the decisions log, and the phase gate. Carry the whole `current/` folder
across unchanged and add scope notes rather than rewriting it.
