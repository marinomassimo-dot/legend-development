# Cycle 361 · Compare neurons at the same input

**Decision.** Score absolute entry and late spiking in all eligible cells. Conditioning on the first successful stimulus is a separate question. A putative intervention preserving later firing at the expense of recruitment would fail the primary joint interpretation.

**Coverage.** [Analysis plan](design361.md), [public M1 recordings](recruitment265.md) [PMID 33184512](https://pubmed.ncbi.nlm.nih.gov/33184512/). With the fixed 100 pA step, a usable baseline and passive trace left 235 room-temperature Pvalb cells from 96 mice. Among those, exonic Sqor was detected in 15, Cth in 6, Mpst in 22 and Ethe1 in 77, against 155 for Kcnq5, 49 for Kcnj11 and 126 for Abcc8. Including introns moves Cth to 48 and Kcnq5 to 213. Sparse joint panels need sensitivity to counting method. Do not select candidate cells by requiring all the transcripts.

**Transitions.** In the same cells 116 never fired during the pulse, five fired only in the middle, eight fired in the last but not the first 100 ms, 16 in the first but not the last 100 ms and 90 in both windows. One had a spike in the short post-step window. These labels permit intermediate spikes except in the 116 silent cells. In the ten warmer Pvalb recordings one had early firing and none late. That group cannot discriminate late responders at this input. The absence of timestamps across sweeps and the prestimulus screening rule preclude a test of spontaneous network activity or second-train recovery here.

**Carrier challenge.** [PMID 39178951](https://pubmed.ncbi.nlm.nih.gov/39178951/), abstract. Rhodoquinone-deficient worms failed to survive high sulfide, whereas ubiquinone-deficient worms could recover. This challenges an obligatory ubiquinone interpretation in that organism. It neither names the acceptor at mammalian SQOR nor establishes transfer to ordinary neuronal work. In the 30 December Europe PMC MED search, title/abstract (rhodoquinone OR rhodoquinol) AND (SQR OR SQOR OR sulfide OR sulphide) yielded six records, none resolving that neural question. Separate searches on sulfide oxidoreductase and fumarate also failed to identify a joint brain result. The [brain data](parallel360.md) support interest in the comparison. A negative index search can miss a measurement reported only within a paper.

**Veto.** [PMID 20149843](https://pubmed.ncbi.nlm.nih.gov/20149843/), abstract. The attenuation of NaHS-associated protection by KATP blockers in hypoxic SH-SY5Y cells concerns survival. It provides a reason to challenge an indiscriminate removal of this conductance. [PMID 35184043](https://pubmed.ncbi.nlm.nih.gov/35184043/), abstract, reports minimal activity changes in a mitochondrial BK preparation with donor alone but substantial reactivation after hemin inhibition despite detectable modification. Baseline channel state matters. [PMID 27984177](https://pubmed.ncbi.nlm.nih.gov/27984177/), already used in [355](sulfur355.md), offers alternative Na and NMDA effects in neonatal networks. None of these preparations tests the proposed combinations. Better survival with lost recruitment, or better evoked firing with loss of survival, would preclude inferring joint rescue.

## Replay

[Fixed steps](fixed361.py) CACHE SCRATCH OUT, using [357](switch357.md) public cache and Python environment. [Pulse coverage](fixed361.tsv) and [gene coverage](counts361.tsv). A unique 600 ms pulse, median baseline between −105 and −38 mV, drift below 5 mV, peak prestimulus below −20 mV and the prior negative-step quality rule. No eligibility based on firing at this step. Entry and late outcomes use the detector in [277](readsteps277.py). Independent unit for validation is the mouse. Warm and room series are not exchangeable.

## Next four

1. Can a competing family of channel markers improve fixed-input prediction after passive controls in unseen mice?
2. Can sulfur or GSH markers add information beyond the strongest non-sulfur alternative, without selecting on held-out outcomes?
3. Does early performance already account for any predictive gain for late recruitment?
4. Which direct human or neuronal evidence would overturn the passive explanation or change the value of NAC combinations?
