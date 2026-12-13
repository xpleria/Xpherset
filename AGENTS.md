# Xpherset agent instructions

classification: [ATTN-PUBLIC]

<!-- Hub template: project-setup/templates/10-agents-md-template.md of agent-knowledge-hub. Verbatim copies of this file: none. -->

## Project

Xpherset documents one owner's Hermes Agent setup so that others can rebuild it: the profiles and
their configuration, inter-agent (crew) communication, how crew roles and models are chosen, and
the skills and scripts in use, for two variants (Hermes + Discord, and Hermes only). It ships
sanitised copies of those skills and scripts. Harness-agnostic crew practice lives in
[agent-knowledge-hub](https://github.com/xpleria/agent-knowledge-hub); Xpherset links to it and
never copies it. The repository is private now and will be **public**: hard constraints below.

## Public-repo rules (never break)

- Nothing secret is tracked: no `.env`, `auth.json`, tokens, keys, OAuth or MCP URLs that carry
  keys, and no Hermes config copied verbatim (sanitised excerpts only).
- Personal identifiers become placeholders: Discord guild, channel, thread, message and bot IDs,
  user names, e-mail addresses and local paths (`<HERMES_HOME>`, `<WORKSPACE>`, `<GUILD_ID>` ...).
- Copy files in from a live setup only through `tools/sanitize/sanitize.py`, never by hand.
- Run `python tools/sanitize/check_public.py` before every commit and push; it must print OK.
  Install the pre-push hook once per clone with `python tools/sanitize/install_hook.py`. Never
  bypass a gate failure (`--no-verify`, allowlisting a real value); fix the file.
- Model-constellation suggestions are proposals and stay in `agent-docs/02-forge/` until the owner
  signs them off.

## Information classification

Repository classification: ATTN-PUBLIC

Labels: `ATTN-PUBLIC` (approved for publication), `ATTN-PROTECTED` (non-public work and
infrastructure details), `ATTN-PRIVATE` (information about a person), `ATTN-CRITICAL` (secret
values). Only content whose labels are exactly `ATTN-PUBLIC` goes into this repository.

- Every markdown document carries `classification: [ATTN-PUBLIC]` directly under its title. The
  gate fails on a missing line or on any other label. Unlabelled material counts as
  `ATTN-PROTECTED`.
- Folder default for non-markdown files (`crew/`, `tools/`, `.github/`, `LICENSE`): `ATTN-PUBLIC`,
  enforced by the same gate.
- Secret values are never written anywhere: not in files, messages, logs or commits.
- A reference is classified by what it reveals, not by its target: "the key is in
  `<HERMES_HOME>/.env` as `<PROVIDER>_API_KEY`" is public; a real path or host is not.
- Derived content (summaries, excerpts, copies from a live setup) is public only after it went
  through `tools/sanitize/sanitize.py` where applicable and the gate passed.
- `python tools/sanitize/check_public.py --history` (full history, author and committer emails)
  runs on every push and in CI. Details:
  [information classification](docs/90-development/50-information-classification.md).

## Working practices

- Inspect existing files first and match their structure. Make the smallest change that solves the task.
- Every behaviour change to a script ships with a test in the same change.
- Commit only when the owner or the Orchestrator permits it; one logical change per commit, explicit
  paths (`git add <paths>`). Never push unless asked.
- Never discard work with `git checkout`, `git restore` or `git reset`. Use `git stash push -u -m <name>`.
- One writing agent per working tree at a time; crew members work in their own worktrees.
- Ask the owner before a consequential choice. If a rule is ambiguous, stop and ask.
- Owner decisions go into permanent docs in neutral words. Quote the owner only in transient docs
  (forge, horizon, briefs), paraphrased where the quote would identify him.
- Secrets: documentation work never reads, prints or moves credential files of the live setup.

## Documentation and work tracking

<!-- Canonical section: found by this heading, updated in place, never duplicated. Full rules: docs/README.md ("Documentation conventions") and agent-docs/README.md. -->

- **`docs/` holds settled facts:** normative (rules, requirements, accepted decisions) and descriptive (what the scripts, skills and tooling do now). Never status, plans or proposals. Tiers in authority order are listed in `docs/README.md`. A higher tier governs a lower one.
- **`agent-docs/` holds the work lifecycle:** `01-lore/` lessons (living; obsolete statements are replaced), `02-forge/` active topics (status only in each progress file; lessons in each topic's active-lore file, woven into `01-lore/` at close-out), `03-horizon/` future work, `04-chronicle/` a thin register of closed topics.

Before a task: read `docs/README.md` and the tier files the task touches; check `agent-docs/02-forge/00-forge-index.md` for an active topic covering it, and continue that topic; check `agent-docs/01-lore/00-lore-index.md` for lessons in the subject area.

During and after a task: a behaviour change updates the matching `docs/` fact in the same change, unless it sits inside an open forge topic. Then the update waits for acceptance, under "Pending docs update" in the progress file. Work on a forge topic updates its progress file in the same session. Topics move only on the owner's sign-off of the work, in the same session, by the transitions in `agent-docs/README.md`. Record the sign-off in the topic index. Passing tests and your own judgement are not sign-off. Verify a claim against the live setup, the Hermes documentation or the scripts before it enters `docs/`; otherwise record it as "to verify".

Naming: `NN-topic-slug.md` and `NN-topic-slug/`; numbers are reading order; every folder has `00-<slug>-index.md`; evidence sits in `99-<slug>-evidence/`; no version or date suffixes. Every page opens with the Scope, Keywords, Status, Updated and Sources header. Neither tree holds runnable code or generated files; code lives in `skills/`, `crew/` and `tools/`.

## Cross-project knowledge hub

A project-invariant knowledge hub lives in [agent-knowledge-hub](https://github.com/xpleria/agent-knowledge-hub)
(usually cloned beside this repository as `../agent-knowledge-hub`). Read its `AGENTS.md` first.
Recall past scenarios by keyword from `recall/`, and read the page in `roles/` for each role you
hold, `practices/` before delegating or committing, and `project-setup/` for docs and repository
setup. Crew roles and practice are documented there; this repository covers only their Hermes side.

## Definition of done

The script tests pass (`python -m unittest discover -s tools/sanitize/tests`, plus the suites under
`crew/` once they exist) with their output stated, a changed script is covered by a test that failed
before the change, every fact cites its source, indexes and links check clean, the public gate prints
OK, and the work is committed with explicit paths.
