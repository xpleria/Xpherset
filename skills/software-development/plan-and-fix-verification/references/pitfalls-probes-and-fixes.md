# Pitfalls 21-26, 33-36, 39, 47, 49-51, 53, 54: probes, fix verification and test discrimination

classification: [ATTN-PUBLIC]

## Pitfalls: probes and fixes

21. **Never hand over a suggested fix you have not run against your own probe.** A snippet can
    read as the obvious remedy and still fail the exact scenario you diagnosed — e.g. answering
    "shutdown hangs" with `Cancel(); await task;` keeps the final `await` unbounded and deadlocks
    against the very provider that ignores cancellation. If a fix would make your failing probe
    pass, say so and show the probe going green; if you did not, present it as a starting point,
    not a fix. Being corrected here is cheap; shipping the snippet is not.

22. **A fix that satisfies every existing test can still be a regression — read what the tests
    do not assert.** The common shape is a test whose fixture returns promptly, so it passes
    against both the broken and the fixed code. When reviewing someone else's fix, ask what
    fixture would have to change for the test to fail; if the answer is "none", the test is not
    a discriminator and the property is unverified. Report it as unverified rather than fixed.

23. **A changelog line describing a mechanism is checkable against the source — verify it.**
    Claims like "file I/O methods now use async `System.IO` APIs" are greppable. When a
    reporter states they corrected a stale doc line, open the file and confirm; doc/code drift
    on a consumer-facing migration note is the highest-cost kind, because the consumer reads it
    to decide what to change.

24. **Reverting a fix to test a claim can fail to compile, and that is a result, not a dead
    end.** Analyzers promoted to errors (`VSTHRD003`, `CA2007`) often make the naive revert
    illegal. A compile failure at the revert site still tells you the guardrail is real — report
    that, then add a local `#pragma` purely to get the behavioural revert to compile, run it,
    and restore. Confirm restoration by grepping for a marker unique to the fixed version
    before declaring the tree clean.

25. **In a read-only inspection, running the tests is allowed and fixing the bug is not.** Run tests only when authorized; use an isolated copy if they can write generated, tracked, or other protected files, so "do not modify any files" is a reason to run it, not a reason to work blind from the source. The inverse is absolute: a one-line defect you are certain about is the *deliverable* of the inspection, and repairing it destroys both the evidence and the clean-tree receipt you just took. **This applies when the ask is a verdict.** When the ask is a progress measurement on a tree that is actively being written, do not run the suite — see the "how far along" subsection above.

26. **A test asserting on a derived flag instead of the underlying state is not a discriminator.** The shape is a test that reads a boolean the implementation sets rather than the value the boolean stands for — it passes against the broken model, so a red suite elsewhere can coexist with a whole unreachable code path. Ask what would have to change for the test to fail; if the answer is "the seat is wrong and the test never checks the seat", say the property is unverified and point at the assertion.

33. **A test that asserts on a derived accessor cannot tell you its own derivation is wrong.** The same shape as pitfall 26, one level up: assertions written against `state.caller_seat()` rather than the seat pass whether the Caller derivation is right or wrong. So the fix turns the suite green *and* silently re-anchors the test to the corrected model, which looks like closure. Whenever you hand back a fix to a held finding, name the assertions that will keep passing either way so the reader knows the green is not evidence.

34. **A defect of the same class sitting next to the one you were asked about belongs in the report, labelled as adjacent.** Impact analyses surface the requested class by grepping, and the same grep usually turns up a second instance in a different layer — a UI label table or layout constant carrying the identical left/right confusion. List it in its own bucket, one or two lines, and do not fold it into the requested fix's scope; the user decides whether it rides along.

35. **Do not derive the corrected behaviour from the diff's own prose.** An impact analysis of a doc change is only as good as its re-derivation from the authoritative spec; the diff author and the doc author are the same person, and a confident restatement of the wrong premise is the most expensive thing you can hand back. Cite the rules section that settles it.

36. **Unverified is not clean.** When the deliverable is a progress figure and the suite was deliberately not run, the unexercised volume is part of the finding — name it in lines and files, and as the largest open risk once two rounds have gone unproved. A percentage plus "untested" reads as reassurance; the user is entitled to know the size of the blind spot.

39. **A probe that reports a defect in a small, pure, heavily unit-tested function is
   usually the probe's own fixture.** Before believing it, check that the subject
   actually holds the value under test and that you are not reading a counter after
   the setup routine that resets it has run — a correct "is it in the hand?" guard
   reports a defect for a card that was never held. Re-run with a corrected fixture,
   then record the area in a "ruled out" table with the cleared output. Two false
   positives cleared this way is evidence the remaining findings are sound, and the
   user needs to know which areas were checked rather than skipped.

47. **Probe drivers fail silently when the system under test has no automated
   actors, and when their stop condition fires on the wrong iteration.** Two
   distinct harness traps that both produce confident nonsense: seeding every seat
   as human means the driver that advances the machine has nothing to advance, and
   a loop that stops on a hand counter reports the wrong hand as "the last one".
   Both surfaced as findings that were wrong. After any surprising result, ask
   whether the harness could produce it — a surprising value in a well-tested
   system is more often the fixture than the code.

49. **A passing test can pass for the wrong reason, and an early return makes it
   vacuous.** An action submitted as illegal may be refused by a phase guard before
   the rules are consulted, so the test proves the guard rather than the named rule —
   read the refusal *reason* (`invalid` vs `refused`), not the boolean. A single
   `if x != null:` around the only assertion is the same defect in disguise: it cannot
   fail, and it usually guards a real guarantee (a non-privileged actor, a single
   entry point). Check reachability across seeds before calling it vacuous, though —
   an early return that never fires is latent, not live.

50. **A re-validation round is a re-run of the probes plus a re-anchor of the citations,
    not a re-read of the report.** Three traps produce a confident wrong answer:
    identical pass/fail *totals* can hide an entirely different set of failures (diff the
    test names, and report newly-failing / newly-passing / still-failing as three lists);
    `git diff` against HEAD describes a branch's whole uncommitted working state, which is
    usually work predating your findings rather than a response to them (use file mtimes
    to establish what actually moved); and every `file:line` rots the moment the file
    changes, so a still-real defect cited at a stale line reads as a fixed one. Confirm
    the defect *site* is unchanged before calling a finding still open.

51. **An empty result from a parsing helper is a broken path far more often than a clean
    result.** Quoting and path separators differ between the shell and a code-execution
    kernel, so a `cat` that reads nothing makes every downstream set comparison
    vacuously empty and reports "nothing changed" with total confidence. Assert the input
    was actually read before believing an empty diff, and cross-check against the
    per-script tallies the runner prints — they must sum to the headline total.

53. **Fixing the cause a report names does not close the finding.** See the numbered step in
    "Fixing a reviewer's defect list": re-run the report's own reproduction. A suite that
    was green before the fix and green after it is not evidence the finding closed.

54. **A test that reads an expected value after the call that mutates it asserts nothing.**
    `call(); assert_eq(state.field, before - delta)` computes `before` from the *already
    mutated* state, so it passes for any mutation that changes nothing at all — the same
    false green as an early return around the assertion. Capture every operand the expected
    value depends on *before* the call. When an assertion fails with a value equal to
    "nothing changed at all", suspect this before suspecting the code.
