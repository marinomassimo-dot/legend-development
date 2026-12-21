# ADV-793 · what the thirty `codex/sci-*` branches hold

IT Orchestrator, 2026-12-21. Read only toward history: nothing landed, merged, rebased, deleted or pushed from these refs.

## Result

* **One linear stack, not thirty separate branches.** Every ref is an ancestor of `codex/sci-trigonelline-20261202` (104 commits, no merges, merge base `8c46b7227`). Each ref adds one compound to the one before it.
* **Whole stack from the merge base:** 307 files, 10,807 insertions, 56 deletions. 299 added files (30 compound dossiers in `continuous_compounds/`, 25 session evaluations) and 8 modified files.
* **Counts from the merge base are cumulative.** `acetone` shows 163 files and 6,845 lines because it includes the 15 compounds under it; its own increment (4 commits) is 14 files, 8 of them new, and 234 inserted lines. The last commit alone (3 files, 16 insertions) is not the increment.
* **Not on `main`:** 0 of 30 dossier folders, 0 of 299 added files as identical content, 0 of 25 session evaluations by path.
* **Kind:** each dossier is a `README.md` with a decision, a frozen pretest, TSV tables (sources, derived values) and Python replays. No figures.
* **Already reviewed on `main`:** 7 of 30, no failed claim (ADV-469, 471, 472, 479, 487). 3 more review attempts were blocked (ADV-470). 20 have no review.
* **Second copy:** `/home/desktop/legend-codex-sci-stack-2026-12-20.bundle` (ADV-754). Checked today: SHA-256 matches, `git bundle verify` reports complete history, its 30 heads equal the live refs. It is on the same disk. `ls-remote` returns no `codex/sci-*` head on `development` or `origin`.

## Verdict

None is a duplicate and none is scaffolding as content. The three-way verdict does not separate the thirty; review status does. "Worth landing" means not on `main` and not scaffolding. I did not re-read the science.

As refs, 29 of the 30 names are intermediate checkpoints: the tip alone keeps everything. Losing any other ref loses nothing while a descendant exists. Losing the tip alone loses only the trigonelline increment.

**Nothing needs landing tonight.** The recorded route is SCI_CODEX's own landing path, after the operator lifts its pause (ADV-487 review record).

## Per branch

"From merge base" is files / insertions. "Own" is the difference from the previous ref in the stack: files touched / of them new / insertions.

| # | `codex/sci-…` | from merge base | own | dossier md / tsv / py | review on `main` | verdict |
|---|---|---|---|---|---|---|
| 1 | `nitrazepam-20261129` | 12 / 189 | 12 / 6 / 189 | 2 / 2 / 1 | ADV-470 review blocked | worth landing, review first |
| 2 | `lonafarnib-20261129` | 22 / 634 | 16 / 10 / 452 | 2 / 5 / 2 | reviewed, ADV-471, 479: no failed claim | worth landing |
| 3 | `hymecromone-20261129` | 33 / 1,235 | 17 / 11 / 608 | 2 / 6 / 2 | none | worth landing, review first |
| 4 | `trofinetide-20261129` | 43 / 1,834 | 16 / 10 / 606 | 2 / 5 / 2 | none | worth landing, review first |
| 5 | `hmb-20261129` | 56 / 2,677 | 19 / 13 / 850 | 2 / 7 / 3 | none | worth landing, review first |
| 6 | `flunarizine-20261129` | 64 / 2,951 | 14 / 8 / 281 | 2 / 4 / 1 | ADV-470 review blocked | worth landing, review first |
| 7 | `bovine-lactoferrin-20261129` | 71 / 3,220 | 13 / 7 / 276 | 2 / 3 / 1 | reviewed, ADV-469, 472: no failed claim | worth landing |
| 8 | `mefenamic-acid-20261129` | 85 / 3,878 | 20 / 14 / 665 | 2 / 9 / 2 | none | worth landing, review first |
| 9 | `prazosin-20261129` | 95 / 4,303 | 16 / 10 / 432 | 2 / 5 / 2 | reviewed, ADV-471: no failed claim | worth landing |
| 10 | `gamma-tocopherol-20261129` | 104 / 4,619 | 15 / 9 / 323 | 2 / 5 / 1 | none | worth landing, review first |
| 11 | `succinic-acid-20261129` | 116 / 5,067 | 18 / 12 / 455 | 2 / 7 / 2 | none | worth landing, review first |
| 12 | `ethotoin-20261129` | 123 / 5,383 | 13 / 7 / 323 | 2 / 3 / 1 | none | worth landing, review first |
| 13 | `glucosamine-sulfate-20261129` | 131 / 5,862 | 14 / 8 / 486 | 3 / 3 / 1 | none | worth landing, review first |
| 14 | `progabide-20261129` | 143 / 6,161 | 18 / 12 / 306 | 3 / 6 / 2 | none | worth landing, review first |
| 15 | `dapagliflozin-20261129` | 155 / 6,618 | 18 / 12 / 464 | 3 / 6 / 2 | none | worth landing, review first |
| 16 | `acetone-20261129` | 163 / 6,845 | 14 / 8 / 234 | 3 / 3 / 1 | none | worth landing, review first |
| 17 | `l-tyrosine-20261129` | 174 / 7,182 | 17 / 11 / 344 | 3 / 5 / 2 | none | worth landing, review first |
| 18 | `clorazepate-20261129` | 182 / 7,461 | 14 / 8 / 286 | 3 / 3 / 1 | none | worth landing, review first |
| 19 | `tizanidine-20261129` | 192 / 7,742 | 16 / 10 / 288 | 3 / 4 / 2 | none | worth landing, review first |
| 20 | `l-5htp-20261129` | 203 / 8,021 | 17 / 11 / 286 | 3 / 5 / 2 | none | worth landing, review first |
| 21 | `trihexyphenidyl-20261129` | 213 / 8,200 | 16 / 9 / 186 | 3 / 4 / 1 | reviewed, ADV-487: no failed claim | worth landing |
| 22 | `magnesium-l-threonate-20261129` | 223 / 8,434 | 17 / 10 / 241 | 3 / 4 / 2 | none | worth landing, review first |
| 23 | `ethyl-pyruvate-20261129` | 233 / 8,666 | 16 / 10 / 239 | 3 / 4 / 2 | reviewed, ADV-471: no failed claim | worth landing |
| 24 | `trimethadione-20261129` | 241 / 8,841 | 14 / 8 / 182 | 3 / 3 / 1 | reviewed, ADV-469: no failed claim | worth landing |
| 25 | `tetra-o-acetyl-mannac-20261129` | 254 / 9,071 | 19 / 13 / 237 | 3 / 6 / 3 | none | worth landing, review first |
| 26 | `tramiprosate-20261202` | 268 / 9,421 | 20 / 13 / 357 | 3 / 7 / 3 | none | worth landing, review first |
| 27 | `d-serine-20261202` | 284 / 10,028 | 22 / 16 / 614 | 3 / 9 / 4 | reviewed, ADV-469: no failed claim | worth landing |
| 28 | `tiratricol-20261202` | 293 / 10,318 | 15 / 9 / 297 | 2 / 5 / 2 | ADV-470 review blocked | worth landing, review first |
| 29 | `vinpocetine-20261202` | 300 / 10,537 | 13 / 7 / 226 | 2 / 4 / 1 | none | worth landing, review first |
| 30 | `trigonelline-20261202` | 307 / 10,807 | 13 / 7 / 277 | 2 / 4 / 1 | none | worth landing, review first |

The own insertions add up to more than 10,807 because later increments rewrite lines of the shared files.

## What a landing would have to handle

* The dossier folders are pure additions. The 8 modified files have all changed on `main` since the merge base too: `continuous_compounds/README.md`, the receipt ledger, `coverage_report.md`, `reading_state.md`, `state_manifest_current.md`, and `ranking.json`, `selections.tsv`, `unit_inputs.tsv`.
* The stack appends 267 rows to the hash-chained receipt ledger (160 partial full text, 93 abstract only, 14 queried) and `main` has appended 107 to the same base. The two chains cannot be merged as text; the rows would have to be recorded again. Only 10 to 19 of the 267 match an identifier `main`'s ledger already holds, depending on which fields are compared.
* In the 23 unreviewed dossiers, 228 of 265 source identifiers (PMID, PMC, DOI; counted per dossier) appear nowhere on `main`.

## Method and limits

* Equivalence was checked by blob hash, by folder name under `continuous_compounds/` and by first-level headings on `main`. Neighbours found, none an equivalent: `cav3_pair_adv009_20261115` (flunarizine, channel question only), the HE broad sheet naming tiratricol, the ManNAc files (a different compound from tetra-O-acetyl-ManNAc). An analysis inside a file whose name and heading do not mention the compound would be missed.
* Sampling: every ref was counted; contents were opened for only a few dossiers.
* Not covered: untracked or ignored raw inputs the replays may have used outside git.
