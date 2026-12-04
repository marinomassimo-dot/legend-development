### census (disease-models/wwox/analysis/woree_therapeutic_class_census_20260921.md)
L252: 🔴 **And the most decision-relevant line in the table is the one that is easiest to misread.** Gene addition does not "win" 71.6 % of alleles in the way a splice-switching ASO would win a splice allele: **AAV gene addition is allele-agnostic — it adds a transgene and does not care what the endogenous alleles are, so by mechanism its addressable share is 100 % of patients.** What the 56.8 % actually measures is the **complement**: the share of reported patients for whom **no allele-specific lever is conceivable at all**, because neither allele leaves anything to rescue. The two allele-specific levers are each bounded by a minority of alleles; the allele-agnostic one is bounded by none. **That asymmetry, not the percentage, is the finding.**
L376: - The lever that reaches the largest share of reported patients is **the allele-agnostic one**, and it reaches them **because** it is allele-agnostic. **56.8 % of classified individuals have no allele-specific lever available on either allele.**
L377: - The largest **allele-specific** class is PROTEIN-RESCUE at **28.4 % of alleles**, but only **13.6 % of individuals** could be served by it alone — and **0 % of it is demonstrated**.

### tx007 ceiling (disease-models/wwox/analysis/tx007_genotype_class_ceiling_20260921.md)
L134: but every patient line is a **different individual on a different background**: WOREE `WSM S` (c.517-2A>G
L135: homozygous), `LM-iPS` (c.864G>A over a ~93 kb 16q23.1 deletion), `WCH S` (c.410G>T p.Gly137Val / c.517-2A>G);
L136: SCAR12 `WPM S` and `WPM D` (both c.1114G>C homozygous). **The comparison that generates the gradation —
L137: KO > WOREE > SCAR12 — varies genotype and donor background together, and no isogenic patient-allele knock-in

### lysis census row 7 (disease-models/wwox/analysis/wwox_missense_abundance_lysis_census_20260922.md)
L81: | **7** | `G372R` | **forebrain organoids**, ventricular zone; n=2 affected homozygotes vs n=2 heterozygous parents, same family | **N/A — no lysis.** Fixed sections. Verbatim: *"sections were warmed to room temperature and washed in PBS for rehydration, **permeabilized in 0.1% Triton X-100 in PBS (PBT)**"* | **N/A (fixed, permeabilised)** | 🟡 **N/A — nothing is discarded, because nothing is cleared.** ⚠️ Note separately that this paper *does* fractionate — *"organoids were grinded in a **hypotonic lysis buffer** … then **0.5% NP-40** was added … After centrifugation, the **cytoplasmic fraction** was collected. Afterwards, **nuclear fraction** was obtained by incubating remaining pellet in a hypertonic nuclear extraction buffer"* — but that is **cytoplasmic/nuclear on the KO lines, not soluble/insoluble on the missense**, and a hypertonic-KCl nuclear extract is not an insoluble-fraction 

### experiment ledger -07 (disease-models/wwox/research/experiment_ledger_current.md)
L493: ## EXP-20260927-DOMINANT-NEGATIVE-07
L494: 
L495: **DECIDES** — Does the mutant protein interfere with wild-type WWOX? This gates **gene replacement**,
L496: which is currently the only modality with demonstrated functional rescue in a patient-derived model —
L497: so it gates the programme's strongest route, and nobody has tested it.
L504: **The gap it closes.** Every efficacy datum for gene replacement comes from a **null** background —
L505: an animal with no protein at all — not from a missense knock-in. Gene addition assumes the supplied
L506: wild-type copy works in the presence of whatever the mutant allele produces. If the mutant protein is
L507: insoluble or aggregation-prone — the branch `-03` may return — that assumption is not safe: an
L508: aggregating species can sequester its correctly-folded counterpart.
L509: 
L524: | Wild-type function impaired without abundance change | 🟡 Interference at the interface, not at the level of protein fate. Names a mechanism and keeps the route with a monitor |
L525: | Effect only at supraphysiological mutant load | 🟡 An artefact of the assay's own overexpression. Report the ratio at which it appears and do not transfer it |
L526: 
L527: **FALSIFIER** — the assumption, currently unstated wherever gene replacement is proposed, that the

### ADV-140 (disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv140_aqeilan_fig6_sci_20261121/RESULT_ADV140_AQEILAN_FIG6_SCI_20261121.md)
L14: Fig. 6 is the AAV9-SynapsinI-WWOX experiment, not a baseline comparison. Week-10 organoids are infected with AAV9-EGFP (control) or AAV9-WWOX and read at week 16 (AM legend; PP2 Methods say week 11, an internal inconsistency in PP2). The WT arm is untreated (no WT plus AAV9-EGFP, no WT plus AAV9-WWOX): **the comparator for "similar to WT" is not vector-matched**. Baseline frequency, amplitude and active-region statements are read from the AAV9-EGFP groups of the same panel. The earlier week-7 comparison (cell-attached, spikes per neuron, AM Fig. 1D) is a different preparation and age.
L17: Preparation for rows 1 to 3: Ca2+ imaging of whole organoids, week 16, one experiment; legend n: **organoids** WT 3, SCAR12 EGFP 6, SCAR12 WWOX 8, WOREE EGFP 6, WOREE WWOX 6; event rate additionally **regions of interest** WT 20, SCAR12 EGFP 30, SCAR12 WWOX 30, WOREE EGFP 40, WOREE WWOX 40 (so about 5 to 7 regions per organoid). Test named: multiple t-tests with Benjamini-Hochberg false-discovery-rate control. Values are bar readings with my own measurement against the axis (reading error about 2 axis units; the blind reader's numbers agree within it). Marks are those printed on the figure.
L24: | 1 | Event rate | treatment effect | SCAR12 EGFP vs WWOX | 0.075 to about 0.003; **** | MADE |
L25: | 1 | Event rate | treatment effect | WOREE EGFP vs WWOX | 0.257 to about 0.001; **** | MADE |
L27: | 2 | Mean amplitude (dF/F0) | same sentences | SCAR12 vs WT | 0.023 vs 0.061; *** | MADE |
L28: | 2 | Mean amplitude | same | WOREE vs WT | 0.023 vs 0.069; **** | MADE |
L29: | 2 | Mean amplitude | treatment effect | SCAR12 | 0.061 to 0.013; *** | MADE |
L30: | 2 | Mean amplitude | treatment effect | WOREE | 0.069 to 0.044; * | MADE |
L35: | 3 | Active regions | treatment effect | SCAR12 | 100 to about 60; * | MADE |
L36: | 3 | Active regions | treatment effect | WOREE | 100 to about 70; * | MADE |
L48: * **Lines (PP2 EV10 and EV12):** each genotype is two lines pooled: SCAR12 = WPM S and WPM D, WOREE = WSM S and LM-iPS, n about 4 organoids per line. The AM legend does not say which lines enter Fig. 6; the AM mentions "one experiment" (replicates are biological and technical from one experiment). Independent differentiations are not stated for either version. **n is organoids (and regions of interest), not lines or differentiations, for every Fig. 6 metric.**

### ADV-414 brief (disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv414_replacement_time_course_brief_sci_20261204/COLLABORATOR_BRIEF_REPLACEMENT_EXPRESSION_TIME_COURSE.md)
L9: What the document does **not** ask the laboratory to do: show efficacy of any vector, choose an absolute amount for a person, study a mutant other than the null, work after P30, or measure survival to adulthood. The second measurement named in Section 14 (regional expression against outcome across vector classes) is not requested here.

### ADV-423 matrix (disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv423_strategy_allele_matrix_sci_20261204/MATRIX_STRATEGY_BY_ALLELE_CLASS_ADV423.md)
L12:   - `analysis/woree_therapeutic_class_census_20260921.md` (2026-09-21): five therapeutic classes (RNA-RESCUE, PROTEIN-RESCUE, GENE-REPLACEMENT, READ-THROUGH, UNASSIGNABLE) against allele counts of one classified cohort. Its structural statement: the allele-agnostic lever is bounded by no allele class; allele-specific levers are each bounded by a minority. It predates and does not contain AMPAR, myelination, GSK-3beta, Src, sterol or NMDAR lines, has no evidence or counter-evidence per cell and no missense-by-domain or deletion columns. Its patient shares are derived from printed percentages (its own verification note), so no count is taken from it here.
L52: **L02 gene replacement (reach 8; evidence 3).** Only DEL coded A (the target, a missing protein, is the same as in the models). NSN coded C after the blind reader: nonsense is predicted NMD-sensitive in 23 of 32 held alleles but NMD was never assayed, the same reason that codes NSN C for L03 and L05, and ADV-412 section 6 says nonsense and frameshift were "not separately tested; the null is the nearest class". NSE, FS, SPL, MWW, MSD, OTH coded C: ADV-412 section 6 states that replacement has never been tested on a mutant-protein background and that interference by a residual product is an inference, not a test. This differs from the 2026-09-21 census, which reads the lever as bounded by no allele class: both readings stand and are not adjudicated; the difference is what a residual product does. Evidence (all one laboratory): Obeid 2026 (PMID 42422765), mouse Wwox-null, neonatal intracere
L101: - A replacement vector applied to a mutant-protein (missense) background: **not found after** the ADV-412 corpus search of 2026-12-04 (its section 6).

### ADV-412 map (disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv412_gene_replacement_map_sci_20261204/MAP_GENE_REPLACEMENT_ADV412_SCI_20261204.md)
L20: 6. **Replacement against allele-specific levers.** For the null-like class replacement is the only strategy with a held in-vivo rescue; for nonsense or frameshift alleles the suppressor-tRNA lever has no assay of any kind; for the missense alleles replacement has never been tested on a mutant-protein background (section 6). Replacement loses on window, irreversibility, an unmeasured upper bound of expression for a tumour-suppressor target, and transgene immunity in a null-like class.
L101: | Q230P (protein not detected, one soluble-lysate endpoint, one donor line) | not tested; equal to the null if no mutant protein persists | RP-015 matched-expression panel: one preparation | same as null if the mutant protein is absent | mutant-protein interference unmeasured (inference, not tested) |
L102: | G137E (RNA unmeasured) | not tested | RP-015, RP-037: premise gated by the RNA of c.410G>A (rank 1 brief) | if the RNA is aberrant (frameshift): replacement is the null-class lever | if the RNA is normal and a folded missense protein is made, replacement adds wild type on top of a mutant background, never tested |

PubMed abstract facts as retrieved 2026-12-04 (quoted in the adjudication; nothing else of these papers is supplied): PMID 14526170 abstract says WWOX isoforms lacking SDR exons localise to the nucleus 'possibly functioning as dominant negative inhibitors of full length WWOX'; PMID 12514174 abstract says a dominant negative WOX1 blocked p53-mediated apoptosis and bound p53 but not JNK1; PMID 27629717 abstract says the low-expression construct corrected motor deficits and the construct with 3- to 8-fold higher expression did not; PMID 27289174 abstract says 8 of 9 children had prevention or halting of disease, 7 of them treated presymptomatically.
