# Bitbucket Pipelines API — endpoints, fields, and the shapes that fail

classification: [ATTN-PUBLIC]

The API is how a push is verified when the host's web UI is not in front of you. Every endpoint below
was exercised; the failure messages are the ones the API actually returns.

Base: `https://api.bitbucket.org/2.0/repositories/{workspace}/{repo_slug}`

## Authentication from a script

Consult Bitbucket documentation for the exact token type, endpoint, username form and scopes. Git HTTPS and REST may require different credentials; commit author email does not establish account identity.

Never put the token in argv. Write a curl config file and pass it with `-K`:

```sh
umask 077
printf 'user = "%s:%s"\n' "$EMAIL" "$TOKEN" > "$CONF"
trap 'rm -f "$CONF"' EXIT          # or delete it when the check ends
curl -sS -K "$CONF" -o "$OUT" "$API/pipelines/?sort=-created_on&pagelen=6"
```

On Windows/MSYS the config path and `-o` path must be native (`cygpath -m`) — native curl does not
understand `/tmp/...`. And `-o /dev/null -w '%{http_code}'` can exit 23 while printing nothing useful;
write to a real file in the scratch dir.

## Listing runs — the only reliable source of a run's state

```
GET {base}/pipelines/?sort=-created_on&pagelen=6
```

Per run, the fields that matter:

| Field | Use |
| --- | --- |
| `target.commit.hash` | match to `git rev-parse HEAD` — never trust the newest run |
| `target.ref_name` | the branch the run belongs to |
| `state.name` | `PENDING` / `IN_PROGRESS` / `COMPLETED` |
| `state.result.name` | `SUCCESSFUL` / `FAILED` / `STOPPED` / `ERROR` (present once completed) |
| `uuid` | needed for the steps call |
| `build_seconds_used` | how long it ran |
| `state.result.error` | plan/YAML-level failure — read this before hunting a failing step |

A run appears a few seconds **after** the push, so "no run for this commit yet" on the first poll is
normal, not a broken trigger — sleep and re-poll rather than concluding the pipeline did not fire.

## Single run — do not depend on it

```
GET {base}/pipelines/{uuid}
```

Measured: this can return a body with **no `state` key**, so a poller that reads its state there raises
`KeyError` on a run the list endpoint reports perfectly. Take state from the list endpoint; use this one
only for incidental detail.

## Steps — the UUID's braces must be encoded

```
GET {base}/pipelines/%7B<uuid>%7D/steps/?pagelen=30       # {uuid} unencoded fails
```

Unencoded, the API answers:

```json
{"error": {"message": "Bad request", "detail": "Unexpected response body",
           "data": {"key": "unexpected.response.body"}}}
```

That message reads as if the credential or the request body were wrong; it is the braces.

Per step: `name`, `state.name` / `state.result.name`, `build_seconds_used`. Parallel steps run in
*isolated containers*, so a tool installed in the setup step is absent from the test and lint steps.

A full log for one step:

```
GET {base}/pipelines/%7B<uuid>%7D/steps/{step_uuid}/log
```

## Reporting the result

Claim success only when the run is `COMPLETED`, its overall result is `SUCCESSFUL`, and every required step is `SUCCESSFUL` —
quote the step names and their seconds. When a local check failed but the pipeline's version of it passed,
say both: it usually means the local failure was environmental (a missing table, a service the pipeline
provisions), and the pipeline's pass is the independent evidence for that claim.

Before pushing, read `bitbucket-pipelines.yml` and map the branch: a branch listed under
`pipelines.branches` overrides `default`; unlisted branches fall through to `default`. That decides
whether the push can deploy anything at all, which is what the user actually needs to know.
