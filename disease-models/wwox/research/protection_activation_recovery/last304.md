# Cycle 304 · Which recovery is worth pursuing?

[303](robust303.md) left a lower cortical Nptn inclusion count, a weak case for a receptor switch, and an unresolved distinction between energy and transmission. The final comparison asks what survives removal of the strongest interpretation. All recommendations concern experimental model comparisons.

## A sharper anatomical question

**Concordance.** In public [P47T GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), cortical Nptn inclusion counts decrease in all eight combinations of two junction sides, two sexes and two sequencing blocks. These reuse only ten experiments. The mean of the two boundaries in the combined prefixes drops from 59.00 to 52.25 in males and 68.75 to 55.67 in females. Skipping differs by sex, rising from 45 to 59 in males and falling from 55 to 49 in females. The estimated inclusion fraction even changes by +0.87 points in females in block one. The observation to carry forward is lower inclusion signal per fixed number of sampled sequences. A uniform increase in skipping is unsupported.

**Denominator sensitivity.** The combined cortical Nptn inclusion ratio is 0.843 using geometric means and equal sex weights. It is 0.805 relative to Syt1, 0.788 relative to Sv2a and 0.806 relative to their sum (single omissions 0.673–0.965 for the sum). But the first technical block alone gives a female ratio of 1.361 relative to Sv2a. Neither comparator counts synapses. In the combined data, Gabrg2 inclusion gives 1.134 alone and 1.084 relative to the sum (0.887–1.324 under omissions). The measurements do not support a simple parallel loss of both included forms.

**What to measure.** Revisit the primary endpoints behind [97](ig1.md) and [the pump comparison](pump.md). The [Np65 study, PMID 43099216](https://pubmed.ncbi.nlm.nih.gov/43099216/) separates surface inhibitory receptors and evoked inhibition from total neuroplastin. In the separate [PMCA study, PMID 42387534](https://pubmed.ncbi.nlm.nih.gov/42387534/), both neuroplastin forms can contribute to calcium regulation. [PMID 33627404](https://pubmed.ncbi.nlm.nih.gov/33627404/) also implicates Np65 in excitatory plasticity. These are previous sources, counted once, with abstracts rechecked. None demonstrates that an Np65 shift causes a WWOX phenotype.

At matched afferent spikes and postsynaptic calcium entry, compare surface Np65, Np55, total neuroplastin, PMCA abundance and calcium decay beside receptor surface availability, evoked charge and intrinsic chloride. Lower Np65 with preserved calcium clearance and impaired inhibitory response would move attention to receptor organization. Slow decay with both neuroplastin forms maintained would shift attention to pump function, energy or other clearance routes. Improvement of principal-cell excitability alone would not demonstrate restored inhibition. Use cell identity and developmental stage in the comparison. The anatomical hypothesis is compatible with different upstream and downstream lesions.

## A stress test of the return response

**Joint sensitivity.** In the [Allen mouse synaptic physiology reference](https://registry.opendata.aws/allen-synphys/), repeat [297](same297.md) on the 25 selected PV outputs with both orders represented. For 4 seconds versus 250 ms, count a positive fitted response difference at pulse 9 and in the mean of pulses 10–12. There are 17 joint positives unadjusted, 15 subtracting baseline fits, 13 subtracting differences before the gap (first and late respectively). Only nine meet all three definitions together, across eight slices and eight presynaptic drivers. Seven satisfy only the first-return criterion consistently, five only the later criterion and four neither. Reweighting each slice equally gives 34.1% joint positives using all three definitions. These are endpoint sensitivities in a selected reference dataset, not response rates in WWOX.

**Order matters.** Eight of 25 meet all three definitions and exceed 0.02 mV on both unadjusted changes. Just two meet all three and show both unadjusted gains in each presentation order. The latter is a different criterion from a gain at all four positions in 297. Few trials on one side limit the test. The additional requirements are sensitivity checks, not a validated threshold. A weak late gain can coexist with an apparently impressive first return. Count missing responses in the primary prospective endpoint. These retrospective matched analyses necessarily select usable fits.

## Decision for the next comparison

**Remove the main premise.** If the proposed metabolic block is absent, a comparison of natural recruitment with direct drive at two intervals still separates a deficit in incoming drive from a deficit after a successful spike. If the Np65 signal reflects tissue composition, that same design still tests delivery, postsynaptic restraint and the interval effect. A simultaneous recording of the local energy and pH time course is more informative than a baseline pool. This is the first comparison I would support. It is distinct from the portfolio order, which covers several mechanisms and disease contexts.

| Comparison | What survives a contrary result | What would move it forward |
|---|---|---|
| Creatine plus pyruvate | If refill is normal but initial reserve is low, any benefit may belong to creatine alone. | Local energetic recovery precedes improvement in absolute late restraint. The pair improves on each component, with equal initial work and no excess background. |
| ALCAR plus alpha-lipoic acid, new in [282](combined282.md) | Even if higher medium GABA reflects slower clearance, the measured co-treatment signal still permits a test of synthesis versus disposal. | New transmitter production and late inhibitory output increase beyond both singles, without excess excitation. A shared tissue signal alone cannot establish co-exposure. |
| NB6 (experimental nanobody) plus pyruvate, new in [289](contrast289.md) | If the presumed fuel deficit disappears, only a timing perturbation remains justified in tissue. | Selective access at the relevant target and better weak-input response at a fixed false-response rate. |
| CPR1-B or trans-MiM111 (experimental drugs), each with creatine | Without a local supply defect the mobility rationale is weak. Distributed mitochondria need not deliver more usable energy. | Confirm local utilization under load before crediting transport. Verify that distal spike arrival and output do not deteriorate. |

**Close.** No new exposure basis or upward movement. The ALCAR combination remains the most informative new active comparison in this window. Its rationale for inhibitory selectivity and rapid recharge has weakened. See [283](clearance283.md) and [290](failure290.md). Neither drug priority nor a treatment order for children follows. The primary experimental decision is which input fails, at which time, and whether a combination contributes more than its better constituent.

**Replay.** Run [last304.py](last304.py) with the public Allen cache described in 296 and this directory, then [supply304.py](supply304.py) with this directory. [Sex and boundary counts](bysex304.tsv), [vesicle references](supply304.tsv), [criteria by pathway](joint304.tsv), [equal weighting](equal304.tsv). The code checks the prior 25, 17, 15 and 13 counts before the intersection. No individual patient data are involved. The next questions remain open at window close.

## Next four

1. Does Np65 at identified pyramidal synapses predict inhibitory receptor surface availability better than total neuroplastin at comparable inhibitory input?
2. Which calcium clearance measure stays abnormal after matching calcium entry, Np55, PMCA abundance, pH and local ATP recovery?
3. Can direct interneuron recruitment restore absolute late restraint on a second weak train without increasing false responses in a WWOX model?
4. Conditional on the first failure, does creatine plus pyruvate or ALCAR plus alpha-lipoic acid improve on each single component at demonstrated target exposure?
