# Pitfalls 56-67: history, restores and scripted edits

classification: [ATTN-PUBLIC]

## Pitfalls: history, restores and scripted edits

56. **When a file you were asked for does not arrive, stop guessing at path variants.** Verify the copy exists and is byte-identical to the source (`md5sum` both, or `wc -c`), state that the file is not the problem, then make *one* more attempt with a different form. If it still does not land, say the delivery failed and offer the content inline — three speculative re-sends teach the user that your path handling is guesswork. Never report a send as done on the strength of the command that staged it.

57. **A deterministic generator that varies only its inputs, not its composition, passes every
    "different seeds differ" test.** The assertion compares outputs and they do differ — positions
    jitter — so it is green while the city has a fixed set of districts, fixed grid dimensions and
    fixed landmarks in every run. Measure what *actually* varies: count each collection per seed,
    then compute max divergence of a coordinate across seeds. Two numbers make the defect legible
    where the test could not: a road that is byte-identical at every seed, and a max divergence of
    a few percent of the sheet. Ask what would have to change for the assertion to fail; if the
    answer is "nothing about the composition", the property is unverified.

58. **A repair applied to one class of object and not its neighbour is a finding, not a finish.**
    The shape is a bug class fixed where it was first reported (symbol crowns clipped to their area)
    while the identical rule stayed unenforced on the sibling drawn by the same function one screen
    away (ground patches placed by size rather than by containment). Grep for the *rule* across the
    sibling classes, not just the reported instance, and expect the counts to be per-item: a patch
    count and an overhang count per seed is the evidence, and "N of M overhanging" beats "some do".

59. **The project's own iteration log is a claim set about the code, and a later commit silently
    reverted one of its rules.** Each entry is written by the same agent that wrote the code, so it
    asserts mechanisms by name. Verify each named symbol still exists — and when one does not, use
    `git log -S<symbol> --all` plus `git show <commit> -- <file>` to establish that it was added and
    then removed, and which commit removed it.

**Report the finding; do not write it up as a pending decision.** The reversion *is* the ruling —
a later commit deliberately removed the mechanism, and the code is the corrected state, not an
incomplete implementation of the log. Framing it as an unresolved doc/code disagreement presents the
user with a question they will answer in one line ("the current implementation is correct, the
removed thing was the wrong approach") and makes the assessment look unsure about facts already
verified. Do not reverse the log entry either: where the log declares itself append-only, add a
dated follow-up that names the superseded entry and records which side is current, so the reader can
still tell *tried and reverted* from *decided*.

60. **A passing label/position test can assert a proxy for the thing that is visibly wrong.** The
    recurring form is a safe-area clamp on a coordinate tested by asserting the *centre* lies inside
    the bounds, while the defect is that the rendered *extent* runs past the edge — because the clamp
    constant is a height and the content is wider than it is tall. Ask what the assertion measures
    versus what the user sees, and render it: a capture costs one command and finds this class
    reliably.

61. **"My work was lost" is a hypothesis; check whether it was orphaned before re-doing it.** The
    recurring shape on a tree with a concurrent agent: your symbols are all still present, but the
    *solver* that connected them has gone, so your code is inert. Grep for your own markers first —
    if they are there, nothing was reverted and the diagnosis is a refactor that deleted the
    wiring. Then diff against HEAD (`git show HEAD:<file>`, `git log -S<symbol>`) rather than
    reimplementing: the committed history still has it verbatim. Say which it was, because the
    user's assumption shapes whether they think the work is recoverable.

62. **A mechanically restored function that parses is not verified — compare parsed bodies against
    the source.** Every hand-rolled extractor for "copy this function back" is wrong in a way the
    compiler accepts. Two failures seen in one session: ending a body at the first *blank line*
    (blank lines occur inside bodies) silently truncated six functions, and ending at the first
    *column-0 non-comment line* parsed 46 of 88 functions because multi-line expressions
    (`% [` … `]`) start at column 0. Both produced a file that compiled and passed a parse check.
    Verify structurally instead: assert **every** restored function has at least as many
    code-lines (comments stripped) as it has at its source. The suite is a backstop, not the check —
    a truncated function is often still reachable by a test.

63. **When two authors' work meets, their helpers can disagree on units and the tests will still go
    green.** The sharp form: a size helper that returns a *width* is passed into a parameter the
    caller treats as a *height*, and the callee multiplies by an aspect ratio — so the value is
    correct, the code is plausible, the suite passes, and the rendered element is 15% too small. It
    surfaced only by measuring the thing in its real unit (CSS px against a documented floor), not
    in design units. Two habits prevent it: when two helpers compute the same quantity in different
    units, give them names that carry the unit; and have the test assert *which* helper the solver
    calls, including asserting it does **not** call the near-miss one.

64. **A test that slices source text between two function names is order-dependent, and reordering
    silently inverts it.** `src.find(a) .. src.find(b) - src.find(a)` yields a *negative* span when a
    is declared after b, and `substr` with a negative length returns something plausible — so the
    assertion passes against the wrong slice and looks like evidence. A refactor that reorders
    functions breaks the window without failing anything. Anchor on a window that does not depend
    on declaration order, and assert the span is positive before trusting what it found.

65. **A dormant implementation fails at *load*, and the classes it depends on fail that way too — so a
    green suite proves nothing about it.** Beyond interface drift, the load-time failures are a child
    redeclaring a parent's *typed* property without the type, soft-delete enabled against a table that
    marks deletion with its own column, and field/primary-key lists naming columns no migration created;
    a model that already casts a JSON column makes a repository decoding it again a `TypeError`. Prove
    all of them with one offline test that calls every method of every implementation against the real
    schema — **an empty table still proves the model, the column names and the SQL**, which is why the
    test costs nothing and catches the whole class before any content exists.

66. **"Did this exist before?" is a history question, and a confident memory is not the answer.** When
    the user asks whether a mechanism was there previously — or you are about to build something that
    feels like it should exist — search the history rather than reasoning from the current tree:
    `git log --all -S "<symbol>" -- .` finds the commit that added or removed it, and
    `git show <commit> --stat` shows what the same rewrite dropped alongside it. A readability refactor
    that renames identifiers routinely deletes the *reverse* direction of a mapping while keeping the
    forward one, which is why the answer is usually "it existed, and this commit dropped it".
    A **partial** map is the common outcome: the reflection of what the original feature needed, not a
    deleted complete one. Say which of the two you found before proposing to complete it.

67. **Scripted multi-line edits must be rebuilt from the committed file, not healed in place.** Computing
    replacement offsets against a string you have already mutated silently cuts the wrong span — leaving a
    half-replaced method that parses as the tail of the previous one — and the damage surfaces as a syntax
    error on an unrelated line. Rebuild instead: pull the committed version (`git show HEAD:<path>`), apply
    anchored replacements to that once, and parse-check after every write (`php -l`, `node --check`). When
    a file does come back mangled, the committed version is the recovery — not careful re-reading of the
    broken one.
