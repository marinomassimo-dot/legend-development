# WOREE | Can a neuron benefit when its neighbour recovers WWOX?

26 December 2026 · Research review 22 · [Prior review](debt.md) · [Combination assessment](../resilience_combinations/2026-12-26.22.json) · [Delivery assessment](receiver_pk.md)

**Decision.** First investigate whether uncorrected inhibitory neurons recover. The published cortical averages challenge a simple model in which every uncorrected neuron remains as hyperactive as the average untreated neuron. The simplest viable alternative is altered network input. Direct exchange of metabolites would require additional evidence. No percentage of cells required for clinical benefit can be estimated.

## 1. What the mouse rescue data can rule out

**Cortical measurements.** In [PMID 34747138](https://link.springer.com/article/10.15252/emmm.202114599), compare [Fig. 1E](https://pmc-oa-opendata.s3.amazonaws.com/PMC8649866.1/EMMM-13-e14599-g001.jpg), [2G](https://pmc-oa-opendata.s3.amazonaws.com/PMC8649866.1/EMMM-13-e14599-g006.jpg) and [3B](https://pmc-oa-opendata.s3.amazonaws.com/PMC8649866.1/EMMM-13-e14599-g004.jpg). The text summarises positivity as 60–70%. We used the approximate cortical bars for each transgene separately. Staining at P17 or P19 and spontaneous neocortical recording at P18–21 were separate measurements. Three animals per group, 30 neurons per rescued group and WT, 45 in untreated KO. Under anaesthesia, blind cell-attached recordings started on detection of a spike. No matched WWOX status for each recorded neuron was verified.

**Mixture check.** Suppose positivity equals the share p among recorded neurons, and the remaining neurons still average the untreated KO rate K. The treated mean R must be at least (1 − p) × K, even allowing zero firing among corrected neurons. Using K ≈ 9.4 Hz gives the following [arithmetic](receiver_bounds.tsv).

| Transgene in null mice | Cortical positive fraction | Observed R, Hz | Lowest R under the model, Hz | Highest possible mean in negative cells if p applies, Hz |
|---|---:|---:|---:|---:|
| Mouse | ~0.56 | ~1.3 | 4.14 | 2.95 |
| Human | ~0.62 | ~1.5 | 3.57 | 3.95 |

The discrepancy survives simultaneously adding five percentage points to p, subtracting 1 Hz from K and adding 0.3 Hz to R. Those are illustrative perturbations of graph readings, not uncertainty intervals. [A second calculation](receiver_mix.tsv) uses the text range and sixfold KO mean. If corrected cells become WT-like, the predicted average remains 2.5–3.0 times WT. Neither calculation uses individual data or tests statistical equivalence.

**Selection alternative.** A preferential effect on high-firing cells, a recording field with higher local correction, or a mismatch between detection and true transduction could erase the discrepancy. At p = 0.65, correcting a subset previously averaging 8.69 times WT while the others already average WT would reproduce both means without any benefit to neighbours. The decisive result is change in the *same* confirmed negative recipients over time. Gating on a spike can exclude silent cells. Include silent cells in the denominator of a future comparison.

**Second study.** [PMID 42422765](https://pmc.ncbi.nlm.nih.gov/articles/PMC13343157/), Fig. 2 and [Fig. S3C](https://pmc-oa-opendata.s3.amazonaws.com/PMC13343157.1/mmc1.pdf#page=4), compare expression configurations. Fig. 7E reports reduced spike-wave discharges in a high-dose group, five pups per group. Do not assign coverage from S3C to individual recordings in Fig. 7. The two publications share a research programme. [Human organoids, PMID 34268881](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/), Fig. 5A–C, support a neural contribution outside systemic rescue. Their add-back does not identify neighbouring recipients.

## 2. Where to look, and what could actually cross

**Exchange evidence.** [PMID 39809779](https://www.nature.com/articles/s41419-025-07342-4), Figs. 3–4. In sensory axons the transferable signal was PAD11, a fluorescent analogue generated through SARM1 activity. Estimated degeneration index at 24 h was about 0.40 with one side injured versus 0.79 with both injured. With one side injured, Cx36 knockdown gave about 0.90 versus 0.44 for scramble, n = 3. The gap narrows later. The proposed export of NMN and return of endogenous NAD in Fig. 4f remain hypotheses. Trace movement from injured axons cannot establish replenishment in the reverse direction. Cx43 results in engineered non-neural cells do not establish neuronal transfer.

**Electrical alternative.** [PMID 11516403](https://pubmed.ncbi.nlm.nih.gov/11516403/), abstract, links cortical Cx36 loss to less synchronised inhibition. The [Baylor AES 1.019 abstract](https://aesnet.org/abstractslisting/cellular-and-circuit-dysfunction-driving-targeted-therapy-in-wwox-epilepsy) reports that inhibitory Wwox loss suffices for spontaneous seizures. Sufficiency of loss leaves selective rescue open. Recovery of inhibitory timing could lower the burden on many cells without any molecule moving between them.

**Permeability and harm.** [PMID 22752717](https://pmc.ncbi.nlm.nih.gov/articles/PMC3626077/), Table 1 and Fig. 2, shows large differences in Cx36 permeability between dyes. Neither a dye nor electrical coupling calibrates NAD flux. [PMID 26017008](https://pmc.ncbi.nlm.nih.gov/articles/PMC4446213/), Figs. 4–7, links conductive channels to increased death in injured cortical cultures. Donors could lose reserve or share injury. Do not promote increased coupling as an intervention.

### New analysis of public WWOX models

**Cell classes.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), postnatal mosaic preprint, [UCSC](https://cells.ucsc.edu/?ds=whole-brain-perturb). In non-targeting controls, after matching inhibitory and glutamatergic nuclei on animal, batch and five depth bands, isocortical Gjd2 averages were 108.43 and 2.89 per million nuclear UMIs. Joint Gjd2 and Sarm1 detection was 29.78% versus 1.42% (overlap weight 23,312 per class). In hippocampus it was 33.44% versus 2.33% (weight 1,857). Safe-targeting isocortex gave 30.58% versus 1.37%. These comparisons locate a candidate population. The cells need not be connected. [Class checks](receiver_cells.tsv)

**Interneuron check.** Separately match guide and both comparator groups within class, mouse, batch, predicted group, subclass and depth. In isocortical GABA nuclei Gjd2 was 102.95, 103.28 and 110.04 CPM for Wwox guide, non-targeting and safe-targeting. Wwox itself was 71.86, 88.58 and 92.03. Within the predicted Pvalb subclass, joint detection in guide nuclei was 42/99 (42.4%), close to 39.2% and 41.4% weighted in controls. Eight litters contributed. Joint detection in guide-labelled Sst and Lamp5 was 9/33 and 9/63. The Vip comparison had one supported guide nucleus. These are annotated subclasses, not physiological identification. [Subclass and depth sensitivity](receiver_pairs.tsv)

**Challenge to co-regulation.** Given the two detection margins within each matched stratum, random pairing already predicts 43.8% joint detection in guide Pvalb nuclei. Many strata have only one guide nucleus, making that check partly deterministic. In the larger non-targeting sample the comparable figures are 39.2% observed and 39.1% expected. Across three, five and ten depth bands guide detection stays around 42%, and safe controls around 41–42%. No persuasive evidence of a special Wwox-induced co-expression programme. A Wwox guide is not evidence that the cell is protein-null.

**Early hippocampus.** [PMID 33914858](https://pubmed.ncbi.nlm.nih.gov/33914858/), [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684). With at least two inhibitory markers and other classes excluded, Gjd2 was detected in 7/74 control and 0/58 S-KO nuclei. After depth and identity matching this becomes 7/70 versus 0/48. With a single marker allowed, including mixed profiles, it is 10/658 versus 2/648. Across all classes 13 mutant nuclei have Gjd2. This is a rare, selection-sensitive readout with one pool per arm. Do not infer a missing channel. [Gate checks](receiver_gates.tsv) · [Matched counts](receiver_p17.tsv)

**Region and stage.** In the same study family, coding RNA geometric loss/control in [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) was 0.594 for Gjd2 in S-KO hippocampus (single omissions 0.508–0.739, 3 vs 2), 0.536 in neural KO and 0.958 in global KO. In [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) S-KO cortex it was 1.025 (0.942–1.088, 3 vs 4). Kcnc1 was 0.574 and 0.619 in S-KO hippocampus and cortex. Their within-sample Gjd2/Kcnc1 contrasts were 1.034 and 1.656. A shared shift with fast-spiking maturation is plausible only in some contexts. The later mosaic and early deletion differ in age, coverage, region and intervention. This is not a longitudinal transition.

**Human challenge.** [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), PMID 34268881, four KO and two WT bulk organoids from one background. GJD2 rose 1.874-fold (omissions 1.445–2.528), yet relative to the geometric mean of GAD1, GAD2 and SLC32A1 it was 0.154. Those markers themselves rose 21.35, 7.97 and 10.65-fold from low baselines. Relative to KCNC1 the GJD2 ratio was 1.849. No stable inference about channel abundance per interneuron. [All bulk comparisons](receiver_bulk.tsv)

## 3. Distinguish four mechanisms in the same experiment

**Recipient test.** At fixed correction fraction and expression level, compare clustered versus dispersed correction, mapping physical contacts and inhibitory inputs separately. Verify recipient genotype and transgene negativity independently of staining intensity. Include corrected cells, adjacent and remote uncorrected cells, sham and fully rescued controls. Block assignment by animal or independent differentiation. Analyse all assigned cells, survival and the subset still capable of responding. Equal cell count alone can conceal preferential correction of a highly connected subtype.

| Explanation | Prediction in confirmed uncorrected recipients | What would weaken it |
|---|---|---|
| Intrinsic rescue or sampling | Recovery confined to corrected cells or differences vanish after accounting for subtype and selection | Longitudinal recovery in the same negative cells |
| Reduced network load | Benefit follows inhibitory connectivity and reduced spontaneous firing | Persistence after matching actual spike work, input and recruitment |
| Electrical coordination | Reproducing electrical coupling without molecular passage reproduces protection | A residual benefit unique to molecularly coupled contacts |
| Metabolic sharing | Transfer precedes reduced recipient SARM1 activity, preserved NAD and better next response at matched work | No resolved transfer with adequate sensitivity, or no incremental function despite transfer |

Test conditioned medium and glial support separately. A short-range effect can also arise from shared extracellular conditions. Follow intact doubly labelled NAD and its fragments, NMN, absolute cADPR, NAD and ATP/ADP on both sides. Distinguish precursor recycling and extracellular exchange. Label alone cannot assign route. Require contact dependence and a loss of incremental protection when molecular sharing is interrupted but electrical drive is restored. Track donor cost, late inhibitory charge per command and per successful spike, next-train recovery, excess excitation and bursts. A loss of benefit with Cx36 reduction alone cannot separate conduction from transport.

## 4. Where the other three mechanisms intersect

**Damage amplification.** [PMID 41997149](https://pmc.ncbi.nlm.nih.gov/articles/PMC13285980/), Figs. 1–3, S2 and 4. After genotoxic injury in sensory neurons, cADPR/NAD rose about 50-fold at eight hours with MNNG and 25-fold at 24 hours with etoposide. Early PAR and γH2AX persisted with Sarm1 deletion despite protection. The shared NAD denominator can inflate both NMN/NAD and cADPR/NAD. This supports a downstream SARM1 test before direct PARP inhibition. It does not show that repair was completed. Demand equal initial damage, retained early PAR and unimpaired disappearance of actual breaks, with viable-cell tracking and preserved repeated output. In [WWOX organoids](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/), Fig. 3E–F places damage markers in ventricular progenitors. Extension to postmitotic neurons needs direct testing.

**Compound specificity.** DSRM-3716 preserved axonal area in the separate FUS motor-neuron challenge in Fig. 4. MY-9B versus MY-9A offers a distinct stereochemical control ([PMID 35994671](https://pmc.ncbi.nlm.nih.gov/articles/PMC9436332/), Figs. 2, 4–5). Check off-target KEAP1 effects. [PMID 42156967](https://www.nature.com/articles/s42004-026-02074-8), Fig. 4e–f, shows faster neurite loss at low exposure to NB-7 or compound 14 in a Vacor model. Check the entire response trajectory, including falling exposure. Do not attribute that observation to NB-4746 or to every inhibitor. If SARM1 suppression helps both donor arrangements equally, direct axon protection may still matter independently of sharing.

**Pool formation versus refill.** [PMID 35868311](https://pmc.ncbi.nlm.nih.gov/articles/PMC10353453/), Fig. 5F–M, links NADK2 K76Q and K304Q substitutions to impaired kinase activity. This leaves native deacetylation by SIRT3 unverified. The reverse association is plausible given lower hepatic SIRT3 protein after Nadk2 loss ([PMID 35944895](https://pmc.ncbi.nlm.nih.gov/articles/PMC9403569/), Fig. 5F–G). Resolve acetylation at the native sites, activity per kinase molecule and new matrix NADP formation at fixed substrate availability.

**Stronger alternative.** [PMID 22416140](https://pmc.ncbi.nlm.nih.gov/articles/PMC3340192/), Fig. 2, shows that SIRT3 with NAD restores activity of IDH2 acetylated at K413. [PMID 21094524](https://pmc.ncbi.nlm.nih.gov/articles/PMC3018849/), Fig. 4D–E, links Sirt3 to IDH2 activity and the NADPH fraction in mouse neocortex under caloric restriction. In the isocortical inhibitory screen, guide/non-targeting ratios were 1.014 for Sirt3, 0.981 for Nadk2 and 0.954 for Idh2. RNA does not decide enzymatic activity. If matrix NADPH refills through IDH2 with unchanged NADK2 activity and total NADP(H), retire direct kinase activation as the explanation for that gain.

**Recycling demand.** GSR consumes one NADPH per GSSG reduced to two GSH. More capacity costs NADPH only when flux increases. [PMID 24814729](https://pubmed.ncbi.nlm.nih.gov/24814729/), abstract, reports higher striatal GSH at four hours and higher GSR activity at 24 hours. The later measurement cannot explain the earlier change by itself. A separate [rat brain mitochondrial study, PMID 21061051](https://pmc.ncbi.nlm.nih.gov/articles/PMC3040633/), Fig. 2, found slower calcium release without a resolved difference in combined NAD(P)H oxidation.

**Glial challenge.** Reanalysis of [GSE237422](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE237422), PMID 37549281, neonatal mouse astrocytes outside WWOX. SFN/vehicle nascent RNA folds for Gsr, G6pdx and Pgd were 2.795, 2.219 and 3.648 without cytokines and 3.052, 1.787 and 2.871 with cytokines. Thus relative induction of Gsr versus G6pdx increased from 1.26 to 1.71, but versus Pgd it moved from 0.77 to 1.06. The latter inflammatory ratio spans one for some trimmed intervals. Only two tracks per condition. This warrants a stress-dependent test, not a diagnosis of NADPH shortage. [Denominator checks](receiver_glia.tsv)

Measure cytosolic and matrix NADPH separately during repeated activity. Compare GSR capacity with supplied cofactor against actual GSSG reduction and de novo GSH synthesis. Include peroxide burden, glutamate and competing NADPH sinks. An activity cost requires a longer NADPH deficit and worse second response at equal work, reversible by correcting supply. If both redox and output improve, prefer shared support.

## 5. Decision and replay

**Research order.** Keep NAM plus pyruvate and NAC plus sulforaphane tied for distinct questions. Compare the first when energy recovery lags and the second when antioxidant defence limits output. Defer the triple. Add pyruvate plus NB-4746 (investigational drug) on hold, solely to separate early substrate failure from later SARM1-dependent damage. Compare vehicle, each component and the pair. Require acute fuel use, demonstrable distal cleavage, independent evidence of repair and incremental late function over the better single. Drop the inhibitor if cleavage is absent. Drop pyruvate if it adds no usable reserve. No exposure or efficacy of this combination in WOREE was verified. [Galeno delivery review](receiver_pk.md)

**Method.** Explore First 3.5 brought the opposing electrical and donor-cost explanations into the same comparison. Atlas finding `debt-neighbour` at revision `2d92fae70` led back to PMID 39809779 Fig. 4. Its two-way metabolite model remains hypothetical. The graph and its underlying paper count once. Study figures, selected results and methods, abstracts where indicated, public aggregate reanalyses and sponsor/registry statements. No new wet-lab work or treatment recommendation.

Use the [public cache layout](README.md) with the existing [GEO input hashes](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv). B contains files/geo and files/reference_ensembl_r92. D is this directory, OUT an empty existing directory and MOSAIC the UCSC cache. [Pinned files](receiver.sha256) include the metadata, S3 and compressed features. The glial calculation uses the [prior tracks](debt_glia_rna.tsv). Python and NumPy suffice. For an empty mosaic cache, run the following optional retrieval from D first. This requests only the pinned metadata and gene blocks from the public study.

~~~sh
python3 -B - "$MOSAIC" <<'PYTHON'
import json, sys
from pathlib import Path
from fetch import get
folder = Path(sys.argv[1])
folder.mkdir(exist_ok=True, parents=True)
index = json.loads(get(folder, "index.json", "exprMatrix.json").read_text())
for line in Path("receiver.sha256").read_text().splitlines():
    digest, name = line.split()
    if name.endswith(".bin"):
        get(folder, name, "exprMatrix.bin", index[name[:-4]])
    elif name.endswith(".gz"):
        get(folder, name, "metaFields/"+name[:-3]+".bin.gz")
    elif name.endswith(".xlsx"):
        get(folder, name, "https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx")
    else:
        get(folder, name)
PYTHON
~~~

Recompute the eight tables from the pinned files.

~~~sh
python3 -B "$D/receiver.py" "$MOSAIC" "$OUT"
(cd "$B" && python3 -B "$D/receiver_p17.py" "$OUT" && python3 -B "$D/receiver_bulk.py" "$OUT")
for f in "$OUT"/receiver_*.tsv; do cmp "$f" "$D/$(basename "$f")" || exit 1; done
~~~

Comparisons are exploratory. CPM is the weighted mean of per-nucleus counts per million. Weights sum to the smallest arm size per stratum. Litter omissions retain the original strata. Joint detection means at least one UMI from each gene in the same nucleus. Conditional expectation uses the product of detection proportions per stratum before aggregation. Bulk folds compare geometric means without an offset. Raw means are arithmetic. The same study can appear in several tables. Numbers of nuclei, repeated tracks, omissions and graph links do not multiply biological replication.
