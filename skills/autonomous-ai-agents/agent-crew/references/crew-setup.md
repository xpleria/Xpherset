# Crew setup

classification: [ATTN-PUBLIC]

Configure each role for the installation. Credentials must remain in the authorized
secret store and must never be pasted into chat or printed by diagnostic scripts.

## Profiles and routes

1. Define roles, responsibilities, permissions, working directories and the project's
   routing guide. Choose valid model IDs, provider, delegation routes, fallback policy,
   context and cache budgets for each role using current installation documentation.
2. Create or clone profiles using the installation's supported procedure. When cloning,
   replace inherited role instructions and remove private project memory before first use.
   Restrict each role to the tools and projects it needs, without assuming one project's
   toolset covers every future assignment.
3. Configure channel bindings, mention requirements, a bounded bot hop limit and the
   desired behavior for messages arriving during a running turn. Register addresses in
   the installation's routing registry if it has one. Keep IDs and secrets local.
4. Test each profile in isolation, then with all relevant profiles active send harmless
   messages both ways. Verify permitted messages wake the intended recipients and messages
   outside each recipient's configured bindings do not. A posted reply alone is not proof
   of a functioning wakeup or channel filter.

## Optional delivery helpers

A local sender, address registry and turn-end notifier can automate routing, dispatch
records and missed-report alerts. They are not bundled with this skill. If installed,
use their own documentation and test dry-runs, delivery failures, intended recipients,
turn-end notices and duplicate suppression. Otherwise send manually, track dispatches
and schedule explicit follow-ups. A notifier supplements rather than replaces reports.

## Changes and restarts

Audit actual non-secret settings against the local crew guide; report discrepancies
and intentional exceptions. Coordinate one editor for shared instructions and merge
pending profile edits before syncing copies. Apply changes at an agreed safe point.
Before a restart inspect agent activity, jobs and unsaved work; contact affected agents
and request explicit safe-point replies. Afterward verify loaded settings, message routes,
processes and jobs, and resume only what did not survive. Never assume a saved setting
is already active. For a cross-project coordinator, define its authority, routing and
shared-resource responsibilities in the project guides.
