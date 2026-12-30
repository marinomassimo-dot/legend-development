# Cycle 343 · Define the compound and test the channel link within mice

**Decision.** Downweight the specific GPX1–Kv7.5 coupling argument. Keep the comparison of glutathione recovery with and without a precursor. A shared perturbation label does not guarantee shared structure or a comparable neuronal response.

**Within animal.** [PMID 42039528](https://pmc.ncbi.nlm.nih.gov/articles/PMC13108593/), same public mosaic as [342](conditional342.md). Only 18/45 mice in seven litters have cortical Pvalb-labelled profiles with and without Kcnq5 detection in both compared arms. These contribute 60/98 tagged profiles. On the prior five depth bands, calculate the Gpx1 detection gap inside each mouse, then subtract its control gap. Relative to non-targeting controls the mean contrast is −10.9 percentage points, median −3.6, 10 negative and 8 positive. Relative to safe-targeting controls the mean is −8.0, median **+6.9**, 8 negative and 10 positive. The mean shrinks versus the pooled equal-mouse analysis, with a different eligible population. The Gsr contrast has the opposite mean sign. The result neither generalizes to a joint antioxidant program nor identifies a responder population. Mouse selection and detection dropout remain important.

**Identity.** In [GSE92742](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE92742) BRD-K59058747 maps to [L-acetylcysteine](https://pubchem.ncbi.nlm.nih.gov/compound/12035) with 58 signatures in four lines. In [GSE70138](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE70138) the exact same name maps to BRD-K67174965 with the opposite stereochemical key, [D-acetylcysteine](https://pubchem.ncbi.nlm.nih.gov/compound/94364), 42 signatures in seven lines. Sulforaphane BRD-A58955223 has one unspecified stereochemical key across releases with 262 and 42 signatures. Each release has 42 shared cell, time and nominal dose labels between those two names. None compare the two singles in a neuronal WWOX model. These records concern annotation, not verified contents, free exposure or a pair. Across 1,031 shared compound names with 27-character keys, 908 share at least one full key, 103 share connectivity alone and 20 lack even common connectivity. [PMID 7722634](https://pubmed.ncbi.nlm.nih.gov/7722634/) reports protection from withdrawal-associated death by both enantiomers in a separate neuronal model. Stereochemistry alone cannot establish the direction of a functional effect.

**Matrix context.** The six glucosamine signatures in GSE92742 span NEU, NPC and FIBRNPC at two times. OGT and [OGA, formerly MGEA5](https://www.ncbi.nlm.nih.gov/gene/10724/) are inferred, HAS3 absent. The context labels do not resolve extracellular deposition, intracellular modification, cell maturity or the origin of [the change in inhibition](conditional342.md).

**Coverage.** The two gene metadata files have identical SHA512. Of 40 voltage-gated potassium channel genes, none is a direct landmark, 15 are in the better-inferred subset, 15 in other inferred genes and 10 absent. Of 14 defense genes, NFE2L2, KEAP1, HMOX1 and TXNRD1 are landmarks. No direct landmark in the ten-gene inhibition panel or twelve-gene matrix panel. These are exact symbol joins apart from OGA. Do not equate absence in this release with absence of the protein. Do not infer the contents of another platform from public reference coverage.

## Public replay

- Run [within343.py](within343.py) with the same CACHE and OUT as 342. [Results](within343.tsv) post hoc, with control and band sensitivities. The sign counts refer to mouse contrasts, not independent families.
- Run [reference343.py](reference343.py) with the six unmodified GEO supplementary records in CACHE and an existing OUT directory. [Digests](reference343.sha512) · [contexts](reference343.tsv) · [name checks](identity343.tsv) · [coverage](coverage343.tsv). Signature counts do not count independent studies. The human Kv family follows the [HGNC complete set](https://www.genenames.org/download/statistics-and-files/). GEO metadata and targeted abstract only.

## Next four

1. What happens to measured cortical potassium channel RNA in an independent acetylcysteine screen?
2. Do antioxidant and activity-linked markers agree in that screen or is a simpler culture-state shift possible?
3. Can the same readout support a matrix mechanism at the sampled time?
4. Which findings survive alternative control libraries and library-size corrections?
