"""Named patches for the public copy of skill `git-push-rejected-auth`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'git-push-rejected-auth/references/host-auth-error-strings.md': [('SPAN',
                                                                   '4. **Try the other git before asking',
                                                                   'git/helper choice, not a new secret — '
                                                                   'and no secret ever passes through the '
                                                                   'transcript.',
                                                                   '4. **Try another discovered Git '
                                                                   'executable** with prompts disabled; a '
                                                                   'different helper may work without '
                                                                   'exposing a secret.'),
                                                                  ('SPAN',
                                                                   '**Where a token may live',
                                                                   'unpushed, with its hash.',
                                                                   '**Check approved credential stores '
                                                                   'without printing values.** Configure an '
                                                                   'available credential helper for the '
                                                                   'host; if authentication remains '
                                                                   'unavailable, report the branch as '
                                                                   'committed but unpushed, with its hash.'),
                                                                  ('helper = "!sh '
                                                                   '$HOME/bin/git-credential-hermes-env"',
                                                                   'helper = "<configured-helper>"'),
                                                                  ('SPAN',
                                                                   '1. Ask git what it will send, and '
                                                                   'compare it against the credential you '
                                                                   'expect:',
                                                                   '   If they differ, another helper '
                                                                   'answered.',
                                                                   '1. Run credential lookup without echoing '
                                                                   'its output. Compare the complete '
                                                                   'returned value privately with the '
                                                                   'expected credential and report only '
                                                                   'match or mismatch.'),
                                                                  ('SPAN',
                                                                   "Test it against the host's API before "
                                                                   'blaming git',
                                                                   '  `200` = that username works for git. '
                                                                   'Try both forms before touching '
                                                                   'configuration.',
                                                                   'Consult the host documentation for the '
                                                                   'exact token type, endpoint, username '
                                                                   'form and required scopes. Test the '
                                                                   'relevant Git or REST interface with '
                                                                   'credentials supplied by an approved '
                                                                   'store, using a protected temporary curl '
                                                                   'configuration rather than command '
                                                                   'arguments. Remove it on exit. Report '
                                                                   'only status and redacted diagnostics; a '
                                                                   '401 alone does not distinguish invalid '
                                                                   'credentials from other authentication or '
                                                                   'permission issues.'),
                                                                  ('5. Only if no store holds anything '
                                                                   'relevant, ask for a token and say which '
                                                                   'scopes it needs.',
                                                                   '5. If authentication remains '
                                                                   'unavailable, ask the user to '
                                                                   'authenticate or provision a scoped '
                                                                   'credential through the approved store; '
                                                                   'never request a secret in chat.'),
                                                                  ('SPAN',
                                                                   '1. Run credential lookup without echoing '
                                                                   'its output.',
                                                                   '   (`credential fill`), not by running '
                                                                   'the script by hand, where `$HOME` and '
                                                                   'stdin may differ.',
                                                                   'Inspect only necessary, redacted helper '
                                                                   'metadata. If a credential lookup is '
                                                                   'authorized, verify its host and '
                                                                   'repository context, disable prompts, '
                                                                   'capture stdout without logging it, and '
                                                                   'report only a match or mismatch. Never '
                                                                   'print credential output.'),
                                                                  ('| `You may not have access to this '
                                                                   'repository or it no longer exists in '
                                                                   'this workspace` | The credential did not '
                                                                   'authenticate at all — the message is '
                                                                   'generic and also appears for anonymous '
                                                                   'access | Diagnose the git/credential '
                                                                   'helper first; it is not a permissions '
                                                                   'statement |',
                                                                   '| `You may not have access to this '
                                                                   'repository or it no longer exists in '
                                                                   'this workspace` | Ambiguous repository, '
                                                                   'authentication or permission failure | '
                                                                   'Check repository identity, '
                                                                   'authentication and permissions '
                                                                   'separately |'),
                                                                  ('Git over HTTPS with an API token is '
                                                                   'governed by the same repository scopes '
                                                                   'as the API, so a token\n'
                                                                   'that fails the API check fails the push '
                                                                   'for the same reason — test the API '
                                                                   'first: it fails faster and\n'
                                                                   'prints the specific reason.',
                                                                   'REST and Git HTTPS authentication may '
                                                                   'differ. Test the interface relevant to '
                                                                   'the task using the documented token type '
                                                                   'and scopes.'),
                                                                  ('```bash\n'
                                                                   "TOKEN=$(grep -m1 '^BITBUCKET_API_TOKEN=' "
                                                                   '"$ENV_FILE" | cut -d= -f2- | tr -d '
                                                                   '\'\\r\' | sed \'s/^["\'\\\'\']//; '
                                                                   's/["\'\\\'\']$//\')\n'
                                                                   'echo "token length: ${#TOKEN}"   # '
                                                                   'verify extraction, never the value\n'
                                                                   'curl -s --max-time 30 -u '
                                                                   '"<EMAIL>:$TOKEN" '
                                                                   'https://api.bitbucket.org/2.0/user | '
                                                                   'head -c 200\n'
                                                                   '```\n'
                                                                   '\n'
                                                                   'Omit `-o /dev/null` when you need the '
                                                                   'reason rather than just the status code: '
                                                                   'the error body is safe\n'
                                                                   'to show, the token is not.',
                                                                   'Retrieve credentials from an approved '
                                                                   'store without printing them. Supply them '
                                                                   'through a protected temporary curl '
                                                                   'config, remove it on exit, and report '
                                                                   'only the HTTP status and a redacted '
                                                                   'diagnostic. Do not put credentials in '
                                                                   'argv.')],
 'git-push-rejected-auth/references/author-identity-rewrite.md': [('SPAN',
                                                                   '- Never rewrite published commits: that '
                                                                   'is the rule.',
                                                                   '  has no API, so A always needs the '
                                                                   'owner.',
                                                                   '- The standard identity rewrite recipe '
                                                                   'applies only to unpublished commits, and '
                                                                   'requires approval. A public-history '
                                                                   'rewrite is a separate migration '
                                                                   'requiring explicit authorization and '
                                                                   'impact assessment. See '
                                                                   '`references/author-identity-rewrite.md`.'),
                                                                  ('SPAN',
                                                                   "- `git log --format='%ae %ce'",
                                                                   '  push of a whole repository (host '
                                                                   'migration), check `git log --all` '
                                                                   'instead: tags are rejected too.',
                                                                   '- Compare author and committer emails '
                                                                   'with the approved publishing identity '
                                                                   'locally for all intended commits and '
                                                                   'tags. Report only a redacted verdict.'),
                                                                  ('S=<native scratch '
                                                                   'path>/export.fi                   # e.g. '
                                                                   '<HOME>/hermes/cache/scratch/export.fi',
                                                                   'S="${SCRATCH_DIR:?set a native scratch '
                                                                   'directory}/export.fi"'),
                                                                  ("`not a git repository: '/d/...'`",
                                                                   '`not a git repository` with an MSYS '
                                                                   'drive path'),
                                                                  ('Read the target address from an existing '
                                                                   'commit by that account on the host\n'
                                                                   '(`git log -1 --format=%ae origin/main`, '
                                                                   'e.g. '
                                                                   '`<numeric-id>+<login>@users.noreply.github.com`), '
                                                                   'not from memory.',
                                                                   'Obtain the intended account’s verified '
                                                                   'address from the host account settings; '
                                                                   'another author may own the latest remote '
                                                                   'commit.'),
                                                                  ('SPAN',
                                                                   '## Recipe A (preferred): fast-export | '
                                                                   'sed | fast-import',
                                                                   'verification of trees and commit '
                                                                   'messages.',
                                                                   '## Recipe A: history-aware rewrite\n'
                                                                   '\n'
                                                                   'Back up the affected refs. Use a '
                                                                   'history-aware tool such as '
                                                                   'git-filter-repo with an exact-address '
                                                                   'mailmap and a carefully scoped '
                                                                   'unpublished range. Verify the tool’s '
                                                                   'documented range and ref behavior first. '
                                                                   'Do not edit fast-export streams with '
                                                                   'sed: length-framed messages and file '
                                                                   'data may contain matching lines. '
                                                                   'Preserve messages, tree contents, merge '
                                                                   'structure and dates; verify them against '
                                                                   'the backup before publishing.'),
                                                                  ('- **`git filter-branch` fails on the '
                                                                   'Windows git-bash host** (`not a git '
                                                                   'repository` with an MSYS drive path) '
                                                                   'even with\n'
                                                                   '  `GIT_DIR` exported: its internal shell '
                                                                   'resolves the MSYS path. Use recipe A.',
                                                                   '- `git filter-branch` may fail on MSYS '
                                                                   'paths. Use a verified native repository '
                                                                   'path or the documented history-aware '
                                                                   'fallback.'),
                                                                  ('SPAN',
                                                                   '## Recipe B: rebase with --reset-author',
                                                                   '## Pitfalls',
                                                                   '## Verify the rewrite\n'
                                                                   '\n'
                                                                   'For each approved ref compare with its '
                                                                   'recorded backup: verify exact intended '
                                                                   'identity mappings, each commit tree, '
                                                                   'parent topology, messages and required '
                                                                   'dates. Do not reset every author or '
                                                                   'timestamp in a mixed-author range. '
                                                                   'Update authorized hash references and '
                                                                   'retain the backup until accepted.\n'
                                                                   '\n'
                                                                   '## Pitfalls'),
                                                                  ('SPAN',
                                                                   '- When printing an identity summary, '
                                                                   'mask addresses',
                                                                   '  scripts that strip fields can leak the '
                                                                   'private address into the transcript.',
                                                                   '- Compute identity comparisons locally '
                                                                   'and report only counts or exact-match '
                                                                   'verdicts; do not emit private addresses '
                                                                   'or domains.'),
                                                                  ('SPAN',
                                                                   '\n\n## Detailed rebase alternative',
                                                                   'Naming the rejected commit range and the '
                                                                   'target address in the question is '
                                                                   'enough.',
                                                                   '')]}
