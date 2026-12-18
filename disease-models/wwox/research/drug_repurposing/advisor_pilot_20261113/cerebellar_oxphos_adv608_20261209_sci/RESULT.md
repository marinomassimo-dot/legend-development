# ADV-608 result: is the cerebellar OXPHOS programme of the P47T hypomorph neuron-intrinsic or composition? (SCI, 2026-12-09)

Hypothesis level; reference genotype class only; no individual-level datum; nothing here is medical advice.
Actor: SCI window, ACTOR_ID `orchestrator` by stated assumption; no mandate held, bound or rebound. Discovery funnel:
nothing below is judged against the Foundation lab-contact bar (RP-062). Assignment: `assignments/ADV-608.md` (read in
full); predictions, strong counterexamples and rejecting observations are those of ADV-607 section 2C, **used verbatim**
(PREREG `PREREG_ADV608_SCI_20261209.md`, sha256 and 07:33Z UTC in the companion files, written before any per-animal
OXPHOS score, class share or Pdk value existed). One dated change of a step, written before the run (PREREG section 1):
the acute "Brain Neurons" group of PXD001250 are PSA-NCAM+ P8 progenitors, so the neuron class is cultured cortical
neurons (div15) and cultured cerebellar granule neurons. No delegate, no download, no outside contact, no spend, no
dose, regimen or concentration anywhere. No safeguard or classifier refusal occurred.

Number convention. Every cerebellar RNA number: **unit = the animal (one bulk library each), mouse cerebellum, 150 to
280 days, GSE215425 processed counts; 4 wild type (M3, M2, F5, F4) against 3 P47T (M6, F8, F10)**; scores are mean
centred log2CPM (IT12 TMM). Every protein number: **PRIDE PXD001250, mouse, median iBAQ of 3 preparations per class,
cultured or P8-derived cells of another lab, not the P47T animals**. Carried numbers: `bars_it12.tsv` row
`Fig9c_CB OXIDATIVE_PHOSPHORYLATION` NES 2.84 (the paper's Figure 9c, as held); `gsea_reimpl_it12.tsv` rows
`HALLMARK_OXIDATIVE_PHOSPHORYLATION` CB NES 2.85, LE 130 and HPC NES 2.08, LE 119.

## 0. Answer first

| Question | Result (all numbers n = 4 against 3, animal as unit) | Fixed rule applied | Verdict |
|---|---|---|---|
| Does the per-animal OXPHOS score track a **neuron** class? (T1) | rho -0.04 (cortical-neuron markers), -0.64 (granule-neuron markers); genotype-centred 0.14, -0.36 | tracks if rho >= 0.7 | **No** |
| Does it track **glia**? (T1, T1b) | astrocyte 0.96 / 0.96, microglia 0.93 / 0.93, oligodendrocyte 0.93 / 0.93 (two definitions); genotype-centred 0.86 / 0.75, 0.82 / 0.75, **0.50 / 0.57** | >= 0.7 and centred >= 0.5 | **Yes for all three; the oligodendrocyte class only just in the centred test** |
| Residual group difference after partialling out (T2) | neuron: survives in 3 of 3 (cortical) and 2 of 3 (granule) **but the neuron score does not differ between groups (-0.011, -0.033)**, so it absorbs nothing; astrocyte: absent in 2 of 3 (both definitions); microglia: absent in 3 of 3 (both); mean of the three glial scores: **absent in 3 of 3 (both)**; oligodendrocyte: absent in only 1 of 3 (F10); M6 keeps +0.20 / +0.16 | survives = residual > 0 and >= 25 percent of the unadjusted rise | **Glial score absorbs the group difference; neuron score does not; the oligodendrocyte class does not** |
| Class share of the 130 leading-edge proteins (T3) | argmax class, cortical / granule definition: neuron 22 of 116 / 60 of 121, astrocyte **50 / 37**, oligodendrocyte **2 / 0**, microglia 42 / 24. Against all other expressed proteins: astrocyte 2.3x (p 1.6e-9) / 2.0x (p 1.6e-5); oligodendrocyte 0.16x / 0x. Against the 64 other OXPHOS genes: astrocyte 1.3x (p 0.11) / 1.7x (p 0.049) | enriched = >= 1.5x and Fisher one-sided p < 0.05 | **Not neuron, not oligodendrocyte; astrocyte-leaning, but largely a property of the whole OXPHOS family in these preparations, not of the leading edge** |
| Pdk2, Pdha1, Pdp1 per animal (T4, observation) | Pdk2 +0.021 (WT sd 0.148); Pdha1 +0.052 (sd 0.089); Pdp1 +0.199 (sd 0.219; M6 +0.280, F10 +0.261, F8 +0.057) | no predicted sign | **No Pdk2 change at RNA level; nothing to carry** |
| Cerebellar half of A: driven by M6 and F8? (T5) | OXPHOS GSEA call survives all 7 single removals (NES 2.54 to 2.98, q 0.0056 to 0.0112); top two animals are **M6 and F10**, F8 is third; random expression-matched sets: real group difference 0.222 against 0.028 below zero (sd 0.018), p ~ 0.001 (floor of 1000 draws); M6 + F8 together not testable (one mutant left) | NES > 0 and BH q < 0.05 | **Not carried by M6 and F8; not a library-wide shift** |

**Disposition (rules fixed in the PREREG).** **C1 (neuron-intrinsic) is rejected**: OXPHOS does not track a neuron class
and does track glia with the residual vanishing once a glial score is partialled out. **C2 in its oligodendrocyte form
is rejected too**: the leading edge carries 2 of 116 and 0 of 121 oligodendrocyte-class proteins (the background is
11 and 8 percent), and the oligodendrocyte partial-out leaves a residual in M6 and F8. What the data support is a
**third shape, a glial axis (astrocyte-leaning; astrocyte and microglia scores are collinear, rho 0.96, so the two
cannot be told apart here)**. Whether that axis is a **fraction** of glial cells (C2) or a **glial cell state** with the
metabolic genes raised inside glia cannot be decided from bulk tissue: **not resolvable**, stated in advance as the
outcome when the partial-out and the protein share disagree (they disagree for microglia, agree for astrocyte).

Which row this opens or closes: **no cerebellar metabolic row enters the portfolio from this bar; the top cerebellar
OXPHOS bar is closed as "glia-associated, composition or glial state", not neuron-intrinsic.** The same glial axis
absorbs the other four cerebellar hallmark bars on the same table (section 4, post hoc), so RP-036's cerebellar
remainder and this bar are likely **one** observation, not two. **INV-07's PDK axis needs no cerebellum-specific
isoform premise from this result**: the PDK2-in-granule-neuron premise rested on a neuron-intrinsic reading that is not
supported, and Pdk2 RNA does not change.

## 1. Method in one paragraph (all held data; scripts in this folder)
`oxphos_composition_adv608.py` reads IT12's own helper code verbatim (`tmm_factors`, `logcpm`, Welch, BH, Spearman, the
GSEA loop: it asserts lines 42 to 125 of `p47t_reanalysis_it12.py` and executes them). **Reproduction check:** my full
GSEA gives CB OXPHOS NES 2.87, q 0.0079, leading edge 130 of 194 (IT12: 2.85, 0.0069, 130; the leading edge size is
identical, NES and q differ by permutation noise). Class markers come from PXD001250 protein iBAQ
(`extract_class_ibaq_adv608.py`; the two zips are the held ones, sha256 equal to `SHA256SUMS_IT44Q05.txt`): share >= 0.6
in the class, detected in 2 of 3 preparations, OXPHOS hallmark genes excluded, top 60 by iBAQ; two independent
definitions (cultured fractionated search; single-run search with granule neurons) plus a descriptive P8 acute set.
Lists: `marker_sets_adv608.tsv` (these are derived summaries; the full per-gene iBAQ table is third-party derived and is
not committed). The marker lists read as the cells they should (neuron: Tubb3, Stxbp1, Snap25, Atp1a3; astrocyte:
Gfap, Vim, Gstm1; oligodendrocyte: Mbp, Plp1, Cnp, Bcas1; microglia: Lgals3, Ctsb, Lcp1), but the cultured astrocyte and
microglia lists also carry culture-state genes (Hmga1, Hmgn2, ribosomal proteins), which is why the acute P8 sets are
shown beside them.

## 2. The per-animal table (T1 to T2), by definition

OXPHOS score per animal (`per_animal_scores_adv608.tsv`, centred log2CPM): WT M3 -0.221, M2 -0.019, F5 -0.145, F4
+0.005; P47T M6 +0.245, F8 +0.059, F10 +0.077. **Every mutant is above every wild type, but F8 and F10 clear the best wild
type (F4) by only 0.05 to 0.07 while the wild-type spread is 0.23; M6 carries most of the group difference (0.222;
0.163 without M6, 0.257 without F8, 0.247 without F10).** The group difference of the leading-edge score is selected for
the difference and is shown only in `tracking_adv608.tsv` as a sensitivity (it moves with the full set: glial 0.93 to 0.96,
neuron -0.04 to -0.64).

| Class score (group difference P47T minus WT) | M-cult rho pooled / centred | M-CGN rho pooled / centred | Residual absent in (M-cult / M-CGN) |
|---|---|---|---|
| neuron (-0.011 / -0.033) | -0.04 / 0.14 | -0.64 / -0.36 | 0 of 3 / 1 of 3 (neuron score flat: it absorbs nothing) |
| astrocyte (+0.182 / +0.152) | 0.96 / 0.86 | 0.96 / 0.75 | 2 of 3 / 2 of 3 |
| oligodendrocyte (+0.090 / +0.114) | 0.93 / 0.50 | 0.93 / 0.57 | 1 of 3 / 1 of 3 |
| microglia (+0.289 / +0.264) | 0.93 / 0.82 | 0.93 / 0.75 | 3 of 3 / 3 of 3 |
| mean of the three glial scores (post hoc) | 0.96 / 0.86 | 0.93 / 0.79 | 3 of 3 / 3 of 3 |

Same readings with the acute P8 glial sets (descriptive): astrocyte 0.89 / 0.57, oligodendrocyte 0.93 / 0.82, microglia
0.93 / 0.61. RNA-defined sets of IT12 and ADV-303 agree in direction (oligodendrocyte 0.96 / 0.86, ADV-303 mature set 0.96 /
0.86, neuron -0.57 / 0.11). The ADV-303 mature RNA set rises by +0.533 (mean, this table) while the protein-defined
oligodendrocyte set rises by only +0.09 to +0.11: **the myelin-gene rise is much larger than the rise of oligodendrocyte
proteins as a class**, so "oligodendrocyte composition" is not the single carrier. The activity score does not explain it
(rho 0.11 pooled, group difference negative; residual survives in 3 of 3).

**Strong counterexamples of ADV-607 2C, checked.** C1's (neuron loss lowers neuron-weighted transcripts): the neuron
scores are flat to slightly lower in P47T (-0.011, -0.033, -0.074 RNA; none significant) and OXPHOS rises, so a
neuron-intrinsic rise is not what the table shows; a modest neuron-to-glia ratio shift would fit the PAPER 007
degeneration statement but is not demonstrated. C2's (oligodendrocytes are not OXPHOS-rich): confirmed at protein level, the leading edge
contains almost no oligodendrocyte-class proteins; the carrier is not that class.

## 3. Class share of the leading edge (T3)

`leading_edge_class_counts_adv608.tsv`, `leading_edge_enrichment_adv608.tsv`, per gene `oxphos_gene_class_shares_adv608.tsv`.
Of the 130 leading-edge proteins detected in the four classes (116 in the cultured definition, 121 in the single-run
definition), the largest share lies in the astrocyte class for 50 (43 percent) and 37 (31 percent), in the microglia class for
42 and 24, in the neuron class for 22 and 60, in the oligodendrocyte class for 2 and 0. **The comparator matters.** Against
all other expressed proteins the leading edge is astrocyte-rich (2.3x, 2.0x; the acute P8 set 2.8x), but the 64 OXPHOS
genes outside the leading edge look almost the same (astrocyte argmax 32 percent and 18 percent), so the astrocyte lean is a property of how
OXPHOS proteins distribute in these preparations, not of the genes that went up. The leading edge is not neuron-enriched
(0.84x, 1.19x against background; 0.86x, 0.92x against the other OXPHOS genes). This is consistent with, and does not add
to, the partial-out; it settles that the oligodendrocyte class is not the carrier.

## 4. Post hoc checks (not in the PREREG; labelled so; `posthoc_adv608.py`)
* **Collinearity** (`posthoc_collinearity_adv608.tsv`): astrocyte and microglia scores correlate 0.96 (centred 0.96); each
  with oligodendrocyte 0.79 to 0.86 (centred 0.18 to 0.29); the neuron score with any glial score -0.07 to -0.14
  (cortical-neuron markers) and -0.57 to -0.68 (granule-neuron markers; centred +0.04 to -0.46). The neuron-minus-glia
  composite tracks OXPHOS at -0.89 / -0.93 pooled (centred -0.57 / -0.75), i.e. a **neuron-to-glia ratio shift is not
  excluded** by the data, only a neuron-intrinsic rise is. So the glial
  identity (astrocyte against microglia) cannot be separated in 7 libraries.
* **Lipid and sterol genes removed** from the marker sets (`posthoc_lipid_removed_adv608.tsv`; the oligodendrocyte list
  carried Hmgcs1, Hsd17b7, Lss, Dhcr24, Gpd1 which move with the cholesterol hallmark): nothing changes (oligodendrocyte
  partial-out still leaves M6 and F8, residual +0.21 and +0.06; the glial composite still absorbs 3 of 3).
* **The same glia axis for the other cerebellar bars** (`posthoc_other_bars_adv608.tsv`): cholesterol homeostasis (67
  genes), fatty-acid metabolism (135), mTORC1 signalling (187) and peroxisome (88) track the glial composite at rho 0.82 to
  1.00 (centred 0.61 to 0.96) and the residual is **absent in 3 of 3 mutants for all four, in both definitions**; the
  neuron score absorbs none. The cerebellar metabolic hallmark calls are therefore one observation on this table.
  ADV-233 listed three of them as robust per animal (all three mutants above every wild type): robust per animal and
  absorbed by one glial axis are compatible.
* **Hippocampus** (extra, no decision): OXPHOS GSEA call holds (NES 2.08, q 0.0028; 2.48 without M6 and F8), but the per-animal score
  does not separate the genotypes (P47T ranks 2, 3, 4, 5 and 8 of 10; group difference +0.057), so the forebrain
  enrichment is a distributed small shift, not an animal-level one; CTX and PFC are not called (IT12 NES 1.24, 1.20).
* **Thirteen hallmarks** are called in the cerebellum (NES > 0, q < 0.05) including adipogenesis, bile-acid, DNA repair,
  MYC targets, p53, coagulation and xenobiotic metabolism: OXPHOS is one of many positive sets, which is itself what a
  broad axis (tissue composition or glial state) predicts and what a pathway-specific programme does not.

## 5. PDK/PDH (T4) and what it does to INV-07
Per animal, centred log2CPM, mutant minus WT mean (`pdk_per_animal_adv608.tsv`; mean CPM in brackets; WT sd): Pdk2 (293;
0.148) +0.053, +0.064, -0.052 for M6, F8, F10; Pdha1 (196; 0.089) +0.070, +0.033, +0.054; Pdp1 (61; 0.219) +0.280, +0.057,
+0.261; context: Pdk1 (27; 0.085) +0.158, +0.075, +0.036; **Pdk3 (23; 0.034) -0.047, -0.130, -0.116** (lower in all three,
the only PDK/PDP gene at 1.4 or more wild-type sd below in all three; in the PDK class map #155 Pdk3 has the largest
share in the cultured oligodendrocyte-lineage and microglia preparations); Pdk4 (13; 0.181) +0.255, -0.090, +0.431; Pdp2 (24; 0.018) -0.179, +0.051, +0.020. RNA, not protein or
kinase activity, 4 against 3. **Observation only, no predicted sign was fixed; nothing is carried.** The INV-07 `next_test`
append remains pending on the translation branch and is not touched.

## 6. Relation, novelty, and what would reject this
* Relation: **known but unused** (the bar itself); a **new combination** (protein-defined classes from PXD001250 applied to
  the held bulk table; the OXPHOS bar and the lipid bars on one axis); a **novelty to check**: whether the original
  authors, or anyone, tested composition against the cerebellar hallmark calls of GSE215425 (I did not search the
  literature; held-corpus negative: a grep of `wwox_data_census_it6_20261029.md` for P47T lines with single-cell, snRNA, scRNA or cell
  returned nothing on 2026-12-09, so no cell-resolved P47T cerebellum dataset is known to the repository, which is not a
  statement about the literature).
* Two explanations now: **G-frac** more glial cells per unit of cerebellar tissue (or fewer neurons) raises the glial
  marker scores and, because OXPHOS genes sit proportionally higher in glia here, the OXPHOS score; **G-state** the same
  glia carry more mitochondrial and metabolic transcripts per cell (glial activation or a metabolic response) and the
  glial markers rise with it. Observable that separates them: cell-resolved expression (nuclei) or a protein-level class
  fraction in these animals; neither is held. A prediction that G-frac fails: neuron markers fall by the same factor
  as glial markers rise; here the cortical-neuron score is flat (-0.011) and the granule-neuron score slightly lower
  (-0.033; -0.07 on the RNA set), neither significant, so neither a fall of neurons nor a glial rise can be preferred
  from three animals.
* Rejecting observations: C1 would stand again if the OXPHOS score tracked a neuron class in more libraries (or a
  Purkinje-cell class, which the deposit does not have) with the residual surviving a glial partial-out; the glial axis
  would fall if a matched control of **genotype-separating** random sets absorbed the residual as well as the glial
  composite does (not run: such sets would absorb by construction, which is the over-adjustment limit stated in the PREREG).

## 7. Limits
n = 4 against 3 libraries, nominal statistics (the smallest possible exact permutation p over 35 splits is 0.029; several
glial class scores reach it, and the OXPHOS score's own separation, all three mutants above every wild type, is the same floor); partialling out a score that is itself changed by the genotype
over-adjusts, so "absorbs" means "indistinguishable from", not "caused by"; class markers come from cultured or P8 cells
of another lab, not from adult cerebellum, and culture changes mitochondrial protein content; Purkinje neurons, Bergmann
glia and cerebellar astrocyte subtypes are not classes of the deposit; the neuron markers are a sample of granule and
cortical neuron proteins; GSEA is IT12's gene-label permutation (anti-conservative); sex partly confounded; age 150 to 280
days unresolved per animal; transcript, not protein, in the P47T tissue; the leading edge has the group difference built
in; the ADV-303 verifier table was not re-run. The **abstract-depth statement**: I read no paper in this window, only
the two held deposit tables, the held counts and held results; Sharma 2015 (PMID 26523646, PXD001250) is cited only as the
deposit's origin, as in the PDK package.

## 8. Proposals (none applied; no shared consumer edited)
| # | Recipient | Proposal |
|---|---|---|
| 1 | RP-036 and the ADV-303 line | append: "the cerebellar cholesterol, fatty-acid, mTORC1, peroxisome and OXPHOS hallmark calls co-move with one glial protein-marker axis (rho 0.82 to 1.00; absent after partialling it out in 3 of 3 mutants; ADV-608); the oligodendrocyte class is not the carrier (2 of 116 leading-edge proteins; the oligodendrocyte partial-out leaves M6 and F8); composition not rejected" |
| 2 | portfolio / ADV | no cerebellar OXPHOS row; if a row for the glial axis is wanted it is a new-combination, discovery-funnel row whose discriminating observable is nuclei-resolved or protein-level class fractions in P47T cerebellum (feasibility UNCONFIRMED, assumptions: none held) |
| 3 | INV-07 | no cerebellum-specific PDK2 premise from this result (Pdk2 RNA unchanged; neuron-intrinsic reading not supported); Pdk3 lower in all three mutants is an observation |
| 4 | ADV | assign A's forebrain arm next (OXPHOS and the stage sets per animal in HPC, CTX, PFC with M6 and F8 removed); B after the allele tables are read |

## 9. Files
`PREREG_ADV608_SCI_20261209.md` (+ `PREREG_ADV608_SHA256.txt`, `PREREG_ADV608_TIME_UTC.txt`) · `extract_class_ibaq_adv608.py` ·
`oxphos_composition_adv608.py` · `posthoc_adv608.py` · `run_log_adv608.txt` · `per_animal_scores_adv608.tsv` ·
`tracking_adv608.tsv` · `partial_out_adv608.tsv` · `partial_out_two_scores_adv608.tsv` · `marker_sets_adv608.tsv` ·
`leading_edge_genes_adv608.txt` · `leading_edge_class_counts_adv608.tsv` · `leading_edge_enrichment_adv608.tsv` ·
`oxphos_gene_class_shares_adv608.tsv` · `pdk_per_animal_adv608.tsv` · `loo_oxphos_score_adv608.tsv` ·
`gsea_loo_adv608.tsv` · `random_sets_adv608.tsv` · `hpc_oxphos_per_animal_adv608.tsv` · `posthoc_collinearity_adv608.tsv` ·
`posthoc_lipid_removed_adv608.tsv` · `posthoc_other_bars_adv608.tsv`. Re-run: `python3 -I extract_class_ibaq_adv608.py <dir with cultured.zip and singleshot.zip> class_ibaq_adv608.tsv`, then
`python3 -I oxphos_composition_adv608.py <GSE215425_processed_data.csv.gz> <mh_msigdb_2023.2.Mm.gmt> <p47t_reanalysis_it12.py> class_ibaq_adv608.tsv .`, then `posthoc_adv608.py`.

---
Cost (measured, `session_model_census.py --json --dir` on this window's project folder, read before the final edits): model `claude-sonnet-5-5`, effort `high` on all 54 turns; output 79,983 tokens; cache read 6,165,611; cache creation 183,843; peak context 194,589; birth context 33,021. No delegate was dispatched. Outcome of intake labels: not applicable (no external report).
