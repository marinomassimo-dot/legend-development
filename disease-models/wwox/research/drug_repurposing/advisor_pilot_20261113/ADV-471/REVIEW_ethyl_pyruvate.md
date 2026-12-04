# ADV-471 · independent review · ethyl pyruvate dossier (continuous compound #248)

Reviewer: SCI window, 2026-12-04, no mandate. Dossier read from the SCI_CODEX branch tip `codex/sci-trigonelline-20261202` by `git archive` into a private temp folder (read-only; no branch, ref or ledger touched). Research use only; not medical advice. No dose, regimen, bath or exposure figure of any drug is written here: where the dossier carries one, this record says "matches" and names the table, sentence or panel, not the value.

Dossier files opened: `README.md`, `first_pass_20261129.md`, `pretest.md` (first lines), `access.tsv`, `quant_inputs.tsv` (via the replay), `comparison.tsv`, `wwox_bulk.tsv`, `replay_comparison.py`, `replay_expression.py` (header only).

## 1 · Identifiers (resolved before any statement; PubMed esummary and PMC id converter, 2026-12-04)

| PMID | First author, year, journal | DOI | PMC | Resolves as the dossier says |
|---|---|---|---|---|
| 17893460 | Zeng, 2007, Anesthesiology, ethyl pyruvate vs pyruvate, neonatal rat cortical slices | 10.1097/01.anes.0000281898.01966.1e | none | yes |
| 27059390 | Moro, 2016, Brain Res, pyruvate after traumatic brain injury (cortical contusion) | 10.1016/j.brainres.2016.04.005 | PMC4899222 | yes |
| 26422524 | Lopalco, 2016, J Pharm Sci, pyruvic acid decarboxylation with peroxide; ethyl pyruvate adduct | 10.1002/jps.24653 | PMC4814373 | yes |
| 25333921 | Shin, 2015, Mol Med, ethyl pyruvate, calcium chelation, HMGB1 | 10.2119/molmed.2014.00039 | PMC4365067 (abstract only in the PMC XML) | yes |
| 30134799 | He, 2018, Mol Med, HMGB1/TLR4/MD-2 by SPR (corrected version) | 10.1186/s10020-018-0023-8 | PMC6085627 | yes |
| 20348922 | Maroso, 2010, Nat Med, TLR4 and HMGB1 in ictogenesis | 10.1038/nm.2127 | none | yes |
| 18835526 | Bennett-Guerrero, 2009, J Cardiothorac Vasc Anesth, phase II ethyl pyruvate | 10.1053/j.jvca.2008.08.005 | none | yes |
| 16213467 | Li, 2005, Biochem Pharmacol, plasma esterases | 10.1016/j.bcp.2005.09.002 | none | yes |
| 33035271 | whole-blood study, PLOS ONE 2020 | 10.1371/journal.pone.0240541 | PMC7546475 | yes |
| 30958803 | JCI retraction notice 2019;129(5):2166 of Walker 2017 (PMID 28504645) | 10.1172/JCI129285 | PMC6486347 | yes |
| 30290271 | Hussain, 2019, Neurobiol Dis, Wwox deletion, interneurons | 10.1016/j.nbd.2018.09.026 | PMC7104842 | yes (held dossier exists on `main`: `fulltext_dossiers/PMID30290271.md`) |

No identifier mismatch. The README links most sources by URL or PMC id with the PMID beside them; the retraction and He links carry no PMID in the README (they are in `access.tsv`).

## 2 · Coverage of cited sources (target: every cited source reached)

| Source | Depth reached |
|---|---|
| Zeng 2007 | indexed abstract only (publisher PDF returns HTTP 403 for the dossier; not retried here); abstract read in full |
| Moro 2016, Lopalco 2016, He 2018, PLOS ONE 2020 | open full text (PMC XML) |
| Shin 2015 | open full text (publisher PDF, HTTP 200, text extracted); the PMC XML carries the abstract only |
| Maroso 2010, Bennett-Guerrero 2009, Li 2005 | indexed abstracts (the dossier also used abstracts) |
| JCI retraction notice | open web page, notice text read |
| Held WWOX dossier PMID 30290271 | file exists on `main`; contains the three phenotype words (gliosis, IL-6, interneuron: 7 hits) — content not read beyond that |
| GSE158681, GSE158682 | public TPM tables downloaded fresh; Ensembl REST for mouse transcripts; recomputed independently |
| GSE156243 (organoids) | **not reached** |
| PubChem formula masses | not opened; the ratio was recomputed from masses 110.04 and 116.1x quoted in `first_pass_20261129.md` |

## 3 · Claims and verdicts

| # | Claim in README | Source row | Verdict |
|---|---|---|---|
| 1 | P7 rat cortical slices after imposed oxidative injury: both compounds enter reported TCA metabolites; ATP and N-acetylaspartate preservation favored the ester; ester plus radical scavenger preserved ATP best; abstract gives neither replication unit nor ATP effect size | Zeng abstract Results and Conclusion | REPRODUCES. Unstated: the abstract says "pyruvate", not "sodium pyruvate"; and the **README row omits the abstract's TUNEL result (ester arm with less than half the positive cells of the pyruvate or scavenger arms), which favours the ester**; `first_pass_20261129.md` does carry it |
| 2 | Moro: sodium pyruvate improved the dentate-gyrus interhemispheric glucose-utilization measure compared with the ester, p<0.05, 10 rats per treatment; Fig. 4 | Moro Results on Fig. 4 and abstract | REPRODUCES (dentate gyrus, p<0.05 versus the ester arm; n=10 per injury arm). Unstated in the row: the abstract concludes the ester was "as effective" as the salt for neuroprotection and that the ester also improved glucose metabolism in four regions; the dentate gyrus is the one region reported with a salt advantage. The row is correct but selective |
| 3 | Nominal sodium-to-ester molar ratio of the administered amounts is 26.38 | Moro abstract and Methods amounts; mass ratio recomputed with 110.04 and 116.11–116.12 | REPRODUCES (26.38) |
| 4 | Lopalco: pyruvate forms acetate at pH 7.4 | abstract: decarboxylation to acetic acid over pH 2–9, rate independent of pH above 7 | REPRODUCES |
| 5 | Ester peroxide adduct 42.7, 62.4, 72.7% of observed ester species at pH 5, 25 °C, at three peroxide levels | Lopalco Table 2 (oxo + hydrated + adduct sum to 100% in each row) | REPRODUCES |
| 6 | The same adducts as 42.7, 31.2, 24.2% of each starting peroxide pool | recomputed: percent × ester amount ÷ peroxide amount | REPRODUCES arithmetically. Unstated assumption: that the observed ester species equal the whole starting ester (NMR integration of three forms, no hydrolysis term) |
| 7 | Shin: paired second high-K⁺ calcium fluorescence peak as a percent of the first at three nominal ester levels: 66.4, 56.0, 41.4 (n = 44, 50, 60 cells); vehicle first and second means both 0.47 (29 cells) | Shin Results on Fig. 1B/1C; cell counts as printed | REPRODUCES (all three percents, all four cell counts, vehicle value). The README's replay labels the locator Fig. 1C; the text cites Fig. 1B for the highest level; not resolved panel by panel |
| 8 | BV2 cells, ionophore, calcium addback restored HMGB1 phosphorylation (Fig. 7E, four independent experiments) | Fig. 7 legend: "Representative images from four independent experiments … (n = 4)" | REPRODUCES |
| 9 | "Cell-free dye effects appeared at higher nominal concentrations and pyruvate interfered optically" | Shin chelation assay section | NOT CHECKED (reachable in the PDF; not read) |
| 10 | He: SPR apparent affinity favoured disulfide over reduced HMGB1 9.36-fold for TLR4–MD-2 (0.42 vs 3.93 µM), nearly identical for TLR4 alone (0.64 vs 0.65 µM); three repeats | He Fig. 2 caption and Results | REPRODUCES; 3.93/0.42 = 9.357. Unstated: the ± values are fit errors of one representative sensorgram per condition ("representative of three repeats"), not replicate SDs; the non-oxidizable mutant arm (weaker binding to TLR4 alone than either of the other two forms) was not carried; the publisher correction exists and the corrected version was used |
| 11 | Maroso: HMGB1 and TLR4 antagonists suppressed seizure precipitation and recurrence in acquired epilepsy mouse | Maroso abstract: "Antagonists of HMGB1 and TLR4 retard seizure precipitation and decrease acute and chronic seizure recurrence" | REPRODUCES |
| 12 | Retraction: Walker JCI epilepsy-biomarker paper; notice names HMGB1 isoform measurements in Figs. 1B, 2, 4A, 5A and Supplementary Fig. 3 as unreliable | JCI notice text, same five panels, "unreliable and likely to be fraudulent" | REPRODUCES. The notice also says the corresponding author states the ELISA total-HMGB1 data (Figs. 1A, 3, 4B and the totals inside 1B, 2, 4A) are reliable; the dossier excludes the whole paper's inferences, which is more conservative than the notice |
| 13 | Held WWOX dossier records gliosis, IL-6 elevation, loss of subsets of inhibitory interneurons (P17 hippocampus) | `PMID30290271.md` on `main`, three phenotype words present | PARTLY CHECKED (words present; the specific P17 hippocampus assignment not read) |
| 14 | HMGB1 KO-minus-control mean log2(1+expression): +0.252 cortex (4 control, 3 KO), −0.808 hippocampus (2 control, 3 KO), −0.244 organoids (2, 4) | independent: GEO TPM tables, transcripts summed per sample: cortex +0.2522, hippocampus −0.8084 | REPRODUCES for the two mouse panels; organoid NOT CHECKED. The sample numbers are printed in the README (unlike the prazosin dossier) |
| 15 | TLR4 directions differ between panels and mean normalized values below one; LY96 rises in both mouse panels; SLC16A7 and MPC2 decline in all three systems | independent mouse values: Tlr4 −0.30 (cortex) and +0.14 (hippocampus), mean TPM below one in all four mouse group means; Ly96 +0.61 and +0.95; Slc16a7 −0.96 and −0.93; Mpc2 −0.25 and −0.99 | REPRODUCES for the mouse panels; the "all three systems" part needs the organoid series: NOT CHECKED |
| 16 | Cardiac trial: 49 ester, 53 placebo, no clinical or systemic inflammatory difference | Bennett-Guerrero abstract: placebo n = 53, ester n = 49, no statistically significant differences | REPRODUCES |
| 17 | Species esterase difference | Li abstract: human plasma has no carboxylesterase, in contrast to mouse, rat and others | REPRODUCES |
| 18 | Whole blood: 35 adult citrated samples; impedance mean 11.7 to 7.8 Ω at the upper nominal addition, −33.3% | PLOS ONE abstract and Fig. 1 legend ("WB samples (n = 35)"); 43 healthy male volunteers aged 27–47 recruited overall | REPRODUCES. Unstated: healthy male volunteers only; samples are not stated to be 35 donors |
| 19 | Source-integrity and interpretive statements (no WWOX exposure data, hypothesis, discriminating comparison) | interpretive | NOT TESTABLE as claims |

Replay: `replay_comparison.py` executed; output **equals** `comparison.tsv` (diff empty). `replay_expression.py` not run (same dependency pattern as the prazosin dossier: it reuses a manifest and code in two other dossier folders); the mouse expression values were reproduced by my own route (claims 14–15).

## 4 · Counts

18 testable claim groups (1–18): **14 reproduce outright** (1–8, 10, 11, 12, 16, 17, 18); **2 reproduce for the parts reached with an organoid arm NOT CHECKED** (14, 15); **1 partly checked** (13); **1 NOT CHECKED** (9); **0 fail**. Claim 19 is interpretive and not counted. Selectivity, not error: claims 1 and 2 are correct but each leaves out a result that cuts the other way from the row's emphasis.

## 5 · Unstated limits found

1. Claim 2: the Moro dentate-gyrus difference is the only salt advantage; the paper's own conclusion is ester-equivalence for neuroprotection and four-region glucose-metabolism benefit with a far smaller nominal amount.
2. Claim 1: TUNEL readout (favours ester) in the README omitted, present in the first-pass file.
3. Claim 6: peroxide-pool conversion assumes the NMR species sum equals the starting ester.
4. Claim 10: SPR ± are fit errors on a representative trace.
5. Claim 12: the notice itself calls total-HMGB1 ELISA data reliable.
6. Claim 18: healthy male volunteers.

## 6 · Could a reviewed note reach `main`

No folder `continuous_compounds/ethyl_pyruvate/` exists on `main`, and the card generator reads `continuous_compounds/README.md` rows and `<slug>/README.md` on `main`, so a note beside a missing README creates no card. Landing path: SCI_CODEX's own landing of the chain after the operator lifts the recorded pause; reviewed-delta owner: the reviewer; order: ADV. Not to be copied: every bath, dose, and nominal-amount figure (rows 1–3, 5–7, 18), the retraction-dependent items, and the dossier's verdict sentence as if reviewed. A name-level search of `main` finds the compound in 3 files only, so no current card or comparison on `main` would change.

Fragile on its face? The verdict ("conditional mechanistic comparator; low pediatric priority pending verified neural exposure") is hedged and survives; the fragility is in the evidence base (one abstract-only primary study for the key neonatal comparison, one single-region salt-over-ester difference, a retracted source correctly excluded), which the dossier states.
