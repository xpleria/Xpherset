# Auditing executable user documentation

classification: [ATTN-PUBLIC]

- Inventory every changed and untracked guide before editing. A normal Git diff omits new files; validate their links, fences and transcript contents explicitly.
- Build the documented revision (or verify source parity with a checkout that has dependencies). Compare command syntax against its parser, and diagnostic codes, severities and call sites against production source, not a design list or a browser mock.
- Replay each worked example from the Markdown inputs in a fresh scratch project. Use a disposable user home for discovery/override examples; stale templates, output files, or even empty layer directories can change the results.
- Capture stdout, stderr and the exit status. Check expected failure statuses as rigorously as successes. Substitute only scratch path prefixes and identify any excerpts explicitly; do not rebuild an error message or generated file from memory.
- Verify the finalized fenced transcripts mechanically against the captures by command and section. A global anchor can update the wrong transcript even when the inserted text itself was genuinely captured.
- Distinguish application bugs from documentation errors. Report reproduced behavior with source and a minimal repro; do not change production code when the user requested a doc-only audit.