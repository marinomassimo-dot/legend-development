# Cycle 100 · What can a synapse do after the first response?

The receiving neuron in [cycle 99](iqend.md) could have an adequate starting response but little capacity to adjust it. A simpler explanation is that different inputs are recruited on the second train. Distinguish immediate recovery, long-term potentiation (LTP) and recruitment before assigning the effect to metabolism. Public data and targeted passages only. This is a research comparison.

## 1 · Recruitment of an AMPA receptor reserve

**Reserve.** [Granger et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC3998843/) manipulated receptor replacement in CA1. A reserve of receptors could support potentiation with different receptor subunits. A transcript shift alone does not determine the size of that reserve. [CaMKII site knock-in, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC5059846/) reduced Schaffer to CA1 LTP by about 60% despite preserved basal transmission. This is evidence for a regulated response involving the accessory protein γ8. It concerns a change in synaptic strength over time, not seconds-scale recovery.

**WWOX boundary.** [Bretón et al., Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC8609180/) observed larger miniature excitatory currents in cortical pyramidal cells after neuronal Wwox loss. Decay did not clearly change. A universal shortage of basal AMPA responses fits poorly. Miniature events in pyramidal neurons cannot establish recruitment of fast inhibitory cells.

## 2 · Baseline and dynamic range can diverge

**Calcium.** [IQSEC2, Fig. 4E and Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC10548395/) separates high basal exchange activity with a compressed calcium response in R359C from impaired activity in Q801P. The former retained an initial potentiation but showed little further increase on repeat induction. Later potentiation was possible in the latter. The successive stimuli included two, three and four trains. Neither a fixed workload nor the Wwox transcript difference was tested.

**Timing.** [Single-spine structural plasticity, Figs. 5–6](https://pmc.ncbi.nlm.nih.gov/articles/PMC11745398/) had a refractory period even in the absence of the disease model. A second expansion at the same spine was possible again after about an hour. Look first at the response to a short identical second train, then separately at adaptation after potentiation. A change of head volume cannot substitute for either inhibitory charge or local ATP recovery.

## 3 · Which input changes?

**Pathways.** In [mouse CA1 PV interneurons, Figs. 2 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3624852/) feedforward and feedback inputs showed different long-term changes under the same Hebbian pairing (+3.6% and +38.4% respectively). Short-interval paired responses alone would miss this difference. [TARP localization and knockout, Figs. 5 and 8](https://pmc.ncbi.nlm.nih.gov/articles/PMC6601775/) put AMPA density at PV synapses at 30.5% and at perforated synapses at 33.0% of reference after γ2 loss. γ8 loss left 17.7% at nonperforated synapses. Both proteins can occur at PV synapses. Developmental deletion cannot establish selectivity of an acute drug.

**Public comparison.** [Calculation](tarp.py) using the [previously fixed inputs](preservation.sha256) in [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) and [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425). Run `python3 -B tarp.py CACHE OUT` in this directory. [All estimates](tarp_ratios.tsv) and [unavailable ratios](tarp_missing.tsv). Ratios compare mutant with control geometric means within assay, equal weighting of sexes for P47T. No pseudocount. Last columns enumerate equally or more extreme absolute log contrasts under within-stratum reassignment, exploratory only, assuming exchangeability. Library omission is a sensitivity check. Regions share study families. No inference of receptor assembly or cell correction.

| Material | γ8/γ2 RNA | Drop one library | Tail | γ8/GRIA1 | γ2/GRIA4 |
|---|---:|---:|---:|---:|---:|
| P17 S cortex | 0.843 | 0.718–0.926 | 13/35 | 0.991 | 1.027 |
| P17 S hippocampus | 0.743 | 0.690–0.784 | 2/10 | 0.988 | 1.075 |
| Adult P47T parietal cortex | 1.019 | 0.955–1.087 | 89/100 | 1.028 | 1.011 |
| Adult P47T hippocampus | 1.013 | 0.973–1.054 | 79/100 | 1.009 | 0.834 |
| Human knockout organoids | 1.508 | 1.224–1.832 | 6/15 | 1.147 | 0.396 |

**Denominator.** The two auxiliary proteins broadly track the selected pore transcripts in S cortex and hippocampus, despite a reduced γ8/γ2 ratio. In S hippocampus both also fall relative to four neuronal transcripts (0.572 and 0.770). In organoids the direction changes and γ2/GRIA4 is low even though γ2 relative to the neuronal panel is 1.407. Cell mix, developmental stage, transcript usage and receptor redistribution all remain candidates. The adult P47T comparison cannot identify a protective program in children.

## 4 · Useful recovery versus disinhibition

**Drug contrast.** γ8-selective ES-481 (experimental drug) provides a specificity test against perampanel (drug). [Early adult crossover, results](https://pubmed.ncbi.nlm.nih.gov/42312676/) had 22 randomized and 17 double-blind completers. The overall diary comparison gave p=.097, the highest-dose week p=.047 and the EEG comparison did not show a clear difference. This does not establish a PV-sparing exposure or a benefit in WOREE. The [preclinical pharmacology](https://pubmed.ncbi.nlm.nih.gov/27820603/) motivates the contrast. It supplies no reason to add an energy partner yet.

**Partner risk.** [NAC in rats after cocaine exposure, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC2661026/) restored bidirectional plasticity. [NAC in WAG/Rij rats, abstract](https://pubmed.ncbi.nlm.nih.gov/35167014/) increased spike-wave activity. [Prenatal creatine, Figs. 1–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6770830/) increased excitability alongside improved LTP in adult offspring. The exposures and models differ. Do not equate potentiation with a safer second response. Keep NAC plus creatine conditional.

**Discriminator.** For the Baylor question, compare identified feedback and feedforward input, PV spike timing, inhibitory charge per command and per successful spike, pyramidal late output, and unstimulated bursts. Compare AMPA modulators at matched suppression of recurrent activity and verify that baseline recruitment remains useful. Match first-train work when assessing ATP recovery. A stronger second pyramidal response with weaker PV output and more spontaneous discharge counts against functional rescue. Test a metabolic partner only for a remaining deficit, against both components. No new combination meets that test.

## Next four questions

1. Can γ8 antagonism spare the inhibition needed to stop a burst at equivalent control of recurrent excitation?
2. Can auxiliary protein composition change sensitivity even when the γ8 transcript is unchanged?
3. Does relatively preserved motor performance mask a cost in learning, vigilance or useful sensory processing?
4. Is there a measured residual deficit after AMPA modulation that could justify a metabolic partner in WWOX?

### Primary source locators

[PMID 27667007](https://pubmed.ncbi.nlm.nih.gov/27667007/) · [PMID 23235828](https://pubmed.ncbi.nlm.nih.gov/23235828/) · [PMID 34634460](https://pubmed.ncbi.nlm.nih.gov/34634460/) · [PMID 37787765](https://pubmed.ncbi.nlm.nih.gov/37787765/) · [PMID 39772745](https://pubmed.ncbi.nlm.nih.gov/39772745/) · [PMID 27076426](https://pubmed.ncbi.nlm.nih.gov/27076426/) · [PMID 23339172](https://pubmed.ncbi.nlm.nih.gov/23339172/) · [PMID 42312676](https://pubmed.ncbi.nlm.nih.gov/42312676/) · [PMID 27820603](https://pubmed.ncbi.nlm.nih.gov/27820603/) · [PMID 35167014](https://pubmed.ncbi.nlm.nih.gov/35167014/) · [PMID 19136971](https://pubmed.ncbi.nlm.nih.gov/19136971/) · [PMID 31461895](https://pubmed.ncbi.nlm.nih.gov/31461895/) · [PMID 32901915](https://pubmed.ncbi.nlm.nih.gov/32901915/)
