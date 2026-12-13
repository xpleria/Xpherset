# Reading a large SQL dump

classification: [ATTN-PUBLIC]

A large MySQL-compatible SQL dump can provide schema evidence without loading it into a database.

## Shape of the file

- One `INSERT INTO \`table\` (cols) VALUES (...);` per statement, values comma-separated inside
  parentheses, several tuples per statement.
- **Statements span multiple physical lines**, and the newlines are literal `\n` escapes *and* real
  line breaks: a `sample_records.notes` value carries `\r\n` escapes, while the tuple itself is broken
  across lines. Never parse per line.
- Distinguish SQL NULL from quoted text according to the exporter's syntax and escaping rules.
- `CREATE TABLE` blocks give columns, but keys and unique constraints arrive later as
  `ALTER TABLE ... ADD ...` (see pitfall 7 in SKILL.md).
- A table can be dead: present, populated, referenced by nothing. Say so explicitly rather than
  documenting it as if it were live.

## Procedure

1. `grep -n '^INSERT INTO' dump.sql | cut -c1-60` — gives the statement line numbers and shows how
   many statements per table (a big table is many statements; a small one is one). Use it to find
   the region you need instead of scanning the file.
2. Supply the dump path and requested table names to a validated, dialect-aware SQL parser. Report each requested table’s statement, parsed-row and rejected-row counts. Fail on unsupported syntax, malformed or incomplete statements, and rejected rows; do not silently replace undecodable bytes. Validate against representative multiline and escaped values before using results.

## Traps that produced wrong results here

1. **Off-by-one on the table name.** `"INSERT INTO "` is 12 characters, so the backtick is at index
   12 and `line.index("`", 12)` *is* that backtick: the slice `line[12:index]` is empty and every
   table is silently skipped. Use `line.index("`", 13)` with `line[13:...]`.
2. **A literal space where the file has a newline.** The header line ends `VALUES`, so a pattern
   written as `VALUES (.*)` never matches; use `VALUES\s*(.*)` with `re.S`.
3. **Per-line parsing on a multi-line statement.** Both the header and each tuple can wrap; only the
   accumulated statement is parseable.
4. **No self-check.** Print per-table `statements / rows parsed / rows rejected` and compare the
   counts against a `count(*)`-style endpoint before you quote any number.

## Row counts, accurately

Compare like-for-like counts from a comparable live snapshot, recording timestamps and consistency limits. `MAX(id)` alone proves neither row count nor snapshot equivalence.

## Publishing the result

Extract once, then write the findings into the database reference page: table list with engine and
row counts, the columns worth annotating, the reference/lookup tables with their ids, and the
relationships the schema cannot express (polymorphic owner columns, ids that appear only as magic
numbers in code, one-to-one side tables). Record the derived content→term inventory there too — it is
what an agent would otherwise reopen the dump to compute.
