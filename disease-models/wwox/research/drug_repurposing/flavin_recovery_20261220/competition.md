# Can ATP loss alone explain slow formation of FMN?

20 December 2026. **A modest ATP change around a millimolar baseline has limited leverage in one isolated enzyme term.** Sustained ADP accumulation, a lower local starting concentration or a change in substrate availability could matter more. This calculation tests identifiability. Neither a conversion deficit nor ATP limitation has been measured by this analysis in WWOX.

## Two independent comparisons of the same fractional change

**Nucleotide sensitivity.** For the human riboflavin kinase (RFK) ATP curve, evaluate the dimensionless apparent rate fraction

```text
v = A / [A + Km × (1 + D / Ki)]
```

Here A and D represent effective ATP and competing ADP in an isolated assay. [Anoz-Carbonell et al., PMID 32649804, Table 1 and Fig. 2](https://doi.org/10.1096/fj.202000566R) give an apparent ATP Km of 30 µM and an ADP inhibition constant of 33 µM. The starting scale comes from a [presynaptic ATP reporter in another model, Fig. 2A](https://pmc.ncbi.nlm.nih.gov/articles/PMC3955179/). A mean presynaptic concentration cannot be used as a measurement of accessible local MgATP. We use 1,400 → 700 µM solely as a stress test. All ADP values and durations are hypothetical.

| ADP assumption (µM) | Instantaneous reduction in the ATP-dependent term | Mean reduction if present for five seconds per minute |
|---|---:|---:|
| Ignore competition | 2.05% | 0.17% |
| 50 → 25, constant ATP/ADP | 1.99% | 0.17% |
| 50 → 50 | 4.87% | 0.41% |
| 50 → 200 | 19.09% | 1.59% |

The final column assumes uniform production in the reference state and full recovery for the remaining time. More sustained deficits or greater production during periods of high demand would change the result. Separately, with ATP alone and an apparent Km of 8.10 µM for the reference human FAD synthase isoform 2 ([Olsen et al., PMID 27259049, Table 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC4908180/)), the same ATP change gives a 0.57% term reduction. The two enzyme terms cannot be multiplied to infer pathway flux.

**Product inhibition as an alternative.** The same human RFK study also reports competition of FMN against riboflavin. Consider that separate curve, holding the nucleotide conditions fixed. Write x for free riboflavin divided by its apparent Km and y for accessible FMN divided by its inhibition constant. Both scale constants in this experiment are 2.5 µM. For a fractional response r relative to baseline, the increase in y giving exactly that ratio is

```text
v = x / (1 + x + y)
change in y = (1/r − 1) × (1 + x + y)
```

At the illustrative midpoint x = y = 1, three different changes each give a 19.09% decrease relative to the starting rate on their respective curves.

| Separate explanation | Change yielding the same relative decrease |
|---|---|
| Nucleotide competition | ATP halves and ADP rises fourfold in the last scenario above |
| FMN feedback | Accessible FMN increases by 0.708 times its inhibition constant at fixed free vitamin |
| Substrate availability | Free riboflavin falls to 73.86% of its starting value at fixed accessible FMN |

This is an algebraic counterexample to identifying cause from one rate. The starting rates on the two published curves differ. No interaction model or physiological concentration for free FMN is assumed. The calculation does not establish that a downstream bottleneck raises accessible FMN. Binding, transport, turnover and compartmentation can obscure or reverse that prediction.

## How this changes the comparison

If both new FMN and new FAD are low, first check entry and retention of labelled riboflavin, [analytical separation](exposure.md), RFK capacity, product loss and subsequent use. In parallel ask if FMN is being consumed, sequestered or fed back. Where energy is the proposed mediator, the relevant signal is improvement of **new formation per available precursor** as energetic recovery improves at comparable evoked work. The same intervention could improve [transmission](buffer.md) through another mechanism. A B2-related interpretation would weaken if cofactor formation remains unchanged with verified energy recovery and sufficient measurement precision.

[Reader](competition.py) · [Sensitivity table](competition.tsv). Run `python3 -B competition.py | cmp - competition.tsv`. Substrate and product values on the flavin axis are dimensionless multiples of the corresponding constants. The final column is the multiplier on starting free riboflavin that would mimic the same relative decrease with FMN fixed. Each row is checked by substitution. The 36 rows are constructed examples, with no biological replication or efficacy estimates.
