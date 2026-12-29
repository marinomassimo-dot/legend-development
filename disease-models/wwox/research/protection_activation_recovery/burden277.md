# Cycle 277 · Which neuron is asked to do more work?

The [prospective question](plan276.md) survives. A larger late voltage dip in inhibitory cells after an extra 20 pA is easy to obtain by comparing cells that fired very different numbers of spikes. The WWOX comparison needs paired measurements of input, output and load. A modulator can influence the two sides of the very same connection differently.

## Activity and time

**Time origin.** I extracted all 65,943 current commands in 855 assets of the public M1 series ([Scala et al., PMID 33184512](https://pubmed.ncbi.nlm.nih.gov/33184512/)). Zero acquisition onset fields are finite. The within-sweep clock is usable. Sweep order supplies no reliable duration between stimuli. Test the voltage after a positive 600 ms command relative to its own 100 ms pre-step median. Do not equate any voltage difference with the ability to respond to a second stimulus.

**Load changes the comparison.** Room preparation, layers 2/3 and 5, first detected spiking grid point. Each entry is a cell median. The offset clock starts at command end. Last gap is the time between the last spike and that offset.

| Family and increment | Cells | Spikes | Last gap ms | 10–40 ms, mV | 130–180 ms, mV |
|---|---:|---:|---:|---:|---:|
| Pvalb 0 | 234 | 5 | 106.54 | +2.24 | −0.530 |
| IT 0 | 186 | 1 | 442.10 | +6.59 | −0.502 |
| Sst 0 | 204 | 3 | 182.60 | +3.88 | −0.987 |
| Pvalb +20 pA | 231 | 19 | 15.88 | +1.47 | −1.102 |
| IT +20 pA | 186 | 3 | 310.34 | +7.44 | −0.507 |

**Internal control.** The 234 and 186 threshold cells came from 96 and 90 mice, respectively, with possible shared animals. Restricting to low drift and noise, an independently bracketed rheobase and quiet post-offset traces leaves Pvalb versus IT medians −1.043 versus −0.507 mV at +20 pA. Changing the spike detector gives a Pvalb range −1.102 to −1.043 mV in the initial quality set. But even a subthreshold command can leave a residual. At threshold the median late Pvalb difference relative to its own −20 pA step is −0.598 mV. Relative to the grid point just below threshold it is only −0.134 mV (232 cells). IT gives −0.569 and +0.024 mV (183 cells for the latter). Neither comparison isolates the causal effect of a spike. Order, step size and voltage-dependent conductances differ.

**Overlap failure.** Within layer, at +20 pA, 134 disjoint Pvalb–IT pairs meet 4 mV and 40 MΩ calipers. They still differ by 14.84 spikes in mean absolute count. Require exact spike count, last gap within 10 ms and current within 20 pA. Only four pairs survive even without those voltage and resistance checks. With all five checks one pair remains, and at threshold zero. Consequently no primary between-family estimate of recovery at equal work. A smaller conditional analysis cannot answer for the full population. Use direct within-cell tests at matched spike timing and an independent near-threshold probe. Separate reduced intrinsic gain from normal gain with missing synaptic drive.

## Which excitatory marker travels across models?

**Regional marker.** In [P47T GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) the mutant/control fold of Slc17a6/Slc17a7 is 0.554 across ten tags after averaging log contrasts within tag. Single-tag omissions give 0.520–0.605. Equal sex weighting gives 0.540, with one of 100 restricted allocations at least as extreme. CTX, PFC and HPC give 0.501, 0.433 and 0.785. Replacing the denominator with Dcx and Sox11 gives 0.906 across regions, 1.042 in males and 0.828 in females. This was selected because it drove the [previous loss of support](target276.md). The label check is descriptive and assumes exchangeability within sex. The tissue difference does not identify a projection or a protein deficit.

**Selection effect.** In [P17 hippocampal nuclei GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), leave Slc17a7 entirely out of positive selection and match on detection of the other three excitatory markers, depth quintiles and state. Common weight 916 per arm. Slc17a6 CPM rises 1.364-fold, Slc17a7 falls to 0.782 and their ratio rises 1.745-fold. With Slc17a7 included in both classification and matching, its positivity is identical by construction. The ratio becomes 1.062. Depth deciles give 1.840 and 1.074. These are associations in different selected subsets, one pool per arm. A direction shared with P47T tissue is unsupported. Allele, preparation, region and cell selection all differ. A change in terminal VGLUT2 release cannot be inferred.

## Independent pharmacological alternative

**Target cell.** A fresh reader suggested enhancing residual excitatory drive to interneurons with (+)-EU1180-453 (experimental research compound). I checked the primary reports. In P11–15 mouse hippocampus, postsynaptic NMDAR charge on stratum radiatum interneurons changed from −6.2 to −10.2 nA ms without a detected change on pyramidal cells. Yet the pyramidal compound potential had a smaller depolarizing peak (5.5 to 4.0 mV) and a larger hyperpolarizing phase (−2.8 to −4.1 mV). These phases include overlapping currents. [PMID 40560934, Figs 4 and 7](https://pmc.ncbi.nlm.nih.gov/articles/PMC12416225/). This does not isolate PV neurons or demonstrate better access to weak stimuli.

**Input terminal.** The same PAM enhanced paired-pulse facilitation onto CA1 pyramidal cells, with no detected enhancement onto radiatum interneurons. Pyramidal miniature event frequency increased without an amplitude change. Loss of CA3 GluN1 removed the detected paired-pulse enhancement in a mature comparison. [PMID 43044834, Figs 3–8](https://pmc.ncbi.nlm.nih.gov/articles/PMC13873001/). Presynaptic modulation can favor excitation of a different target from the postsynaptic gain. Recording conditions differ. No net excitation estimate by combining studies. The reports share investigators.

**Genetic counterexample.** The [Grin2d gain-of-function model, PMID 40200555, abstract](https://pubmed.ncbi.nlm.nih.gov/40200555/) shows greater inhibitory activity alongside 1.5-fold evoked responses and 1.7-fold action potential generation. A developmental mutation and an acute modulator are different perturbations. More inhibition cannot itself serve as the safety readout.

**Decision.** Retain (+)-EU1180-453 as a circuit probe pending evidence on selective function and exposure. A metabolic partner must address a measured deficit persisting after recruitment, with fewer failures at weak input and no increase in runaway activity. Do not infer this from more inhibitory charge or from voltage recovery. The conditional Kv3–creatine comparison remains unresolved. No test in WWOX or recommendation for use.

## Reproduction

Use the [265 inputs and attribution](recruitment265.md) and 262 negative-sweep cache, one BLAS thread, NumPy, h5py and SciPy. With working directory at the repository root, run [readsteps277.py](readsteps277.py) on the DANDI cache, then [access277.py](access277.py) and [support277.py](support277.py) with cache and output directories. Validate [timing and combined input digest](timing277.tsv), [detector audit](audit277.tsv), [offsets](offset277.tsv) and [matching](support277.tsv). Use [vglut277.py](vglut277.py) with the output directory and pinned public inputs as in 276. See [marker references](vglut277.tsv), [detections](detect277.tsv) and [matching](matchex277.tsv). No pseudocount. New calculations are exploratory and concern public group data. Targeted results and legends only where indicated.

## Next four

1. Can RNA improve prediction of membrane recovery in new animals once spike timing, work, cell class and recording quality are known?
2. Which GluN2D-dependent signal would expose an undesirable increase in excitation before adding a substrate?
3. Is the proposed receptor accessible in Wwox inhibitory cells, or does the expression contrast depend on developmental stage, cell selection and region?
4. Is there any credible exposure and incremental functional rationale for combining a GluN2C/D modulator with creatine, and what would disqualify the pair?
