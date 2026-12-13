# FTPS recon and drift verification for a hand-deployed site

classification: [ATTN-PUBLIC]

Use when the application is published by hand (FTP/panel, no pipeline) and the documentation must
state what production actually runs. Use the approved credential store.

## 0. Handle the credentials safely

Never execute a credential file as shell. Retrieve credentials from an approved store, write a mode-600 curl config in a protected scratch directory, pass it with `--config`, and remove it on exit. Use `--ssl-reqd`; never downgrade on TLS failure, and stop on certificate-name mismatch. Redact host and account names in public examples; never print secrets.

## 1. Establish the account's scope before writing anything

```bash
curl -sS --ssl-reqd --config "$FTP_AUTH_CONFIG" "ftp://$FTP_HOST/"
```

The listing tells you what the account is rooted at, which decides every path you document:

- **A chroot shows a directory that is not the hosting account's home** — the paths in the
  application's own error output (an absolute server path in a backtrace) are the tell. A denied
  `cd` to the level above (`Server denied you to change to the given directory`) confirms you cannot
  walk up.
- **`/` on the FTP account is frequently the site's document root**, in which case a sibling
  checkout directory visible there is *inside* the served tree, and another project deploying with
  `REMOTE_PATH=/` would land on top of this site. Say so in the deploy doc.
- Configuration values may be placeholders. Verify the remote directory by listing it and record only the observed value.

## 2. Drift check: does production match the repository?

The cheap, high-value test — download a handful of files that matter and diff them against the
tree. This is what converts "the repo is the site" from an assumption into a statement:

Supply `ENTRY_POINT` and `CONFIG_FILE` as existing sample paths. For each, download to a fresh destination in a private scratch directory; compare it only if curl succeeds, and report download failures separately. Check line endings before calling a difference drift.

Read the result precisely:

- **`diff --strip-trailing-cr` clean** — the file is the same content, uploaded with different line
  endings. Not drift. State it that way so a later reader does not chase it.
- **A difference that is an appended block** — usually host-panel additions (a PHP handler in
  `.htaccess`). Characterise it, and make the deploy doc say which copy is authoritative.
- **A genuinely different body** — the repo is behind or ahead of production. Say which direction,
  because "production is newer" changes how a maintainer deploys.
- Pick the files that carry the most meaning (entry point, request pipeline, config, the piece being
  documented). A whole-tree hash sweep over FTP is not worth the time; a dozen well-chosen files is.

## 3. What exists only on the server

List the directories the repo does not track (upload targets, generated files, and older script copies)
and document them as server-only. Uploads are additive: nothing removes them, and a reader who
equates repo content with the live site will be wrong in a way that matters when the site is
replaced.

## 4. Uploading, and the mirror trap

```bash
# one file (the normal case) — the local path must be a native path for a native curl
curl -sS --ssl-reqd --ftp-create-dirs --config "$FTP_AUTH_CONFIG" \
     -T "$LOCAL" "ftp://$FTP_HOST/$REMOTE"

# several files: loop. Do NOT expect -T to mirror a directory.
while IFS= read -r f; do
  curl -sS --ssl-reqd --ftp-create-dirs --config "$FTP_AUTH_CONFIG" -T "$f" "ftp://$FTP_HOST/$f" && echo "uploaded $f"
done <<'EOF'
example/entry.php
example/config.php
EOF
```

**`curl -T` takes a file, never a directory** — `-T <dir>/` fails with
`(26) Failed to open/read local data`. A mirroring tool (`lftp`'s `mirror`) would do it in one
command, but lftp/wget/ncftp are commonly absent on a Windows workstation; check before promising it.

Verify by reading the file back and diffing (§2) rather than trusting the upload's exit status, and
confirm any probe file you created is gone afterwards.

## 5. Rollback

Roll back only from an independently verified previous deployment artifact or commit; local HEAD is not proof of what was deployed. Verify the artifact and explain what a database restore would discard.
