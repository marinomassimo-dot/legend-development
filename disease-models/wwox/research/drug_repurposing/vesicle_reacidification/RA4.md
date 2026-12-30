# RA4 · Does total pump RNA obscure an insert-specific change?

**1. Targeting is conditional.** [Poëa-Guyon et al., primary abstract, PMID 16621796](https://pubmed.ncbi.nlm.nih.gov/16621796/) reports that neurons coexpress both C-positive a1 variants. Recombinant a1-I concentrates at axonal varicosities, whereas a1-IV reaches dendrites and axons. The [authors' later review](https://pmc.ncbi.nlm.nih.gov/articles/PMC11113229/) links the seven-residue N insert with the distinction (indexed passages only). This does not assign inhibitory specificity or catalytic impairment. [Rat P25286, VAR_SEQ 706–711](https://www.uniprot.org/uniprotkb/P25286/entry) identifies the C segment.

**2. P17, whole tissue.** [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), series designs, GSM4805477 and GSM4805491 processing, published Salmon TPM, four matched complete coding transcripts in release 92. [Paths](a1_paths.tsv), [inputs](annotations.tsv), [per library](a1_tpm.tsv), [group results](a1_proxy.tsv). Relative levels are geometric mutant/control, shares are arithmetic means per library. Omission bounds describe sensitivity, not confidence.

| P17 tissue and model | Libraries control/loss | Total a1 | PTEDEV-compatible share control → loss | PTEDEV-compatible TPM fold (omit one) | Skipping TPM fold |
|---|---:|---:|---:|---:|---:|
| Hippocampal neuronal deletion | 2/3 | 1.045 | 67.7 → 42.7% | 0.657 (0.546–0.808) | 1.876 |
| Hippocampal Nestin deletion | 2/2 | 1.173 | 77.1 → 51.3% | 0.774 (0.684–0.877) | 2.482 |
| Hippocampal global deletion | 3/2 | 0.953 | 53.1 → 46.1% | 0.824 (0.635–1.069) | 1.095 |
| Cortical neuronal deletion | 4/3 | 0.911 | 96.2 → 95.5% | 0.905 (0.789–1.054) | 1.069 |

**3. Missing path.** Mouse PTEDEV and human PSEDEV each span 18 nt. Mouse ARKDFW is a separate 18-nt exon assigned zero TPM. Neither release 92 mouse nor release 99 human represents both the long N segment AELHHQQ and the C peptide on a single complete annotated a1 path. N-compatible shares in hippocampal neuronal deletion rise from 0.42% to 1.17%, too small by themselves to explain the C shift under these assignments. The release-specific transcript constraint can distort both estimates. [Human local junctions](junction_reference.tsv) can distinguish two sides of C inclusion, direct skipping, a separate local alternative, N extension and upstream skipping. Short reads do not phase the distant events. The human read check is distinct from this mouse result.

**4. Counter-reading and choice.** Shifts in non-neuronal contribution, neuronal age, reference paths, end coverage, or case-specific RNA integrity could give the same result. Even the two hippocampal genetic contrasts come from the same project. Library counts are not proven independent animals. The cortical result strongly challenges a universal splice deficit. Do not select a pump activator on this evidence. A mixture explanation or unchanged a1 on uncoated inhibitory vesicles at matched load would downweight selective loss.

**Next four.** Compare purified profiles, infer mixture demands, challenge with neuronal and glial references, and ask which conclusion survives a broader compositional alternative.
