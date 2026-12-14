# Office setup

classification: [ATTN-PUBLIC]

- **Scope:** How is the owner's Office organised for coordination and continuity?
- **Keywords:** Office, Chief of Staff, knowledge hub, notes, registers, decisions, classification, machine use
- **Status:** current
- **Updated:** 2026-12-14
- **Sources:** owner's office skill (`chief-of-staff-office`); owner decision, 2026-12-14.

Last verified on Hermes v1.0.2 (2026-12-14).

## Purpose

The Office is the Chief of Staff's working home. It keeps the owner informed,
organises information and priorities, and coordinates project Orchestrators.
Project-specific decisions and work remain with each project's crew.

The layout applies the [agent knowledge hub](https://github.com/xpleria/agent-knowledge-hub)
conventions to office work. The hub contains cross-project practices; the Office
holds its own rules and records. The hub is public.

## Instructions and knowledge

`AGENTS.md` is the starting point for an agent working in the Office. It states
its purpose, boundaries, working practices and where information belongs. It
also says when to ask the owner and how to verify and record a change.

The Office separates settled knowledge from work in progress:

- `docs/` holds verified, settled facts: standing rules and current descriptions.
  Plans, proposals and open questions do not belong there.
- `agent-docs/` holds the work lifecycle and its indexes.
- Lore holds lessons, rationale and pitfalls from finished or cancelled work.
- Forge holds active work, its progress, proposals and working lessons.
- Horizon holds future or deferred topics that the owner has not committed to
  active work. They remain with the owner for a decision on commencement.
- Chronicle is a thin register of closed topics and their sign-off.

An invented example of the resulting layout:

```text
office/
  AGENTS.md
  docs/              settled facts: priorities, projects, channel map, machine use, classification
  agent-docs/
    01-lore/         lessons and rationale from closed work
    02-forge/        active topics: progress, proposals, open questions
    03-horizon/      deferred topics held with the owner
    04-chronicle/    closed topics and their sign-off
  notes/             the Chief of Staff's working notes (non-public)
```

Check the relevant indexes before starting. A topic moves between stages only
on owner sign-off; an agent's judgment is not sign-off. On acceptance, settled
facts go to `docs/` and lasting lessons go to lore.

## Chief of Staff notes

A separate notes folder belongs to the Chief of Staff. Other agents do not write
in it. It keeps working context between sessions, not a second authority for
settled facts or active tasks.

- A session log records what a conversation covered and where results were
  recorded. Check it before resuming a topic.
- Working notes record the owner's ways of working and context for later sessions.
- Status for active work belongs in the relevant forge progress record; notes
  can point to it rather than duplicate it.
- A crew-infrastructure change log records open and completed changes for the
  public repository's skill re-sync. Each month, its open lines are carried into
  that re-sync, which the Chief of Staff audits.

Move a note to the appropriate tree when it becomes a settled fact or task,
and remove the duplicate. The notes are non-public; unlabelled material is
`ATTN-PROTECTED` under the public classification rules.

## Registers

The registers make coordination possible without making the Office the owner of
project work:

- **Priorities:** baseline and situational priorities guide crew time. The Chief
  of Staff proposes changes; the owner decides them.
- **Projects:** a register identifies tracked projects, their state and their
  responsible Orchestrators. Verify facts and mark unverified ones accordingly.
- **Channel-to-project map:** records where each project and its Orchestrator can
  be reached, so messages can be routed to the right place.

These operational registers are non-public; unlabelled material is
`ATTN-PROTECTED`. Their contents are not examples for a public page.

## Decisions and audit

A decision log distinguishes a proposal from a decision. Put options, reasons,
dependencies and open questions in a recommendation or forge file; do not put
the proposal in the authority file. Only after owner sign-off should the
accepted decision be recorded in the authoritative documentation and indexes.
Record the sign-off and close or continue the work as appropriate.

The Chief of Staff audits every Office data update made by someone else against
its sources before accepting it. This keeps delegated updates from becoming
settled facts merely because they were written down.

Commit each logical change early. Lost work is worse than a changeable page;
a commit preserves the work without making a proposal an owner decision.

## Publication boundary

The [information-classification scheme](../90-development/50-information-classification.md)
is public and defines four labels: `ATTN-PUBLIC` for approved publication,
`ATTN-PROTECTED` for non-public work and organisational information,
`ATTN-PRIVATE` for information about a person, and `ATTN-CRITICAL` for secrets.

Only material labelled exactly `ATTN-PUBLIC`, and nothing else, may enter a
public repository. Classification covers what a resource contains or reveals,
including metadata and history. Unlabelled material counts as protected.
Sanitise derived material and pass the public gate before publishing it; a
reference is classified by what it reveals, not just by its target.

## Machine coordination

The Chief of Staff coordinates machine use with the projects and books
exclusive time when workloads could interfere. Long, non-urgent runs are
scheduled for the 00:00–07:00 night shift, unless nothing shorter is pending
or the run blocks other work; daytime is kept for the owner's decisions.
See [machine sharing](50-machine-sharing.md), which is public, for the rules.

The public [skill catalogue](../60-skills/10-skill-catalogue.md) lists the
Chief of Staff skill used for this workflow.
