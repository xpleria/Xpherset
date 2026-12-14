---
classification: [ATTN-PUBLIC]
name: reading-sources-for-model-docs
description: "Use when sourcing doc values. Fetch, read, mark each."
version: 1.1.0
---

# Reading sources for model docs

Use when model inputs need evidence labels for read, snippet, or synthetic values.

## Scope and fetch

- Read the model's field definitions and a representative existing record first. List each requested field and its units, and distinguish the quantities and contexts a field describes.
- If a web extraction omits the cited section or table, find a direct PDF or an author-hosted or institutional copy. Download with `curl -fSL --max-time 25 -o <scratch>/source.pdf <url>`, confirm the file type, then use Poppler’s `pdftotext` if installed, or an available PDF reader or renderer, to locate the exact entry and printed page. Check the original page if headers or columns are ambiguous; search results and omitted sections are leads, not read evidence. Do not rule out figures from a chapter labelled an extended summary or from a text-only extraction; check the rendered pages.

## Fetch

- `web_extract` can fail with a gateway error for whole sessions. Do not stop: `curl -sL -A "Mozilla/5.0" -o x.pdf URL` into `$TMPDIR/src`, then `pdftotext` (poppler is on the git-bash path).
- Publisher PDFs often answer 403. Look for author-hosted or institutional copies via `web_search`, open repositories and, for biomedical articles, the open full-text XML of the Europe PMC service.
- Check the HTTP code and `file x.pdf`: an empty file or an HTML 404 saved as `.pdf` looks like a download.

## Read

- For plotted values, if a PDF renderer is available, render the relevant page with `python -m pypdfium2_cli render <scratch>/source.pdf --pages N -o <scratch> --scale 1.8` or another PDF renderer. Inspect the panel with `vision_analyze`, cropping to retain ticks, units and the legend. Verify the target series against the legend before reading the extent against the ticks; if overview and crop disagree, recheck the axes and don't average conflicting readings. Cite the printed page and figure/panel (state if unnumbered), and label visual spans “read from chart, approx.” Define what was included, such as the main point cloud excluding isolated points. Do not call a visual marginal span a computed percentile or a joint envelope, or substitute a related axis for one the figure doesn't plot.
- Before transferring a value, match the measured quantity, units, instrument, sampling geometry, site, season and conditions. Keep distinct measurements separate, such as room-air and surface-temperature readings. Require the same plot or transect observation for a paired measurement; a methods section saying both variables were collected does not establish a numeric pair. Keep mismatched readings as analogues, not calibration points.
- Distinguish observed range, sample mode, cultivation optimum and physiological limits; uneven sampling or regional conditions can make one a poor proxy for another. For an ordinal indicator table, open the primary export, check the header and exact taxon row, and cite both. Preserve decimal scores and missing markers; a decimal mean of ranks is not a continuous measurement. Do not convert an ordinal score to physical units, a duration or a threshold without a separately justified mapping.
- When a summary's headline and description disagree on identity, verify the keyed entry and adjacent taxa before transferring traits; a correctly titled page can contain a neighbouring taxon's description.
- For columns start with default reading order; try layout mode for tables, and verify uncertain rows on the rendered page.
- Quote only text you saw; if a source's wording is garbled or you paraphrase, do not put it in quotation marks.
- Write small helper scripts as files in the scratch dir (using the active runtime’s approved invocation) and generate tables and headline values from the same output, using one data file so counts in the prose match the tables. Record input assumptions, model/library version and validity range; assert a physical identity or a reference case plus the table schema before inserting the output. Report scenario sweeps as sensitivity, not confidence intervals. Leave out-of-domain cells marked unavailable rather than extrapolating or silently converting missing values to zero.

## Record

- Mark each value with the requested provenance and give author, year, and the exact printed page, table/row or named web section. In a read/abstract-only/not-found brief, reserve **read** for the supporting passage actually inspected, use **abstract-only** when only the abstract supports the value, and mark unverified fields **not found**. Track transferability separately: a read measurement is not automatically a usable model input.
- Apply the project’s documented provenance labels or define a short legend distinguishing direct, derived, second-hand, and synthetic evidence. Count markers by script if reporting totals.
- Reconcile the gap list and source register against the final field matrix before handoff; remove gaps closed by later retrieval and distinguish unread or unavailable material from pages checked without finding the value. In the compact-label scheme, the gap list includes every value not marked R or RD. In the source register distinguish read in full, read in part, retrieved but unread, and refused. Where valid sources disagree, show both and explain which, if either, fits the model field.
