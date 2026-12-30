# Cycle 337 · At what resolution is the apparent agreement preserved?

**Local support.** In [the same V1 plotting archive](drive331.md), [PMID 32598278](https://pmc.ncbi.nlm.nih.gov/articles/PMC7324160/), Figure 3, compare mean responses within mouse, recording day nested in mouse and channel nested within day. The nine mouse-days all have both classes. Only 15 of 43 inhibitory and 75 excitatory channel groups overlap, retaining 16 inhibitory and 17 excitatory units. A channel can contain unrelated units. No channel has two units of each class. [Reanalysis](matched337.py), [results](matched337.tsv).

**Co-occurrence.** With the same windows as cycle 331, all nine mouse-days show a late decline of both averages, seven show an early inhibitory increase, and four also show an early excitatory decrease. Of the 15 overlapping channels, ten show a joint late decline, six additionally an early inhibitory increase and four all three signs. Seven of nine days remain under a three-unit minimum, with late joint decline in all seven. This is a joint timing comparison, not proof of connectivity, response to a weak stimulus, or an intervention on the same projection. None of those was established here.

**WWOX intersection.** In the [P17 hippocampal nuclei](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) compare all [cycle 305 contrasts](matched305.tsv) by shared threshold, depth bins and state criterion. Six settings overlap across cell classes. Both inhibitory Kcnc1 and excitatory Slc12a5 are below one in three. Replacing Kcnc1 with Kcnc2 yields two. Excitatory Slc12a5 ranges from 0.984 to 1.094 in twelve settings, Nptn and Gabrg2 stay above one. The inhibitory Kcnc1 reversal to 1.222 has overlap weight eight at the three-marker threshold. [Cycle 321](lineage321.md) assessed a two-marker comparison. These are technical variants of the same single pool per genotype. [Summary](linked337.tsv) is not evidence that ion transport or receptor localization is preserved. No presynaptic and postsynaptic pairing is known.

**Fallback.** If the first response fails but repeated direct drive, release and target efficacy remain intact, check whether a physiological input arrives at all. Preserve weak-input timing and selectivity before adding an intervention. No simultaneous functional impairment of both drug targets in a connected Wwox preparation was identified. Keep AUT00206 and OV350 separable as single probes and the pair conditional.

## Next four

1. Does changing the RNA estimator on the same nuclei preserve the apparent two-gene alignment?
2. Which differences remain after explicitly separating the small inhibitory support from the primary comparison?
3. Is any combination supported by a same-setting receptor anchor in addition to the transporter?
4. Which functional rescue would overrule the weak transcript support, and which observation would stop the pair?
