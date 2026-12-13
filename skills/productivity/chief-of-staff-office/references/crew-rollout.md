# Rolling out crew to another project

classification: [ATTN-PUBLIC]

Use this after the owner approves a project's crew. Work in priority order. Any crew messaging or status scripts are optional local helpers and must be configured for the installation.

## Before setup

Determine whether the planned changes actually require a gateway restart. If so, notify affected sessions, request safe points, record background jobs that must be relaunched and track acknowledgements. Never disclose another project's details in a project-specific message.

## Setup

1. Create and register the required project and role threads. Record their identifiers and configured reply thread.
2. Back up the routing registry, register the configured coordinator reply route, and validate it.
3. Back up affected profile configurations and update bindings using the supported interface; do not read credentials.
4. Update the project map and validate routes using the explicitly selected orchestrator profile.

## Release and first brief

After applying bindings and any required restart, verify one authorized end-to-end message and reply before dispatching real work. Notify affected teams and verify that owners relaunch interrupted jobs. Send the Orchestrator a self-contained brief: scope, authorized repositories, team roles, thread IDs, routing key, approved provider or budget constraints, expected report and open questions. Assign roles by workload and use the smallest crew that covers it.

Check shared repositories for pre-existing changes and treat unrelated work as off-limits. For public repositories specify the privacy and review requirements. Track acknowledgements, setup progress and open decisions in the coordination tracker and update the thread register.
