# Pitfalls 27, 28, 30, 38, 40-46, 48, 52, 55: spec-conformance traps

classification: [ATTN-PUBLIC]

## Pitfalls: spec conformance

27. **When triaging a failure, the spec outranks both neighbours.** A test and an implementation agreeing with each other proves nothing — both can contradict the authoritative document, and the agreement just makes the bug look intentional. Cite the spec section in the report, not the sibling test.

28. **A reserved word used as an identifier can parse in one scope and fail in another.** A function no test reaches can hold a defect the suite structurally cannot see, and "it compiled at the one call site I read" is not evidence. Grep for the keyword across the file; report it as *latent*, listed apart from real failures.

30. **A stub whose docstring describes behaviour it does not implement is a finding, even with no red test.** A function returning an empty collection under a comment explaining the real mechanism passes every assertion that only exercises the empty case. When reading an in-flight tree, diff each docstring's claim against its body — the gap between them is the most actionable thing you can hand back.

38. **An out-of-domain sentinel is a defect even where the type system tolerates it.** Using a real value from the value domain to mean "no value" (an index equal to the array length standing in for "no seat") works until something indexes with it. Look for it specifically in a state machine's loop-termination condition, where the natural fix is to count events rather than compare positions — a positional condition is only correct when the terminator is guaranteed to be the same seat that started.

40. **In a spec-conformance audit, a fully green suite is the first finding and must
   be reconciled defect by defect.** Name the specific assertion in the test file
   that let each defect through (a threshold assertion satisfied by a broken
   derivation; a mode no test drives past its first hand; a rule no test asserts
   against). Without that reconciliation the report reads as a contradiction of
   the implementer's own build, and the reader discounts both.

41. **A state machine that drains its own advance loop makes every human-input window
   the spec opens unreachable.** Diff the spec's "may be raised / may be challenged at
   any point" clauses against the phases that are actually observable as decision
   points from outside. A phase reachable only inside the loop is not a window.

42. **A cumulative threshold reused as a per-event trigger makes the mode unwinnable.**
   When a spec has both an "immediately fails if…" clause and an "is successful only
   if…" clause, they are different predicates over different quantities; collapsing
   them means success is unreachable and the round type can only ever cost its stake.
   Read the two clauses as two functions before reading the implementation.

43. **Verify the caller passes the argument the rules-layer function was written to
   accept.** A correct `teenank(turup_setting_team: int)` invoked as `teenank(-1)` is
   a one-token defect that no type checker catches and no test of the function itself
   catches — the function is correct and the orchestration is not. Attribute the
   finding to the orchestrator and say so in the report; it is what makes a long
   defect list feel tractable.

44. **A guard on a state machine that names the wrong boundary inverts the spec's
   intent.** When the spec both *opens* a window ("may be challenged even after
   the last hand") and *closes* one ("before the debt transaction is made"), a
   guard that checks only the two phases it happens to know about closes neither:
   the opened window stays unreachable because the loop drains past it, and every
   phase *after* the boundary accepts the action too — including a terminal state,
   where it rewrites a result the spec has already settled. Both halves need fixing
   and neither alone is correct; report them as one defect with two halves.

45. **A correct verifier for an event nothing can produce is an unreachable
   subsystem, and it usually signals a contradiction between two project
   documents.** If the rules make an illegal act a defined, penalised game
   situation while an architecture document requires the engine to refuse illegal
   actions, both cannot hold — and the refusal is invisible until you count
   production attempts. Sweep for it: attempt the forbidden act across a full
   run and report accepted-vs-refused. Then raise it as a *decision* (accept and
   flag / add an explicit variant action / accept the narrowing as a documented
   rules change), because resolving it means editing the architecture document,
   not just the code.

46. **A reachability check that tests the wrong adjacent field disables a feature
   entirely.** Comparing a *result* field to identify whose turn it is — the seat
   that already did the thing rather than the seat that currently holds the right
   — reads correct and is wrong for the whole round, because the result field is
   unset exactly when the check matters. When a field name is a near-neighbour of
   another (`turup_setter_seat` vs the pass holder, `dealer` vs `caller`), list
   the fields a spec-mandated decision needs and check each is present *in the
   view the UI reads*. A field the projection does not carry makes the
   corresponding requirement unimplementable no matter what the UI does — and that
   is a projection gap, not a UI gap, so route it there.

48. **A failing suite has more than one cause, and the buckets need opposite fixes.**
   Partition failures into test-side (wrong assumption in the test, engine right) and
   engine-side (real defect) before proposing anything. Many failures sharing one
   symptom is usually one bad test helper — prove it by writing the corrected
   helper in a probe and re-running — while a resource the spec says must be
   returned and the code discards shows up as several unrelated-looking downstream
   failures plus one conservation number that localises it. State which failures are
   independent of the big one, because that is what proves the engine defect is real
   rather than a second symptom of the test bug.

52. **An operator chosen for the exceptional case becomes a constant for the common one.**
    Deriving subject A's outcome from subject B's, `a == b and x` is correct only when A
    and B are usually the *same*; where the spec makes them usually different, the
    conjunction is false almost always and silently pins one side of the outcome, so the
    whole downstream chain (scoring, state rotation, win condition) degenerates into a
    fixed schedule. Read the spec for the normal relationship between the two, not the
    exceptional one, and write the conditional that expresses it. The tell is a derived
    value that never varies across a long simulated run while its inputs do.

55. **A feature that is always refused is indistinguishable from a feature the rules
    forbid — so prove reachability before believing either.** A guard whose body raises
    (a typed-parameter mismatch against an untyped argument, say) returns the same
    "refused" result as a guard that evaluated the condition and said no, so the whole
    situation is unreachable while reading as a legitimate rules decision. When a
    spec-mandated situation never appears in a full run, inspect the refusal *reason* and
    the guard's own parameter types before accepting the rules-based explanation; the UI
    hides a button for the same reason, which makes the cause doubly invisible.
