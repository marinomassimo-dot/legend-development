# Cycle 311 · Check the spike clock before choosing a recruitment intervention

A shorter somatic spike latency survives three definitions of spike time. Its downstream consequence is much less secure. A more promising separation is between two functions of neuroplastin. An alternative partner could preserve the calcium pump and still leave a deficit of available inhibitory receptors. This is a question for the next comparison.

## 1 · What is actually timed?

**Source audit.** In the [Allen r2.1 medium release](https://allen-synphys.s3-us-west-2.amazonaws.com/synphys_r2.1_medium.sqlite), link the verified mouse stimulus and recording identifiers from [280](pulse280.md) to the recording and stim_spike tables. [Extraction](stamp311.py) verifies the relevant page intervals and row totals, reads only the needed fields, confirms each spike count and each single-spike maximum-slope time against the previous stimulus table, and retains only aggregate output. See [flow](clocks311.tsv) and [timestamp grids](grid311.tsv). The source sample-rate field was absent in this comparison (coded −1). The deposited clocks do not all lie on a single simple 20 µs grid. Do not assign a physical sampling period from rounded group differences.

At the ninth Pvalb stimulus after eight timed single spikes, of 24 counted singles without a slope time after the short gap, only four had a peak time and none had an onset time. At long delay the counts are one and zero among four. Therefore swapping definitions cannot retrieve most incomplete events. For the short and long gaps, respectively, 370/429 and 319/363 opportunities have all three times. Failure to detect a clock remains different from absence of a spike.

**Constant support.** [Replay](definition311.py), [results](definition311.tsv) and [tolerance table](bounds311.tsv). Reuse the two gap conditions, presentation balancing and pulse 10–12 averages of [310](recruit310.md). First reproduce both late amplitude and latency aggregates, then require all three clocks for late, first returning and pre-gap windows on each paired sweep. No rematching after the completeness filter. On the primary recipe, the 23 initial connections become 19 in 16 slices with 74 paired contrasts. The long-minus-short median is −0.033 ms for maximum slope and onset and −0.037 ms for peak. Sixteen connections are faster by all three definitions. This argues against the initial prediction that the observed sign mainly reflected the chosen clock.

A tolerance of 0.02 ms retains 14, 12 and 14 faster connections respectively, and 0.05 ms retains seven by each clock. These are hypothetical tolerances on contrasts. Only 10/19 have larger fitted late inhibitory magnitude and 9/19 have that increase plus earlier maximum slope. Among the 11 connections with complete records in both matching recipes, changing the matching increases the median late amplitude contrast from 0.0097 to 0.0572 mV while reducing 44 paired observations to 34. This is a change in the selected sweeps within shared connections, distinct from changing which connections qualify. No axonal arrival or useful spike control was measured.

## 2 · Two neuroplastin functions

**Different partners.** [PMID 28779130](https://pmc.ncbi.nlm.nih.gov/articles/PMC5544750/), Figs. 4–5. In transfected HEK cells both rat Np55 and Np65 increased endogenous PMCA protein (Fig. 5a, four experiments per series). [PMID 29056295](https://pubmed.ncbi.nlm.nih.gov/29056295/), abstract, identifies both neuroplastin and basigin as auxiliary partners for calcium pumps. Compare the [prior PMCA analysis](pump.md). In the [other study](https://pmc.ncbi.nlm.nih.gov/articles/PMC13812217/) (PMID 43099216, Fig. 5A–D), Np65 prevented the current deficit with Nptn deletion and Np55 did not (11 neuron pairs from three mice for each comparison). This revisits the same Fig. 5 as [305](convergence305.md). There is no matched demonstration of simultaneous pump preservation and receptor loss in one cell. The contrast is a test of possible dissociation across contexts.

**Partner contrast.** [Public mosaic screen](https://cells.ucsc.edu/?ds=whole-brain-perturb), [analysis](membrane311.py), [pinned features](membrane311.sha256), [gene table](panel311.tsv), [reference sensitivity](relative311.tsv). First reproduce the cortical Pvalb Nptn ratio of 0.937 from [310](recruit310.md). In 95 Wwox-labelled cells across eight litters with matched mouse, batch, subclass, depth and guide count bands, relative to non-targeting controls:

| Quantity | Ratio | Range across litter omissions |
|---|---:|---:|
| Nptn | 0.937 | 0.892–0.964 |
| Bsg | 1.107 | 1.084–1.150 |
| Nptn / Bsg | 0.847 | 0.803–0.869 |
| Nptn / geometric mean of Syt1, Sv2a | 0.942 | 0.905–0.975 |
| Nptn / geometric mean of Ncam1, Ncam2 | 1.058 | 0.963–1.280 |
| Nptn / geometric mean of four Atp2b genes | 0.949 | 0.891–1.280 |

Only four Atp2b4 molecules were recorded in that arm. Keep the PMCA denominator provisional. Nptn/Bsg is 0.834 versus safe-targeting controls and 0.837/0.847 without the guide-depth match. In pooled excitatory nuclei it is 1.035/1.063 with guide-depth matching, but 0.872/0.854 in the corticothalamic subclass. A general excitatory–inhibitory difference is therefore premature. Neither total Nptn nor the quotient tells us the Np65 fraction, occupancy of the PMCA complex or compensation. Multiple denominators share the same data. The [earlier MCT2 review](../axonal_reserve_20261225/recovery62.md) motivates a separate substrate-transport check.

## 3 · More firing can still degrade useful output

**Information loss.** [PMID 22875944](https://pmc.ncbi.nlm.nih.gov/articles/PMC6363100/), Figs. 3 and 5, rat cerebellum. THIP increased sensory-evoked failures from 3.8% to 24.9%, with spontaneous firing falling from 1.0 to 0.37 Hz. Sensory signal-to-noise was 58.5% of control (n=5). No detectable reduction of evoked excitatory input was reported. Removing inhibition also impaired discrimination, with an adjustment for phasic effects. This gives a reason to compare evoked success with spontaneous output. The rat granule cell circuit cannot calibrate a WWOX cortical interneuron.

**Input dependence.** [PMID 12741990](https://pubmed.ncbi.nlm.nih.gov/12741990/), abstract, relates changes in gain to the fluctuations and kinetics of synaptic drive during shunting. [PMID 32327534](https://pubmed.ncbi.nlm.nih.gov/32327534/), abstract, reports that tonic conductance selectively suppressed theta-burst plasticity while sparing spike-timing-dependent plasticity in rat hippocampal slices. This sharpens the question from [310](recruit310.md). At equal input count and mean current, compare the response to time-ordered input versus jittered input and the no-input baseline before inferring an intrinsic firing defect. A change confined to one pattern would leave history, fluctuation sensitivity and receptor kinetics in play.

## 4 · Which mechanism deserves a compound?

**Precursor alternative.** In the mosaic Pvalb comparison Gad1, Gad2 and Slc32a1 ratios are 1.029, 1.033 and 0.979 versus non-targeting controls. [PMID 20664610](https://pubmed.ncbi.nlm.nih.gov/20664610/), abstract, reports a GAD65-dependent component of glutamine-derived GABA synthesis alongside residual GAD67 pathways and broader cortical metabolic changes in knockout mice. [PMID 12679782](https://pubmed.ncbi.nlm.nih.gov/12679782/), abstract, reports that altering uptake extends tonic conductance to pyramidal cells in guinea pig hippocampus. Adding precursor and reducing reuptake make different predictions. Only a fall in transmitter per delivered spike with a demonstrable supply deficit warrants prioritizing precursor support. Global ambient gain can alter the response even when filling is normal.

**Decision.** Keep AUT00206 plus OV350 conditional on early recruitment loss together with a separate native driving-force defect at preserved effective conductance. Verify release and receptor availability if amplitude remains low with imposed chloride. The latter was already observed for spontaneous events in [305](convergence305.md). An independent strategy reader, given a limited public packet, chose this separation. It reinforces the rationale for a discriminating comparison without adding evidence. Check AZD7325 and ganaxolone separately only where functional surface receptors remain available. Neither the clock comparison nor the partner signal changes joint exposure or demonstrates efficacy.

Explore First brought a previously separate PMCA partner question into the GABA-A analysis. A fresh reader restored the release alternative to the next comparison. All six tables reproduced byte for byte. Run membrane311.py with the UCSC cache and output path, and definition311.py with the cycle 296 cache, Allen medium file and output path. Partial paper reads are confined to the indicated results and figure legends, with abstract-only material identified above.

## Next four

1. Does lower Nptn/Bsg survive direct within-animal comparisons, other perturbation labels and mouse model transfer, and where does the pattern fail?
2. Can basigin or Np55 maintain PMCA or monocarboxylate transport while leaving Np65-dependent inhibitory transmission vulnerable?
3. What separates reduced release per fusion from a receptor deficit when native chloride, imposed chloride and a direct target response disagree?
4. Which energetic or inhibitory pair should be retained, weakened or ruled out if calcium clearance and GABA-A availability recover independently?
