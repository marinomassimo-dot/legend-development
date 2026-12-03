# ADV-394 predictions, fixed before any request to an archive and before any per-variant table was read (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Variant class WWOX c.410G>A (p.Gly137Glu); no individual-level detail; no dose, regimen, concentration or exposure figure of any drug.

**Disclosed before the predictions (not blind):** I read ADV-394 and ADV-391 (its result and its predictions file P-A/P-B). From ADV-391 I know: the Vex-seq article (PMID 29859120, PMC5984807, CC BY 4.0) names GEO GSE113163 (raw and processed data) and code on GitHub and zenodo; 2,059 variants in 110 alternative exons; the PMC supplement route is a challenge page and one publisher file-host request was refused (neither will be repeated). No per-variant value has been read by me.

## Rule (inherited unchanged from ADV-391 P-A, not altered after seeing any value)
- Unit: one substitution; species human; assay as the dataset states.
- S1 (wide): any single-nucleotide substitution at the first exonic base (+1) of an internal exon in the dataset.
- S2 (assignment rule): S1 restricted to G>A at +1 with +2 = G, acceptor -3 pyrimidine and -1 = G, split weak (wild-type acceptor score below 0.90) and strong (0.90 or above).
- Aberrant: as the dataset calls it, cut recorded with the number, never re-thresholded after seeing values. If the dataset gives only a continuous change in percent spliced-in with no call, the pre-declared cut is an absolute change of at least 0.10 in percent-spliced-in units (fixed here); a second cut of 0.20 is reported beside it as sensitivity, both fixed now.
- Report n, k, k/n, exact Clopper-Pearson 95 percent interval; compare with 6 of 11 = 0.545 (0.234 to 0.833) of ADV-381 and the 26 ADV-368 controls; n below 5 = "not informative", prior not updated.
- Two explanations for any fraction far from 0.545: (E1) selection: the ADV-368 controls are published suspected variants, a screen is unselected, so the screen fraction is lower; (E2) context: a reporter of an alternative (cassette) exon, with a weak acceptor by nature, is more sensitive, so the screen fraction is higher. Observable that separates them: in the screen, the fraction among the weak-acceptor stratum (score below 0.90) against the strong one; E1 predicts little difference, E2 predicts weak above strong. Counterexample to E1: a screen fraction at or above 0.545.

## Predictions
1. Route works at all (a GEO series page or its file listing is reachable by the public interface without a challenge page): 0.80.
2. A per-variant processed table (variant identity plus a splicing change) can be obtained from open archives (GEO supplementary file, GitHub or zenodo deposit) at under 300 MB total: 0.45. (Reason: GEO series of this type often carry only raw reads or a count matrix; processed per-variant tables more often sit in the code deposit.)
3. A challenge page or a classifier refusal occurs on at least one request: 0.25.
4. If a Vex-seq-type table is obtained: S1 n at least 5: 0.60; S2 n at least 5 in the pooled set: 0.12; S2 n at least 5 in either stratum: 0.05.
5. If S1 is informative: fraction aberrant below 0.545: 0.80 (point estimate 0.10 to 0.35: 0.60).
6. Weak-acceptor stratum fraction not lower than strong (when both have n at least 5): 0.65.
7. Whatever the numbers, the ADV-381 rank-1 categories shift by no more than 0.05 on any one category (a prior from a different-design screen of alternative exons is weak evidence for a minigene of a constitutive-looking exon): 0.75. The "normal only" category is the one expected to move upward if S1 is informative and low.
8. Blind recompute by the delegate reproduces k and n of S1 exactly: 0.80 (a rule on a table is mechanical; the likely failure is a coordinate or strand convention, not arithmetic).

## Addendum A1 (written after the route logs and the file headers, before any S1/S2 value was computed)
- Route facts seen before this addendum: GEO GSE113163 supplementary directory is open (raw per-variant PSI tables per replicate, 1.6 MB archive); the code deposit scottiadamson/Vex-seq (MIT) holds `processed_files/delta_PSI_values.tsv` (columns delta_PSI, delta_psi_K, delta_psi_H, in percentage points of PSI) and `preprocess_data/68_97_final_sequences_fixed.tsv` (exon coordinates, strand, reporter sequence). I saw the first three rows of the delta table (values between -3.7 and 3.4 points; none at an exon boundary) and the headers; no S1/S2 value.
- "Absolute change of at least 0.10 in percent-spliced-in units" is read as **10 percentage points** of PSI (the table is in percent); sensitivity cut 20 points.
- Primary call column: `delta_PSI` (the mean of the K562 and HepG2 deltas, as the table defines it); K562 alone and HepG2 alone are reported as sensitivity.
- The dataset gives no aberrant call, so the pre-declared cut applies.
- The BDGP/NNSplice acceptor score of the rule is not in any table and no installs are allowed: the weak/strong strata of S2 are computed only if S2 reaches n of 5, and then by the MaxEnt 3' value in `splice_site_max_ent.tsv` (a different scorer; the 0.90 cut is not transferable and is replaced by a median split, stated then). If S2 is below 5 this is moot.
- Coordinate conventions are verified on the reporter sequences (AG before the first exonic base, GT after the last) before use.
