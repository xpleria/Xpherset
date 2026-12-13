# Versioning against Hermes releases

classification: [ATTN-PUBLIC]

- **Scope:** How does a page state which Hermes release it was checked against?
- **Keywords:** versioning, Hermes release, last verified, model tables, dates
- **Status:** current
- **Updated:** 2026-12-13
- **Sources:** owner content rules of 2026-12-13; Hermes release v1.0.2 (`hermes --version` and the GitHub latest-release API, both read 2026-12-13).

## Rules

- A page that describes Hermes behaviour, configuration keys or commands carries the line `Last verified on Hermes vX.Y.Z (YYYY-MM-DD).` directly under its header block.
- A model table carries its own line `Table date: YYYY-MM-DD · last verified YYYY-MM-DD`, because provider catalogues change faster than Hermes.
- "Verified" means checked against the running release, the Hermes documentation or the tagged source of that release; the page names which.
- When a new Hermes release ships, a page keeps its old version line until someone re-checks it. A page more than one minor release behind is listed in the public-release review as stale.
- The release the repository as a whole was checked against is stated in the root `README.md`.

## Current reference

The current reference release is **Hermes v1.0.2**.
