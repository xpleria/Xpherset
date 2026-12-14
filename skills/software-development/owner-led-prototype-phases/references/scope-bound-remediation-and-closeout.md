# Scope-bound remediation and phase closeout

classification: [ATTN-PUBLIC]

## Scope-bound remediation and phase closeout

For an authorized remediation or implementation against an approved scope, use this order:

1. Read the committed scope, referenced decisions, current status, and worktree diff before editing; treat approved criteria as authority, not earlier summaries or the current implementation.
2. Preserve pre-existing work, including untracked probes. Inspect before touching; do not reset, stash, clean, or overwrite unrelated changes. If the needed design choice is unresolved or a fix would alter a criterion, stop only that path and present the exact ambiguity, evidence, and smallest owner decision required. For test-only authorization, edit only the named test scope; first verify fixtures and coordinate mapping if expected output is absent, then stop and request authorization if a production defect appears likely. Add targeted regression tests at the failure seam, then run the focused suite and relevant broader checks; avoid import/generation commands when their side effects are not authorized. For GUT projects whose wrapper runs `--import`, use the direct headless runner when imports are outside scope: `godot --headless --path . -s addons/gut/gut_cmdln.gd -ginclude_subdirs`; verify the reported script/test totals rather than treating a successful process exit as proof the intended suite ran.
3. Keep implementation, verification, visual/performance validation, independent re-audit, and owner acceptance as distinct states. Passing automated tests does not establish rendering quality or phase acceptance. Do not claim checks that were not performed, and do not update acceptance status or decision authority as if remediation changed the scope.
4. Close out with a concise report of changes, exact verification results, limitations, and remaining gates. Keep commits, pushes, deploys, and acceptance as separate explicit authorizations.

**A targeted remediation is not acceptance.** Preserve the approved criteria and status until the authorized reviewer/owner completes the separate gate; otherwise a passing implementation report can silently become a false acceptance record.

Engine-specific test-runner lessons that follow this section in the source skill are not shipped.
