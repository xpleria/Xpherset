# CI verification after a push (pipelines, Bitbucket, GitHub Actions)

classification: [ATTN-PUBLIC]

## Things that save a round trip

- Tell the user that a push to a CI-wired branch triggers the pipeline (often including a deploy) so
  they can watch it — and when there is no pipeline config in the repo (`bitbucket-pipelines.yml`,
  `.github/workflows/`), say that plainly instead of leaving it implied, so "nothing happened" is
  never mistaken for a failed trigger.
- **Read the branch's pipeline config before pushing, and say whether your files are even in the
  deployed set.** A packaging step copies a fixed list (`app/`, `public/`, `vendor/`, …), so a push can
  trigger a real deploy that ships none of what you committed — a docs-only change, for instance. State
  that, and read the trigger out of the config (`branches:` → the step list) rather than describing the
  pipeline in general terms: name the actual deploy step and its triggering branch, and distinguish steps that did not run.
- **Bitbucket pipeline specifics:** The `bitbucket-pipelines.yml` uses a `definitions.steps` map with
  step anchors (`&step_name`), then pipeline entries reference them (`*step_name`). Read the
  definitions and map each branch to its effective pipeline: a branch explicitly listed under
  `pipelines.branches` overrides `default`; every unlisted branch falls through to `default`. For
  “checks on all branches except deploy branches,” keep checks in `default` and list only deployment
  branches under `branches`; omit a duplicate `main` entry unless it needs different behavior. The
  `deployment:` key maps a step to a Bitbucket environment and controls variable scope.
  - Nest each anchor's `name`, `script`, `caches` and `artifacts` under the `step: &name` mapping:
    `- step: &test` followed by indented child fields. If those fields align with `step`, YAML anchors
    `null` and Bitbucket rejects the reference as an empty step even though YAML itself parses.
- **Verify Bitbucket CI after an authorized push.** Use the approved token-associated identity, paginate results, and match the exact intended ref and full commit SHA. Bound polling and report unverified on timeout. Check the overall result and all required steps. The pipeline polling helper is not shipped; see `references/bitbucket-pipeline-api.md`.
- **Verify GitHub Actions CI by head SHA and workflow.** Select the intended workflow, inspect its jobs and conclusions, and download logs without forwarding authorization across hosts.


- Treat pipeline steps as isolated containers: installing an extension or tool in dependency setup
  does not make it available to parallel test/lint steps; provision it in each step that needs it or
  use a shared custom image.
