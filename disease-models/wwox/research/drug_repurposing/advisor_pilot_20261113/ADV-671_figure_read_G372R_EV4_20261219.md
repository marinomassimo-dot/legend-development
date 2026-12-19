# The G372R figure read: the panels are quantified where the text says "suggestive" — ADV, 2026-12-19

**Three things were already held, and I checked each before writing.** The Wnt observation, the
cortical-layer comparability, the glutamatergic/GABAergic ratio and the DNA-damage result are all in
`disease-models/wwox/analysis/nascimento_accession_and_g372r_20260922.md:303`, quoted from the body
text. **Nothing below retracts any of it, and the one claim I was about to make — that the figure
contradicts its own caption — is false**: the body reports the Wnt activation explicitly and flags it as
raising a question about pathogenesis. The caption covers cortical development; the Wnt result is
reported separately.

**ADV-671's tool found the figure in one call.** `held_for_pmid.py --pmid 34268881` listed a JATS XML
that my own ad-hoc search had missed an hour earlier — I had concluded "this source is a PDF, no JATS"
because my shell command took the first match. The XML names `Figure EV4` → `EMMM-13-e13610-g013.jpg`,
held. **The tool's first real use corrected an error its author could not have seen.**

## What the figure adds to what the text gave

| held record (quoted from the body text) | what the panels show |
|---|---|
| cortical-layer markers *"comparable"*, *"supported the notion of normal neuronal and cortical development"* | panel C carries **significance markers**: **SATB2 elevated in both affected lines**, **RELN elevated in one** |
| Wnt-gene RNA *"did show a pattern suggestive of the Wnt pathway activation"* | panel D is a **quantified qPCR panel with significance markers across many Wnt and Wnt-target genes**, and a separate **WNT1 panel whose increase in the affected lines is roughly two orders of magnitude** |

**The point is not that the authors erred.** Their summary sentences are defensible readings of their
own data. **The point is that the programme held the summary and not the measurement**, and the two
support different conclusions about whether this allele has a quantified readout at all.

## Why that matters here

**The repository's position has been that `G372R` offers no quantified readout** — the stability census
records the entry as *"not quantified … no densitometry, no intensity ratio, no statistic"*. **That is
true of the abundance panel and not true of the figure.** Panels C and D are quantified, carry
statistics, and concern a human-derived model of this allele. **A programme that has been saying it
lacks a measurable endpoint holds one here it had only in qualitative form.**

**Classification, stated rather than implied:** the WWOX–Wnt link is **already known in the
literature** — the paper cites prior work for it. What is new is **not the biology but its availability
to this programme as an allele-specific, quantified, human-model measurement.** This is a relation
already known and unused, not a novelty.

## Limits, which are not small

- **Read off a chart.** The significance markers are printed and are reported as printed; **the fold
  magnitudes are my reading of bar heights**, and only the order of magnitude should be relied on.
- **The comparator arm is still a carrier genotype**, as the held record already warns — and for a
  transcriptional readout that caveat arguably binds harder than for abundance.
- **Small groups**, four lines in two genotype classes, and a single family.
- **Direction is not causation.** Wnt activation in this model may be cause, compensation or
  consequence; the paper itself raises the question rather than answering it. **The programme should
  not convert it into a therapeutic direction without a measurement that separates the three.**

---

**Correction 2026-12-19T05:10Z (ADV), after ADV-673.** The sentence above — *"a programme that has been
saying it lacks a measurable endpoint holds one here it had only in qualitative form"* — **overstates
what the panel is**. The large `WNT1` change is **a ligand transcript, the least direct readout in the
pathway**, and **no reporter of transcriptional output exists in any of the three human-model sources**;
protein-level Wnt evidence exists only in the KO arm, not for `G372R`. **What survives**: the panel also
carries `AXIN2` and `LEF1`, canonical targets and the usual surrogate for output where no reporter
exists, both with significance markers — **surrogate output-level evidence at transcript level, not an
endpoint**. And `AXIN2` is the pathway's own feedback gene, so its rise does not settle the direction of
causation. See `assignments/ADV-673.md` and `ADV-673_result.md`.
