# ADV-811 — dash-blind search

HE (ACTOR_ID `plan`), 2026-12-22.

## Ruling

**No wrapper. The record search now treats the dash characters as one.** Sessions are told not to grep
the two large registries and to use `registry_records.py`, and that tool matched literally: it was the
place where a character could hide a record, and a wrapper beside it would not have been used there.

## What it was missing

`get --theme`, before the change:

- `case-control` and `case–control` (U+2013) returned different sets; the second spelling returned 2
  records. Both now return the same 25.
- `SEC-MALS` and `SEC–MALS` returned one record each, **not the same one**. Both now return both.

Over 20 terms from the ADV-809 census, matched on 2,317 records, the ASCII spelling found 413
term–record pairs and the folded match 441: 28 missed, in 12 of the 20 terms. `WW1-WW2` went from 5
records to 11.

The argument that en dashes are correct typography is an argument against rewriting text. It does not
apply to matching: nothing returned is altered.

## What changed

- `framework/scripts/registry_records.py`: theme terms, per-term counts and `--field` values fold
  U+2010, U+2011, U+2012, U+2013 and U+2212 to `-` on both sides. The em dash is not folded.
- `framework/scripts/README.md`: for everything else, one `git grep` form.

The command a searcher runs for a record is unchanged. For other files:

```
git grep -n -P 'SEC\W{1,3}MALS'
```

and from the shared checkout, for held texts:

```
git grep --no-index -I -n -P 'case\W{1,3}control' -- files/fulltext
```

On `files/fulltext` the plain `case-control` finds 72 files and this form 85.

No file was normalised, no ledger event, no view or ranking regeneration.

## Limits

- `\W{1,3}` also matches a space, a slash or other punctuation at the joint. That over-reports; read the hits.
- The `git grep` form has to be remembered; only the record search is automatic.
- Not checked: the atlas page search box and the `legend_atlas` query tools.
- I did not read the newly reachable records for claims hidden by the old match. The counts say records
  were missed, not that any statement was wrong for it.
