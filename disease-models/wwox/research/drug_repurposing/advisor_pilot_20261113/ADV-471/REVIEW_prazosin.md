# ADV-471 · independent review · prazosin dossier (continuous compound #234)

Reviewer: SCI window, 2026-12-04, no mandate. Dossier read from the SCI_CODEX branch tip `codex/sci-trigonelline-20261202` by `git archive` into a private temp folder (read-only; no branch, ref or ledger touched). Research use only; not medical advice. No dose, concentration or exposure figure of any drug is written here: where the dossier carries one, this record says "matches" or "differs" and names the table or sentence, not the value.

Dossier files opened: `README.md`, `pretest.md`, `access.tsv`, `derived.tsv`, `bulk.tsv`, `mixture.tsv`, `replay.py`, `replay_expression.py` (`cell_types.tsv` not opened beyond its file name).

## 1 · Identifiers (resolved before any statement; PubMed esummary, 2026-12-04)

| PMID | First author, year, journal | DOI | PMC | Dossier link resolves to the same paper |
|---|---|---|---|---|
| 38570661 | Rupprecht, 2024, Nat Neurosci, "Centripetal integration of past events in hippocampal astrocytes regulated by locus coeruleus" | 10.1038/s41593-024-01612-8 | PMC11089000 | yes |
| 24138901 | Ding, 2013, Cell Calcium, α1-adrenergic receptors, cortical astrocytes, awake mice | 10.1016/j.ceca.2013.09.001 | PMC3858490 | yes |
| 19201164 | Hillman, 2009, Epilepsy Res, α1A activation increases inhibitory tone in CA1 | 10.1016/j.eplepsyres.2008.12.007 | PMC2699218 | yes |
| 23253775 | Harati, 2012, J Neuroinflammation, juvenile and adult BBB and endothelin-1 | 10.1186/1742-2094-9-273 | PMC3547749 | yes |
| 28755207 | Keeshin, 2017, Neurol Ther, pediatric PTSD retrospective chart review | 10.1007/s40120-017-0078-4 | PMC5700900 | yes |
| 33850681 | Hudson, 2021, Ment Health Clin, low-dose prazosin, PTSD nightmares | 10.9740/mhc.2021.03.045 | PMC8019540 | yes |

No identifier mismatch. Note: the README links these by DOI or PMC id only; the PMIDs are in `access.tsv`, not beside the links (clause 1 of the three checks asks for the PMID beside any DOI/PMC link).

## 2 · Coverage of cited sources (target: every cited source reached)

| Source cited | Depth reached | Where |
|---|---|---|
| Rupprecht 2024 main text and Fig. 8 legend | open full text (PMC XML via E-utilities) | printed lags, session counts, legend |
| Rupprecht source-data workbook (MOESM18) | **the file itself, sheets Panel f, g, h, k; SHA-256 equal to the dossier's** | recomputed independently |
| Rupprecht Supplementary Fig. S13 (PDF p. 17) | **not opened** | the per-animal pairing is read from the workbook and the main-text legend instead; the legend states saline first day, prazosin second day |
| Ding 2013, Hillman 2009, Harati 2012, Keeshin 2017, Hudson 2021 | open full text (PMC XML) | all numbers below |
| DailyMed label (set id in `access.tsv`) | open (SPL XML, HTTP 200) | see claim 17 |
| Held kainate combination audit (`RESULT_ADV276_STEP2_BATCH1_SCI_20261125.md`, on `main`) | opened | claim 16 |
| GEO GSE158681 (hippocampus bulk), GSE158682 (cortex bulk) | public TPM tables downloaded fresh; genes mapped through Ensembl REST (mouse transcripts of Adra1d, Itpr2) | claims 12–13, independent of the dossier's replay |
| GEO GSE158684 (hippocampal nuclei), GSE156243 (organoids) | **not reached** | the nuclei table `mixture.tsv` was read only for its internal arithmetic; the organoid values were compared only with the dossier's own `bulk.tsv` |

## 3 · Claims and verdicts

Labels: REPRODUCES / FAILS / NOT CHECKABLE (route closed or data not public) / NOT CHECKED (reachable, not reached in this window). "Unit" is the replicate unit.

| # | Claim in README | Source row | Verdict |
|---|---|---|---|
| 1 | Paired calcium-to-paw lags (four mice, saline vs prazosin) | Rupprecht workbook, sheet `Panel h`, AE3:AG6 (unit: mouse, session average, mouse) | REPRODUCES (four pairs identical) |
| 2 | Mean paired increase 1.82 s, median 1.25 s, leave-one-mouse-out range 1.07–2.19 s, sign reference 0.125 | recomputed from claim 1 by hand: differences 0.70, 4.07, 0.70, 1.80; mean 1.8175; median 1.25; leave-one-mouse-out means 2.19, 1.07, 2.19 and 1.82; two-sided exact sign 2×(1/16) | REPRODUCES |
| 3 | Vehicle always first; day, carryover and treatment confounded | Rupprecht Fig. 8 legend: "first day with saline injection, second day with prazosin" | REPRODUCES |
| 4 | Printed session-average lags 4.5 and 5.9 s | Rupprecht main text, Results on Fig. 8h | REPRODUCES |
| 5 | Fig. 8f caption 19 control and 8 prazosin sessions; worksheet has 18 and 8 | caption: "Nineteen versus eight … n = 4 mice"; workbook sheet `Panel f`: 18 control rows, 8 prazosin rows | REPRODUCES (the caption/worksheet discrepancy is real) |
| 6 | Fig. 8g caption 6 control and 17 prazosin stimuli; worksheet 7 and 18 headers | caption "17 air puffs for prazosin, six for control"; sheet `Panel g` header columns 1–7 and 1–18 | REPRODUCES |
| 7 | Global calcium −34%, paw movement −61% (session medians, unpaired) | recomputed medians from sheet `Panel f`: 5.589 → 3.677 and 0.0851 → 0.0336 (workbook units) | REPRODUCES |
| 8 | Fig. 8i–k: across-animal response 45.7% (vehicle) and 18.4% (prazosin) of baseline; prazosin lower in all three mice; one treated mouse near zero | sheet `Panel k`, three animals × three timepoints averaged per animal: vehicle 0.5365, 0.2751, 0.5586 → 0.4567; prazosin 0.2527, 0.0002, 0.2993 → 0.1841 | REPRODUCES |
| 9 | Ding Fig. 3E and 4B: four mice; 20 baseline and 16 drug startle trials; waves "almost eliminated" | Ding Fig. 3E legend "prazosin: 20 trials baseline, 16 trials with drug in 4 animals"; Fig. 4B legend "n = 4 animals (prazosin, control)" | REPRODUCES (the source says startle responses were "eliminated"; the dossier wrote "reduced", weaker than the source) |
| 10 | Hillman: interneuron firing 203% → 141% (50-unit phenylephrine step), pyramidal 36% → 71% with 5-MU; sIPSC 153% → 115%; zero-Mg population spikes 70±5% → 96±0.3%; picrotoxin 93±2%; male P14–P22 rat | Hillman Results and Fig. 1, 2D, 4 legends; Methods "Male Sprague-Dawley … P14–P22" | REPRODUCES (all eight figures and the species/age/sex) |
| 11 | Hillman n: "n=5 for Figs. 1–2 and n=8 for Fig. 4"; mIPSC and evoked IPSC effects absent | Fig. 1 and 2D n = 5; Fig. 4 n = 8; but the mIPSC panel (2D, miniature) is n = 3 and the evoked-IPSC panel (2F) n = 8 | PARTLY: n = 5 for Figs. 1–2 is imprecise (two panels of Fig. 2 have n = 3 and n = 8); the conclusion (no mIPSC or evoked effect) reproduces |
| 12 | Harati P21/P84 male Wistar; vehicle Kp,uu at the two ages; after endothelin-1; free plasma changes; p = 0.11 for juvenile; n = three or five per group | Harati Results, Table 1 and Fig. 5 legend | REPRODUCES for the printed pairs of ratios and plasma values, but see claim 13 |
| 13 | Juvenile free plasma after endothelin-1 (from the Results sentence) | Harati Results gives one value; **the Discussion of the same paper gives a different value for the same comparison** (same control value, P < 0.05) | **DIFFERENT NUMBER inside the source**: the dossier carried the Results value and did not mention that the Discussion disagrees. Direction unchanged; the product arithmetic of claim 14 would shift for the juvenile arm |
| 14 | Product of group means (four values) | recomputed the four products from the dossier's own printed ratios and plasma values (values not repeated here) | REPRODUCES to two decimals |
| 15 | Keeshin: 40 youth, 34 followed, aged 5–18; sleep score 7.32 → 3.09; 27/34 TF-CBT; 8/34 side effects, 23.5% vs 26% in abstract | Keeshin Results, Table 1 and Table 2 | REPRODUCES (the abstract's 26% is the source's own inconsistency, which the dossier noted) |
| 15b | Hudson: 24/42 improved, 5/42 no change, 13/42 no outcome | Hudson Results and Discussion | REPRODUCES |
| 16 | Held kainate three-antagonist study: mean convulsion duration 115 → 204 s; treated n = 7, vehicle n = 6 later survivors; survival differed | `RESULT_ADV276_STEP2_BATCH1_SCI_20261125.md` | REPRODUCES |
| 17 | US label: no established pediatric safety or effectiveness; orthostatic hypotension, syncope, drowsiness | label text: "Safety and effectiveness in children have not been established"; syncope/postural hypotension and "dizziness or drowsiness" present | REPRODUCES. Unstated limit: the set id is **one repackager's label** of the old-format text, headed "Usage in children"; it is not shown to be the reference-listed label |
| 18 | WWOX mouse hippocampus, log2 ratio with +1 offset: Adra1d −1.54, Itpr2 −0.69; cortex −0.57 and −0.51; omission of one sample at a time keeps direction | independent: GEO TPM tables, transcripts of each gene summed per sample, log2(x+1) group-mean difference: hippocampus −1.5419 and −0.6854 (controls n = 2, knockouts n = 3); cortex −0.5698 and −0.5097 (controls n = 4, knockouts n = 3). Leave-one-out ranges in `bulk.tsv` are all negative | REPRODUCES, with an unstated limit: **the README gives no sample numbers beside these values**; hippocampus has two control samples |
| 19 | Human organoids +0.32 and +0.66; pooled hippocampal nuclei Adra1a 36.0→46.0, astrocytes and inhibitory classes | dossier's own `bulk.tsv` and `mixture.tsv` agree with the README (and within-class plus class-weight terms sum to the pooled change) | NOT CHECKED against GEO (GSE156243: two vs four samples, not stated in the README; GSE158684 not downloaded) |
| 20 | "Single pooled specimens" / "no basis to assume exaggerated glial signal" | interpretive | NOT TESTABLE; stated as a limit by the dossier |

Replay: `replay.py` executed on the SHA-identical workbook; its 23 output rows equal `derived.tsv` (diff empty). `replay_expression.py` could **not** be run: it imports code from two other dossier folders (`cannabidivarin`, `copper_histidinate`) and then a module `analyze` that is not in the exported folder set; the expression claims were therefore reproduced by my own route (claim 18), not by the producer's replay.

## 4 · Counts

20 claim groups (claims 1–19 including 15b; claim 20 is interpretive and not counted): **15 reproduce outright (1–10, 12, 14, 15, 15b, 16); 2 reproduce with an added unstated limit (17, 18); 1 partly (11); 1 different number inside the source (13); 1 not checked (19); 0 fail** in the sense of a carried number that disagrees with its source. Claim 13 is the nearest to a failure: a number the source states two ways.

## 5 · Unstated limits found

1. Harati: Results and Discussion disagree on the juvenile free-plasma value after endothelin-1; the dossier used one without saying so (claim 13).
2. The label is a single repackager's text (claim 17).
3. Replicate counts of the expression contrasts are not beside the numbers; hippocampus controls n = 2 (claim 18).
4. Hillman n by panel (claim 11).
5. Rupprecht Supplementary Fig. S13 and the nuclei and organoid series were not reached by this review.

## 6 · Could a reviewed note reach `main`

No folder `continuous_compounds/prazosin/` exists on `main` and the card generator reads `continuous_compounds/README.md` rows and `<slug>/README.md` on `main`, so a note beside a missing README creates no card. Landing path: SCI_CODEX's own landing of the chain (programme row, checkpoint entry, `prazosin/README.md` and support files) after the operator lifts the recorded pause; owner of the note: the reviewer; order: the ADV host. Not to be copied: every concentration and exposure figure (in the Harati rows, in the pediatric rows and in the Hillman text), the label-derived dosing language, and the dossier's verdict sentence as if reviewed. The link to the existing adrenergic line on `main` is the held kainate combination audit, which the dossier cites by relative path and which exists on `main`.

Fragile on its face? The verdict ("retain as conditional ex vivo comparator; defer systemic pediatric priority; net sign unresolved") is hedged and survives this review unchanged; nothing found moves it.
