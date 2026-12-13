# Changing shared crew tooling

classification: [ATTN-PUBLIC]

Shared crew tooling and profile copies are live infrastructure. Obtain owner approval before changing them. Local crew scripts and hooks are optional helpers; inspect the actual installation rather than assuming they are shipped.

## Stage and review

1. Stage authorized copies in the installation’s configured scratch location. Delegate only staged changes; prohibit real sends, commits and restarts, and do not read credentials.
2. Review the report for omissions and compare the diff to the approved design. Test all affected suites in isolation, including fixtures covering current data formats and error handling. Check root-profile and named-profile path derivation separately.
3. Check that live files have not changed since staging. Merge genuine lessons from skill copies, resolve conflicts with the responsible owner, and verify all intended copies after installation.
4. For profile settings or model routes, back up each target and use supported configuration tools. Require PyYAML explicitly when parsing YAML. Keep approved baseline routes; re-evaluate candidates when terms change. Research model capabilities, pricing and privacy; smoke-test in an isolated profile and verify claims before filing findings in the coordination tracker.

## Install and verify

Enumerate gateway profiles and hooks from the active installation; use the project map only for project associations. Reconcile both against the approved target list. Back up every target to the configured backup location, install with a reproducible script, and retain tests somewhere durable. Verify each installed copy, run dry-run checks and compare hooks with the intended canonical version. Confirm real behavior after the first real event; report a hook as loaded but not yet verified until it runs.

For hooks requiring a restart, obtain safe points and owner approval; account for background jobs that may be interrupted. Record backups, tests, installation and remaining restart work in the tracker. Presence and process checks are snapshots, not proof that a session will remain safe. Use the configured project map when checking worktrees; investigate unknown mappings rather than guessing.
