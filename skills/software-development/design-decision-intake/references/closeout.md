# Close-out of a design forge topic

classification: [ATTN-PUBLIC]

Order used once the owner has accepted every round (all on the forge branch, in its worktree,
then one merge to `main`):

1. **Record the sign-off** as a final round (approvals of any `P<round>-x` choices, owner
   additions) and mark each delegated round's heading "accepted in R<n>-x".
2. **Draft requirements** in an ignored area using the repository’s requirements tier. Derive themes and page counts from the accepted scope; assign one owning page per topic to prevent duplication.
3. **While they run, write the critical tiers yourself:**
   - the repository’s decisions tier index plus one page of fundamental decisions `D-001…`, each one
     sentence of decision plus *Why*; group by the accepted scope.
   - Any last researched fact (e.g. sources behind names) into the ground truth.
   - Move durable lessons into the repository’s designated lessons area, grouping related guidance by subject.
   - Horizon: deferred items with what is needed to start (e.g. first prototype scope with the
     choices left open; open research questions, each with what it would change).
   - Chronicle entry: opened/closed dates and commit, sign-off message, where facts, lessons and
     deferred items went, local material left in `.ref/`, commit range; update its index.
   Commit and push this as part 1.
4. **Review the drafts**: headers, prefixes, no forge/round references, no excluded topics, every round decision placed (check the drafters' "could not place" lists
   against the decisions file), ground-truth links resolve; write the tier index.
5. **Preserve accepted decisions and supporting evidence** in the project’s archival area or cite their pre-deletion commit.
6. **Audit every requirement against the decisions** before close-out. See the audit below.
7. **Update the documentation index** to reflect pages added or removed at close-out.
8. **Delete the forge topic folder**, remove its row from the forge index, run the link check,
   commit, merge the forge branch into `main` with a merge commit through a temporary `main`
   worktree, push, delete the forge branch locally and remotely, remove the forge worktree.
   When a horizon item is later commenced as a forge topic, fix any chronicle or lore link that
   pointed at the horizon file.

## Requirements audit

1. Fan out one read-only audit run per group of three or four pages. Each reads all relevant pages
   (for cross-page conflicts) and the decisions file, and classifies **every** requirement ID:
   OK (with decision ID) / CONFLICT (quote both sides) / UNSUPPORTED (adds a rule or number no
   decision has) / IMPRECISE (wording shifts the meaning) / DUPLICATE (other ID). It also lists
   MISSING decisions and checks naming, exclusions, links and stray forge/round IDs. Output: a
   report with a table per ID and exact proposed fixes. Tell it which superseded rows to read by
   their latest amendment, and that OPEN design-statement items are not authority.
2. Resolve conflicts against the authority, distinguishing player-facing rules from relationships between other entities. Escalate genuine decision conflicts to the owner.
3. Run one editor over all pages with the audits, your resolutions (exact replacement text) and
   the owning-page table: keep each duplicate on its owning page, merging any extra detail into
   it; replace the other copy with an ID-less pointer only where the reader needs the thread; do
   not renumber.
4. If renumbering is required, use a configured tool or a reviewed ID map; verify all IDs and links using the available checker or manually.
5. Review the diff, run the link check, merge through a `main` worktree.
