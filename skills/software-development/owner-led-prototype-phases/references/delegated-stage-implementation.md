# Delegated stage implementation (orchestrating subagents on one checkout)

classification: [ATTN-PUBLIC]

Use this when the owner asks you to implement a planned stage or phase "using sub agents".
You orchestrate, and children do the edits. The children share one working tree, so most of
the failures here come from collisions, not from the code itself.

## Procedure

1. **Confirm branch and HEAD before anything else.** Run `git status -sb`, `git fetch --all`,
   and for each candidate branch `git log -1` plus `git rev-list --left-right --count main...<b>`.
   The right branch is the one carrying the last accepted stage commit, which is not
   necessarily the one named for the work. Report HEAD == origin, and report any uncommitted
   owner edits. Preserve those edits and tell every child not to touch them.
2. **Pin the child model in config, not per call.** `delegate_task` has no model argument.
   Check `delegation.model` / `delegation.provider` in the Hermes `config.yaml`. If they
   differ from what the owner asked for, set them there before you spawn.
3. **Read the stage's plan, progress, open questions and defects files.** If open questions
   change the scope (add or remove work, touch the rules), batch them into ONE `clarify` call
   before spawning. For each question give the decision, the context, the options with their
   project impact, and a recommendation. The answers then go into the children's context as
   owner decisions with the date.
4. **Record a suite baseline yourself** (the full runner, with its Totals block) before any
   child edits. Without it, a red run later cannot be attributed to anyone. The full suite
   takes minutes, so run it as a background process and use the time to write the child
   contexts.
5. **Partition children by file ownership.** Each context lists its owned files and the
   files that are off-limits because another child owns them. Docs/decisions/comments, new
   tests, and per-screen-group UI work partition cleanly. Shared single-entry files (a style
   module, a theme) belong to nobody in a parallel wave: a child that lacks something there
   uses the nearest existing item and reports the gap.
6. **Run waves, not one big batch.** A structural refactor (splitting large scripts) and the
   final docs-match-code pass run in a later wave, after the test-writing and UI waves land.
   A refactor running while another child writes tests makes that child's runs fail for
   reasons unrelated to its own work.
7. **Children run focused tests only.** Use the direct GUT runner with `-gselect`, plus a
   parse check per edited file. At most one designated child runs the full suite, at its very
   end. Godot's `--import` in the wrapper is a shared side effect.
8. **Steer running children when a new parallel child enters their area.** Example: tell the
   test child that UI scripts are now in flight, so any unrelated UI test failures it sees are
   reported as in-flight work, not fixed in production code.
9. **Gates stay with the owner.** Children never commit, push or deploy. Device review,
   commit, and the next stage are separate approvals.
10. **Verify every child self-report.** Read the diff, re-run the focused tests and then the
    full suite yourself, and compare the script count against the baseline plus the files
    added. A child's "tests pass" is a claim, not evidence. Also check:
    - `git status` for stray probes the child said it deleted.
    - Any file-mutation-verifier warning attached to the result.
    - Old symbol names, grepped to confirm a refactor left no old calls behind.
    - Re-read every number against its unit: one child reported a frame diff against an "8%
      threshold" when the threshold was 8/255 per channel.
    - Run any "not re-checked" item yourself before marking it fixed (for example a
      `--verbose` orphan run).
    - After a child deploys, fetch the served `index.pck` with a cache-busting query and
      compare its SHA-256 with the local export yourself before telling the owner to test.
    - If a child reports converting line endings, run `git diff --stat` on those files. With
      `core.autocrlf=true` a whole-file LF/CRLF flip normalises on commit and the stat shows
      only real edits; a stat counting every line means the commit would carry it.
11. **Review owner-facing drafts a child wrote before presenting them.** Rules wording, decision
    records and option lists written by a cheaper model often state the same rule in three
    places, or cross-reference a section that does not contain what is cited. Read the
    surrounding sections, then present the child's draft and a tightened version as separate
    options, with your recommendation. Likewise, check a research child's one-line summary of an
    item against the item text it wrote before relaying it: a summary can claim a consequence
    ("flips the dealer rotation") that the written item and the rules both contradict.

## Before/after screenshot children

- Each visual child captures its BEFORE set before its first edit. When two visual children run
  in parallel, one child's edit can land between the other's BEFORE and AFTER, so a change shows
  up in the wrong group's sheet. Prevent this by ordering: start the captures before any visual
  edit lands. Otherwise require each child to report which visible differences come from files
  it did not own.
- Use the same seed, the same steps and the same size matrix for BEFORE and AFTER. Have the child
  report the per-state pixel diff as well as the sheets. If the child keeps every label at its
  old size, "pixel-identical" is the honest result, and you must tell the owner which screens
  show no visible change.
- Re-capture one state twice on the same tree to learn its run-to-run noise (animated states
  such as a shuffle differ by about 0.5% on their own) before reading a refactor's diff as a
  regression.
- Check a few sheets with vision yourself, then send all of them as `MEDIA:` lines. Report
  separately what was not captured.
- For motion (shuffle, cut, slide), capture each phase as its own labelled frame (lift peak,
  mid-slide, settled), never one mid-animation frame. A single frame blends two phases, so it can
  make a correct direction look wrong to the owner, or a wrong one look right. The owner's device
  run is the authority; when it disagrees with a sheet, trust the device and stop any rework.
- Before reworking an animation the owner calls wrong, restate their spec phase by phase in the
  acting seat's own frame, and name the ONE phase to change. "Toward the centre" applied to the
  whole motion, instead of to the single away-from-the-actor phase, rebuilt what already worked.

## Commit and push by a child (only after explicit owner authorisation)

1. In the child's context, list the files that must NOT be committed: the owner's own pending
   edits, and any ground-truth or rules change still under owner wording review. Partial
   approval of a batch is normal. The authorised remainder ships, and the unreviewed file stays
   modified and unstaged.
2. Stage with `git add -A`, then `git restore --staged <excluded...>`. That command only unstages,
   so it does not conflict with the no-restore rule. Check `git diff --cached --stat` for
   scratch PNGs and probes.
3. Have the child write the same-session tracker updates first: new acceptances, deploy
   evidence, re-checked defects.
4. Leave off the project's "verified" commit prefix until the owner has done the device review.
   Authorisation to commit is not acceptance.
5. Push without force. Afterwards, verify for yourself that `git rev-parse HEAD
   origin/<branch>` match and that only the excluded files remain modified.
6. Before the commit, run one docs-consistency child:
   - grep for 'awaiting review', 'uncommitted', 'working tree' and 'pending' in the forge and
     decision files, and fix the stale ones;
   - add new test files to the testing docs only if those docs keep an inventory;
   - correct test comments that describe superseded behaviour;
   - check that every new script has its `.uid` and that no throwaway files remain;
   - run the full suite and a link check;
   - draft the commit message to a scratch file.
   Then grep for owner rulings that the docs still list as undecided: children only see the
   rulings you pass them.
7. Asked "is the stage done / are the docs aligned?", audit before answering. Check that the
   plan, progress, open-questions and defects files and the lore reflect the commit and today's
   rulings. Dispatch a forge+lore alignment child for the gaps, and answer the stage question
   by naming the remaining gate.

## Child context checklist

- Repo path, branch, and HEAD; "never checkout/restore/reset/stash/clean; do not commit".
- The pre-existing uncommitted files not to touch.
- Shell facts: git-bash, native forward-slash paths, the scratch dir, and never `/tmp` for the
  engine binary.
- The approval gate: a child cannot surface an approval prompt, so a command that smart
  approval escalates (heredocs, `python -c`, `bash -c`, an edit chained with a run) is
  auto-denied, and the child reports it as "user denied". It was not the owner. Tell children to
  make every edit, temporary mutations included, with the patch/write_file tools after a
  read_file backup, to run Godot as a plain separate command, and to report any blocked command
  verbatim and carry on. When a child pauses on such a denial, re-dispatch with these
  instructions; never tell the owner they denied something.
- When two parallel children would each deploy, let only one deploy (or neither) and do one
  combined deploy after both land, so the owner reviews a single build.
- When you stop a child mid-run, check its leftovers yourself before reporting: diff of the
  production files it touched, any TEMP/mutation marker, stray probes, and the served build hash.
- Children sometimes write to a wrong-drive twin of the repo path (`<HOME>/<repo path>` for
  `<drive>:/<repo path>`), and their `rm -rf` cleanup is auto-denied. Clean it up from the main session
  with a targeted `rm <file>` plus an `rmdir` chain, never `rm -rf`, after a `find` shows it
  holds only the stray file.
- When the owner's newer message changes a decision a running child is implementing (even one
  they answered "Alright" to a moment earlier), the latest message wins. Steer the child at once
  with the ruling quoted verbatim, tell it to remove the superseded work and its tests, and have
  it record the reversal in the decision file. If the child finishes before the steer lands,
  dispatch a follow-up child.
- When relaying an owner ruling with a gap, put your reading in the child's context as an
  *interpretation to flag*, separate from the verbatim quote. The decision record must not
  attribute your reading to the owner. List it for confirmation in the report.
- The docs to read first (AGENTS.md conventions, the plan and defects files).
- The owner decisions, verbatim in meaning, with the date.
- The owned files, the off-limits files, and a concurrency note naming the other children's
  areas. If several children each need to change one shared index, none of them edits it. Each
  reports its replacement row, and you apply all the rows in one edit at the end.
- A unique name for each child's scratch script (include the topic and the date). If a child's
  write_file is refused because the name exists, it may run someone else's script and report
  that result as its own check.
- The verification commands, and a required report shape: files changed, exact runner
  totals, artifacts with absolute paths, and anything not done.
