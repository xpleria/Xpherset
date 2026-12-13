"""Additional public-copy patches for codebase-assessment references."""

PATCHES = {
    'codebase-assessment/references/plan-claim-validation.md': [
        ('SPAN', 'For a plan/progress-doc pair', 'without any grepping.', 'For a plan/progress-doc pair that claims a phase is complete, record the complete current status and staged and unstaged diffs. Compare claims with the relevant commit range and inspect changed files; an absent path alone does not prove a behavior or constructor is unchanged. Use a disposable checkout for write-requiring probes.'),
        ('SPAN', '## 1. Clean tree', '## 3. Revert-to-prove', '''## 1. Prepare safely

Use a disposable checkout for probes that write. Discover and preview build-output directories; remove only verified output paths with approval. Never bypass a deletion guard.

## 2. Build / test / pack rows

Run the project's documented build, test and pack commands in the appropriate configuration. Derive example target frameworks and package locations from the actual build. After packing, count the declared artifacts, including `.snupkg` when applicable, and check formats against the declared configuration.

## 3. Revert-to-prove'''),
        ('SPAN', '```bash\ncp <SourceFile>', '## 4. Resolved versions', '''Use a disposable checkout and retain a quoted scratch backup variable pointing to a file in an existing scratch directory. Restore reliably even if a test is interrupted, and compare the full before-and-after diff. Verify that regression tests fail on old logic while unrelated control tests still pass.

## 4. Resolved versions'''),
        ('SPAN', '```python\nimport json, glob, os', '## 5. Import casing', '''Discover `project.assets.json` files from the actual project graph after restore. Read each target's resolved dependencies and compare them with the declared per-target pins.

## 5. Import casing'''),
        ('SPAN', '**Prove which file MSBuild actually found**', '`CS0246`). Rename it back immediately.', 'Check MSBuild import traces for the actual imported file, or reproduce in a case-sensitive disposable checkout.'),
    ],
    'codebase-assessment/references/report-template.md': [
        ("Copy and fill. The user's preferred shape: four categorised tables, then a roadmap.", 'Default template: four categorised tables, then a roadmap; adapt to the request.'),
    ],
    'codebase-assessment/references/spec-diff-impact-analysis.md': [
        ('and whether observable data (shuffle/deal/rendering) changes at all>', 'and whether observable output changes>'),
        ('| File | Why |\n', '| File | Why |\n|---|---|\n'),
        ('| File | Why |   (parameterised on the value rather than its derivation)', '| File | Why |\n|---|---|\nExplain why the consumer is unaffected.'),
        ('| File | Impact |   (enumerate call sites; "correct by construction" is the finding)', '| File | Impact |\n|---|---|\nEnumerate call sites; explain why a consumer needs no edit.'),
        ('| File | Impact |   (line numbers; state that the green is not evidence)', '| File | Impact |\n|---|---|\nGive line numbers; a green test alone is not evidence.'),
        ('SPAN', '## Worked example (direction/ordering derivation)', '\n', '## Worked example: cyclic job router\n'),
        ('RE', r'(?s)## Worked example: cyclic job router\n.*\Z', '''## Worked example: cyclic job router

A router should assign the previous worker in a cycle but selects the next. Fix the role derivation; a consumer reading it changes behavior without needing an edit. A test that obtains its expected value from the same accessor silently reanchors, so assert an independently calculated worker. A consumer passed an explicit worker is unaffected. Separately report a UI label that repeats the incorrect ordering.
''', 1),
        ('<one line: N edits, N test files, 1 new test, 1 unrelated bug; the spec was correct all along>', '<summarize the observed impact counts and the evidence-based verdict on the specification>'),
    ],
    'codebase-assessment/references/spec-conformance-audit.md': [
        ('SPAN', '- **Close with a repair order**', 'catch any of the listed defects, and saying so is part of the handoff.', '- **Close with a repair order** and apply the audited project’s documented regression-test policy.'),
        ('SPAN', 'When an acceptance criterion connects world-space behavior', 'state when no live visual review occurred.', 'For a fictional narrow mask, map requested coordinates through production rounding and clamping to texel centers. Check samples inside and on both sides, then connect source, semantic value and rendered output at the same effective coordinate. Verify vector geometry separately and state when visual review was not performed.'),
        ('SPAN', '- **A sentinel value that is a real domain value', 'wrong fix.', '''- Reject out-of-range indices rather than returning a valid domain value. Check actual call-site arguments: a fictional `quota(ownerId)` must not receive an invalid identifier.
- Distinguish total job limits from per-event limits; they are separate predicates.
- Verify a workflow yields at every required approval state, and does not auto-select a user decision.
- Separate ambiguity from a confirmed spec violation. In delegation, check whether the acting reviewer rather than the assigned reviewer owns the decision; flag repair traps.'''),
        ('SPAN', '```gdscript\nextends SceneTree', '```', '''A fictional minimal probe, adapted to the repository's actual fixture and imports:

```gdscript
extends SceneTree

func _initialize() -> void:
    var fixture := {"status": "pending"}
    print("status=", fixture["status"])
    quit()
```'''),
        ('SPAN', '```bash\n"/c/Program Files/Godot/Godot.exe"', '```', 'Resolve Godot on PATH or configure its executable path. Pass an absolute native probe path, converting it only as needed for the host shell.'),
        ('SPAN', '- **Type inference fails on untyped array access.**', 'otherwise unreachable because the loop drains past it.', '- Untyped array access can require an explicit type annotation. A fictional transition probe should exercise the target state directly and verify fixture preconditions.'),
        ('SPAN', '- Run the repo\'s own suite runner', 'test file that a green summary would hide.', '- Inspect the repository runner to verify whether it includes a parse sweep; do not assume it does.'),
        ('SPAN', 'The most common false positive in this mode', 'needs to know which areas were checked and cleared.', 'Probe fixtures can produce false positives: invalid input may trigger a guard before the target path, and setup may reset a counter before observation. Verify fixture preconditions and counter timing, rerun, and record ruled-out claims.'),
        ('SPAN', 'Throwaway probe outside the repo;', 'written into the tree, which keeps the "do not modify files" instruction intact.', 'Use an isolated project checkout and an authorized scratch probe; Godot may write imports or sidecars into the project.'),
        ('Resolve Godot on PATH or configure its executable path. Pass an absolute native probe path, converting it only as needed for the host shell.', 'Resolve Godot on PATH or configure its executable path. For example, run `godot --headless --path "<isolated-project>" --script "<absolute-scratch-probe.gd>"`, using native paths appropriate to the host.'),
        ('rename to `OFF`, `ENG`.', 'rename the constant to a neutral name such as `ExampleProbeScript`.'),
    ],
    'codebase-assessment/references/subsystem-assessment-and-doc-set.md': [
        ('SPAN', 'A mode of `codebase-assessment` with its own verb:', 'left exactly as found.', 'Document how a subsystem works and which improvements are justified. Write notes only in the authorized folder; leave source and unrelated files unchanged.'),
        ('The tree must be identical at the end — a probe you forgot to delete is a failed receipt.', 'Source and unrelated files must remain unchanged; requested notes are the explicit write exception.'),
        ('SPAN', 'Probes are `SceneTree` scripts', 'writes nowhere.', 'Write probes in authorized scratch space. Use fresh reads or targeted patches for edits. Resolve Godot from PATH or ask for its location; repository helpers are optional. Pass an explicit native absolute path to the probe.'),
        ('SPAN', 'What to measure, in priority order:', 'the per-frame cost of the queries a renderer makes.', 'Choose measures from the subsystem invariants. For example, compare aggregate job counts and verify conservation across several inputs.'),
        ('SPAN', '- **Ship a "what is *not* wrong, measured" section.**', 'separate things that invent gameplay (surface as a design question) from things that do not.', '- Report measured costs against their actual budget. Name unnecessary frameworks and separate new design decisions from implementation improvements.'),
        ('SPAN', 'If the project already has an adjacent notes folder', 'question beat one folder that owns both and gets read by neither.', 'Add reciprocal pointers to related notes only when both documents are within the authorized write scope.'),
        ('See pitfall 59.', 'See pitfall 59 in [the main skill](../SKILL.md).'),
        ('SPAN', "Numbered notes in the project's agent-docs folder, each readable on its own:", '| `070-method.md` | Every command, every probe, and what is measured vs read vs inferred |', '''Fictional layout for an authorized notes folder, with each document readable on its own:

| File | Contents |
| --- | --- |
| `README.md` | Scope, contents and headline findings |
| `01-inventory.md` | Files, roles and data flow |
| `02-operation.md` | Execution walkthrough and properties to preserve |
| `03-findings.md` | Defects by severity and evidence type |
| `04-recommendations.md` | Improvements, costs and design decisions |
| `05-method.md` | Commands, probes and evidence boundaries |'''),
        ('Three things make this deliverable work, and they are the whole difference from a prose review:', 'Two practices make the deliverable actionable:'),
    ],
    'codebase-assessment/references/test-suite-rules-verification.md': [
        ('SPAN', 'The mode where the authoritative document', 'with no edits to existing files.', 'Audit tests against a governing specification; write only to an authorized folder.'),
        ('SPAN', 'The tell in the ask:', 'be based on the rules doc".', 'Treat the governing specification as normative, rather than assuming the implementation or test assertions are authoritative.'),
        ('SPAN', '- **A shared helper encodes one wrong assumption.**', 'faster than any amount of reading.', '- A fictional shared fixture may set the wrong status for several tests; check and isolate that assumption. Independently, a stock transfer may lose one unit: verify conservation before and after the operation.'),
        ('SPAN', '- **A test can pass for the wrong reason.**', 'see the property does hold.', '- A fictional validator may reject malformed input before reaching the intended business rule. Assert the distinct reason code and verify the fixture reaches the intended rule.'),
        ('SPAN', 'A follow-up round —', 'Four traps, all of which produce a confident wrong answer:', 'For follow-up validation, rerun probes and re-anchor citations against the current snapshot.'),
        ('SPAN', '1. **Identical totals are not identical results.**', 'pre-existing, so the user does not read it as a response to your findings.', '1. Equal failure counts can hide different tests. Compare names and list newly failing, newly passing and still failing tests.\n2. Compare the present tree with a saved snapshot, not merely HEAD. Timestamps are hints, not proof.'),
        ('SPAN', '- **GDScript `:=` cannot infer from an untyped expression.**', 'logic error in the output.', '- GDScript inference from an untyped list element may fail; annotate the result explicitly.'),
        ('The two recurring shapes:\n\n- A fictional shared fixture may set the wrong status for several tests; check and isolate that assumption. Independently, a stock transfer may lose one unit: verify conservation before and after the operation.', 'These failure shapes can occur independently:\n\n- A fictional shared fixture may set the wrong status for several tests; check and isolate that assumption.\n- A stock transfer may lose one unit: verify conservation before and after the operation.'),
        ('SPAN', '- **Probes written inside the repo generate `.uid` siblings.**', 'with `git status` that nothing landed outside it.', '- **Godot probes can generate `.uid` siblings.** Use an approved scratch checkout for probes and generated sidecars unless the user specifically authorizes those artifacts in the deliverable. Verify the review tree remains unchanged.'),
    ],
    'codebase-assessment/references/version-and-lifecycle-verification.md': [
        ('SPAN', '```bash\ncurl -s "https://api.nuget.org/v3-flatcontainer/scrutor/index.json"', '```', '''Use a script that checks the HTTP response and JSON shape, filters prereleases, and explicitly reports when no stable versions exist. Treat transport and HTTP failures as errors rather than an empty result.'''),
        ('SPAN', '- **Platform-support claims**', 'This is how you avoid shipping the mirror-image error in either direction — calling a portable primitive Windows-only, *and* calling a Windows-only one portable. Do the check before a platform claim goes into a doc, a code comment, or a recommended-package note.', '- **Platform-support claims:** check official documentation and platform-specific implementation at the release tag or commit matching the tested runtime. Do not infer platform support from the current `main` branch.'),
        ('LSTS/STSI', 'LTS/STS'),
        ('SPAN', 'Do not write a family-wide version for a TFM.', 'A snippet with an unconditional group while the prose says "condition per TFM" is a real defect, and reviewers catch it.', '''Do not assume every package in a family has the same version. In a fictional example, `Example.Core` may have a stable release `2.0.1` while `Example.Logging` has `2.0.3`. Requery each real package and verify its supported target frameworks. Package versions are not runtime servicing numbers. For multi-targeted projects, use conditional pins when the verified compatibility requirements differ by target framework.'''),
        ('TFM → `Microsoft.Extensions.*` version pinning is a silent correctness trap: net9/net10 targeting with `8.0.0` compiles but ships stale behavior. Cross-reference every TFM against its package version.', 'A package version may compile for a target yet fail the project’s support or compatibility requirements. Verify each pin against each target framework and its documented support policy.'),
        ('A family-wide version for a TFM ("net8 → 8.0.31") is almost always wrong: patch numbers differ per package, and a package version is not the runtime servicing number.', 'Family-wide version assumptions can be wrong: patch numbers differ per package, and package versions are not runtime servicing numbers.'),
    ],
    'codebase-assessment/references/weighted-progress-measurement.md': [
        ('SPAN', 'Cite the requirement IDs in the output.', '"when the bots work" is not.', 'Cite requirement IDs; for example, `REQ-042` might require exporting a complete report.'),
        ('SPAN', 'Worked example for a feature with a hard architectural constraint:', 'layout work already de-risked orientation |', '''Fictional example:

| Component | Weight | Reason |
|---|---:|---|
| Domain | 30% | Shared foundation |
| Processing | 35% | Critical behavior |
| Integration | 15% | External boundary |
| Interface | 20% | User access |'''),
        ('4. **Freshness: snapshot, then diff**', '## 4. Freshness: snapshot, then diff'),
        ('SPAN', 'Render an HTML widget and show it with a `::preview` directive.', 'flush-left with no centring wrapper so the frame measures its content correctly.', '''Use a portable Markdown table by default, or standalone HTML when appropriate. Use `::preview` and host-specific CSS variables only when supported by the host. Include the headline, weights and rationale, one tile or row per actual scored component, progress since the prior snapshot, and open work.'''),
        ('Ask where to write, or take the default and say so. The shape that works:', 'Ask for an authorized folder if none is specified. A possible artifact layout:'),
        ('SPAN', '- **Pick a folder the user is comfortable with you writing in, and stay inside it.**', 'later reader does not mistake it for project documentation.', '- **Stay inside the folder authorized by the current user.**'),
        ('SPAN', 'Distinguish sub-components that are not independently deliverable.', 'a UI that renders but cannot be clicked is two components, not one.', 'An adapter that cannot be delivered separately may be scored within its parent; separately score UI display and controls when their progress diverges.'),
        ('SPAN', '**A held finding can escalate because of what got fixed around it.**', 'say what the code should be. Report the change in *character* explicitly, and say whose\nreasoning was right, since "the docs were the sloppy ones" is itself the useful finding.', 'A documentation correction does not close an implementation finding. Reassess the code and keep the finding open until evidence shows it is fixed.'),
        ('SPAN', '**Always check whether existing tests would discriminate the fix.**', 'rather than trusting the green.', 'Check whether tests discriminate the fix: compare a derived `current_assignee()` against an independently computed expectation rather than itself.'),
        ('SPAN', '**Check whether the accompanying test is a discriminator.**', 'is what tells the user whether the rest of the defects can be trusted.', 'Check that the accompanying test fails on the old algorithm and passes on the corrected one; a derived accessor alone can reanchor silently.'),
        ('SPAN', '**Latent defects have a recognisable shape.**', '"this was fixed".', 'A batch iterator may skip a record only for particular input orders. Exercise varied orderings and report evidence that the defect was reachable and removed.'),
        ('SPAN', '**Persistent open items need a deliberate pass.**', 'The user decides whether to schedule a pass.', 'Use issue history to identify persistent patterns and propose a focused pass; the user decides whether to schedule it.'),
    ],
}
