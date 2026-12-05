# ADV-551 — last round of seven identifier edits on four cards (campaign advisor_pilot_20261113)

Measured cost (session_model_census.py --json on this window project folder, at writing): 66 turns, claude-sonnet-5-5, effort high, peak context 157,325 tokens, cache read 6.62 M, output 46.8 k, no delegate.
Window: SCI (orchestrator by stated assumption), no mandate bound, no delegate, own worktree `sci-adv551`. Predictions: `ADV-551_predictions.md` (written before any GEO page, PubMed record or paper was opened).
Order kept: (1) assignment, ADV-549 result, the four card paragraphs and the repo tables read; (2) predictions written; (3) sources opened (GEO series and sample pages, PubMed esearch/esummary, PMC12996706 body); (4) edits written by `apply_edits.py` (each old string matches exactly once); (5) build, section check, dose scan, card compare, tests.
No dose, concentration or amount of any drug is added or kept. The only numbers added are accessions, group sizes, nuclei counts and PubMed record counts.

## 1. Verdict in one block

All seven items are repaired by KIND A (5 items: T2, N1, N2, N3, R1) or KIND B (2 items: T1, C1), as 8 string replacements (N3 needs two) in the one card source `continuous_compounds/README.md`. Rebuilt page: 242 cards, ONLY the four named cards differ, new section hash `b185be0475b695bbda8f364eb0e18c76dcb66879131c061b8c55cd3730c25da8` (base `6774570bebf37491cdca9310dd926e00928656aafd916803412a4172f631aaf9`, the ADV-547 hash, rebuilt from main `06a485be1` in this window); tag, strand, role, title, Decision block, HTML skeleton and link targets identical on the four cards; 0 unreviewed dosing hits (base and new). Diff in section 3. The decision of the series (stop on these cards if the diff holds) is ADV's; the diff is written to be read as a diff.

## 2. Predictions against outcome

| Prediction | Outcome |
|---|---|
| 1 T1 is KIND B | Held. |
| 2 T2 strings recoverable from the repo (0.6) | Held: the three strings are in `ADV-529_result.md` T-neg. I re-ran them today: 3, 0 and 9 records, as printed there. I also read the 12 titles (see 4.2): ADV-529's gloss of query 3 ("the GABA-A tracer route") is looser than the records, so the card says "none a GAT-1 occupancy measurement by title". |
| 3 C1 is KIND B (0.6) | Held. |
| 4 H1: GEO design matches the repo tables | Held for all three series. H2 held in part: the series page alone is not the card's n. GSE158681 deposits 14 samples in three contrasts (global null 3 v 2, neuronal deletion 2 v 3, neural-stem-cell deletion 2 v 2); the card and `bulk.tsv` use the neuronal-deletion contrast (2 v 3). GSE156243 states 4 wild-type samples were run and 2 failed quality control; the card uses 2 v 4. A bare accession would therefore mislead, so the sentences say "neuronal knockout". |
| 5 N2 takes the accession and "one pooled library per genotype" only | Different: I wrote the accession and the nuclei totals (3182 control, 2920 knockout), because ADV-549 asked for pool sizes and they are verifiable twice (series description and barcode lines of the deposited matrices in `files/geo/GSE158684`). I did NOT write "pooled library": the series lists 4 + 4 sample records but states that two matrices (one per genotype) are provided; how many animals or libraries sit in a matrix is not printed, so the card keeps its own words "one deposited count matrix per genotype". |
| 6 N3 stage 2 confirmed (0.85) | Held, with a finding I had not predicted: the four-week brain increase is reported for the **pooled** twelve (the authors combined the groups "given the comparable trajectories"); within the healthy group alone the four-week paired test is not significant. The edit says "analysed pooled for the brain result". |
| 7 characters: NR under about 220, riboflavin under about 180 | NR +336 (miss: three identifiers plus a neuronal and age qualifier, and the nuclei totals), riboflavin +121 (held), tiagabine +341 (the three query strings are the identifier; not predicted), carisbamate -42. |
| 8 diff reader finds an error in my seven edits (0.2) | Open: this is the diff ADV reads. |

## 3. The diff: every changed sentence

Card source: `disease-models/wwox/research/drug_repurposing/continuous_compounds/README.md`. Characters are of the rendered card text (card_compare.py): tiagabine 2333 → 2674 (+341), carisbamate 3185 → 3143 (-42), nicotinamide riboside 1881 → 2217 (+336), riboflavin 1191 → 1312 (+121). Full machine output: `LOG_card_compare.txt`.

### 3.1 Tiagabine hydrochloride

**T1 — KIND B (delete).**
- OLD: "Source-reviewed additions of 2026-12-05 (open full text; one is a preprint) do not change this card's deferred status."
- NEW: (deleted). The dated note stays reachable through the card's own last link ("Reviewed additions of 2026-12-05", `tiagabine/reviewed_delta_20261205.md`); the card's last sentence still says that none of this is a WWOX experiment.
- Quoted passage: none (a deletion; the sentence named no paper).

**T2 — KIND A (query strings inside the sentence).**
- OLD: "No human GAT-1 occupancy by tiagabine was found in PubMed on 2026-12-05 (three abstract-level queries)."
- NEW: "No human GAT-1 occupancy by tiagabine was found in PubMed (abstract-level search, 2026-12-05) with: (1) tiagabine[tiab] AND (occupancy[tiab] OR "GAT-1"[tiab]) AND (PET[tiab] OR positron[tiab]), 3 records, all radioligand-development papers by title, none a human occupancy measurement; (2) (GAT-1[tiab] OR GAT1[tiab] OR "GABA transporter"[tiab]) AND (PET[tiab] OR positron[tiab]) AND (human[tiab] OR humans[tiab] OR volunteers[tiab]) AND occupancy[tiab], 0 records; (3) tiagabine[tiab] AND flumazenil[tiab], 9 records, none a GAT-1 occupancy measurement by title."
- Source: strings from `ADV-529_result.md` T-neg; re-run today by NCBI esearch (counts 3, 0, 9; the same PMIDs as in T-neg for query 1: 41945380, 40908122, 29763549). Titles read (esummary): query 1 = "Discovery of the First Brain-Penetrant Radioligands for Visualizing the GABA Transporter 1 (GAT-1)...", "Toward Imaging of the GABA Transporter Type 1 In Vivo: Quantitative Evaluation of 4 Novel PET Radiotracers in Nonhuman Primates", "Development of Positron Emission Tomography Radiotracers for the GABA Transporter 1"; query 3 = nine records, one of them the card's own human flumazenil study (PMID 18615011), others flumazenil-binding or unrelated pharmacology titles (a rat migraine study, a baboon self-administration study, a liver-disease pharmacokinetics update). Corpus: PubMed only, abstract level, no full-text search; a second reader is still needed if a decision rests on the negative (roadmap check 3).

### 3.2 Carisbamate

**C1 — KIND B (delete the phrase).**
- OLD: "Retain as an exposure-conditional comparator for late recruitment; no pediatric WWOX trial priority is assigned now."
- NEW: "Retain as an exposure-conditional comparator; no pediatric WWOX trial priority is assigned now."
- Quoted passage: none. The phrase's origin is "late circuit recruitment" in `carisbamate/exposure_and_disposition_20261127.md` (Decision line), which the card does not reproduce and which an outside reader cannot resolve in one clause; the note keeps it. The card has no separate Decision block, so the retention statement is the card's decision line: the comparator role and the no-priority statement are unchanged, only the "for late recruitment" qualifier leaves the card.

### 3.3 Nicotinamide riboside chloride

**N1 — KIND A.**
- OLD: "NMNAT2 RNA decreases in three WWOX bulk profiles (mouse cortex, mouse hippocampus, human organoids)."
- NEW: "NMNAT2 RNA decreases, control against knockout, in three WWOX bulk profiles: mouse cortex (GSE158682, 4 v 3 samples), mouse hippocampus (GSE158681, 2 v 3) and human organoids (GSE156243, 2 v 4); the mouse knockout is neuronal, at postnatal day 17."
- Quoted passages (GEO series pages and sample records, opened 2026-12-05): GSE158682 overall design "CRTX-S-KO (n=3) samples comapred to the CRTX-S-Ctrl (N=4)", samples "age: P17", "genotype: Wwox deletion in neurons". GSE158681 overall design "WT (n=3) vs KO (n=2), S-Ctrl (n=2) vs S-KO (n=3), N-WT (n=2) vs N-KO (n=2)", the S samples "Hippocampus", "age: P17", "Wwox deletion in neurons". GSE156243 overall design "4 KO samples and 2 WT samples were included in final analysis, after 2 WT samples failed quality control". Group order and unit: control first, knockout second; unit = one GEO sample (one RNA-seq library); the group sizes equal the `wt_n`/`ko_n` columns of `nicotinamide_riboside/bulk.tsv` for NMNAT2 in the three models. The direction of the NMNAT2 change (cortex -0.23, hippocampus -0.27, organoid -0.69 on the table's delta scale, every leave-one-out range below zero) is unchanged and is not re-derived here.

**N2 — KIND A.**
- OLD: "In mouse hippocampal nuclei, from one deposited count matrix per genotype, NMNAT2 RNA is lower relative to all four measurable neuronal markers in both excitatory and inhibitory nuclei."
- NEW: "In mouse hippocampal nuclei at postnatal day 17 (GSE158684, one deposited count matrix per genotype: 3182 control and 2920 neuronal-knockout nuclei), NMNAT2 RNA is lower relative to all four measurable neuronal markers in both excitatory and inhibitory nuclei."
- Quoted passages: GSE158684 overall design "hippocampal nuclei were isolated from S-Control (total number of nuclei, 3182) and S-KO (total number of nuclei, 2920)"; data processing "Two raw count matrices are provided, one for S-Control and one for S-KO treated samples"; samples "age: P17", "Wwox deletion in neurons". Independent check: the deposited barcode files `GSE158684_ctrl_filtered_barcodes.tsv.gz` and `..._ko_...` in `files/geo/GSE158684` have 3182 and 2920 lines. The analysis itself (axon_markers.tsv, classes exc/inh) uses a subset of these nuclei per class.

**N3a, N3b — KIND A (two replacements in one sentence).**
- OLD: "In a spectroscopy study of healthy adults given oral NR (PMID 41858901), whole-blood NAD rose in all six by day 8 while the occipital-lobe NAD signal did not rise at group level; in a second stage the authors report a measurable cerebral increase after four weeks of treatment."
- NEW: "In a two-stage spectroscopy study of oral NR (PMID 41858901), whole-blood NAD rose in all six healthy adults of stage 1 by day 8 while the occipital-lobe NAD signal did not rise at group level; in a second stage (six healthy adults and six people with Parkinson's disease, analysed pooled for the brain result) the authors report a measurable cerebral increase after four weeks of treatment."
- Quoted passages (PMC12996706 body, via NCBI efetch): "Stage 1 was a crossover PK study with NR and NMN on six healthy volunteers (3 female/3 male). Stage 2 was a parallel group PK study with NR on six healthy volunteers (3 female/3 male) and six PwPs (3 female/3 male)."; "Given the comparable trajectories in both groups, data were combined for secondary analysis" followed by the pooled brain result (rise over four weeks, paired test significant in the pooled cohort). Not written on the card, but read: within the healthy group alone the four-week paired brain test is not significant (p between 0.05 and 0.06) and within the Parkinson's group it is; this is why the card now says "pooled".

### 3.4 Riboflavin

**R1 — KIND A.**
- OLD: "...seen in juvenile Wwox-deficient mouse hippocampus and cortex and in a human knockout organoid, did not reproduce in adult Wwox P47T mouse hippocampus (GSE215425, five against five animals; two of the three rose)."
- NEW: "...seen in juvenile mouse hippocampus (GSE158681, 2 control against 3 neuronal-knockout samples) and cortex (GSE158682, 4 against 3) and in a human knockout organoid (GSE156243, 2 wild-type against 4 knockout samples), did not reproduce in adult Wwox P47T mouse hippocampus (GSE215425, five against five animals; two of the three rose)."
- Quoted passages: as N1 (the same three series, the same contrasts). Direction checked against `riboflavin/screen.tsv`: SLC52A2, RFK and FLAD1 are negative in all nine model contrasts (delta -0.24 to -1.07, every leave-one-out range below zero). "Wwox-deficient" is replaced by the series' own "neuronal knockout" because the two mouse series delete Wwox in neurons only.

## 4. What was checked, and how

### 4.1 Rebuild and checks (all from this worktree, merged main `06a485be1`)

| Check | Result |
|---|---|
| Pages build base and new (`repurposing_shareable_package.py --pages-out`) | base section hash = ADV-547's `6774570b...` (485,718 bytes); new `b185be04...` (486,494 bytes) |
| `ADV-464/section_check.py` base v new | 242 cards both; added [], removed []; changed = carisbamate, nicotinamide_riboside, riboflavin, tiagabine (`LOG_section_check_base_vs_new.txt`) |
| `ADV-551/card_compare.py` | on the four cards: HTML skeleton identical, link targets identical (4, 3, 5, 6), Decision block text identical; the only text differences are the sentences of section 3 (`LOG_card_compare.txt`) |
| `ADV-476/dose_scan.py --reviewed` on both builds | TOTAL unreviewed dosing hits 0, reviewed non-dosing hits 5, 42 files, base and new (`LOG_dose_scan_new.txt`) |
| `repurposing_view.py check` and `repurposing_shareable_package.py --check` | "view is current (full, it)", "view is current (shareable, en)", "package is current" |
| `scripts/test_structured_data_integrity.py` | Ran 5 tests, OK (result read before committing) |
| `framework/scripts/test_repurposing_compound_analyses.py` | Ran 10 tests, OK |
| `framework/scripts/test_repurposing_view.py` | Ran 241 tests in 959 s, OK (`LOG_test_repurposing_view.txt`; the "STALE" and "FAIL (1 violation)" lines in that log are the test's own negative cases, as in the ADV-547 log) |

### 4.2 Hypotheses

H1 (the identifiers sat in sibling tables and the series pages agree with them) is the finding: all seven items were mechanical once the repo tables were checked against GEO and PubMed. H2 (n used differs from n deposited) held in part and changed the wording of N1 and R1 (section 2, row 4). Counterexample to H1 that was looked for and not found: any group size in `bulk.tsv` that disagrees with the series design.

## 5. Observations beyond the seven (not edited; ADV decides)

1. **The orphan lead-in remains on 11 other cards.** After T1, "Source-reviewed additions of 2026-12-05 ..." still appears 11 times in `continuous_compounds/README.md`, in seven wordings; the carisbamate card carries one of them ("Source-reviewed additions of 2026-12-05, each at its stated depth and none changing the disposition, comparison or next step.") followed by sentences that do carry identifiers (PMIDs 36828035, 18494790, 21123672). The new ADV rule (a pointer to a dated note that carries no identifier is deleted) would delete the pointer part on those cards; the order limited this round to four cards and seven items, so none was touched. T1 was the only such pointer among the items read in ADV-549.
2. **"initial recruitment" on the carisbamate card** ("...matched sodium charge, recovery and initial recruitment") has the same unresolved referent as C1's "late recruitment". ADV-549 did not flag it and it is not among the seven; unedited.
3. **Nuclei per matrix:** GSE158684 lists 4 + 4 sample records but provides one aggregated matrix per genotype (the card's "pool"); the number of animals behind a matrix is not printed. The card states what is deposited and not an animal number.
4. **Query 3 of the tiagabine negative** returns nine records of which only the human flumazenil study and a few related titles concern binding; the card now says "none a GAT-1 occupancy measurement by title" and not "the GABA-A tracer route".

## 6. Merge with ADV-550 and landing

ADV-550 (generator edit and cards on metformin, free Neu5Ac and in-vivo exposure figures) had not landed on `development/main` when this result was written (fetch at `06a485be1`, no new commits). Before the final build I merge main again; if ADV-550 has landed, the line below states whether any of the four cards is among its cards and the section hash is recomputed.

Merge line: `git fetch development main` at the end of the window showed no commit beyond `06a485be1`, so ADV-550 had not landed and no merge was needed; whether any of the four cards is among ADV-550's cards could not be tested and is open for whoever lands second (the two edits are separate sentences: this round touches only the eight strings of section 3). The section hash `b185be04...` is for main `06a485be1` plus this round; if ADV-550 lands first it must be recomputed after the merge.

## 7. Validation rule (ADV-551)

- **Decision changed.** Whether the series on tiagabine, carisbamate, nicotinamide riboside and riboflavin stops after this round. Answer from this window: the seven items are repaired as listed in section 3, no wrong number, direction or claim was touched, and the seven edits can be read as a diff; the stop is ADV's call.
- **Minimum useful result.** The old / new / kind / quoted-passage table for every changed sentence (section 3), the rebuilt section hash, the four-card-only change and the zero dosing hits (section 4): delivered.
- **GO action.** ADV reads section 3 as a diff; if it holds, the series stops on these cards (PEA and citicoline already deploy as is).
- **NO-GO consequence.** If the diff reader finds a fault in one of the eight replacements, that sentence is repaired alone; nothing else on the cards changes.
- **Inconclusive use.** The three minor ADV-549 items (T2, C1, N3) were single-reader judgements; T2 and N3 are now identifier-complete, C1 is deleted, not defined. If the diff reader disagrees on C1 the remedy is a KIND A definition of "recruitment", which needs the disposition note's meaning in one clause.

## 8. Limits

Group sizes and accessions are read from GEO series and sample pages and from the repo tables; no count matrix or expression value was recomputed. PubMed negative: abstract level, one database, today only. PMC12996706 read at body depth through NCBI efetch (no Europe PMC, no publisher page). No classifier or safeguard refusal occurred; no 403 or challenge page was served by any NCBI endpoint used. No private table, no individual-level detail, no outside contact beyond NCBI (PubMed, GEO, PMC). SCI_CODEX was not contacted, woken, edited or directed; the held ADV-407 worktree and the frozen RP-045 material were not read.

## 9. Cost and landing (filled at the end)

Landing: one commit on branch `worktree-sci-adv551`, landed with `safe_push.py` (line below, if the gate passed).
