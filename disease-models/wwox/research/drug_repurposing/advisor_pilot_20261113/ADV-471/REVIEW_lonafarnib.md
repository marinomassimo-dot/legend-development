# ADV-471 · independent review · lonafarnib dossier (continuous compound #227)

Reviewer: SCI window, 2026-12-04, no mandate. Dossier read from the SCI_CODEX branch tip `codex/sci-trigonelline-20261202` by `git archive` into a private temp folder (read-only; no branch, ref or ledger touched). Research use only; not medical advice. No dose, concentration, exposure or pharmacokinetic figure of any drug is written here: where the dossier carries one, this record says "matches" or "does not match" and names the table, sentence or panel, not the value.

Dossier files opened: `README.md`, `pretest.md` (not read beyond its title and size), `comparisons.tsv`, `bulk.tsv`, `replay.py`, `replay_expression.py` (header). **Not opened:** `cell_types.tsv`, `mixture.tsv`, `source_values.tsv`. The folder has **no `access.tsv`**: the dossier carries no per-source hash or access-status table (the prazosin and ethyl pyruvate dossiers do).

## 1 · Identifiers (resolved before any statement; PubMed esummary, 2026-12-04)

| Source in README | Resolves to | PMID | DOI | PMC |
|---|---|---|---|---|
| "Wang et al., Fig. 5" | Wang HY 2012, Cell Death Differ, WWOX promotes neuronal differentiation (GSK3β, Tau) | 22193544 | 10.1038/cdd.2011.188 | PMC3354054 |
| "Chang et al." (Oncotarget article 2876) | Chang JY 2015, Oncotarget, TRAPPC6AΔ extracellular plaque-forming protein; includes the Wwox knockout panel | 25650666 | 10.18632/oncotarget.2876 | PMC4414138 |
| "Hernandez et al." (author-laboratory PDF only) | Hernandez I 2019, Sci Transl Med, farnesyltransferase inhibitor activates lysosomes and reduces tau pathology | 30918111 | 10.1126/scitranslmed.aat3005 | PMC7961212 (author manuscript) |
| "Model-genetics primary control" | Gamache J 2019, Nat Commun, factors other than hTau overexpression in rTg4510 | 31171783 | 10.1038/s41467-019-10428-1 | PMC6554306 |
| "Sugiura et al." | Sugiura H 2022, J Neurosci 42:2598–2612, farnesyltransferase inhibitor in Tsc2+/− mice | 35121635 | 10.1523/JNEUROSCI.0449-21.2022 | PMC8944237 (abstract only in PMC) |
| "Bjorkli et al." | Bjorkli C 2022, Front Pharmacol, combined targeting in 3xTg mice | 36052130 | 10.3389/fphar.2022.913971 | PMC9426773 |
| PHF-1 epitope paper | Otvos 1994, J Neurosci Res | 7534834 | 10.1002/jnr.490390607 | none |
| pediatric oncology abstract | Kieran 2007, J Clin Oncol | 17634493 | 10.1200/JCO.2006.09.4243 | none |
| "Primary progeria pharmacodynamics" | PMC3478615 resolves to a trial of lonafarnib in children with Hutchinson–Gilford progeria (PNAS 2012) | see claim 17 | | PMC3478615 |

Every identifier resolves to a paper of the stated subject. **The README gives no PMID, DOI or PMC id for Hernandez 2019, the paper carrying the central claims; the only locator is an author-laboratory PDF URL** (three-checks clause 1: the PMID should sit beside the link).

## 2 · Coverage of cited sources (target: every cited source reached)

| Source | Depth reached |
|---|---|
| Wang 2012, Chang 2015, Gamache 2019, Bjorkli 2022 | open full text (PMC XML) |
| Hernandez 2019 | open full text of the **author manuscript** (PMC7961212). The dossier says it read the **final published text** (pp. 3–9, Figs. 2, 3, 5, 6 and S2, S9); the final article was not fetched here. Claims that exist only in the final text are listed NOT CHECKED below |
| Sugiura 2022 | abstract only. Publisher PDF returned HTTP 403 (challenge page, recorded, not retried); the PMC copy carries only the abstract |
| Otvos 1994 | not opened |
| Kieran 2007 | indexed abstract read |
| Progeria trial PMC3478615 | open full text (main text, no supplement) |
| US label (DailyMed set id in the README) | open (SPL XML, HTTP 200) |
| Pharmacokinetic supplement (CloudFront PDF), EMA assessment report | **not reached** (not opened this window) |
| GEO GSE158681, GSE158682 | public TPM tables downloaded fresh; Ensembl REST transcripts; recomputed independently |
| GEO GSE156243 (organoids), GSE158684 (nuclei) | **not reached** |

## 3 · Claims and verdicts

| # | Claim in README | Source row | Verdict |
|---|---|---|---|
| 1 | Wang: WWOX suppressed GSK3β-stimulated pS396/pS404 and partly restored Tau-dependent microtubule assembly; S422 as a control | Wang Results: "WWOX inhibited GSK3β-stimulated S396 and S404 phosphorylation… restored the microtubule assembly activity of Tau"; S422 "unchanged" | REPRODUCES (the S422 control is in retinoic-acid-treated neuroblastoma cells; the README's "held record preserves S422" is not checked against `claim_registry_current.md` here) |
| 2 | Chang: pT181-positive Tau aggregates higher in 3-week-old global Wwox knockout brain-hemisphere sections than in controls; Fig. 5D; n=5 in the legend | Chang Results: "pT181-Tau aggregates were significantly increased in the brain hemisphere sections of the 3-week-old Wwox knockout mice, as compared to wild type and heterozygous mice (Figure 5D)" | REPRODUCES for finding, figure and age. The n=5 in the legend was not located by my search (NOT CHECKED); page number not checked |
| 3 | Hernandez, primary mouse neurons, Rhes overexpression: fitted nominal PHF-1/TAU5 IC50; five independent experiments; lysosomal blockade removed the reduction, proteasome inhibitor did not; Rhes itself not lysosome-degraded (HeLa) | manuscript Results and Fig. 6 legend: IC50 stated (Fig. 6C, D; value matches the README); "N=5 independent experiments" for C–D and L–O; proteasome inhibitor "had no effect"; lysosomal inhibition "very effective in blocking lonafarnib action"; HeLa supplementary Fig. 7: lysosomal proteolysis inhibition "did not support lysosomal degradation of Rhes" | REPRODUCES (manuscript text; unstated: the README calls the PHF-1/TAU5 ratio a "cellular phenotype, separate from enzyme IC50", which the source also does not claim) |
| 4 | rTg4510, early intermittent oral exposure weeks 10–20: MC1-positive density cortex 183.3 → 88.8 and hippocampus 82.2 → 27.4 cells/mm² vs vehicle; n=6 per group (Fig. 2) | manuscript Results: 183.35 ± 10.43 → 88.78 ± 8.14; 82.24 ± 6.76 → 27.43 ± 5.26; Fig. 2 legend N = 6 | REPRODUCES. Unstated: the groups are mixed-sex (legend: female:male 3:3 vehicle and treated, 1:5 untreated), the README says nothing on sex; route is gavage |
| 5 | Percent MC1 decreases 51.6% (cortex) and 66.7% (hippocampus) | recomputed from claim 4: 51.55%, 66.67% | REPRODUCES (also in `comparisons.tsv`, whose replay equals the file) |
| 6 | Two weeks of treatment beginning at week 20 failed to show an MC1 benefit | manuscript: "ineffective as an acute intervention… 2 weeks… 20-week-old" | REPRODUCES |
| 7 | Cortical phospho/conformation markers fell; no detected difference in TAU5 in a three-animal blot comparison | manuscript: PHF-1, MC1, AT8, AT100 reduced "without a significant effect on total Tau (TAU5)"; legend "(E–K) N=3" | REPRODUCES (the three-animal groups are mixed-sex: unstated) |
| 8 | Rhes suppression phenocopied part of the pathology result; three animals | manuscript Fig. 5 legend and Results (Rhes-miR reduced MC1 in hippocampal formation) | REPRODUCES in direction; the animal number was not read panel by panel |
| 9 | Unexplained unfarnesylated cortical HDJ-2 band in vehicle animals (final article p. 3, Fig. S2G); Fgf14 insertion/deletion effects | author manuscript has no HDJ-2 mention (0 hits); Gamache confirms a transgene insertion in a ~244 kb deletion in Fgf14 | Fgf14 part REPRODUCES; HDJ-2 band NOT CHECKED (final text and supplement only) |
| 10 | Human MAPT-WT and R406W iPSC neurons: intracellular pT181 ELISA declined in both backgrounds (final article p. 9, Fig. S9A–B) | manuscript has no pT181 and no ELISA mention (0 hits); R406W appears only in its RNA-seq panel | NOT CHECKED against the final text; **not present in the author manuscript** |
| 11 | Sugiura: oral exposure raised unfarnesylated protein levels without affecting mTORC1 and MAP kinase signalling; Rheb1 genetic contrast; rapamycin comparison; male mice; central engagement without resolved Rheb mediation | Sugiura abstract | REPRODUCES at abstract level only. Every panel-level number in the README row (n and p of Fig. 3B/3C, Fig. 4B interaction p, within-genotype contrasts, three mice per arm for Fig. 3I) is **NOT CHECKABLE** here (journal PDF challenge page HTTP 403; PMC holds the abstract only) |
| 12 | Bjorkli: local infusion in 3xTg mice; CSF total Tau fell, pTau did not separate; legend n=8 and n=4 with six degrees of freedom | Bjorkli text: LAMP1-positive dorsal-subicular neurons "Lonafarnib infused (n = 4)… vehicle (n = 8)" (the 8 and 4 are a different readout); CSF legend and test df not located | PARTLY: the n=8 / n=4 pair exists in the paper but attached to a different panel in the text I read; the CSF legend claim NOT CHECKED. Direction statements not checked beyond the abstract |
| 13 | PK: oral and intraperitoneal brain and plasma exposure values, AUC ratio, EMA rat AUC ratio | PK supplement and EMA report not opened. The README's own derived ratios (brain/plasma AUC) are reproduced by `comparisons.tsv` from `source_values.tsv`, which I did not open | NOT CHECKED (source values); derived arithmetic REPRODUCES (see claim 15) |
| 14 | US label: indicated from 12 months and a minimum body-surface area in progeria and processing-deficient progeroid laminopathies; pooled safety population 63 aged 2–17; vomiting 57/63, diarrhea 51/63; electrolyte abnormalities 27/63; decreased weight 23/63; open-label single-arm | label SPL: indication and age; "63 patients… 2 to 17 years"; vomiting 57 (90%); diarrhea 51 (81%); the label's adverse-reaction summary lists electrolyte abnormalities and decreased weight | REPRODUCES for 63, 2–17, 57, 51 and the indication; the counts 27/63 and 23/63 were not located in the table text I searched (NOT CHECKED) |
| 15 | Larger label cohort mean total Cmax (n=18), its conversion to a molar total, the unbound ceiling from ≥99% binding, brain-to-bath ratio bounds, nominal-versus-culture ratios | label PK table: the cohort value and n=18 match; label: protein binding ≥99%; arithmetic recomputed by hand: molar conversion with the molecular mass, the 1% ceiling, and the three ratios (including its inverse bath free fraction) | REPRODUCES (all derived values equal the README's). Unstated assumption: unbound equivalence between bath, brain and plasma, which the README states in words |
| 16 | Pediatric CNS-tumor phase I: 53 enrolled, median age 12.2 (3.9–19.5), peripheral HDJ-2 | Kieran abstract: "Fifty-three children… median age of 12.2 years (range, 3.9 to 19.5 years)"; "Farnesylation inhibition of HDJ-2 in peripheral blood was also measured" | REPRODUCES |
| 17 | "Primary progeria study observed peripheral HDJ-2 inhibition at one or both time points in 13/25" | PMC3478615 open main text and raw XML searched on 2026-12-04 for the strings HDJ, farnesylation, "one or both", "13 of", "inhibition of": **0 hits**; the paper reports 25 patients and clinical outcomes | **NOT FOUND in the cited source's open main text** (negative: date 2026-12-04, those strings, PMC3478615 efetch XML, no supplement). The figure may sit in the supplement or in a different report; this review cannot say. This is the one sentence of the dossier whose citation does not support its content as read here |
| 18 | WWOX bulk RNA, KO minus control, log2(1+TPM): RASD2 −0.76 (cortex), −1.17 (hippocampus); RHEB −0.36, −0.79; MAPT lower in cortex; samples cortex 4 vs 3, hippocampus 2 vs 3, organoids 2 vs 4 | independent from GEO tables: Rasd2 −0.7632 and −1.1743; Rheb −0.3584 and −0.7892; Mapt −0.6564 (cortex) and −0.1839 (hippocampus) | REPRODUCES for both mouse panels (sample numbers are stated in the README, a point in its favour). Organoid values (+0.71, +0.31) and the single-nucleus counts **NOT CHECKED** |
| 19 | Mass-balance replay: 62.5% of the pool at 24 h under doubled clearance or fourfold lower influx; 25% and 50% of preexisting label | `comparisons.tsv` reproduced by `replay.py` (diff empty); the model is a synthetic scenario, not a source claim | REPRODUCES as replay; NOT TESTABLE as evidence |
| 20 | Interpretive statements, hypothesis, counterproof, checkpoint | | NOT TESTABLE |

Replay: `replay.py` executed; its 30 data rows equal `comparisons.tsv` (diff empty). `replay_expression.py` not run (same cross-folder dependency pattern as the other two dossiers); the mouse expression values were reproduced by my own route (claim 18).

## 4 · Counts

19 testable claim groups (1–19): **10 reproduce outright** (1, 3, 4, 5, 6, 7, 8, 15, 16, 19); **5 reproduce for the parts reached with a part NOT CHECKED** (2, 9, 11, 14, 18); **1 partly** (12); **2 NOT CHECKED or NOT CHECKABLE** (10, 13); **1 NOT FOUND in the cited source** (17); total 19. **No carried number disagrees with its source; one citation (claim 17) does not support its sentence as read.** Coverage is the limiting quantity: of the dossier's ~17 cited source objects, 11 were reached at open full-text or abstract level, 1 at abstract only for a panel-level row, and the PK supplement, EMA report, Otvos, the final Hernandez text and two GEO series were not.

## 5 · Unstated limits found

1. Claim 17: the 13/25 pharmacodynamic sentence is not in the cited open text.
2. The README has no identifier for Hernandez 2019, and no access table exists for this dossier.
3. Mixed sex in the rTg4510 groups (claims 4, 7).
4. Dependence on the final Hernandez text for claims 9–10 while the open author manuscript lacks them.
5. The Sugiura panel-level numbers rest on a source this review could not open.

## 6 · Could a reviewed note reach `main`

No folder `continuous_compounds/lonafarnib/` exists on `main`; the card generator reads `continuous_compounds/README.md` rows and `<slug>/README.md` on `main`, so a note beside a missing README creates no card. Landing path: SCI_CODEX's own landing of the chain after the operator lifts the recorded pause; reviewed-delta owner: the reviewer; order: ADV. Not to be copied: every concentration, exposure, AUC, Cmax and culture figure (Hernandez, Sugiura, PK and label rows), the label-derived indication and dosing language, and the dossier's verdict sentence as if reviewed. A name-level search of `main` finds the compound in 3 files only (none a card or comparison), so no current card changes.

Fragile on its face? The verdict ("conditional ex vivo probe; defer systemic pediatric priority") is hedged and survives; the fragility is in sourcing (claims that depend on a final text and a journal PDF this review could not open, and the 13/25 sentence).
