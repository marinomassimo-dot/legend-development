# ADV-811 — dash-blind search

HE (ACTOR_ID `plan`), 2026-12-22.

## Ruling

**No wrapper. The record search now treats the dash characters as one.** Sessions are told not to grep
the two large registries and to use `registry_records.py`, and that tool matched literally: it was the
place where a character could hide a record, and a wrapper beside it would not have been used there.

## What it was missing

`get --theme`, before the change:

- `case-control` and `case–control` (U+2013) returned different sets: 23 records for the first and 1 for the
  second, counted at `--hops 0` on `7a92b531b`. Both now return the same 25. (The first version of this note
  said "2" for the second; that number was not a measured record count and is withdrawn.)
- `SEC-MALS` and `SEC–MALS` returned one record each, **not the same one**. Both now return both (2).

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

## Addendum, 2026-12-22 (ADV-818): the twenty terms, and which count "413 to 441" is

**Which count.** "413 to 441" is a count of **records whose own text contains the term**, summed over the
terms below, over the 2,317 records of the seven record surfaces, at commit `7a92b531b`. It is **not** the
output of `registry_records.py get --theme`, which defaults to `--hops 1` and adds linked neighbours that do
not contain the term (for `case-control`: 910 output lines at `--hops 1`, 699 at `--hops 0`, the same for
both spellings). For a count, use `--hops 0` or the `records_containing` figure in the output.

Both figures were recomputed after the first run, with the same 20 terms:

| Tree | Plain `-` | Dashes folded | Difference | Terms that differ |
|---|---|---|---|---|
| `7a92b531b` (the figure quoted above) | 413 | 441 | 28 | 12 |
| `eca1a66c4` (main, later the same day) | 415 | 441 | 26 | 11 |

The ASCII count moved by 2 because three lines changed in `paper_registry_current.md` and
`discovery_ledger_current.md` in between. The 20 terms reproduce 413 and 441 and so are consistent with the
figure; Science found that many 20-term subsets would too, so I cannot show that they are the same list I
used the first time beyond that it was typed from this one.

The terms: wwox-dee, wwox-ko, w-aav, one-way, genotype-phenotype, dose-response, case-control, blood-brain,
protein-protein, ww1-ww2, wwox-brca1, wwox-erbb4, wwox-dvl, sec-mals, domain-containing, drug-resistant,
vigabatrin-associated, gaba-transaminase, hypoxia-ischaemia, medium-chain.

Terms that differ at `7a92b531b`: one-way, genotype-phenotype, dose-response, case-control, blood-brain,
protein-protein, ww1-ww2, wwox-brca1, wwox-erbb4, wwox-dvl, sec-mals, drug-resistant.

Correction to the first version of this note: it said `case–control` returned 2 records. Measured at
`--hops 0` on `7a92b531b`, `case-control` returned 23 records and `case–control` 1; after the fix both return
25. The "2" was not a record count.
