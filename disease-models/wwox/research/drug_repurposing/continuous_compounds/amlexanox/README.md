# Amlexanox, nonsense-allele readthrough and WWOX p.Arg264Ter

Integrated 2026-12-04 under ADV-464 from two records that agree on the numbers: the producer's replay and an independent verification that recomputed the same rows from the original supplementary workbooks. Research use only. Not medical advice. This page carries no exposure figure for any compound.

**Decision.** Retain amlexanox as a conditional, allele-restricted research branch (nonsense variants only) with low priority for organoid allocation on the reporter evidence alone. Do not read the one WWOX reporter row as support for amlexanox: that row has no amlexanox measurement. The pilot result for amlexanox lowers support for a general readthrough effect in that assay and leaves the question for this allele with this compound open. The experiment that could move it needs mature RNA, full-length product from the allele and a concordant function, in that order.

## What the sources show

| Source and locator | Observation | Transfer limit |
|---|---|---|
| [Toledano et al., Nat Genet 2024 (PMID 39174735)](https://doi.org/10.1038/s41588-024-01878-5), Methods "Readthrough compounds", Supplementary Table 2 row 26, Extended Data Fig. 1c–d | Amlexanox is listed in the pilot of an integrated-reporter library in HEK293T cells with validation outcome `No`. Ataluren is also `No`. ELX-02 showed a pilot signal and was left out of the per-variant screen for cost reasons stated by the authors. | The pilot scores aggregate library fluorescence. It supports a lower prior for a general effect in that system. It is not a measurement on WWOX and not a measurement of endogenous transcript. |
| Same paper, Supplementary Table 3 row 4530, columns D–Q | One WWOX reporter, `WWOX_R264X`, local context CAT-TGA-TTT. Untreated 0.165%. G418 2.404% (+2.239 points, 14.57×), 2,6-diaminopurine 2.308% (+2.143 points, 13.99×), clitocine 2.213% (+2.048 points, 13.41×). **No amlexanox value in this table, not even zero.** | Reporter-scale percentages, not protein yield or function. Among numeric UGA-U rows, the WWOX value is at or above 312/337 G418 rows and 331/341 clitocine rows but 123/335 diaminopurine rows. A percentile of 90–92 for diaminopurine in an external summary was wrong (26.6th in that report's own detail table). The comparison is descriptive and includes the WWOX row in the denominators. |
| Same paper, Source Data Fig. 2a | Two read-count entries per condition (52–335 reads for this reporter) share identical `RT` and `sd_RT` on both rows. | Read counts are not biological replicates. Bands of mean ± 1.96 SD in an external note are not confidence intervals of the mean. Treating the SD as a sample SD from two independent replicates gives wide, overlapping ranges for the three positive compounds. No ranking among them is supported. |
| [Iacomino et al., Front Neurosci 2020](https://doi.org/10.3389/fnins.2020.00644), Fig. 1 and genotype text · [ClinVar VCV000241105](https://www.ncbi.nlm.nih.gov/clinvar/variation/241105/) | The reporter corresponds to NM_016373.4:c.790C>T, p.Arg264Ter. The substitution is shown directly in published fetal tissue genotyping. The stop lies upstream of the last exon junction, which predicts nonsense-mediated decay. | A predicted position is not a measured mature-RNA fraction. Truncation and decay are distinct alternatives for this allele. Deletion knockouts do not reproduce the same endogenous stop. [Public allele census](../../ptc_readthrough_it4_e1a_20261028/ptc_alleles.tsv) |
| [Lima Cunha et al., Mol Ther Nucleic Acids 2023](https://doi.org/10.1016/j.omtn.2023.06.016), Figs. 1A–B, 3B/D | In a human optic-cup organoid line heterozygous for a PAX6 nonsense variant, full-length PAX6 was 1.24 ± 0.31 of wild type (about fourfold the untreated line) with amlexanox, versus 0.90 ± 0.50 with ataluren (p = 0.22). Limbal epithelial cells showed reduced viability with amlexanox. | Heterozygous line with one wild-type copy, different gene and context. Total-protein blots do not establish allele of origin or the residue inserted. It is a contextual signal, not WWOX evidence. |

## Why the result is not stronger

1. **Four measures, four reaches.** Pilot validation, a local-sequence reporter row, a predicted-decay position and an organoid in another gene each answer a different question. None measures full-length WWOX in a neuron.
2. **Reporter percentages cannot set an endogenous ceiling.** A value of 2.404% on the reporter scale is not a limit on yield from the endogenous locus.
3. **Residue identity.** Readthrough restores a sequence at the stop codon, but the inserted amino acid is context- and compound-dependent (CFTR precedents) and may not be arginine. Whether any inserted residue is functional is a separate hypothesis from fragment competition. A GDAP1 precedent shows RNA increase and imaging without size or function attributable to restored protein.
4. **Design correction.** A genotype × drug interaction can also arise from different sensitivity to an off-target effect, and a benefit that disappears when the WWOX product is removed is compatible with WWOX dependence only if the intervention is controlled. For four balanced independent arms with n units each and variance σ², the difference of differences has variance 4σ²/n and a simple two-mean difference 2σ²/n: a factor of two, not four, at equal absolute contrast. The needed n depends on the smallest scientifically useful effect, the number of independent lines and differentiations, pairing and variance structure. No n is fixed here.

## One experiment that can change the decision

Order the measurements: (1) mature transcript from the allele in the neuronal line; (2) full-length product with one peptide spanning the stop site and one distal peptide, sensitive to size and origin; (3) a concordant WWOX function and a predefined neuronal outcome. Run with vehicle, an isogenic corrected line and a transcript-null control, at a non-injurious free exposure that the experiment itself must establish.

- Mature RNA present but no full-length product at the stated detection limit: weakens the readthrough route for that allele and exposure.
- Full-length product without functional recovery: lowers amlexanox for development even though readthrough worked. Residue identity helps separate explanations.
- Neuronal improvement also in the transcript-null control: readthrough of WWOX is dispensable for that effect. A TBK1/IKKε effect remains a competing explanation.
- The three positive reporter compounds are useful to calibrate the reporter context. This page does not qualify them as pediatric candidates.

## Review record and limits

- Producer: SCI_CODEX replay of the supplementary rows (2026-12-04). Verifier: Strategy Lead targeted re-read of the methods paragraph, the exact rows in both supplementary tables and the Source Data workbook, with the recomputation unchanged against the producer (2026-12-04, depth `queried_not_full_read`). The claim set is two-party reviewed, both at targeted depth and neither a full-text read.
- Not reviewed here: any clinical or exposure claim. Nothing on this page changes the ranking, the 3+3 count or any registry current file.
- Private full reports are not published. This page cites public sources only.
