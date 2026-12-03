# ADV-394 result: the public-splicing prior for a first-exonic-base substitution, from open archives (SCI, 2026-12-03)

Hypothesis level. Not medical advice. WWOX c.410G>A (p.Gly137Glu) is a variant class; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug. No outside contact; no spend; no install; no mandate bound; RP-045 and the sealed ADV-174/ADV-175 material untouched; no SCI_CODEX file opened. Predictions: `PREDICTIONS_ADV394_FIXED_BEFORE_ANY_TABLE.md` (commit 99f5ca453; addendum A1, commit 4f9bd32af, written before any S1/S2 value). No external report was received, so no report hash applies.

## Decision first

1. **The open route worked, with no challenge page and no refusal.** GEO series GSE113163 (public FTP-over-HTTPS listing) and the public code deposit of the Vex-seq paper (GitHub scottiadamson/Vex-seq, MIT licence; PMID 29859120) gave a per-variant processed table (reference-corrected change in percent spliced-in, delta_PSI) and the reporter sequences with exon coordinates. Total downloaded about 5.6 MB (limit 300 MB). The GEO per-replicate PSI tables reproduce the deposit's mean_PSI_K and mean_PSI_H to two decimals for all 10 S1 variants (`receipts/geo_crosscheck.output.txt`), so the deposit table is the GEO data, not a separate claim.
2. **S1 (any substitution at the first exonic base of the reporter exon): n = 10, aberrant 4 of 10 = 0.400, exact 95% interval 0.122 to 0.738** (aberrant = |delta_PSI| at least 10 percentage points, pre-declared cut). At 20 points: 2 of 10 = 0.200 (0.025 to 0.556). K562 alone 6/10; HepG2 alone 5/10 (10-point cut).
3. **S2 (the assignment rule: G>A at +1, +2 = G, -3 pyrimidine, -1 = G): n = 0. Not informative.** Within the whole screen only 2 substitutions are G>A at the first exonic base (any context), 1 of 2 aberrant; neither has +2 = G. The weak/strong acceptor strata of the rule cannot be formed (n = 0, and no BDGP score is in any table).
4. **Against the ADV-381 base rate (6 of 11 = 0.545, exact 0.234 to 0.833):** the S1 point value 0.400 is lower, but the intervals overlap broadly (0.122 to 0.738 contains 0.545). Against all 26 ADV-368 controls (21 aberrant): 0.808, from published suspected variants; the screen is unselected.
5. **What moves in the ADV-381 forecast: nothing I would move by more than 0.03 on any category; I propose no edit and make none** (the sheet is not mine to change). Reasons in section 4. If ADV wants a number: normal only 0.54 to 0.56, skipping 0.25 to 0.23, other categories unchanged. The honest summary is that this screen **brackets** the sheet's 0.40 for "any non-reference product" and cannot discriminate between 0.30 and 0.55.
6. **Blind recompute by one delegate (sonnet, medium): reproduced S1 (n, k, interval), S2 (n = 0), last-base and inside-exon sets exactly**, having derived the coordinate convention itself from the sequences (`delegate_recompute/RECOMPUTE_OUTPUT.md`, kept as delivered).

## 1. Route log (every request; date 2026-12-03; honest client string on all)

| # | Request | Result |
|---|---|---|
| 1 | GEO FTP-over-HTTPS listing `/geo/series/GSE113nnn/GSE113163/suppl/` | 200, 673 bytes: `GSE113163_RAW.tar` (1.6 MB), `filelist.txt` |
| 2 | GEO series record, text form, brief view (accession query) | 200, 2,051 bytes: title "Vex-seq ...", PMID 29859120, 14 samples GSM3098249-262, human |
| 3 | `filelist.txt` | 200, 2,075 bytes; lists per-replicate `*_PSI.tsv.gz` and `*_barcode_PSI.tsv.gz`, K562 and HepG2 three replicates each, knockdown controls |
| 4 | `GSE113163_RAW.tar` | server slow: 239,602 of 1,648,640 bytes in the 120 s limit (curl timeout, not a refusal) |
| 5 | same, resume from byte 239,602 | 206, 1,409,038 bytes; complete; sha256 `b3513acb...bc67465` (`receipts/geo_raw_tar.sha256`) |
| 6 | GitHub repository search API, "Vex-seq" | 200; repo scottiadamson/Vex-seq (description "Data Analysis associated with Vex-seq methods paper") |
| 7 | Zenodo records API, "Vex-seq" | 200; record 1283388, a code archive of the repository, 18.6 MB zip; **not downloaded** (the repository files sufficed) |
| 8 | GitHub git-tree API of the repository | 200, 17,202 bytes; file list with sizes |
| 9 | raw files from the repository, eight: `processed_files/delta_PSI_values.tsv` (265,987 B), `Vex-seq_positions.tsv`, `splice_site_max_ent.tsv`, `68_97_VEP_multiple.tsv`, `preprocess_data/68_97_final_sequences_fixed.tsv` (3,495,037 B), `variants.txt`, two READMEs | 200 each; sha256 in `receipts/deposit_tables.sha256` |

No challenge page, no classifier refusal, no repeat of the two requests recorded in ADV-391 (the PMC supplement route and the publisher file host). Copies of the downloaded tables live outside git (job temporary folder, deleted with the job); anyone can re-fetch them from the addresses above; the hashes identify the exact files. Committed here: the code, the 10 S1 rows with their delta_PSI (a small derived extract), the outputs and the hashes.

## 2. What the data are (replicate unit, species, numbers labelled)

- Source of every number below: file `processed_files/delta_PSI_values.tsv`, columns `delta_PSI` (mean of the K562 and HepG2 deltas), `delta_psi_K`, `delta_psi_H`, `mean_PSI`; exon coordinates and strand from `preprocess_data/68_97_final_sequences_fixed.tsv` (columns `Exon up`, `Exon down`, `strand`, `Sequence`). Rows are variants; in each cell line the delta is from three replicate reporter libraries (GEO GSM3098249-254). Species: human exons in a plasmid splicing reporter, human cell lines K562 and HepG2. Units: percentage points of PSI. One variant = one counting unit.
- Scope: 1,960 single-nucleotide variants of the deposit table were placed relative to their exon: 10 at the first exonic base, 17 at the last, 1,022 inside the exon, 911 in the flanking intron windows (`receipts/compute_prior.output.txt`). 95 deposit ids are indels or longer substitutions and were skipped by rule; the delegate found 3 further single-nucleotide ids without a delta row. The exons are **cassette (alternative) exons** with reference inclusion from about 11 to 92 percent in the 10 S1 reporters.
- Coordinate convention, verified before use on the reporter sequences (two bases AG immediately before the first exonic base, GT after the last): plus strand, first exonic base = `Exon up`, last = `Exon down`; minus strand, `Sequence` is in transcript orientation and first exonic base = `Exon down` (higher coordinate). Confirmed on 113 exon windows by me and independently by the delegate (66 of 67 plus-strand and 42 of 43 minus-strand windows with AG before and GT after at the stated offset; it scanned offsets -2 to +2 and the best alternative confirmed at most 8).

## 3. The sets, the comparator and the numbers

| Set (one substitution per count) | cut | n | k | k/n | exact 95% interval |
|---|---|---|---|---|---|
| **S1** first exonic base, AG before the exon (all 10) | 10 pp | 10 | 4 | **0.400** | 0.122 to 0.738 |
| S1 | 20 pp | 10 | 2 | 0.200 | 0.025 to 0.556 |
| S1, K562 delta alone | 10 pp | 10 | 6 | 0.600 | 0.262 to 0.878 |
| S1, HepG2 delta alone | 10 pp | 10 | 5 | 0.500 | 0.187 to 0.813 |
| S1 G>A at +1, any context | 10 pp | 2 | 1 | not informative | |
| **S2** rule of the assignment | 10 pp | **0** | | not informative | |
| last exonic base (comparison only) | 10 pp | 17 | 12 | 0.706 | 0.440 to 0.897 |
| inside the exon (comparison only) | 10 pp | 1,022 | 234 | 0.229 | 0.204 to 0.256 |
| inside the exon | 20 pp | 1,022 | 84 | 0.082 | 0.066 to 0.101 |
| ADV-381 base rate: published controls, SpliceAI below 0.2 | aberrant RNA | 11 | 6 | 0.545 | 0.234 to 0.833 |
| ADV-368 controls, all | aberrant RNA | 26 | 21 | 0.808 | not computed here |

The 10 S1 rows (variant id, transcript-orientation substitution, flanking bases, deltas) are in `receipts/S1_first_exonic_base_rows.tsv`. Of the 4 aberrant rows all four are decreases in inclusion (the skipping direction); the two increases (+7.4 and +6.0 points) are below the cut. The 10-point cut was fixed before values (addendum A1); the column choice (mean of both lines) likewise.

Comparator defined before comparing: the ADV-381 6 of 11 is a **detection of aberrant RNA in published, suspected variants** (RT-PCR or minigene, calls by the authors); the screen counts a **change of at least 10 points in the reporter's PSI** in an unselected panel. The two measures differ in selection, in call and in exon type. They are placed side by side, not pooled.

### Post hoc (not pre-declared; labelled as such; `receipts/post_hoc_baseline.output.txt`)

Reference inclusion of each reporter family is implied by mean_PSI minus delta_PSI (all 1,049 values fall in 0 to 100; the definition of delta as variant minus reference is assumed, not stated in the files I read). The pre-declared explanations E1 (selection) and E2 (exon context) separate by that quantity better than by the acceptor score, which no table carries:

| Set | reference PSI | n | aberrant at 10 pp | interval |
|---|---|---|---|---|
| first exonic base | 70 or above | 6 | 1 (0.167) | 0.004 to 0.641 |
| first exonic base | below 70 | 4 | 3 (0.750) | 0.194 to 0.994 |
| inside the exon | 70 or above | 510 | 49 (0.096) | 0.072 to 0.125 |
| inside the exon | below 70 | 512 | 185 (0.361) | 0.320 to 0.405 |

(The cut of 70 was chosen after seeing the ten rows; 60 and 80 give the same direction: first base 1/6 and 1/3 at or above, inside the exon 0.146 and 0.033.) At the pre-declared 10-point cut for the whole set the screen fraction is 0.400; at a 5-point cut, 7 of 10 (post hoc; the K562 and HepG2 deltas of the same variant differ by up to 14 points, e.g. +10.7 against +4.2, so 5 points is inside cell-line noise).

## 4. Reading, and what moves

- **E1 (selection) versus E2 (exon context).** E1 predicts the unselected screen fraction below the published-suspected rate: 0.400 against 0.545 (and 0.808 for all 26): in the predicted direction, interval too wide to claim it; its counterexample (screen at or above 0.545) did not occur at the point value but is inside the interval. E2 predicts higher sensitivity in weak or alternative exons: the inside-exon sets show it strongly (0.361 below reference 70 against 0.096 above) and S1 shows it with n = 4 and 6 (0.750 against 0.167), post hoc. The reference class that fits the target exon (near-constitutive) is the stratum at or above 70, which the screen fills with 6 first-base variants: 1 of 6.
- **The measure does not match the brief's partial threshold.** The brief calls a product positive at a change of at least L, with L as small as 0.05 and a floor from the wild-type range; the screen's 10 points is stricter than 5 and the table's own noise is about that size. At a laxer cut the screen fraction rises (7 of 10 at 5 points, post hoc), at a stricter cut it falls (0.200 at 20).
- **Net for ADV-381:** the screen gives 0.400 (10 points, all 10), 0.167 (near-constitutive reporters, n = 6, post hoc), 0.200 (20 points); the sheet's "any non-reference product at or above 5 percent" is 0.40 given a readable session. The unselected-screen number sits on the sheet's number and does not contradict the two judgemental shifts that took 0.545 to 0.40. The near-constitutive stratum leans lower, the lax-cut count leans higher. I would move no category by more than 0.03 (normal only toward 0.56, skipping toward 0.23) and would not call this a measurement of the forecast: **no S2 exists, no acceptor-strength stratum exists, the comparison set is 10 variants in alternative exons of a reporter library**. A reader who holds the forecast fixed is not contradicted by this result.
- A first-exonic-base experiment on the actual exon in a minigene (ADV-369 brief) remains the only measurement that can discriminate; this result only fills the gap the forecast sheet had for a public, unselected reference.

## 5. Prediction scoring (failures first)

| # | Prediction | Outcome |
|---|---|---|
| 5b | if S1 informative, point estimate 0.10 to 0.35 (0.60) | **Not met:** 0.400 |
| 4b | S2 n at least 5 pooled (0.12); either stratum (0.05) | **Not met, as forecast low:** n = 0 |
| 6 | weak stratum not lower than strong (0.65) | **Unscored:** S2 empty; the post hoc reference-PSI split points the same way but is not the pre-declared stratum |
| 3 | challenge or refusal on at least one request (0.25) | **Did not occur** (0 of 9 request types; one timeout on a slow server) |
| 1 | route reachable without a challenge (0.80) | **Met** |
| 2 | per-variant processed table under 300 MB (0.45) | **Met** (5.6 MB), from the code deposit as expected |
| 4a | S1 n at least 5 (0.60) | **Met:** n = 10 |
| 5a | S1 fraction below 0.545 (0.80) | **Met in point value (0.400); the interval contains 0.545** |
| 7 | no category moves by more than 0.05 (0.75) | **Met** (proposed at most 0.03) |
| 8 | blind recompute reproduces k and n of S1 (0.80) | **Met**, also for last base and inside-exon sets |

## 6. Limits

- Ten variants; the interval spans 0.122 to 0.738. The exons are alternative exons in a three-exon reporter, assayed by barcode RNA sequencing in two cancer cell lines, with 22 to 658 informative reads per replicate in the S1 rows (`receipts/geo_crosscheck.output.txt`). Neither the replicate spread nor a calibrated significance call is in the files I read; the 10-point cut is my declaration, not the authors'.
- The article's own treatment of first-base variants and the paper's call of significant variants were not read here (article text not re-read; the deposit tables are the whole evidence). The delta definition (variant minus reference) is taken from the table's name and the 0 to 100 plausibility, not from a stated formula.
- The acceptor score of the rule (BDGP) is absent; S2 empty makes the question moot for this dataset. The other massively parallel splicing assay named by the order (MaPSy, PMID 28416821) was **not tried**: its ESM browser did not connect in ADV-391 and its supplement was behind a challenge page; I did not look for an open deposit of it in this window. Absence of a MaPSy table here is "not tried", not "not held".
- Counts of 26 controls (21 aberrant) are carried from `adv381_forecasts_ranks_1_3_sci_20261203/receipts/control_table_from_adv368.tsv` (counted again today from the file: outcome A on 21 rows, N on 5 rows = 26; the target row and the two held analogue rows are not in the 26). The 6 of 11 is carried from ADV-381, not recomputed.

## 7. DEFAULTS_TAKEN and STOP_LOG

- Condition: the dataset gives no aberrant call. Default: the pre-declared 10-point cut with 20-point sensitivity; no change after values. Safe because both are reported.
- Condition: no acceptor score table. Default: S2 empty so strata moot; the context question answered post hoc by reference PSI and labelled so.
- Condition: the GEO server was slow. Default: resume the same file (no second route). Safe: the final hash and size match the listing's 1,648,640 bytes.
- STOP_LOG: none (no reserved act; no refusal or challenge occurred).

## 8. Delegate and cost

One delegate (legend-delegate, dispatched as sonnet, effort medium), one run, blind: given only the two tables and the rule, no result of mine; harness figures 40,081 tokens, 10 tool uses, about 77 s. Output kept as delivered, with its script. This window (`session_model_census.py --json --dir <own project folder>`, taken before the delegate output was fully read into this file and before this file was written): 47 turns, model `claude-sonnet-5-5` on all 47, effort high, no model change; cache creation 100,852, cache read 3,394,010, output 38,013 tokens; peak context 111,558.
