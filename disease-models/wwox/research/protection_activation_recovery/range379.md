# Cycle 379 · Match elapsed time and work separately

**Decision.** Ask for the response to a fixed number of inputs and the response at fixed elapsed time. A larger sum of peaks can coexist with a smaller late response. Keep the Kv3 pairs on hold. Preserve the separate redox question.

**Same connection.** Public [PMID 41705663](https://elifesciences.org/articles/103784), [workbooks](https://doi.org/10.12751/g-node.bqni9h) and [input audit](target375.md). No new biological replication. Compare the same column at 80 versus 20 Hz. At the fifth pulse the older mutant mean magnitude changes from 78.60 to 78.55. The 200 ms comparison uses pulse five versus pulse seventeen and changes from 78.60 to 66.45. At the fifth pulse the older control mean increases by 4.79, but at 200 ms it falls by 10.95. All values use the source current scale. The mean paired difference at 200 ms is negative in all four age and genotype groups.

**Accumulation.** [Paired readouts](rate379.tsv). At P32–42 each of nine complete mutant columns has a higher sum of peaks when twenty rather than five stimuli are counted. The average peak falls in eight of nine. The ratio to first at pulse five falls on average by 0.122 despite an essentially unchanged mean absolute fifth response. The first increases from 175.54 to 224.32. The sum of peak amplitudes is not integrated charge, the sign of inhibition or proof of recovery.

**Selection.** [Availability](scope379.tsv). Complete paired samples at 80 versus 20 Hz comprise 14 young control, ten young mutant, twelve older control and nine older mutant columns. Young mean changes at pulse five are −7.08 and −21.85. Retaining all columns with the comparison endpoints instead of full trains yields −7.76 and −18.25. Leaving out a recording date can reverse the near-zero older mutant fifth-pulse comparison, but not the decline at 200 ms in any complete group. Dates may pool or split animals. Connected pairs and missing entries do not establish population inhibition. This is a different potassium-channel disorder, without NAC or Wwox manipulation.

**Return to sulfur.** [PMID 39942681](https://pmc.ncbi.nlm.nih.gov/articles/PMC11820383/), [PMID 28824437](https://pmc.ncbi.nlm.nih.gov/articles/PMC5543101/), [PMID 33854181](https://pmc.ncbi.nlm.nih.gov/articles/PMC8046973/). Reconcile [the exposure check](sulfur367.md) with [the initial channel comparison](switch357.md). The first link requires a change in the relevant sulfur species near the target after NAC. The sympathetic KATP-like response, altered M-current at a higher donor concentration and strong-drive Kv2.1-associated result come from distinct settings. If more initial activity is followed by a smaller late inhibitory effect per arriving spike, compare recruitment and transmission before increasing drive further. A dose of donor in a different preparation cannot identify which channel NAC recruits. The separate vascular contribution remains open.

## Replay

Run `python3 rate379.py CACHE OUT` with [the original workbook](target375.md), sheets 11–14. The column defines the comparison unit, with timing relative to the first stimulus. Complete means every sampled peak in both trains. Endpoint comparisons require first, fifth and 200 ms indices in both. The 40 and 120 Hz columns are sensitivity comparisons, not independent samples.

## Next four

1. Does the 200 ms contrast in connected pairs extend to 40 and 120 Hz, and is it stable if the exact same columns are required across rates?
2. Which of the sulfur, matrix and voltage marker conclusions survives removing each study family?
3. Does agreement between biological and delivery rank identify a stronger mechanism or just a more feasible comparison?
4. Which public observation would reorder the leading NAC comparisons after accounting for the difference between recruitment and maintained inhibition?
