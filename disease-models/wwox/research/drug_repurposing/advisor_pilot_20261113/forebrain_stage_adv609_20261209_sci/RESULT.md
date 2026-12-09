# ADV-609 result: is the forebrain mature-marker fall of the P47T hypomorph a genotype effect or the state of two animals? (SCI, 2026-12-09)

Hypothesis level; reference genotype class only; no individual-level datum; nothing here is medical advice.
Actor: SCI window, ACTOR_ID `orchestrator` by stated assumption; no mandate held, bound or rebound. Discovery funnel:
nothing below is judged against the Foundation lab-contact bar. Assignment `assignments/ADV-609.md` (read in full).
Predictions, strong counterexamples and rejecting observations are those of ADV-607 section 2A, **used verbatim**, with
the names mapped (ADV-607 E1 = A2 "two-animal state"; E2 = A1 "genotype effect in the forebrain"), plus the new rules for
the glial axis and the random control (PREREG `PREREG_ADV609_SCI_20261209.md`; sha256 `cb940e24...86886b85` and
07:52:52Z UTC in the companion files, written before any per-animal forebrain value existed; section 0 of the PREREG lists
what I had already seen: the ADV-303 aggregates **including its single-library leave-one-out ranges**, which make the
ratio prediction less than blind for CTX and PFC). No delegate, no download, no outside contact, no spend, no dose,
regimen or concentration. No safeguard or classifier refusal occurred. No paper was read: abstract depth is zero here,
only held data and held results.

Number convention. Every RNA number: **unit = the animal (one bulk library each), mouse, 150 to 280 days, GSE215425
processed counts; HPC, CTX and PFC each 5 wild type (M3, M2, M1, F5, F4) against 5 P47T (M7, M6, F9, F8, F10)**; scores
are mean centred log2CPM (IT12 TMM) over expressed set genes; "ratio" and "median log2FC" are ADV-303's statistic (median
over set genes of the group log2FC; gene kept if CPM >= 1 in >= 3 libraries). Reproduction check passed: MATURE
-0.194 (HPC), -0.460 (CTX), -0.621 (PFC), identical to `run_log_adv303.txt` rows `HPC/CTX/PFC MATURE` to three decimals.
Every protein-defined number: **PRIDE PXD001250, mouse, median iBAQ of 3 preparations per class, cultured or P8-derived
cells of another laboratory, not the P47T animals** (lists frozen in `marker_sets_adv608.tsv`; ADV-303 stage genes and
OXPHOS genes removed from them). Cerebellar numbers carried from ADV-608 are labelled as such (4 WT against 3 P47T).
Removing M6 and F8 together leaves **3 mutants (M7, F9, F10) against 5 WT: testable** (it was not in the cerebellum).

## 0. Answer first

| Question | Result | Fixed rule applied | Verdict |
|---|---|---|---|
| **A, MATURE set, M6 and F8 removed together** (ratio of the ADV-303 median log2FC to the full value) | HPC **0.16** (-0.031 of -0.194); CTX **1.10** (-0.507 of -0.460); PFC **1.12** (-0.697 of -0.621). Single removals: M6 0.59 / 0.95 / 0.85, F8 0.72 / 1.14 / 1.19 (HPC / CTX / PFC) | A1 if ratio >= 0.7 in >= 2 of 3 regions; A2 if < 0.5 in >= 2 | **CTX and PFC keep (and slightly deepen) the fall; HPC does not** |
| Correlation with the activity score among the 5 mutants (MATURE score against IT12 `ACTIVITY_IEG`) | HPC **-0.50**, CTX **+0.20**, PFC **+0.30** (Nptx2+Bdnf alone: -0.40, -0.10, +0.30) | A2 needs rho <= -0.7 in >= 2 regions; A1 needs \|rho\| < 0.5 in >= 2 | **A1 in CTX and PFC; A2's prediction fails** |
| **Disposition (A)** | ratio >= 0.7 in 2 of 3 and \|rho\| < 0.5 in 2 of 3 | as fixed in ADV-607 | **A1 supported: the CTX and PFC fall is not carried by M6 and F8. A2 rejected for CTX and PFC. HPC: the fall is carried by the two animals, the A2 shape** |
| Per-animal separation (MATURE score, 5 v 5; exact permutation) | group difference HPC **-0.052** (p 0.87), CTX **-0.435** (p 0.040), PFC **-0.582** (p 0.048); 3 v 5 without M6 and F8: HPC +0.062 (0.88), CTX -0.470 (0.054), PFC -0.646 (0.054; floor 1/56 = 0.018). Mutants below the WT mean: HPC 4 of 5, CTX 5 of 5, PFC 5 of 5 | descriptive | CTX and PFC are all-five-below-the-mean but **not** all-below-every-WT (a WT sits among the mutants in both regions); nominal |
| Matched random sets (1000, expression quintiles) | MATURE group difference against the random distribution: HPC -0.052 inside the middle 95 percent [-0.137, +0.208] (tail 0.189; note the median-log2FC statistic gives tail 0.002, the two statistics disagree); **CTX -0.435 tail 0.001, PFC -0.582 tail 0.001**; M6 and F8 the two most extreme animals: no, in all three regions (random 0.076, 0.052, 0.035) | inside the middle 95 percent = not distinguishable from a library-wide shift | **CTX and PFC distinct from random sets; HPC not distinguishable on the score statistic** |
| **B-glial, does the forebrain stage fall track the cerebellar glial protein-marker axis?** (GLIA3 = mean of astro, oligo, micro class scores, two definitions) | MATURE with GLIA3, pooled rho M-cult / M-CGN: HPC 0.61 / 0.60 (centred 0.79 / 0.87), CTX 0.39 / 0.37 (centred 0.18 / 0.15), PFC -0.20 / -0.30 (centred 0.26 / 0.21). Residual after partialling GLIA3 out: absent in 1, 1 (HPC), **0, 0 (CTX)**, 1, 1 (PFC) of 5 mutants. GLIA3 group difference +0.165 / +0.176 (HPC), +0.019 / +0.001 (CTX), +0.076 / +0.069 (PFC): **flat to up, while MATURE falls** | "same axis" needs pooled >= 0.7, centred >= 0.5, residual absent in >= 4 of 5, in >= 2 regions, both definitions | **Not the cerebellar glial axis, in all three regions** (the strong counterexample to a shared axis is met: the composite does not fall with the mature set) |
| OXPHOS set (descriptive) | group difference HPC **+0.057** (p 0.27, tail 0.003 against random sets [-0.027, +0.039]; 4 of 5 mutants above the WT mean; **ratio 1.36 without M6 and F8**), CTX +0.033 (p 0.85; **-0.060 without M6 and F8: carried by M6**), PFC +0.015 (nothing) | A1 keeps >= 70 percent, A2 < half | **HPC: a small distributed shift not carried by M6 and F8 (A1 shape), consistent with ADV-608's GSEA; CTX and PFC: nothing to carry** |

**What the answer changes.** (i) The ADV-303 sign reversal (cerebellum mature set up, forebrain down) may be cited as a
regional property of the hypomorph **for CTX and PFC only** (nominal, 5 against 5); **the HPC part must be withdrawn**:
its -0.194 is the state of M6 and F8 (the per-animal HPC score difference is -0.052, one mutant, M7, is +0.471 above the
WT mean, and the score is inside the random distribution). The sentence "HPC -0.194, CTX -0.460, PFC -0.621" in the RP-036
and ADV-303 wording should read CTX and PFC. (ii) The stage reading is **not one statement across regions** (section 3).
(iii) The fall does not belong to the astrocyte-and-microglia-leaning glial axis that carries the cerebellar hallmark
bars; it co-moves with the **oligodendrocyte-class and, in CTX, the neuron-class protein-marker scores** (section 4,
post hoc random controls), which is a composition or state reading that bulk RNA cannot separate. (iv) A pilot under
RP-016 still needs per-animal seizure burden beside the myelin readout, but A2 is no longer the reason. (v) Question B
is **not conditioned on this result** and may be assigned now (section 6).

## 1. Method in one paragraph
`forebrain_stage_adv609.py` execs IT12's own `tmm_factors` and `logcpm` (lines 42 to 125, asserted), collapses duplicate
symbols by summation (the ADV-303 convention), and reproduces the ADV-303 MATURE medians (assert < 0.0015). Per animal and
region: set scores (centred log2CPM mean over expressed set genes) for OPC, COMMITTED, MATURE, OXPHOS, ACTIVITY and for the
four protein-class sets of two definitions (M-cult, M-CGN; acute-P8 descriptive) with the stage and OXPHOS genes removed
(53 and 52 oligodendrocyte-class genes remain of 60; 59 to 60 for the other classes; none thin); group differences with
M6 and F8 removed singly and together (exact permutation over genotype labels), Spearman with the activity score within
the mutants, Spearman of MATURE (and OPC, COMMITTED, OXPHOS) with each class score pooled and genotype-centred, OLS
partial-out with the per-mutant survives rule (same sign and >= 25 percent of the unadjusted difference), and 1000
expression-quintile-matched random sets per set and region (seed 20261209). `posthoc_adv609.py` repeats the random control
for the four class scores and the neuron-minus-oligodendrocyte composite (**not in the PREREG; labelled post hoc**).

## 2. Per-animal facts behind the table (`per_animal_scores_adv609.tsv`, `removal_adv609.tsv`)
* **The two animals are the high-activity animals in the forebrain too.** On `ACTIVITY_IEG`, M6 and F8 are the top two of
  10 in HPC (2.02, 2.63; next F4 0.62), CTX (1.39, 1.64; next F4 0.91) and PFC (1.21, 1.84; next M2 0.86). Without them the
  three remaining mutants (M7, F9, F10) are **below** the WT mean in activity in all three regions (group difference -0.64,
  -0.71, -0.67): **the CTX and PFC mature-set fall persists in the three lowest-activity mutants** (CTX -0.470, PFC -0.646
  as score difference), which is the observation that the A2 reading (an activity or seizure-burden state of M6 and F8) had
  to lose. The activity score is an RNA surrogate of IEG expression at euthanasia, not a seizure record.
* **Where the mature fall sits per animal.** CTX, lowest to highest: F10, M6, M7, then the WT M2, F9, WT F5, F8, ...; PFC:
  M7, M6, F10, then WT F5, WT M3, F9, F8. M6 is the second lowest in both regions, but F8 is the 7th lowest in both and
  F9 and F8 contribute little (PFC unadjusted -0.18 and -0.09): **the fall is carried by M7, M6 and F10 in CTX and PFC,
  not by M6 and F8.** HPC: M1 and M2 (both WT) are the lowest, then F8, F10, F9, M6; M7 is 9th of 10 (+0.471 above the WT mean).
* **Other stage sets** (`removal_adv609.tsv`, median log2FC, M6 and F8 removed in brackets; nominal): CTX OPC -0.087
  (-0.074), COMMITTED -0.233 (-0.187), MATURE -0.460 (-0.507): **the whole lineage is down, deepening with stage**; PFC OPC
  +0.119 (**+0.171**, score difference +0.174, exact p 0.036 in 3 v 5), COMMITTED +0.087 (+0.080), MATURE -0.621 (-0.697):
  **a precursor-up, mature-down pattern**; HPC: OPC -0.072 (+0.081), COMMITTED -0.130 (+0.128) change sign without M6 and
  F8, nothing stands. CTX and PFC therefore do not show the same stage pattern, so a single "stage" statement is not
  supported by this table.
* **OXPHOS per animal.** HPC, ascending order of the 10 animals: M1, M3, F8, F4, M2, F9, M6, M7, F10, F5 (the mutants sit
  at ranks 3, 6, 7, 8, 9): group difference +0.057 (4 of 5 mutants above the WT mean, p 0.27), larger without M6 and F8
  (+0.086). CTX: M6 alone (+0.443 above the WT mean) carries the +0.033; PFC: none.

## 3. Prediction check against ADV-607 2A (all rules as fixed)
| Item | Fixed prediction | Observed | Met? |
|---|---|---|---|
| A2: ratio < 0.5 in >= 2 regions | | 0.16, 1.10, 1.12 | **No** (1 of 3) |
| A2: rho <= -0.7 in >= 2 regions | | -0.50, +0.20, +0.30 | **No** (0 of 3) |
| A1: ratio >= 0.7 in >= 2 regions | | CTX, PFC | **Yes** |
| A1: \|rho\| < 0.5 in >= 2 regions | | CTX 0.20, PFC 0.30 (HPC 0.50 is not < 0.5) | **Yes** |
| Rejecting observation of A2 (ratio >= 0.7 in >= 2 and no correlation) | | both hold | **A2 rejected for CTX and PFC** |
| Rejecting observation of A1 (ratio < 0.5 in >= 2 regions) | | HPC only | **Not met; A1 not rejected** |
| Strong counterexample to A2 (long-lived transcripts; the single removals already keep 74 to 80 percent in CTX and PFC) | | confirmed: both removals together keep 110 to 112 percent | stands |
| Strong counterexample to A1 (an effect that reverses by region is not a plain property of reduced function) | | **stands**: stage pattern differs between CTX and PFC (section 2), HPC absent, cerebellum up | stands; A1 here means "present in the mutants of two forebrain regions", not "one mechanism" |
| Cerebellar half of ADV-303 (rejected if a single removal leaves the mature median below +0.3) | | not re-run; ADV-608's per-animal table: M6 carries most of the group difference, all seven single removals keep the OXPHOS call | carried, not re-tested |

## 4. The glial protein-marker axis (step 3), and what the class scores add
Strict reading of the fixed rule: **no region qualifies** as "same glial axis" (pooled rho with GLIA3 < 0.7 in CTX and PFC;
HPC pooled 0.60 to 0.61 although centred 0.79 to 0.87, which is the genotype-confounded pattern the rule names; residual
survives in 4 of 5 or 5 of 5 mutants). In the **cerebellum** the same composite carried rho 0.93 to 0.96 and absorbed the
group difference in 3 of 3 (ADV-608); here it is flat or slightly up in the forebrain while the mature set falls. The
astrocyte class and the microglia class co-vary in the forebrain too (rho 0.92 HPC, 0.60 to 0.64 CTX, 0.81 to 0.87 PFC), so
they cannot be told apart.

**Descriptive, class by class (PREREG table, MATURE target; the decision used GLIA3 only).**

| Region | Oligodendrocyte class (stage genes removed): group diff; rho pooled / centred; residual absent in | Neuron class: group diff; rho pooled / centred | Reading |
|---|---|---|---|
| HPC | -0.004 / -0.036; 0.81, 0.72 / 0.81, 0.77; 3, 4 of 5 | +0.019 / +0.075; -0.59, -0.26 / -0.52, -0.27 | no class change; the HPC MATURE score is itself not a robust fall |
| CTX | **-0.101 / -0.116**; 0.73, 0.85 / 0.27, 0.49; 1, 4 of 5 | **+0.068 / +0.107**; **-0.88, -0.89 / -0.70, -0.85**; neuron partial-out absent in 3, **5** of 5 | oligodendrocyte-class markers down, neuron-class up, MATURE falls with the neuron score |
| PFC | **-0.059 / -0.095**; **0.83, 0.77 / 0.66, 0.58**; 2, 3 of 5 | +0.010 / +0.062; -0.35, -0.42 / -0.26, -0.05 | oligodendrocyte-class markers down with MATURE; the neuron class does not move |

**Post hoc (not in the PREREG): matched random sets for the class scores** (`posthoc_class_random_adv609.tsv`; M-cult / M-CGN;
tail fraction towards the observed sign, 1000 sets). CTX oligodendrocyte class -0.101 / -0.116 (tail 0.003 / 0.001; **with
M6 and F8 removed -0.081 / -0.107, tail 0.007 / 0.001**), CTX neuron class +0.068 / +0.107 (0.022 / 0.001; removed +0.079 /
+0.099, 0.008 / 0.002), CTX neuron-minus-oligodendrocyte composite **+0.169 / +0.223 (0.001 / 0.001; removed +0.160 / +0.206)**;
PFC oligodendrocyte class -0.059 / -0.095 (0.023 / 0.003; removed -0.073 / -0.111, 0.026 / 0.003); PFC neuron class not
distinguishable (0.65 / 0.09). So, **independently of the 11 mature genes**, the protein-defined oligodendrocyte-class
markers fall in CTX and PFC and (CTX) the neuron-class markers rise, outside matched random sets and without M6 and F8.
**The disproportion of ADV-608 repeats:** the myelin-gene fall (score difference -0.44 CTX, -0.58 PFC) is about 4 times
(CTX) and 6 to 10 times (PFC) the fall of the oligodendrocyte class (-0.10 to -0.12 CTX, -0.06 to -0.10 PFC), so "oligodendrocyte fraction" is not the single carrier of the stage-gene change
(the same finding as in the cerebellum, with the opposite sign: oligodendrocyte class +0.09 to +0.11 there). **Direction of
the class score by region: cerebellum up, CTX and PFC down**: the regional sign reversal is therefore not an artefact of the
eleven ADV-303 genes.

## 5. Relation, novelty, what would reject this
* Relation: activity-dependent myelination is a **known relation** (not searched here); **known but unused**: the
  per-animal discipline of ADV-233/239 had not been applied to the stage sets; **new combination**: stage sets per animal
  with removals of the two high-activity animals, the activity correlation and the protein-defined class scores in three
  forebrain regions (CTX neuron up, oligodendrocyte class down); **novelty to check** (I did not search the
  literature): whether anyone reported a regional sign reversal of myelin genes in this hypomorph or in Wwox models. Negative
  from the held corpus: ADV-607 grep, 2026-12-09, found no leave-two-out of the ADV-303 forebrain stage sets in
  `adv303_p47t_stage_markers_it_20261128/` (not a statement about the literature).
* Two explanations now (forebrain, CTX and PFC): **F-comp** a lower oligodendrocyte-lineage fraction (or a higher neuron to
  oligodendrocyte ratio; the CTX neuron-minus-oligodendrocyte composite is the cleanest observable) with the mature genes
  falling more than the class because mature genes are the most lineage-specific; **F-state** the same cells
  down-regulate myelin genes (a state change, possibly a response of the lineage to something upstream) while the
  class markers follow partly. Observable that separates them: nuclei- or protein-resolved class fractions in these
  animals (UNCONFIRMED feasibility; none held) or an independent histological myelin readout. The regional pattern
  (CTX lineage-wide down; PFC precursor up, mature down) is the thing a single explanation must reproduce.
* A prediction that fails F-comp: the class markers of the oligodendrocyte lineage would not fall (they do, but modestly);
  one that fails F-state: the genes of a cell-state module should fall independently of lineage genes (not tested).
* Rejecting observations (for this window's reading): A1 would be withdrawn if a larger forebrain cohort or a per-animal
  seizure record shows the fall tracks burden; the class-score pattern would fall if a **genotype-separating** random
  set absorbed it as well (not run; same over-adjustment limit as ADV-608).

## 6. Question B: are the allele tables held? (checked only, not run)
**Partly held, residue-level tabulation not confirmed.** ADV-607 names `PAPER 018`, `PAPER 040`, `PAPER 117`
(cohort tables) as the source; I did not open them and did not resolve their PMIDs in this window. Held analysis files
that bear on the same step (not read by me beyond their headers, 2026-12-09, `disease-models/wwox/analysis/`):
`ft116_cohort_triage_20260921.md` (states a complete per-patient variant table in PMID 37583270, five alleles not
otherwise held) and `oliver2023_table1_independent_reconstruction_20260921.md` (PMID 36779245, Table 1 reconstructed);
`sdr_missense_readout_assessment_20260920.md` states that **no residue-mapped SDR function assay exists in the Chang/NCKU
corpus**. Structure and conservation (step 2 of ADV-607 B) are **not held** and no tool is installed. B's first step
(tabulate missense alleles with residue and phenotype class from held text) is feasible from held files; whether the
within-allele spread, which `CLAIM 017` already says is large, defeats any allele-level predictor is the counterexample
to read first. **B does not depend on A's forebrain result;** the one link is that the P47T mouse's regional pattern
(CTX and PFC fall, cerebellum rise) is now a property of the hypomorph in two regions, which B's step 3 (shared against
null-specific genes at adult ages) would need only if an adult null contrast is held (not checked).

## 7. Limits
n = 5 against 5 (3 against 5 without M6 and F8), nominal statistics (exact permutation floors 1/252 and 1/56; the CTX and
PFC MATURE p values 0.040 and 0.048 become 0.054 in 3 v 5); the random-set control is of the set mean, not of the
median-log2FC statistic in every row; the HPC disagreement between the two statistics (score difference -0.052, median
log2FC -0.194 with tail 0.002) means the HPC "fall" is gene-wise but not animal-wise: M7 reverses it; class markers from
cultured or P8 cells of another laboratory and built with a cerebellar expression filter; partialling out a class score
that itself changes with the genotype over-adjusts ("absorbs" means "indistinguishable from"); neuron-to-glia ratio
shifts are not separated from state shifts in bulk; age unresolved per animal; sex partly confounded; the activity score is
an RNA surrogate; the OXPHOS leading-edge GSEA was not re-run (the HPC removal result is carried from ADV-608:
NES 2.48 without M6 and F8); the 4 against 3 cerebellum was not re-run. The PREREG decision used GLIA3 only; the
class-by-class table and the post hoc random controls are descriptive and labelled.

## 8. Proposals (none applied; no shared consumer edited)
| # | Recipient | Proposal |
|---|---|---|
| 1 | RP-036 and the ADV-303 line | dated line: "forebrain mature-marker fall: CTX -0.460 and PFC -0.621 persist with M6 and F8 removed (-0.507, -0.697; the three remaining mutants have lower activity than WT) and lie outside expression-matched random sets (tail 0.001); **the HPC -0.194 does not** (carried by M6 and F8, ratio 0.16; per-animal score difference -0.052, p 0.87); the fall does not track the cerebellar astrocyte/microglia-leaning glial composite (rho <= 0.39 in CTX and PFC; composite flat or up) but co-moves with oligodendrocyte-class (down) and, in CTX, neuron-class (up) protein-marker RNA scores; stage pattern differs by region (CTX lineage-wide down, PFC OPC up and mature down); composition not rejected (ADV-609)" |
| 2 | ADV-303 stage reading | quote it as CTX and PFC; the HPC median is dropped; keep "composition not rejected" |
| 3 | portfolio / ADV | the glial-axis row stays cerebellum-led; HPC OXPHOS tracks the composite (rho 0.83 / 0.81 pooled, 0.70 / 0.55 centred) but the residual survives in 3 of 5 mutants, so it is **not** a second region. A separate new-combination row is justified only for "CTX neuron up, oligodendrocyte class down, three lowest-activity mutants": discriminating observable nuclei- or protein-resolved class fractions (UNCONFIRMED) |
| 4 | ADV | assign B now; first step is the held-text allele table, with CLAIM 017's within-allele spread read first |

## 9. Files
`PREREG_ADV609_SCI_20261209.md` (+ `PREREG_ADV609_SHA256.txt`, `PREREG_ADV609_TIME_UTC.txt`) ·
`forebrain_stage_adv609.py` · `posthoc_adv609.py` · `run_log_adv609.txt` · `per_animal_scores_adv609.tsv` ·
`removal_adv609.tsv` · `activity_corr_adv609.tsv` · `axis_tracking_adv609.tsv` · `partial_out_adv609.tsv` ·
`random_sets_adv609.tsv` · `class_sizes_adv609.tsv` · `posthoc_class_random_adv609.tsv`. Re-run:
`python3 -I forebrain_stage_adv609.py <GSE215425_processed_data.csv.gz> <mh_msigdb_2023.2.Mm.gmt> <p47t_reanalysis_it12.py> ../cerebellar_oxphos_adv608_20261209_sci/marker_sets_adv608.tsv .`,
then `posthoc_adv609.py` with the same arguments.

---
Cost (measured, `session_model_census.py --json --dir` on this window's project folder, read before the final edits): model
`claude-sonnet-5-5`, effort `high` on all 35 turns; output 49,966 tokens; cache read 3,248,568; cache creation 137,327; peak
context 148,073; birth context 33,721. No delegate was dispatched. Outcome of intake labels: not applicable (no external report).
