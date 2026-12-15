# ARC, EGR1 and NPTX2 in WWOX loss · inverse cortical screen

14 December 2026 · exploratory RNA comparison for Compound Analysis · [original filter](plan.md) · [all 218 exposures](profiles.tsv) · [reference audit](reference_audit.tsv)

[Follow-up with Gene Compass across the same 218 exposures](../gene_compass_screen_20261215/README.md) · [per-compound results](../gene_compass_screen_20261215/all_218.md)

## Decision

**No exposure demonstrates functional restoration.** A stable NPTX2 band cannot be resolved with these controls. If preserving NPTX2 means avoiding a decrease, ramipril merits a replication check. Increasing an already high transcript could also be undesirable. Neither definition is a validated proxy for protecting inhibition. This comparison carries no automatic ranking weight.

## Disease anchors before drug transfer

Values are knockout minus reference means of log2(1 + abundance). Units are libraries, with no assumption that tissues from the same project or organoids of the same background are independent clinical replicates.

| Model | KO / reference | ARC | EGR1 | NPTX2 | AGT, follow-up | ACE, follow-up |
|---|---:|---:|---:|---:|---:|---:|
| [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) WiBR3 human cerebral organoids, week 15, CPM | 4 / 2 | −0.77 | −1.01 | +1.11 | +2.40 | +0.45 |
| [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) mouse neuronal deletion, P17 cortex, TPM | 3 / 4 | −2.58 | −1.20 | +0.45 | +1.67 | −0.37 |
| [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) same model and age, hippocampus, TPM | 3 / 2 | −1.25 | −0.47 | +1.07 | −0.07 | −0.73 |

[Library values](libraries.tsv) and [single-library omissions](disease.tsv) show stable signs for the three anchors in the first two strata. Hippocampal Egr1 spans −1.49 to +0.07 after omissions. In [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), hippocampal nuclei assigned to excitatory neurons show Arc 10.99 → 5.03, Egr1 11.64 → 4.83, Nptx2 8.08 → 19.81 CPM. [Nuclear counts](nuclei.tsv) represent one pooled matrix per genotype. Assignment uses the existing nine-class marker rule with a 500 UMI floor. This is a compartment check with sparse RNA and uncertain assignments. It provides no biological replication. No nasal data enter this analysis.

The hypothesis is a selective loss of activity-dependent transcription despite elevated NPTX2. Alternatives include timing relative to discharges, cell abundance and network state. Basal RNA cannot establish impaired inducibility. [Narp and excitatory input to PV interneurons](https://pubmed.ncbi.nlm.nih.gov/20729843/) motivate testing a protective role in a different model. NPTX2 abundance alone cannot establish that role in WWOX loss.

## What was measured after exposure

[GSE110256](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110256) and [primary methods](https://academic.oup.com/hmg/article/27/18/3206/5036793) cover primary E16.5 mouse cortical cultures at DIV21, 8 hours, 218 compounds, one library each and nine 0.2% DMSO vehicles. No WWOX loss intervention, ATP flux, evoked response or firing measurement. RNA changes in these cultures and disease differences are separate observations. Do not add them to estimate treated disease. [Nominal concentrations](exposures.tsv) are factual matches to the [public Neuron Screen selector](http://bigbear.med.uottawa.ca:1000/apps/mouseCorticalRNA-app/) by name, including hydrate, salt and rifampicin naming equivalents. They do not measure free or intracellular exposure. Specific primary methods and abstracts were checked. No full-paper coverage is claimed.

Drug minus median vehicle log2(1 + CPM) for each gene. Equal-weight means across disjoint gene sets defined in [screen.py](screen.py). The thresholds were set in the [plan](plan.md) before the joint filter was applied to the names. The dataset and some individual profiles were already familiar. These descriptive thresholds are working assumptions. There are no replicated drug estimates or multiplicity-controlled discoveries.

| Cumulative step | Compounds | Held-out vehicles |
|---|---:|---:|
| ARC and EGR1 each ≥ +0.25 | 41 | 4 |
| NPTX2 ≥ −0.15 | 36 | 4 |
| Glycolysis, respiratory chain and synaptic machinery each ≥ −0.15 and other immediate early genes ≥ −0.25 | 33 | 4 |
| Other immediate early genes ≤ +0.50 and stress and heat panels each ≤ +0.25 | 8 | 0 |
| Also NPTX2 ≤ +0.15 and both genes ≥ +0.15 above the other immediate early genes | 3 | 0 |

[Vehicles](vehicles.tsv) were each tested against the remaining eight. The 4/9 result warns against reading simple direction as rescue. Zero of nine after filtering is insufficient to estimate a low false positive rate. Relative RNA normalization can mask a global fall per cell. These panels cannot exclude toxicity, silencing, a generalized activity surge or changing cell composition.

| Exposure, µM | ARC | EGR1 | NPTX2 | Main reason to withhold |
|---|---:|---:|---:|---|
| Methsuximide 20 | +0.43 | +0.42 | −0.03 | Strict on pooled controls, 1/9 omissions. [Prior dossier](../continuous_compounds/methsuximide/README.md). [Major metabolite](https://pubmed.ncbi.nlm.nih.gov/6403891/) untested. |
| Omeprazole 10 | +0.48 | +0.42 | −0.08 | Strict on pooled controls, 1/9 omissions. NPTX2 −0.41 against the two vehicles sharing its sequencing identifier block. |
| Tadalafil 1 | +0.87 | +0.61 | +0.11 | Strict on pooled controls, 4/9 omissions. Loses selectivity with median ratios. Block EGR1 +0.07, NPTX2 −1.05 and glycolysis −0.39. |
| Ramipril 0.1 | +0.75 | +0.59 | +0.34 | Further NPTX2 increase. Preserving its level is unresolved. |
| Ondansetron 1 | +0.44 | +0.46 | +0.54 | Further increase and reference dependence. |
| Primidone 50 | +0.62 | +0.36 | +0.64 | Further increase and no selective induction. |
| PF-04191834-00 1 | +0.28 | +0.45 | −0.06 | Excess over other immediate early genes only +0.07. |
| Tolterodine tartrate 0.05 | +0.72 | +0.42 | −0.06 | Excess only +0.07. |

## Why the strict test cannot decide

For any fixed exposure, omission changes the reference by the same amount across compounds. The NPTX2 contrasts span 0.519 across nine single omissions, wider than the full 0.30 band. No constant drug value can fit. **Zero strict survivors is forced by the reference.** An alternative median-ratio normalization uses genes positive across all 227 libraries, with size factors scaled to the median library size. [Threshold sensitivity](sensitivity.tsv) varies rise, tolerance and the other immediate early gene ceiling on pooled controls. Omission checks share data and never count as replications.

**Post hoc diagnostic.** The [reference audit](reference_audit.tsv) repeats both normalizations and CPM omissions using an arithmetic mean of logged values or dropping one extreme at each end before averaging. Widths remain 0.461 and 0.486. Dropping only the upper bound on NPTX2 while retaining all stress, activity and selectivity checks leaves ramipril under all three estimators. Ondansetron survives the two means only. This asks a different question. Ramipril's median-reference omissions give ARC +0.55 to +1.01, EGR1 +0.50 to +0.95 and NPTX2 +0.13 to +0.65. Each individual shift is inside observed vehicle variability. The two vehicles sharing identifier 3147 yield +0.68, +0.65 and +0.02. The second dot-separated library identifier is a technical sensitivity check of uncertain biological matching. The 29 other drugs sharing 3147 give +1.40, +1.02 and +0.92 and a broad early response of +0.72. Active drugs cannot substitute for controls.

## Can a shared RNA state mimic the finding?

This second check changes the decision. It was devised **after** seeing the leads. For ramipril the mean respiratory change of −0.063 passes the planned floor, yet all 11 respiratory markers go down and all 12 synaptic markers rise. [Marker counts](coherence.tsv) show this combination in five of 218 exposures, all within GSM2983350–GSM2983355. The sixth has 11 of 12 synaptic markers up. Only one of 218 has both complete patterns with median ratios. For ramipril, seven respiratory genes remain lower under that normalization. The genes are correlated, not independent trials.

Excluding all screening markers and angiotensin probes, 11,049 count rows with median CPM ≥5 across the 218 active exposures enter a descriptive comparison. Center each log2(1 + CPM) row at its median. Compute cosine similarity of the centered library profiles. [Each of the six](neighbours.tsv) has its closest active profile within that segment. Their mean pairwise similarity is 0.899, second highest among [213 overlapping windows](windows.tsv) of six active accessions. A shared culture or technical effect is credible. Accession order does not identify a plate. These selected windows cannot yield a valid discovery p-value.

[Follow-up of the eight](followup.tsv) compares each drug with the gene-wise median of its 3, 5 or 10 closest other exposures by that off-panel similarity. None retains the one-sided selective screen against those comparators. For ramipril versus the closest five, ARC +0.71 and EGR1 +0.34 remain higher, with NPTX2 +0.30. The excess over other immediate early genes falls from +0.35 to +0.066, below +0.15 at all three neighborhood sizes. The mean respiratory difference becomes +0.021. These are post-treatment matches. They can remove real shared biology. They neither replace vehicles nor establish that a batch caused the signal.

**Implication.** Retain ramipril as a contrast for replication. Resolve plate, vehicle and independent culture provenance before attributing a selective response or interpreting the weak respiratory change as a drug effect. With no matched validation, no compound advances.

## New question raised by ramipril

Of seven ACE inhibitors, only ramipril meets the eight-profile filter. At the same nominal 0.1 µM, enalapril gives −0.19, −0.16 and +0.26. Captopril, fosinopril, lisinopril, perindopril and trandolapril also fail this filter at their respective exposures. Unmatched conversion and engagement preclude a compound versus class conclusion.

AGT, encoding the precursor angiotensinogen, is elevated in organoids and cortex even [relative to each of seven glial markers](agt_relative.tsv) across library omissions. These log differences do not deconvolve cells. Hippocampal bulk Agt is inconclusive. Assigned astrocytic nuclei show 33 → 106 Agt UMI (22.58 → 61.60 CPM), one pool each. Cortical Ren1 is concentrated in one KO library (10.93 versus 0.28 and 0.06 TPM). ACE directions disagree. In [untreated reference cultures](probes.tsv), Ace is detectable (median 11.60 CPM), Ren1 and Agtr1a/b are sparse (0.03, 0.05 and 0.03). Ramipril-exposed Agt is 2.60 versus median vehicle 2.46 CPM. No evidence here of excess angiotensin II, conversion to ramiprilat, pathway correction or adequate [central exposure](https://pubmed.ncbi.nlm.nih.gov/29982257/). This post-selection link competes with reactive gliosis, developmental state and ordinary vehicle variation.

One external countercheck illustrates the transfer limit. [PMID 21845573, abstract](https://pubmed.ncbi.nlm.nih.gov/21845573/) reports improved viability with both ramipril and perindopril under one glutamate challenge in newborn rat cortical cultures, with no significant protection at the lower challenge. Ramipril was tested at 30 µM, 300 times the nominal concentration in this screen. Survival under injury cannot resolve the compound difference here or demonstrate preserved neuronal activity.

**Decision-changing comparison.** First recover the original plate and culture assignments if available. Then compare ramipril and enalapril, with active forms as conversion controls, in the same WWOX-deficient and isogenic reference neuron–glia backgrounds, with independent differentiations and paired vehicles. Document a deficit in evoked ARC and EGR1 before intervention. Measure matched ACE engagement and substrate conversion before interpreting a class effect. Compare stimulus-minus-baseline responses at matched initial evoked activity, testing the genotype-by-exposure difference. Require maintained NPTX2 protein and PV recruitment, energy reserve under load and evoked information, without excess spontaneous bursts. If the basal change merely follows firing or stress, the deficit is absent, or physiology worsens, drop this rationale. If active forms converge at equal engagement, pursue the pathway rather than a unique parent drug effect. No inference about seizures or development follows from RNA alone.

## Replay

Python 3.10+ and NumPy. Download the combined count table and series matrix from [GEO](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE110nnn/GSE110256/) into INPUT. Compressed SHA-256 values are checked. The disease replay uses the LEGEND public-data layout in FILES, with GEO count, transcript TPM and filtered matrix files under geo per accession, and Ensembl 92 GRCm38 cDNA FASTA under reference_ensembl_r92. It reuses [the existing loader](../ganaxolone_20261123/analyze.py).

    python3 -B screen.py INPUT OUT
    python3 -B context.py FILES OUT
    python3 -B locality.py INPUT OUT

OUT also includes gene_check.tsv (individual markers), closest_actives.tsv (all active comparisons) and contrasts.tsv with every exposure, normalization, omission, available identifier comparison and active-drug sensitivity. Profiles record the tested form and GSM. A missing exposure stays untested. The Compound Analysis loader links matching forms to existing cards without creating or promoting candidates.
