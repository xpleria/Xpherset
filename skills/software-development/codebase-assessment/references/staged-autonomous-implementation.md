# Status and quality review, roadmap, staged implementation

classification: [ATTN-PUBLIC]

## Status + quality review, roadmap, then autonomous implementation by stage

The ask is "check the status, assess quality in all aspects, propose a roadmap", often followed by
"apply your recommendations and implement until stage N".

1. **Status receipt and a real gate first:** branch, HEAD, ahead/behind the release branch, a clean
   Release rebuild and the CI's exact test command. Report numbers, not adjectives.
2. **Score each aspect** (build/analyzers, tests, architecture, dependencies, docs, examples,
   release path) on a 10-point scale with the evidence for each score. Examples and consumer docs
   are an aspect of their own and are usually the weakest.
3. **Stage the roadmap by authority, not size:** decisions that need the owner come first (Stage
   0/1, each with context, options and a recommendation), then implementation stages, and the last
   stage holds every irreversible action (merge to the release branch, tag, publish). "Implement
   until stage N" never authorises that last stage.
4. **When told to apply your recommendations, record each one as a decision** (D-numbered, with
   reasoning and rejected options) in the project's decision file before implementing it, so the
   owner can reverse a decision without re-reading code.
5. **Every "already wired" claim is checked against a call site.** A package reference plus a doc
   comment saying a registration exists is not the registration; grep the method in `src/`. Writing
   an end-to-end test for each subsystem the roadmap touches is what finds these.
6. **One commit per decision or fix**, full Release+Debug gate before each, and push the feature
   branch only. Delegate well-specified, low-risk pieces (an example, a client package), then
   re-verify each child's claims against the real code before committing.
7. **Close with a delivery record** in the agent-docs tier (delivered / verified how / open items /
   decisions waiting) and a short report: what changed, what was verified, real bugs found, what
   remains open. Keep unverified items (CI run, service-manager runs) labelled unverified.
