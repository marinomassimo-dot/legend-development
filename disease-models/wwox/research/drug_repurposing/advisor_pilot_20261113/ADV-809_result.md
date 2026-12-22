# ADV-809 · character variants of one term inside the repository

IT Orchestrator, 2026-12-22. Measurement only: no file edited except this note, no normalisation, no view or ranking regeneration. The census script was run from the job directory and is not shipped; its definitions are below so the numbers can be re-derived.

## What was measured

All tracked text files under `disease-models/` (md, json, jsonl, tsv, txt: 18,519 files) at `origin/main` on 2026-12-22. A *term* is a token of letters and digits joined by one or more dash characters, each part holding a letter; its key is the token lower-cased with every dash replaced by ASCII `-`. Dash characters counted: ASCII `-`, U+2010, U+2011, U+2012, U+2013, U+2212. The em dash (U+2014) is excluded, as it is punctuation and not a joiner. A key is **multi-form** when the same key occurs with two or more dash characters.

Layers (a file is in exactly one): **C4** = the four scientific current files (4 files). **CW** = C4 plus every other `*_current.md` under `disease-models/` and every `.md` in `registries/` (22 files; this includes `discovery_ledger_current.md`, a reasoning-layer file whose name says "current"). **AN** = `analysis/` (247). **VERB** = the receipt ledger and the deep-dive manifests, which carry quotations (601). **RS** = the rest of `research/` (17,634, mostly the campaign's notes, packets and views). **OT** = other (11).

Limits: the token rule misses a term split by a space (so "WW domain–containing" is caught as `domain-containing` and "size-exclusion chromatography–multiangle" is caught as `chromatography-multiangle`); it counts forms, not meanings; the held full texts under `files/` are untracked and were not scanned.

## Result 1 · which terms exist in more than one form

| Layer | Files | Distinct keys | Keys with any non-ASCII form | Multi-form keys | Keys with a hyphen-lookalike (U+2010/2011/2012/2212) |
|---|---|---|---|---|---|
| C4 (four current files) | 4 | 3,566 | 73 | **31** | 15 (in 2 files) |
| CW (all current + registries) | 22 | 4,361 | 109 | **31** | 11 (in 3 files) |
| AN (analysis) | 247 | 13,866 | 393 | 155 | 139 (in 26 files) |
| VERB (receipts, manifests) | 601 | 12,809 | 436 | 267 | 284 (in 61 files) |
| RS | 17,634 | 78,229 | 1,562 | 940 | 591 (in 162 files) |

The 31 multi-form keys of CW, by what the second form is:

- **Hyphen-lookalike (5):** `wwox-dee` (14 files ASCII, 1 U+2010: `full_text_queue_current.md`), `wwox-ko` (7 / 1), `w-aav` (3 / 1), `one-way` (3 / 1), `wwox-as1` (1 / 1, U+2011, `batch_queue.md`). These are never typed on purpose; they come from copying out of a PDF or HTML.
- **En dash at a joint of two terms or a range (24):** `genotype-phenotype`, `dose-response`, `case-control`, `blood-brain`, `protein-protein`, `kaplan-meier`, `mann-whitney`, `shrake-rupley`, `ww1-ww2`, `wwox-brca1`, `wwox-atm`, `wwox-myc`, `wwox-mtor`, `wwox-erbb4`, `wwox-dvl`, `ezrin-wwox`, `gst-wwox`, `medium-high`, `p1-p5`, `p0-p5`, `s1-s2`, `s1-s6`, `ev1-ev5`, `a-g`. The en dash is the typographic convention for a pair or a range, so it is correct, and the ASCII form of the same joint is the lesser typography.
- **En dash inside a compound the source wrote that way (2):** `sec-mals` and `domain-containing` (the official name "WW domain–containing oxidoreductase").

C4 has the same shape: 10 lookalikes (`drug-resistant`, `vigabatrin-associated`, `case-control`, `metabolome-genome-wide`, `gaba-transaminase`, `alpha-adrenergic`, `hypoxia-ischaemia`, `medium-chain`, `glut1-ds`, and one mixed `b-cell-specific`) and 21 en dashes.

## Result 2 · does one file carry both forms

Yes, and often. Counting a file once per key it carries in both forms: **C4 28 (key, file) pairs in 4 files; CW 24 pairs in 5 files** (`discovery_ledger_current.md` 10, `full_text_queue_current.md` 9, `working_model_history.md` 3, `dismissal_ledger_current.md` 1, `batch_queue.md` 1). In C4: `paper_registry_current.md` 23 keys, `claim_registry_current.md` 3, `working_model_current.md` 1, `literature_tracking_log_current.md` 1.

**SEC-MALS corrected.** ADV counted 1 file ASCII and 1 file with U+2013 among current and registry files. The census finds **one file carrying both**: `research/discovery_ledger_current.md`, ASCII at line 910 (inside a `REVIVAL_TRIGGER`: "any SEC-MALS, native-PAGE, crosslinking, analytical ultracentrifugation or deposited structure showing self-association of WWOX") and U+2013 at line 1623 (an Italian evidence line, "NMR+ITC+SEC–MALS convergenti nel frammento"). Neither of the four scientific current files names SEC-MALS in any form. Across all of `disease-models/` (git grep -F, explicit code points): ASCII in 18 files, U+2013 in 7. So the within-file case ADV's decision rule describes ("one file carries both forms") holds, but it is a file of the reasoning layer, and each of the two lines is individually correct.

The other two terms ADV sampled, re-measured on my definition: `sds-page` CW 2 files ASCII, 0 other (C4 1); `co-immunoprecipitation` CW 3 ASCII, 0 other (C4 2). My counts are one lower than ADV's (3 and 4); the difference is a file-set difference I cannot see from here (my CW is 22 `.md` files), not a disagreement about a character.

## Result 3 · do the canonical and analysis layers disagree

Systematically, in one direction. Of the 1,481 keys that C4 shares with AN, the form sets differ for 90 (6%); of the 1,867 that CW shares with AN, for 100 (5%). The pattern in the largest cases is the same: the canonical files are ASCII and analysis carries the same key in ASCII plus a few lookalikes (`wild-type` 109 files ASCII and 5 U+2010 in AN against 11 ASCII in CW; `co-immunoprecipitation`, `log-rank` 14 and 6; `spike-wave`, `rna-seq`, `half-life`). In the other direction a form exists in canon and not in analysis for 18 keys (C4) and 24 (CW). The analysis and research layers hold the lookalikes because they are written from copied source text; canon holds few because it is written in prose and reviewed.

**Effect on search, the number that matters.** For keys that have a non-ASCII form somewhere, a search for the ASCII spelling alone misses the file in: C4 4 of 4 files, CW 16 of 22, AN 145 of 247, VERB 89 of 601, RS 1,106 of 17,634. These counts are inflated by pair and range en dashes that nobody would search for in ASCII; on the lookalikes alone (the cases where the searcher cannot see the difference), the files are C4 2 of 4, CW 3 of 22, AN 26 of 247, VERB 61 of 601, RS 162 of 17,634.

## Is it a class, or three incidents around one term

A class. Three terms sampled by hand was a sample, and it was not unrepresentative: 31 multi-form keys in the four current files and in the wider current set alike, 11 to 15 hyphen-lookalike keys in canon, 139 in analysis. What the census does **not** show is how many of those hide a claim: SEC-MALS hid one because a sentence asserted an absence of it. The other 30 canon keys were not read for that, and I do not claim the rest are harmless or harmful.

## Recommendation: a search wrapper; normalisation only for the lookalikes, later and optional

1. **Normalising is not right for most of the variants.** 24 of the 31 CW keys and 21 of the 31 C4 keys are en dashes that are correct typography (pairs, ranges, named pairs). Folding them to ASCII would make the text worse and erase the difference between a joint and a compound.
2. **Verbatim quotation cannot be normalised in 2 of the 3 places it lives.** The receipt ledger holds 307 lookalike characters and 1,222 en dashes and is hash-chained: it cannot be edited at all (`fulltext_receipts.py verify` would halt LEGEND). The deep-dive manifests hold 980 lookalike characters in 143 of 600 files; they are quotations, and editing them changes reviewed locators. The quote matcher in `deepdive_manifest.py` is already blind to the dash character (`_match_key` keeps only alphanumerics, with a separate guard on decisive characters), so quotation verification would not break either way; it is search that fails.
3. **A wrapper fixes all layers at once, including the ones that cannot be edited.** It would fold U+2010 to U+2013 and U+2212 to `-` in both pattern and text (so "SEC-MALS" finds all three forms), print which file used which form, and take `-F`. Nothing in `framework/scripts/` does that today: `git grep` for the dash code points in the scripts finds a clause splitter and two test files, no search tool. Placement belongs to Harness (RP-081): a small addition to the scripts README row that routes "find a term" beside the two-registry rule, and one script.
4. **Normalisation of the lookalikes only**, in non-quotation prose of canon. A second count, by character join (any alphanumeric on both sides of a U+2010/2011/2012/2212, including numeric ranges, which the term rule above excludes), gives in the four scientific current files: `working_model_current.md` 2, `claim_registry_current.md` 4 (3 of them inside a quotation on the line, so they must stay), `paper_registry_current.md` 22 (0 inside a quotation), `literature_tracking_log_current.md` 2: 30 joins, of which 27 outside a quotation. (The term table's "15 keys in 2 files" and these 30 joins in 4 files measure different things: the first needs a letter in each part, the second does not.) The other current files add more. That is a BATCH_COMMIT act of about 27 record-scoped operations for a benefit the wrapper already gives, so I would not run it unless a reader of those files asks for it. Doing nothing about canon text is defensible once the wrapper exists.
5. **A cheap guard against recurrence at the source:** none proposed; the lookalikes come from copied PDF text and I measured no tool that writes them.

## Paste line for RP-015

"ADV-809 (IT, 2026-12-22): census of dash variants over 18,519 tracked text files in disease-models/. The four current files hold 31 multi-form terms (10 hyphen-lookalikes, 21 en dashes); 22 current-and-registry files hold 31 (5 and 26). SEC-MALS: the same file, discovery_ledger_current.md, carries ASCII (line 910, a REVIVAL_TRIGGER) and U+2013 (line 1623); neither scientific current file names it. Canon is mostly correct en-dash typography (pairs and ranges) plus a few copied lookalikes; analysis holds 139 lookalike keys. Not three incidents: a class, size above. Normalising is wrong for most variants and impossible for the hash-chained receipt ledger and the quotation manifests; the quote matcher is already dash-blind. Recommendation: one search wrapper (RP-081), no normalisation edit."

*Correction, same day (IT): the first version of item 4 gave "about 28 operations" and mixed the two counts above; the 30 joins, 27 outside quotations, are re-derived from the per-file counts.*
