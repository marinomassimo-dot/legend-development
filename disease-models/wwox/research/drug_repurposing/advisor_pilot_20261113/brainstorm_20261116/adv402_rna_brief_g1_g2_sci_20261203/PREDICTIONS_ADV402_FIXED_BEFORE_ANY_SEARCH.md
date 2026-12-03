# ADV-402 predictions, fixed 2026-12-03 before any sequence record, supplement or abstract search was opened

Hypothesis level. Not medical advice. No individual-level detail, no drug amounts.
Known before writing (from the brief, sections 13.1 and 14.2, and the ADV-400 result): the Addgene sequence files need a login; the map does not annotate the vector exons; V1 is a published primer pair (Payer 2019, PMID 30418605) used in 293T; five PubMed abstracts of SH-SY5Y minigene assays were listed on 2026-12-03 by a title-and-abstract search. Nothing else was read.

## G1: the vector sequence by open routes (each route tried once)

| # | Prediction | Probability |
|---|---|---|
| G1-1 | No open GenBank-format record of pSpliceExpress or of its parent Exontrap/pET01 is found in NCBI nucleotide by name search | 75 percent |
| G1-2 | The vector paper's open text and its supplement carry a map but no full sequence | 80 percent |
| G1-3 | The Addgene sequence page is login-gated or a challenge page; recorded as a result and the route stops | 80 percent |
| G1-4 | At least one open user paper (Europe PMC full text) states the size or the exon content of the empty-vector spliced product | 35 percent |
| G1-5 | Overall: the vector nucleotide sequence is NOT reached by an open route | 75 percent |
| G1-6 | If any record or statement is reached, the 222 and 109 are confirmed (not corrected) | 75 percent |
| G1-7 | The cloning-site flanks (four G + attB1 / attB2 tails, insert from vector exon 2 to exon 3) are confirmed in the paper text to the level already in section 13.2 and no further | 70 percent |

## G2: second-host splicing precedents

| # | Prediction | Probability |
|---|---|---|
| G2-1 | At least 6 distinct sources with a splicing minigene or reporter assay in SH-SY5Y or Neuro-2a are found in open abstracts | 85 percent |
| G2-2 | Of those, none uses an exon-trapping two-exon vector of the pSpliceExpress or pSPL3/Exontrap class in SH-SY5Y or Neuro-2a at open depth | 70 percent |
| G2-3 | Most sources do not state a transfection efficiency (stated in fewer than half) | 70 percent |
| G2-4 | At least one source reports a host difference (a minigene exon spliced differently in a neural line from HEK293 or HeLa), almost always for a neuron- or tissue-regulated exon, not for a constitutive one | 60 percent |
| G2-5 | No source runs a first-exonic-base variant of a constitutive exon with a head-to-head HEK293/SH-SY5Y comparison | 85 percent |
| G2-6 | Verdict on the brief's use of a second neural host as a gate for NORMAL: LEAVES UNTESTED 60 percent; WEAKENS 25 percent (neuron-specific programme absent in undifferentiated lines; low plasmid efficiency); SUPPORTS 15 percent |

## Two explanations, observable, counterexample (before analysis)

- **E1, the second host is a realistic gate**: SH-SY5Y or Neuro-2a transfect well enough and a wild-type minigene splices as in HEK. Observable: at least 3 sources show the wild-type reporter spliced as expected in either line by RT-PCR. Counterexample: a source in which the wild-type reporter fails to express or splices differently from HEK for a constitutive exon.
- **E2, the second host adds little for a constitutive exon and is a lineage claim**: neuroblastoma lines lack much of the neuron-specific programme unless differentiated or supplemented (SRRM4/nSR100 and others), so a NORMAL call there is not evidence of normal splicing in neurons. Observable: sources in which a neuron-specific exon is not neuron-like in the undifferentiated line, or needs a factor added; and the absence of any head-to-head constitutive-exon comparison. Counterexample: a source showing a constitutive-exon variant effect that differs between HEK and the neural line.

## Rules fixed now

- Depth label per row: FULLTEXT_OPEN (the lines were read in an open full text), ABSTRACT (abstract only), NOT_REACHED. A body that is not open is not claimed.
- A 403, challenge page or classifier refusal is recorded and the route stops; no retry, no workaround.
- A number from a source is carried with its sentence or panel locator, replicate unit and species.
- G2 verdict wording uses only: SUPPORTS, WEAKENS, LEAVES UNTESTED, each with the rows behind it.
- The blind reader gets only the extracted lines (verbatim, with locator) and the claims drawn from them, and reports for each claim: supported, not supported, overreach.
