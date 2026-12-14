"""Named patches for the public copy of skill `git-ci-verification`.

Re-keyed after the shared-library consolidation (2026-12-14): entries follow the text they
anchor on into whichever skill file now holds it. Order within a file is the application order.
"""
PATCHES = {'git-ci-verification/references/push-and-ci-verification.md': [('SPAN',
                                                                 '  pipeline in general terms: `deploy_test`',
                                                                 'nobody pushed to is exactly the '
                                                                 'distinction the user needs.',
                                                                 '  pipeline in general terms: name the '
                                                                 'actual deploy step and its triggering '
                                                                 'branch, and distinguish steps that did not '
                                                                 'run.'),
                                                                (' (see `ftp-deploy-manual-curl`)', ''),
                                                                ('SPAN',
                                                                 '- **Verify GitHub Actions CI by head sha',
                                                                 '  `T=$(reg query',
                                                                 '- **Verify GitHub Actions CI by head SHA '
                                                                 'and workflow.** Select the intended '
                                                                 'workflow, inspect its jobs and '
                                                                 'conclusions, and download logs without '
                                                                 'forwarding authorization across hosts.\n'
                                                                 '\n'
                                                                 '  `T=$(reg query'),
                                                                ('SPAN',
                                                                 '  `T=$(reg query',
                                                                 "| tr -d '\\r')`.",
                                                                 ''),
                                                                ('step reserve logs to find failing jobs.',
                                                                 'logs for each failing step to find failing '
                                                                 'jobs; see '
                                                                 '`references/bitbucket-pipeline-api.md`.'),
                                                                ('SPAN',
                                                                 '- **Verify Bitbucket CI via the API after '
                                                                 'pushing:**',
                                                                 '    paths are not translated for native '
                                                                 'binaries.',
                                                                 '- **Verify Bitbucket CI after an '
                                                                 'authorized push.** Use the approved '
                                                                 'token-associated identity, paginate '
                                                                 'results, and match the exact intended ref '
                                                                 'and full commit SHA. Bound polling and '
                                                                 'report unverified on timeout. Check the '
                                                                 'overall result and all required steps. The '
                                                                 'pipeline polling helper is not shipped; '
                                                                 'see '
                                                                 '`references/bitbucket-pipeline-api.md`.')],
 'git-ci-verification/references/bitbucket-pipeline-api.md': [("Bitbucket's **API** wants the "
                                                               'Atlassian-registered **email** as the '
                                                               'username, with the token as the\n'
                                                               'password. The **git** endpoint wants the '
                                                               'Bitbucket *username* instead — a credential '
                                                               'that is right for\n'
                                                               'one is wrong for the other (see '
                                                               '`host-auth-error-strings.md`). When the '
                                                               'credential helper stores only a\n'
                                                               'token, `git config --get user.email` is '
                                                               'usually the right email; try it before '
                                                               'asking the user.',
                                                               'Consult Bitbucket documentation for the '
                                                               'exact token type, endpoint, username form '
                                                               'and scopes. Git HTTPS and REST may require '
                                                               'different credentials; commit author email '
                                                               'does not establish account identity.'),
                                                              ('Claim success only when the overall run is '
                                                               '`COMPLETED` **and** every required step is '
                                                               '`SUCCESSFUL`',
                                                               'Claim success only when the run is '
                                                               '`COMPLETED`, its overall result is '
                                                               '`SUCCESSFUL`, and every required step is '
                                                               '`SUCCESSFUL`')]}
EXCLUDE = {'git-ci-verification/scripts/pipeline-status.sh': 'Credential handling, temporary files and success '
                                                   'reporting require a substantive redesign.'}

# The pipeline polling helper is excluded; replace its pointer.
PATCHES.setdefault('git-ci-verification/SKILL.md', []).append(
    ('RE', r'- `scripts/pipeline-status\.sh` — [^\n]*\n[^\n]*\n[^\n]*Run it after pushing to Bitbucket\.\n', '- The pipeline polling helper is not shipped.\n', 1))
