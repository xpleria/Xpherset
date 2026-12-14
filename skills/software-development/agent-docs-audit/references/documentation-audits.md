# Documentation audits

classification: [ATTN-PUBLIC]

## Recording a whole-document coherence audit

For a repo-wide documentation audit, create a topic-specific review folder rather than placing unrelated findings in a narrower pacing or rule ledger. Put the scope, authority hierarchy, review status, verification limits, and link to a numbered open-findings ledger in its `README.md`. For each finding, cite the current `path:line`, classify it as contradiction, ambiguity, citation defect, or coverage gap, and record severity, evidence, status, and the next action; keep resolved findings and ruled-out historical text distinct from open items. Verify delegated audit claims against the current source before recording them—subagent summaries are leads, not evidence. Keep normative docs unchanged unless authorized, and distinguish document/link checks from tests or runtime behavior that were not performed.

For audits that span several dated snapshots, preserve each snapshot as historical evidence but scope its claims to the state and checks at that time. Update the current audit index, coverage/findings, progress, and journal on closeout; grep for `pending`, `unverified`, and similar status language and classify each hit as current or explicitly historical. After an independent review, record its verdict and execution limits, source-check each suggestion, and either resolve it or state why it remains non-blocking—do not copy reviewer wording into the status without reconciling it with current evidence.

Things that make these read as analysis rather than a changelog:

- **Ground-truth pointer.** Name the spec/doc the work is measured against.
- **The finding that shaped everything.** Lead with it, not with the file list.
  For example, a retry job sent one notification twice; lead with that finding.
- **Decisions with their reasons,** including the option rejected and why.
- **A status table** separating done from broken.
- **"Things a reviewer must not take on trust."** Name every unverified edit, every
  missing doc, every check not yet run. This is the most valuable section in the
  folder and the one most often omitted.

## Auditing documentation against the tree: check every claim, and add a divergences section

Verify each factual documentation claim against the code, including these common stale claims:

| Claim type | How it goes stale | Check |
| --- | --- | --- |
| Status line ("design only", "nothing implemented") | written once at the start, never revisited | `grep -rn "not implemented\|nothing implemented\|not started" <docs>` |
| Named mechanism | the implementation found a different mechanism that works | grep the symbol the doc names; it must exist |
| `file:line` anchor | any edit above it | re-grep the anchor and confirm it names the same function |
| File/type of a resource | right path, wrong resource class | load it and read what it actually is |
| A **defect or symptom claim** | the defect gets fixed and the page keeps describing the bug | re-walk every defect entry against the code; mark each closed **with the fix and the verification that closed it** |

A defect list is the claim type that rots fastest, because fixing the defect is what makes the document
wrong — and the same pass that fixes one entry usually closes several. Update all three places in one go:
the defect/audit page (closed, with its evidence), the ledger of outstanding work (the entry *deleted*, since
its rule is that an entry goes when the work lands), and the progress log (what landed, and how it was
proved). Two failure modes to watch: a **fixed** defect left reading as open sends the next session to
re-diagnose working code, and a *page of defects with no closure column* cannot express the difference —
so give each entry a state (open / fixed-with-evidence / decided-not-a-defect), and when a finding turns out
to be an owner ruling rather than a bug, say so instead of striking it.

A mechanism claim is the dangerous one: the doc reads as considered design, and the wrong
mechanism in a design document is what a later implementer builds.

**Close out a phased prototype by auditing every acceptance criterion as its own claim.** Read the current scope and implementation; distinguish code present, test coverage, test execution, manual/visual evidence, and owner acceptance. Run the baseline suite, perform literal configuration-change procedures exactly as written, then restore the baseline setting. Before the completion report, run or confirm a full-suite result against the final worktree and retain the runner's actual summary (scripts, tests, passes, assertions, elapsed time where available). If that output was truncated, demoted, or conflicts with a status note, rerun rather than infer counts or repeat stale documentation; report verified execution separately from coverage, visual review, and owner acceptance. Keep configurability and performance as separate verdicts: a successful larger-size run can prove the configuration path works without establishing an acceptable performance ceiling; when budget-setting is deferred, record measured costs and state that they inform a later ceiling decision rather than silently treating the test threshold as owner-approved. If a full run times out, isolate the relevant tests to expose the failing assertion, but report the full-run result as unverified.

For stage closeout, check each acceptance criterion against current implementation and evidence; reconcile stale status, distinguish owner review from test results, and compare current deployable inputs with the verified release. Report whether any production artifact changed and whether deployment or acceptance remains pending.

For an approval-status or documentation-alignment request after a commit, audit the lifecycle tiers against the committed state before answering:

1. **Forge.**
   - The progress file names the commit SHA and subject, not "the next commit".
   - The plan reflects follow-up work and names all remaining gates.
   - Open questions are checked against every ruling given since their `Updated` date.
   - The defects file gains every defect found or fixed in the session, including flaky tests (open, not investigated).
2. **Lore.** Gains the durable lessons, each with a Src and a Check verified at HEAD.
3. **Grep** `working tree|uncommitted|not committed|next commit|awaiting owner` across agent-docs, and list the `Updated` dates older than the session.
4. **Answer** with all remaining gates, their owners and evidence, separating non-blocking backlog. Delegate fixes only if useful, within the repository’s actual ownership boundaries.

For **capability matrices**, derive rows from the scope's named behaviors, not from whatever features happen to be easiest to test. For each row, classify it as shared and exercised, environment-specific, or not applicable with a concrete scope/architecture reason; distinguish a behavior used by both environments with different semantics from genuinely shared implementation. Calculate any percentage from explicitly applicable rows and state the numerator and denominator. For every claim, cite the exact test/assertion or probe that demonstrates it; source tracing explains mechanism, but is not runtime evidence. Record uncovered behaviors as coverage gaps rather than allowing a passing broad suite to imply they are tested.

For **extension-change matrices**, execute each named extension scenario independently using disposable copies of resources where feasible. Hold other inputs constant, verify the modified identifier/resource was loaded, and confirm the observable generated output changed. Record the exact resource/configuration path, output evidence, production files changed (or none), and separate temporary probe/test-fixture changes from production changes. Mark source-traced scenarios as source-traced—not experimentally demonstrated—and avoid claiming general extensibility from one successful case. Do not implement abstractions just to improve matrix scores; preserve environment-specific seams when that is what the architecture actually has.

For manual extensibility criteria, answer each named extension path separately; identify concrete code couplings, and say "not demonstrated" rather than claiming impossible from one observed path. If using a temporary definition/resource as proof, assert that its new identifier was actually loaded and preserve which production paths changed separately from temporary probes before removing them. Do not implement abstractions just to make a manual criterion pass when scope forbids speculative generalization. For an accepted limitation with future implementation, identify the actual phase-scope artifact that should own the work; a review record alone is not an implementation home. If that phase is not scoped or authorized, record the recommended destination as a proposal, but do not create scope or imply approval. When the owner asks only to capture and commit a milestone despite an open defect, treat it as snapshot preservation: document the observation and verified checks, keep the defect open, and do not imply phase acceptance. When the owner explicitly accepts a phase despite unverified gates, record that acceptance as authoritative instead of leaving status pending; map every criterion to evidence and label each as passed, unverified, or accepted with a limitation. Keep unresolved defects open and never describe an unperformed check as passed. In either case, distinguish scope approval, owner acceptance of the phase, and authorization for the next phase; phase acceptance alone does not authorize later work. Reconcile stale status across the decision record, README, plan, progress tracker, and defect page, and point each to the closeout record.

**Do not silently rewrite the sections the divergence affects — add a numbered
divergences section and leave the decisions readable as decisions.** A design doc that
is edited to match the code has lost the record of *why*, which is the part with value.
The shape:

```
## N. Where the implementation departed from this design

**The implementation uses a different resource type.** The design anticipated another type. Reason for the difference: ...
```

Each entry names the affected section, the actual mechanism, and why the original approach did not survive.

**Say which is not verified in the same breath as the status.** A docs pass that
corrects status lines to "implemented" without adding "not confirmed on hardware"
converts an honest unknown into an implied one.

## Design docs that are also plans: a deferred feature needs evidence, not a checklist row

A plan's "deferred" table row reads as covered. It is not, and the gap it hides is
usually the implementation, not the decision. Record, in the feature's own section:

- **what is not there** — identify the missing behavior concretely;
- **what the current behavior therefore is** — explain its consequences;
- **the exact residual work**, so picking it up does not require re-deriving the design.

And mark the plan row as a *partial*, not a tick: a tests step whose whole premise is
"after visual inspection passes" cannot be ticked when no inspection has happened, however
many tests exist.

## Auditing a plan after owner feedback

When the owner asks for another audit after updating a plan, re-read the **current** plan and the directly governing companion documents (owner answers, proposal/open-questions file, README, progress tracker). Do not rely on the previous audit or assume the latest edit fixed every finding.

- Check each prior finding against the exact updated wording, then scan for new contradictions introduced by the update.
- Separate **scope approval from implementation authorization**: an approved scope or progress plan is not permission to edit code. A direction can be settled while execution remains unapproved; unknown parameter ranges may still require code inspection or owner review.
- Audit prerequisite ordering for cycles. If a task listed as pre-authorization requires implementation, visuals, or deployment, record the conflict and ask the owner to resolve the order; do not infer an exemption or begin work.
- Reconcile status claims across plan and progress tracker. If a phase prerequisite is now settled, remove stale “awaiting confirmation” language; if approval itself is still pending, keep that gate explicit.
- When the owner explicitly waives a verification item and gives a scope reason (for example, a prototype UI is not production-bound), record it as **waived by the owner**, preserve the reason, and remove it from the phase's pending gate. Do not describe waived evidence as performed or keep the phase open to enforce a check the owner has declined.
- Check whether an item is genuinely an open question or already answered by owner direction and represented in the plan. Mark answered items resolved at their source instead of leaving the next reader to re-ask them.
- For proposed interactive features, require observable input→output acceptance checks. If the backing capability is not established, explicitly scope a labeled, non-interactive shell and do not count navigation/static content as feature completion.
- Report only remaining discrepancies, prioritized by whether they block approval or implementation. If none remain, say the audit is clean; do not manufacture a finding from a merely unknown implementation detail.

## Answer “are you done?” with a check, not a summary

Verify the applicable claims independently: worktree and commit state, tests, and deployment. Do not claim checks that were not relevant or performed.

Then correct anything earlier in the session that the check contradicted. A verification that
quietly reverses two prior claims is worth more than a clean “yes”, and leaving the earlier
claim standing is how a user keeps trusting a number that was wrong.

**Downgrade every verification claim the moment a later check weakens it — do not let
earlier phrasing survive.** A round that ends "confirmed live" and a later round that
cannot reproduce it are not both accurate: the second result governs, and the report must
say so plainly, including when the weaker evidence was gathered earlier in the same
session. Carrying a stale "verified" forward is how a user ends up debugging a build you
told them was good.

State the confidence level of each claim in the same breath: a hash comparison proves the
live site serves that artefact; a render proves only the surface shown; driving the deployed UI
proves only the input path actually exercised. A main-menu render does not prove a later feature
flow, and reaching a subsequent phase does not prove an intervening result or dialog was displayed.
Capture each required transient state directly. For example, capture a fictional confirmation message while it is visible; if the normal browser is unavailable, an approved isolated browser may be used. Report only what was actually observed, and leave unperformed checks pending.

