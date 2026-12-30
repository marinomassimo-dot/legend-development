# Cycle 339 · A receptor ratio changes sign between tissue and selected nuclei

**Contrast.** Compare the loss-to-control change in Gabra2/Gabra1. The [six matched hippocampal excitatory settings](anchors338.md) give 0.607–0.655 across both normalization choices. In [P17 hippocampal tissue](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681), the neuronal deletion contrast instead gives 1.466 using coding TPM. Global deletion gives 1.279 and Nestin deletion 0.510. The latter crosses one after deletion of one library. These models are distinct, with few samples, and the nuclear and tissue contrasts are related study material. Cell composition and nuclear capture remain open explanations.

**Sensitivity.** Using the deposited effective-length proxy in the neuronal hippocampus gives 1.075, with single-library omissions 0.695–1.663. In [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) 0.955 becomes 0.769. This proxy cannot recover counts. In [P47T](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425), PFC and cerebellum exceed one across usable omissions. Hippocampus and cortex have ranges crossing one. [Table](subunit339.tsv) uses ranges across conditions for nuclei and valid omissions for bulk. Coding replay and coding TPM rows for the same contrast are rechecks of the same libraries.

**Human support.** [WiBR3 organoid counts](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243). The GABRA2 zeros from [cycle 308](exchange308.md) reproduce. Only two estimated GABRA1 counts occur across the two control libraries, with one control zero. Four mutant libraries yield nine for GABRA1 and 9.137 for GABRA2. Both genes are present in the matrix. Missing support is not biological absence. Leave this transfer unresolved. [Script](subunit339.py), run with the directory containing the pinned public Salmon table and an output directory, and [summary](human339.tsv).

**Choice.** Hold the α2/3 modulator pairing. In a connected preparation compare surface subunit availability with current onset and decay at the same GABA waveform and driving force. If amplitude scales but the normalized waveform is preserved, prioritize availability. A waveform shift with stable surface measurements would challenge that account, while subunit composition, desensitization and auxiliary proteins would remain alternatives. Verify native chloride separately. Do not select a subunit from tissue RNA alone.

## Next four

1. Can an observed current shape change be explained by changing the mix of receptor populations alone?
2. Which measurement discriminates that explanation from a smaller surface population or altered chloride drive?
3. Can a drug that selectively prolongs currents recover the tail without excessive carryover to the next weak response?
4. Which direct result would move the receptor pairing above a recruitment comparison?
