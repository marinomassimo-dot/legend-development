# Astrocyte glutamate handling and the interpretation of NAC in WWOX loss

**Decision.** Keep compensation and failed compensation open. The same nuclear samples support lower Slc7a11 RNA among astrocyte nuclei rich in Slc1a2. They cannot establish a coordinated response within an individual astrocyte, less glutamate export, faster clearance or a benefit of reversing either change. For N-acetylcysteine (NAC), glutathione (GSH) and extracellular glutamate can increase together in another model. A more informative comparison would track both alongside evoked recovery.

At revision 62725f185 the Atlas entry finding:slc1a2-astrocyte-selector-sensitivity and the [underlying note](../continuous_compounds/acetylcysteine/mechanism.md) distinguished mean nuclear abundance from detectability. The [REDOX4 analysis](../redox4_20261216/README.md) asked about precursor availability. Those are summaries of the same two pools used here. The present analysis asks what happens when the two markers are read jointly. No drug was tested in the Wwox comparison.

## Joint RNA analysis

**Two expression bands.** In [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), after excluding Slc1a2 from the astrocyte classifier, 203 control and 179 neuronal Wwox knockout hippocampal nuclei were assigned to the astrocyte class. The high band starts at the weighted control median of 6,460.545 Slc1a2 CPM. The table reports all nuclei retained on common support, with raw counts and separate weighted means. None is a biological replicate of its pool.

| Slc1a2 band | Pool | Nuclei | Slc7a11 UMI | Nuclei with Slc7a11 detected | Matched mean Slc7a11 CPM |
|---|---|---:|---:|---:|---:|
| High | Control | 97 | 185 | 62 | 654.1 |
| High | Knockout | 103 | 79 | 40 | 214.8 |
| Low | Control | 98 | 101 | 40 | 355.5 |
| Low | Knockout | 71 | 14 | 9 | 82.8 |

**Sensitivity.** The high-band Slc7a11 mean fell in all 24 readings of the same data. The low-band mean fell in 21. In the alternative Glul and Slc1a3 selection, the low-band contrast was 539.9 to 582.8 CPM. Capping the upper tail gave 367.4 to 321.3. A single knockout nucleus contributed 192.8 CPM to the uncapped mean. Selections differ in state and coverage. The most restrictive selector has very little common support. These are exploratory checks following inspection of the original marginal results.

**Joint frequency.** In a separate comparison balancing only the two genotype pools, a high Slc1a2 signal with no detected Slc7a11 occurred in 17.97% of weighted controls and 36.15% of weighted knockouts. The respective products of the marginal proportions within strata, averaged with the same weights, were 22.82% and 40.97%. The observed proportions were thus 4.85 and 4.82 percentage points below the reference. The larger joint fraction tracks the changed marginals in this analysis. The similar gaps do not demonstrate equivalence. There is no basis here for concluding that loss of Slc7a11 in an individual cell induced Slc1a2 in that cell. Nondetection can reflect sampling.

## Pharmacology outside WWOX

**Paired readouts.** In activated BV2 microglial cells, free NAC was associated with higher intracellular GSH and higher extracellular glutamate. Pharmacological inhibition of system xc− attenuated the glutamate increase. Dendrimer-conjugated NAC had a different profile. See [PMID 29258545](https://pmc.ncbi.nlm.nih.gov/articles/PMC5735803/), Figure 5 and corresponding results. The cell-line experiment is separate from the Rett mouse arm. It cannot establish the route of intact NAC entry, astrocyte behavior or a brain effect. The conjugate is distinct from NAC amide.

**Compartment and excitability.** In [PMID 21490221](https://pmc.ncbi.nlm.nih.gov/articles/PMC6622811/), Figure 4c reports increased extracellular hippocampal glutamate during local NAC exposure in awake rats. Figure 5e–g reports higher susceptibility in acute provocation experiments in mice exposed to NAC. The effect on pilocarpine threshold was absent in xCT-null mice. These are distinct preparations. They do not measure simultaneous GSH and glutamate under NAC in WWOX or predict spontaneous seizures. A different Slc7a11 mutant showed lower seizure thresholds ([PMID 34747522](https://pubmed.ncbi.nlm.nih.gov/34747522/), abstract). In a Kcna1 model, additional Slc7a11 loss modified hippocampal enlargement without reducing seizure severity ([PMID 36417872](https://pubmed.ncbi.nlm.nih.gov/36417872/), abstract).

**Opposite context.** In rats pretreated with NAC before focal ischemia, extracellular glutamate was lower than in ischemic controls in hippocampus at 30 and 60 minutes and in frontal cortex also at 90 minutes ([PMID 29045497](https://doi.org/10.1371/journal.pone.0186243), Figures 1G and 2G). This comparison does not isolate faster uptake from reduced release or establish a direction in WWOX.

**Synaptic gain.** Loss of xCT in mice increased CA1 AMPA receptor abundance and CA3 to CA1 transmission ([PMID 25429150](https://pubmed.ncbi.nlm.nih.gov/25429150/), abstract). Lower tonic glutamate could therefore coexist with stronger synaptic responses. Larger excitatory miniature currents in neuronal Wwox knockout mice were recorded in neocortical layer II/III ([PMID 34634460](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/), Figure 4). Neither preparation establishes xCT mediation in WWOX.

**Clearance.** In [PMID 33841104](https://pubmed.ncbi.nlm.nih.gov/33841104/), abstract, higher GLT-1 protein in mice after two different interventions did not accelerate basal clearance or prevent slowing during activity. One intervention also changed cortical release. Comparing the decline of evoked glutamate requires accounting for the initial release and continuing input.

**Human spectroscopy.** In [PMID 35839558](https://pubmed.ncbi.nlm.nih.gov/35839558/), abstract, a preliminary placebo-controlled study in schizophrenia or schizoaffective disorder reported increased medial prefrontal GSH with only a trend toward lower glutamate. Spectroscopy does not isolate extracellular glutamate. Neither a different direction in another compartment nor a tissue pool measurement resolves the WWOX question.

## What would change the comparison

**Functional contrast.** In existing WWOX-deficient and corrected preparations with a documented deficit, compare NAC with concurrent vehicle in each background. Distinguish glutathione synthesis in neurons from total glial GSH. Pair resting extracellular glutamate with the late glutamate signal after repeated input at comparable initial release. Estimate uptake and exchange separately where possible. Record physiological discrimination of evoked inputs and pathological discharges. Less release can mask impaired clearance. A lower baseline can coexist with a prolonged tail.

Recovery of neuronal GSH and evoked function without worsened glutamate accumulation or pathological activity would support further investigation. A GSH gain alone would be insufficient. If GSH rises while glutamate accumulation and discharges worsen, lower priority for this endpoint. If synthesis is preserved, extracellular glutamate is lower and recovery is intact, avoid assuming that increasing xCT is desirable. Without a measured glutathione deficit, the precursor hypothesis remains unverified.

## Methods and reproduction

Run `python3 -B replay.py /path/to/files` with NumPy and the six GSE158684 files identified in the [hash table](../continuous_compounds/creatine/inputs.tsv). The [classifier](../ganaxolone_20261123/analyze.py) retains nuclei with at least 500 UMI. The primary selector excludes Slc1a2 from assignment. Repeat with the original classifier, with Aqp4 and Aldh1l1 detected together, and with Glul and Slc1a3 detected while excluding Sox10 or Olig2 detection. Each selector has its own control cut. The primary strata combine successive doublings of total UMI from 500 and the number of detected Aqp4 and Aldh1l1 markers. Weight common strata by the smaller sample count for the two pools when determining the control cut and [joint fractions](joint.tsv). For [band comparisons](bands.tsv) use the minimum count across both bands and both pools per stratum. Eight strata contribute to the main four-way comparison, with a sum of minimum counts of 39. This weight is neither a nucleus count nor an animal count.

Six variants per selector use the control median and tertile boundaries, finer depth bins, depth alone, or a control median of raw Slc1a2 UMI within each stratum. Low and high classify cross-sectional RNA levels. They are not longitudinal changes. The 500 UMI detection estimate is the exact probability of at least one observation under sampling without replacement from that nucleus. Post hoc sensitivity columns cap CPM at the selector-wide 95th percentile, report the largest weighted contribution and bound the changes after leaving one nucleus out while retaining weights and nonempty strata. The two tables reuse one pool per genotype. No animal-level precision, regional transfer to neocortex, flux or ranking can be inferred.
