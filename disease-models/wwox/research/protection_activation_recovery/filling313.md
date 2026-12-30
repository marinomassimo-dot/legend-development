# Cycle 313 · Identifying the denominator before choosing a supply intervention

There is a regional difference worth keeping. A lower estimated cortical Np65 path survives a substantial change of basigin comparator. The hippocampal contrast crosses unity. Neither result identifies the limiting step of inhibitory transmission. A separate set of functional experiments indicates how to localize that step.

## 1 · Composition in P47T

**Cerebellar reference.** In [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), P47T/P47T versus controls, the lower Nptn/Bsg ratio (0.803 in [312](parallel312.md)) is compatible with several different changes. Estimate each gene against a geometric marker panel, log contrasts with equal weight to sexes, four controls and three mutants. [Panel checks](panel313.tsv) include single-library omissions that keep both arms per sex, all single-marker omissions and descriptive enumeration of labels within sex. Only 18 assignments exist in cerebellum. Panels are exploratory and markers can change within a cell type.

| Reference in cerebellum | Nptn | Bsg |
|---|---:|---:|
| Synaptic | 1.220 | 1.520 |
| Neuronal | 1.094 | 1.363 |
| Endothelial | 0.984 | 1.226 |
| Astrocyte | 1.016 | 1.266 |
| Oligodendrocyte | 0.749 | 0.933 |
| Granule-associated | 1.044 | 1.301 |
| Purkinje-associated | 1.140 | 1.420 |

The basigin direction survives each single marker deletion within the endothelial panel (1.13–1.27), yet stays below one with each oligodendrocyte omission (0.83–0.98). A proportional change in endothelial markers alone fits poorly. The opposed denominators prevent a claim that the basigin change is intrinsic to neurons. The ratio between the two columns is algebraically fixed. Seven rows do not give seven replications.

## 2 · Isoform scope at P17

**Coding paths.** [Hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) in neuronal loss versus control. Compare geometric library ratios with no pseudocount. [Transcript estimates](map313.tsv), [crossed definitions](split313.tsv), [single transcript deletions](drop313.tsv). All seven cortical and fourteen hippocampal sample descriptions including the other genotypes list KAPA stranded mRNA capture, 75-cycle single-read sequencing and Salmon 1.2.1, e.g. [GSM4805477](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4805477) and [GSM4805491](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM4805491). Matching descriptions leave library effects, tissue, shared sequences and ambiguity in assigning short reads unresolved.

| Nptn / Bsg definition | Hippocampus, 2 controls and 3 loss | Cortex, 4 controls and 3 loss |
|---|---:|---:|
| All / all | 0.864 | 0.926 |
| All / coding | 0.863 | 0.927 |
| Coding / coding | 0.603 | 0.770 |
| Coding / Bsg-205 | 1.483 | 0.776 |
| Nptn-212 / coding | 0.430 | 0.553 |
| Nptn-212 / Bsg-205 | 1.058 | 0.558 |
| Nptn-212 / Bsg-205, omit one library | 0.991–1.135 | 0.476–0.628 |

**Two sources of ambiguity.** The original shift upon restricting to coding RNA comes almost entirely from Nptn. A distinct change occurs when testing which Bsg coding estimates support the contrast. In the hippocampus mean Bsg-205 TPM goes from 337 to 130, while Bsg-203 goes from 178 to 246 and Bsg-202 from 69 to 164. The latter two do not share the same first coding segment length as Bsg-205 and Bsg-203 has an incomplete CDS flag. Omitting either alone leaves the original coding ratio below one (0.777 or 0.787). Restricting to both shared-end paths Bsg-201 and Bsg-205 together reverses it to 1.474. Cortical Bsg-205 dominates both arms. No basis to assume that the alternate forms are inactive.

**Domain comparison.** Nptn-212 carries the [348-nt Ig1 cassette](ig1.md) and Bsg-201 also has a 348-nt coding segment absent from Bsg-205. A common length does not establish a common function. For the structural sensitivity labelled common, select complete coding paths without a 348-nt segment, with at least 800 coding bases and the usual first coding segment for each gene. For shared_ends require complete coding paths and matching first and terminal coding segment lengths, allowing the two observed Nptn terminal lengths. These rules characterize length patterns only. No protein assignment from abundance, junction sequence, surface transport or physical interaction has been established by the comparison. The Nptn-212 contrast against Bsg-205 is a test of dependence on the comparator, separate from within-gene inclusion.

## 3 · Why success frequency can be deceptive

**Release control.** [PMID 10811737](https://pmc.ncbi.nlm.nih.gov/articles/PMC2269926/), Figs. 2 and 5. In rat hippocampal cultures after interference with vesicle acidification, detected inhibitory miniature size fell by about 56% at one hour. In separate observations, the destaining rate of preloaded boutons was maintained (64 boutons across four coverslips versus 62 across three). Dye uptake in another comparison was lower. Counting small events can miss fusion. The dye experiment did not identify a Pvalb-specific effect and normal destaining alone cannot exclude altered endocytosis.

**Metabolic counterexample.** [PMID 11533137](https://pmc.ncbi.nlm.nih.gov/articles/PMC2278801/), Figs. 1–2 and Results, cultured rat CA3. Inhibiting GABA degradation with vigabatrin increased miniature amplitude from 45.5 to 61.6 pA (11 cells per group) and background noise. Suppressing synthesis shifted the amplitude distribution, but the mean change of about −17% was inconclusive and neither whole-slice nor terminal labelling detected a corresponding reduction. The pharmacology cannot distinguish GAD65 from GAD67. In a separate culture model [PMID 12612025](https://pubmed.ncbi.nlm.nih.gov/12612025/) reported increased ambient GABA with **smaller evoked IPSCs** and unchanged miniature amplitude distribution. A tonic increase cannot substitute for late inhibition evoked by a command.

**Bypass control.** In paired rat cerebellar neurons [PMID 29562170](https://pubmed.ncbi.nlm.nih.gov/29562170/), recovery after presynaptic GABA uncaging following washout tracked recovery after strong synaptic depression. A direct comparison of function after cytosolic GABA restoration and after extra precursor would test which side of synthesis deserves attention. Check fusion separately. Similar time courses do not establish vesicle filling as the cause in WWOX.

## 4 · Exposure versus transfer

**Glutamine constraint.** [PMID 36334048](https://pubmed.ncbi.nlm.nih.gov/36334048/) found mean CSF glutamine about 97 µM higher after twelve weeks in nine adults with MELAS. No bouton or pediatric WOREE exposure follows. [PMID 19175401](https://pubmed.ncbi.nlm.nih.gov/19175401/) found recurrent discharges in 64% and 80% of slices at two glutamine levels in chronic epileptic rats, absent in controls. Different baseline, compartment and model prevent calculation of a margin between these observations.

**Decision.** First compare incremental glutamine with vehicle over a shared glucose and glutamine background, plus a separate control restoring presynaptic GABA. Require a late transmitter gain per fusion, stronger inhibition per command and preserved weak responses without added excitation. If the control works but precursor fails, distinguish entry from synthesis. If both fail despite verified cytosolic recovery and unchanged fusion, inspect vesicle filling and target responsiveness. Reserve a partner such as pyruvate or creatine for a separate, correctable energy defect. Vigabatrin (medicine) and inhibition of acidification serve as counterexamples only. Neither supports a new pair. AUT00206 and OV350 (investigational) remain contingent on measured recruitment and chloride defects in the same network.

[Reproduction](path313.py) uses the pinned release 92 annotation from [cycle 97](ig1.sha256) and the original inputs of [312](transfer312.py). Checked 12 study/definition contrasts before extension. Four outputs replayed byte for byte. Explore First prompted the alternate denominator test. The additional Galeno 2.0 methodological reader disclosed prior topic familiarity and identified the independent control and the counterexample on evoked current. Primary reading was selective for the two studies with panels indicated above. Other physiological evidence is abstract-only. Research use only.

## Next four

1. Does the cortical relative Np65 signal survive estimates from uniquely assignable sequence and plausible cross-assignment among the basigin transcripts?
2. Can wild-type cell reference data bound whether a shift among neurons, glia and vascular cells explains the P47T pattern?
3. Is there direct evidence that a GAD65 deficit reduces release probability while vesicle filling is maintained, and can it coexist with an energy deficit?
4. Which intervention could improve transmitter supply without increasing tonic inhibition if glutamine entry is intact?
