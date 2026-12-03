# ADV-391 predictions, fixed before the foot section of the brief was written and before any per-variant splicing table was read (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Variant class WWOX c.410G>A (p.Gly137Glu); no individual-level detail; no dose, regimen, concentration or exposure figure of any drug.

**Disclosed before the predictions (not blind):** when this file was written I already knew three access results of this window: (1) the PMC article pages of PMID 29859120 (Vex-seq) and PMID 28416821 (MaPSy) were readable as web pages; (2) the three supplement files requested from the PMC `bin` route came back as a reCAPTCHA challenge page, not a spreadsheet (recorded as a result, not worked around); (3) one further request, for the same Vex-seq supplement from the publisher's open-access file host, was refused by the harness classifier and was not retried and not repeated for any other route. No per-variant table has been read. The predictions below concern what a later run of the comparison could reach, and the foot section.

## P-A. The comparison set the assignment asks for (rule fixed here, before any table)

Unit: one substitution. Species human. Assay as the dataset states (MaPSy: allelic ratio in a three-exon reporter; Vex-seq: change in percent spliced-in in a reporter).
- **Set S1 (wide):** any single-nucleotide substitution at the first exonic base (+1) of an internal exon, in the dataset.
- **Set S2 (the rule of the assignment):** S1 restricted to substitutions G>A at +1 whose +2 base is G (so that the change creates an AG dinucleotide at +1/+2, as c.410G>A does), with the base at -3 of the acceptor a pyrimidine (T or C; WWOX exon 5 has T) and -1 = G (invariant), split into a "weak" stratum (wild-type acceptor BDGP/NNSplice score below 0.90; WWOX exon 5 scores 0.81, ADV-368) and a "strong" stratum (0.90 or above).
- **Aberrant:** as the source dataset calls it (stated cut recorded with the number), never re-thresholded after seeing values.
- **Report:** n, k aberrant, k/n, exact (Clopper-Pearson) 95 percent interval, for S1 and S2 and each stratum, per dataset and pooled; compare with 6 of 11 = 0.545 (0.234 to 0.833) from ADV-381 and with the 26 controls of ADV-368 (`receipts/control_table.tsv` of that folder).
- **Stop rule:** a set with n below 5 is reported as "not informative" and the prior is not updated by it.

## P-B. Predictions about that run (scorable by whoever runs it)

1. S2 pooled across the two datasets reaches n of at least 5: probability 0.25 (reason: Vex-seq covers 110 alternative exons and 2,059 variants in total; MaPSy covers 4,964 disease exonic variants mostly inside exons).
2. S1 pooled reaches n of at least 5: 0.80.
3. If S1 is informative, its aberrant fraction is below 0.545: 0.80, with a point estimate between 0.10 and 0.35 (reason: the ADV-368 controls are a published, suspected-variant set in which 21 of 26 were aberrant; high-throughput panels are not selected on suspicion; the MaPSy abstract gives about 10 percent of all exonic mutations altering splicing; the first exonic base is above the average).
4. The fraction for the weak-acceptor stratum is not lower than for the strong stratum: 0.70.
Nothing here is a prior for c.410G>A; it is a prediction of what the public data can say.

## P-C. Predictions about the brief fixes

1. A fresh reader given only the new foot section (one cold-read delegate) finds at least one place where a number is stated without its origin or unit: 0.80.
2. The numeric threshold for the partial outcome survives the cold read without a request to change the number itself (it may be asked to be explained): 0.60.
3. At least one candidate neural-lineage host is verified in a public catalogue today: 0.95 (SH-SY5Y, human; Neuro-2a, mouse). A host for which a minigene transfection is verified in a paper abstract: 0.85.
4. The controls named for fix (c) come from the 26 ADV-368 rows and need no new search: 0.90. A first-exonic-base control with both an aberrant and a normal published outcome exists in the held table: 0.95 (two acceptor-first-base pairs, COL4A5).
