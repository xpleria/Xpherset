---
classification: [ATTN-PUBLIC]
name: agent-docs-audit
description: "Use when auditing or surveying docs against the code."
version: 1.0.0
author: Hermes Agent
license: MIT
platforms: [windows, linux, macos]
metadata:
  hermes:
    tags: [documentation, audit, survey, agent-docs, verification]
    related_skills: [agent-docs-progress-notes, codebase-assessment, technical-plan-review]
---

# Agent-docs audits and surveys

Checking documentation against the tree, and surveying an existing agent-docs corpus before documenting anything new.

## When to Use

- "What's in agent-docs, and is any of it real yet?" or finding where a concurrent agent left a surface for you.
- Auditing documentation against the tree, a plan after owner feedback, or a whole document for coherence.
- Asked "are you done?" and needing to answer with a check.
- Localising a problem before documenting it, or adjudicating an external brief point by point.

## Core procedure

1. Read the matching reference below before starting the audit or survey.
2. Check every claim against the current source, not against another document.
3. Record what you ruled out, and add a divergences section where the code departs from the doc.

## Hard rules

- Do not describe code you have not read in this session: an unread claim is an assumption.
- Check an architecture rule against existing code before it becomes authority.
- While two implementations of one interface exist, both must keep working.

## Pitfalls index

- Recording a whole-document coherence audit: see references/documentation-audits.md
- Auditing documentation against the tree: check every claim, and add a divergences section: see references/documentation-audits.md
- Design docs that are also plans: a deferred feature needs evidence, not a checklist row: see references/documentation-audits.md
- Auditing a plan after owner feedback: see references/documentation-audits.md
- Answer “are you done?” with a check, not a summary: see references/documentation-audits.md
- Answering "what's in agent-docs, and is any of it real yet?": see references/surveying-existing-analysis.md
- Finding where a concurrent agent left a surface for you: see references/surveying-existing-analysis.md
- Localise before documenting, and record what you ruled out: see references/surveying-existing-analysis.md
- While two implementations of one interface exist, both must keep working: see references/surveying-existing-analysis.md
- Do not describe code you have not read in this session: see references/surveying-existing-analysis.md
- Adjudicating an external brief, point by point: see references/surveying-existing-analysis.md
- Check an architecture rule against existing code before it becomes authority: see references/surveying-existing-analysis.md

## References

- `references/documentation-audits.md` — coherence audits, auditing docs against the tree, plan audits, the 'are you done?' check. Read before recording any audit.
- `references/surveying-existing-analysis.md` — localising before documenting, parallel implementations, not describing unread code, adjudicating external briefs. Read before answering "what's in agent-docs?" or adjudicating an external brief.

## Related skills and cross-references

- For the "what's in agent-docs?" survey summary and the other agent-docs rules, load skill `agent-docs-progress-notes`.
- For assessing code defects rather than documentation, load skill `codebase-assessment`.
