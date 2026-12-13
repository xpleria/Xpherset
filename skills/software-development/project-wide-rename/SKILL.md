---
classification: [ATTN-PUBLIC]
name: project-wide-rename
description: "Rename an identifier consistently across code, UI and docs."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [rename, refactor, consistency, grep, git]
---

# Project-wide rename

Carry one name for a thing from the class, through the enum, out to the strings
the user sees, and into the documentation — with nothing left behind.

## When to Use

- The user names something and says to use that name **everywhere**.
- An identifier, enum member, class, file, or user-visible string must change and
  every occurrence has to move with it.
- A rename has already been done once and a synonym survived.

Do NOT use for: renaming a local variable (just edit it), or for a **public
contract** — exported API names, API routes, DB columns, config keys, wire
formats. Those break consumers who are not in this repo; flag them for the user
instead of renaming them.

## Procedure

**1. Inventory before touching anything.** One sweep for every spelling in play,
including the ones you were not told about:

```bash
grep -rniE "old-name|old_name|old name|oldsynonym" \
  .  # inventory all relevant file types; review binary and ignored files separately
```

Expect the count to be larger than the obvious call sites. Prose, doc comments,
test names, doc filenames, and user-facing strings are all in scope; a rename
that updates only the code leaves the documentation lying.

**2. Find the single definition point.** If an enum plus a name/label table
exists, the rename belongs there and everything else should read from it — that
table is what keeps the menu, the title, and the routing from drifting apart. Do
not scatter the new string across call sites.

**3. Move tracked files with `git mv`.** For example, in Godot, move the `.uid` sidecar too only if it exists:

```bash
git mv scripts/old_name.gd scripts/new_name.gd
git mv scripts/old_name.gd.uid scripts/new_name.gd.uid
```

Forgetting a generated sidecar leaves a file the engine still resolves, and the
mismatch surfaces later as an unrelated-looking failure.

**4. Substitute in ordered passes, longest and most specific first** — display
strings and specific phrases before the bare word, or "blue theme" becomes
"blue blue theme". Run it as one scripted pass over the file list rather than
by hand, then **read the result**:

```
display phrases  ->  enum members  ->  class names  ->  bare word  ->  file paths
```

**5. Audit the output.** Bulk substitution reliably produces two kinds of damage:
mangled phrases ("blue, blue-theme"), and doubled words where a phrase rule and
a word rule both fired. Grep for the doubled form and read every changed line in
the user-facing strings — those are the only ones a human will ever see.

**6. Sweep for survivors, then run the suite.** Grep the *old* spelling across
every file type and confirm zero hits outside genuine history (an append-only
changelog records what things were called then). Then the full test suite.

## Pitfalls

- **An old token may be part of the new name.** Searching for `Cache` also matches `CacheStore`. Inspect each hit to distinguish surviving old uses from the new identifier.

- **A bulk pass rewrites prose correctly and grammar badly.** "the old theme"
  becomes "the new theme" (fine) and "a different new theme" where it meant
  "a different palette" (wrong). Fix the handful of awkward results by hand; do not
  re-run the substitution, which will double them.

- **Test function names and doc filenames are part of the rename.** A test called
  `test_the_old_theme_is_visible` is a search index into the behaviour.
  Leave it and the next reader greps for a style name that no longer exists.

- **A rename is the moment to delete stale documentation, not just update it.** An
  "open question" the implementation has already answered is actively misleading
  after a rename — it invites re-litigating a settled decision. Mark it resolved
  and say what settled it.

- **A scripted rewrite can turn a small change into a whole-file diff.** Any
  Python/`sed`-style edit that opens a file in text mode and writes it back emits
  whatever line endings that script produced. Check effective index and worktree endings with `git ls-files --eol`; an explicit `eol=lf` does not imply a CRLF checkout.

  Catch it on **line count and diff size, not by reading the diff** — a small edit reporting thousands of changed lines is an encoding artefact. Check the two sides before
  guessing which ending is right:

  ```bash
  git config core.autocrlf; cat .gitattributes
  git show :path/to/file.gd | tr -cd '\r' | wc -c   # index bytes
  tr -cd '\r' < path/to/file.gd | wc -c              # worktree bytes
  ```

  Do scripted edits as **exact byte replacements** that open the file `'rb'`/`'wb'`,
  assert the anchor string is present, and count its occurrences. A targeted
  replace cannot reflow the rest of the file. Then confirm with `git diff --stat`
  that only your intended lines appear.

- **Respect overwrite guards.** Use a targeted patch or obtain a complete read before replacing a file. Never copy over or delete a target to bypass a refusal.


- **History documents keep the old name; their links do not.** Append-only records (chronicle entries, released changelog sections) say what things were called then: rewrite only link paths that point at renamed files. Record the old -> new mapping once in the authoritative doc (the naming decision and the naming page), so old results, transcripts and logs stay readable. Run the substitution in two passes: path replacements over every file, word replacements over every file except history.

- **Renaming a named family (policies, profiles, releases) also renames its reserved names and its scheme prose.** A scheme like "named after rivers, in order; X and Y reserved" is restated in several places (naming page, decision record, glossary, doc comments, test fixtures that use a reserved name such as `prefix:<reserved-name>`). Grep for the scheme's words and every reserved name, not only the names in use, and rewrite each scheme sentence by hand; a word-level substitution leaves the old reserved list and the old reason behind.

- **Godot: a renamed `class_name` needs the class cache rebuilt.** After `git mv` of a script with a `class_name`, run `godot --headless --path . --import` and check `.godot/global_script_class_cache.cfg` holds the new name and not the old, before running tests; otherwise every script using the new class fails to parse.

- **Do not commit unless asked.** Renames are easy to stage and hard to review;
  report the file list and let the user decide.

- **State the deployment consequence.** The live build still serves the old strings
  until the change is committed, exported, and deployed. Say so explicitly rather
  than leaving the user to find out from a stale page.