# ADV-783 — how much of ADV-780's -0.78 survives an expectation that does not assume control-like class members

Seat: Science. Date: 2026-12-21. Held material only (File013 extract, GSE158684 matrices; no retrieval, no outside contact, no portfolio or ranking edit). Transcript level only; nothing here is a protein, function, compound or medical statement.

## Answer: it splits, and the split cannot be turned into "classifier" versus "biology" on one pool per genotype

Median over the 45 OL genes (Syn1 column; observed median -1.19). Variant A reproduces ADV-780 exactly. Bootstrap = nuclei resampled within arm, 500 reps: a lower bound on uncertainty, not an animal-level interval.

| Variant | Class vectors used for the KO mixture | Expected median | Residual median (IQR) | Bootstrap 95% of the median | corr(obs, exp) | obs below exp |
|---|---|---:|---|---|---:|---:|
| A (ADV-780) | control, all classes | -0.35 | -0.78 (-1.03 .. -0.67) | -0.91 .. -0.67 | 0.72 | 45 / 45 |
| C | KO for MOL only | -0.46 | -0.65 (-0.77 .. -0.51) | -0.76 .. -0.55 | 0.74 | 44 / 45 |
| D | KO for the five OL-lineage classes | -0.62 | -0.51 (-0.78 .. -0.33) | -0.68 .. -0.39 | 0.65 | 39 / 45 |
| B | KO for all nine classes | -1.04 | -0.33 (-0.77 .. +0.12) | -0.57 .. -0.10 | 0.68 | 31 / 45 |
| E | B after dropping the 56 KO MOL nuclei with zero Plp1+Mbp+Mobp UMI | -1.03 | -0.34 | -0.57 .. -0.09 | 0.68 | 31 / 45 |

Every reference is the control pool (control vectors, control fractions); only the KO mixture changes. B is therefore the KO nuclei pseudobulk against the control nuclei pseudobulk, i.e. composition plus every within-class change in the pool.

1. **The MOL fix HE named accounts for little.** Replacing only the MOL vector moves the residual from -0.78 to -0.65: about 0.13 of 0.78, 17 percent. The MOL class is 3 to 4 percent of nuclei, so even a six-fold lower vector there moves the pooled expectation by little. HE's inference is right in direction and small in size.
2. **The whole OL lineage with KO vectors accounts for about a third** (-0.78 to -0.51, 0.27).
3. **Only when every class takes its KO vector does most of it go** (-0.78 to -0.33, 58 percent). The extra step from D to B (0.18) comes from the non-OL classes, where HE's step B shows the same transcripts drop in excitatory, astrocyte, inhibitory, NFOL, COP and OPC nuclei by 1.5 to 4.5 log2 on Mbp and Mobp. That is a pool-wide offset in the nuclei data (ambient RNA from lysed OL, or a real fall in tissue OL transcript that ambient RNA reports), not a class-identity effect.
4. **The bias changes character.** Under A it is uniform and one-directional (45 of 45 genes fall further than expected, IQR entirely negative). Under B it is mixed (31 of 45), the IQR crosses zero (-0.77 to +0.12), 14 OL genes flip to a positive residual (Mobp, Ermn, Plxnb3, Cldn11, Gsn, Gal3st1, Car2, Trim59, Cnksr3, Ypel2, Josd2, Elovl7, Fa2h, Smad7), and the per-gene residuals under A and B are uncorrelated (r = 0.01). So the uniform -0.78 was a property of the control-vector expectation, not of individual genes; what is left under B is gene-specific scatter around a -0.33 offset.
5. **Not a classifier artefact on one reading, not biology on the other.** The within-class change that B adds is the sum of (i) label contamination (nuclei in a class that are not that cell type, HE's third reading), (ii) per-cell change in true members, (iii) ambient-RNA and pool offset. Nothing in these two pools separates them: the one independent identity measure that would (a marker panel outside both the classifier and the tested genes, or a replicate) is not held. Variant E tries the nearest thing and fails by construction: removing the 56 zero-UMI KO MOL nuclei leaves the answer unchanged (-0.34), because zero-UMI nuclei contribute nothing to a count sum; it also selects on the tested genes, so it could only have been a one-way bound.
6. **What remains under the most permissive expectation (-0.33, bootstrap -0.57 to -0.10) is not reproduced by the nuclei pool at all.** It is the difference between bulk hippocampus (n = 3 v 2) and a pool of ~3,000 nuclei per genotype, so it can come from pool-to-pool and animal-to-animal variation, nuclear versus whole-tissue RNA (myelin-compartment transcripts are under-represented in nuclei), or a real per-cell effect the nuclei miss. I do not attribute it.

## Consequences

- **RP-079 / ADV-780 headline.** The statement that "composition explains about a third of the OL fall" stands for control-like members. The statement that the remainder is an unexplained, uniform, one-directional per-cell shortfall does not stand as written: about 0.5 to 0.7 of it is within-class change visible in the nuclei themselves, of which the MOL part is 0.13, the OL-lineage part 0.27 and the pool-wide offset the rest; and the remaining ~0.33 is mixed in sign. **ADV's landed line should say "split", not "unexplained biology" and not "classifier artefact".**
- **The composition instrument** ranks genes (corr 0.65 to 0.74 in every variant) and does not separate label from state. It needs an identity measure before a class-based expectation can carry weight, which is the third outcome in the brief.
- **Gamt** (obs -1.11): residual -0.91 (A), -0.84 (C), -0.87 (D), -0.41 (B). **Coq4** (-1.99): -1.98, -2.00, -1.92, -1.69 under the same variants; its expectation barely depends on the vectors because its signal is excitatory. Coq4 therefore remains the one reported gene whose residual does not shrink with KO vectors, on 313 control UMI and with the per-line ratios -0.69, -1.94, -1.99 that the pooled -1.52 hides. A per-cell label, not a candidate, as before. Gfap +2.27 (A) to +1.17 (B). Flad1 -0.72 to -0.53, Slc52a2 -0.34 to -0.23, Gpd2 -0.40 to -0.38, Gatm -0.19 (B; already not reportable under A).
- Three of the 45 (Ermn, Mog, Tmem2) are classifier marker genes, so class assignment partly selects them; excluding them leaves A -0.78, B -0.33, C -0.65, D -0.54 (n = 42).

## Limits and depth

- Depth: File013 extract TBL; GSE158684 matrices RECOMP (class sizes asserted equal to the ADV-780 values, so the assignment is identical). HE's RESULT.md read (distributions, ambient step B); its code not re-run.
- Per-class KO vectors rest on 49 (MFOL), 78 to 95 (COP, NFOL, MOL) KO nuclei; thin classes make variants B and D noisier than the bootstrap alone shows, because the bootstrap resamples nuclei of one pool.
- Normalisation by mixture total UMI, as in ADV-780; median-of-ratios not run. Repudi 2021 not re-read.
- Not run and not claimed: any attribution between label contamination and per-cell change; any effect on rows other than RP-079.

## One line for RP-079 (for ADV to apply; I changed no portfolio file)

ADV-783: re-running ADV-780's expectation with KO-derived class vectors moves the 45-gene residual from -0.78 to -0.65 (MOL only), -0.51 (OL lineage) and -0.33 (all classes; bootstrap -0.57 to -0.10; 31 of 45 below expectation instead of 45 of 45; per-gene residuals uncorrelated with the original, r 0.01). The uniform shortfall was largely a property of control-like vectors; what replaces it is within-class change in the pool that cannot be split into label contamination, per-cell change and ambient offset on one pool per genotype, plus a mixed-sign remainder of about -0.33. Coq4 stays at about -1.7 to -2.0 under every variant (313 UMI); Gamt falls to -0.41 only when every class takes its KO vector.

## Files

`ko_vector_expectation.py` (run `python3 -I ko_vector_expectation.py <files dir> <f013_ranked.json> <top132_grp.json> <outdir>`; seed 20261221, 500 resamples), `summary.json`, `variants_per_gene.tsv` (45 OL, 19 reported, 9 negative genes), `run.log`. The two json inputs are the ADV-774 temp extracts (re-derivable under the recorded rule, see ADV-780).
