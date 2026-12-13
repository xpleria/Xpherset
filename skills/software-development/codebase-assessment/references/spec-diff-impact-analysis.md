# Impact analysis of a spec/doc change, before code is touched

classification: [ATTN-PUBLIC]

Mode: user supplies one or more doc diffs and asks **"which files does this affect?"**
with an explicit instruction not to change anything. Read-only throughout; the output is
an inventory, and the tree must be byte-identical when you finish.

## Order of work

1. `git diff -- <the doc files>` + `git status --short` — the receipt and the actual change.
2. Grep the **authoritative** source for the claim under correction (the rules /
   requirements doc). Cite the section that settles it. Do not take the diff's prose
   as the specification.
3. Grep the code for the *derivation* (the accessor / constant / formula), not just the
   word. A wrong derivation is usually one expression, and every consumer reads it.
4. Grep the **other doc tiers** for the same claim: glossary, requirements, testing.
   They are usually already right, and that is what shrinks the scope.
5. Grep the tests for the derived accessor by name. Every hit is a test that will keep
   passing after the fix and must be named individually with a line number.
6. Check each consumer to see whether the corrected value actually changes *its* value.
   Consumers of the unchanged role may be entirely unaffected — say so, with the reason.
7. Report. Re-run `git status --short` and confirm it matches the receipt.

## Output template

```
## What the change actually is
<one or two lines: the old and new derivation, plus the spec section that settles it,
and whether observable output changes>

## Affected files

### 1. Must change — the defect itself
| File | Why |
|---|---|

### 2. Changes behaviour, no edit needed — review only
| File | Impact |
|---|---|
Enumerate call sites; explain why a consumer needs no edit.

### 3. Tests that will silently re-anchor
| File | Impact |
|---|---|
Give line numbers; a green test alone is not evidence.

### 4. Tests unaffected, and why
| File | Why |
|---|---|
Explain why the consumer is unaffected.

### 5. Adjacent findings — same class, different layer
### 6. Tools and working notes
### 7. Documentation — already consistent, no change

## Net
<summarize the observed impact counts and the evidence-based verdict on the specification>
```

## Worked example: cyclic job router

A router should assign the previous worker in a cycle but selects the next. Fix the role derivation; a consumer reading it changes behavior without needing an edit. A test that obtains its expected value from the same accessor silently reanchors, so assert an independently calculated worker. A consumer passed an explicit worker is unaffected. Separately report a UI label that repeats the incorrect ordering.
