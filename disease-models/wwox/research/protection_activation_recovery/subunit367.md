# Audit of a putative receptor switch

## A short transcript explains the direction change

[Cycle 172](stage172.md) correctly reported a 1.990-fold rise in the Grin2a to Grin2b ratio when all annotated TPM contributions were summed in [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) P17 hippocampus, neuronal Wwox deletion, three versus two libraries. Withdraw that estimate as support for agreement between a mouse protein subunit switch and organoids. The earlier conclusion that there is no single maturation axis survives. Grin2a falls to 0.525 and Grin2b to 0.264 across all transcripts. Restricting to coding estimates gives 0.517 and 0.673.

| Grin2a / Grin2b | KO / control | Single omissions |
|---|---:|---:|
| All TPM |1.990|1.621–2.400|
| Exclude ENSMUST00000198283.1 alone |0.779|0.715–0.849|
| Coding annotations |0.767|0.705–0.836|
| Longest annotated coding form of each |0.715|0.664–0.770|
| All TPM weighted by deposited effective length |0.721|0.669–0.777|

The Grin2b processed transcript ENSMUST00000198283.1 is 241 nt with tabulated effective length 17. It comprises on average 77.1% of control and 36.2% of knockout Grin2b TPM by library. After effective-length weighting those shares are 0.296% and 0.069%. This multiplication is a sensitivity proxy and does not recover original fragment counts or identify a splicing effect. The result is robust to library omission yet depends on analyte definition. The short form could itself be interesting, but is insufficient to assign a change in receptor protein.

[Decomposition](form367.tsv) · [contrasts](quotient367.tsv) · [code](form367.py) OUT from checkout containing the [176](tissue176.py) public inputs. The longest pair uses ENSMUST00000199708.4 and ENSMUST00000053880.12. Within-library quotients are compared by geometric means. Use both deposited length conventions and no offset.

## A discordant numerical reference

[Full tissue table](tissue367.tsv) and [mosaic table](mosaic367.tsv). Coding [P17 cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) 0.953 (0.669–1.120). [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) P47T hippocampus 0.934 and cerebellum 0.743. [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) human organoids gene-level GRIN2A and GRIN2B counts give 3.803 and 1.424, quotient 2.671 (2.156–3.443). This contrast recovers the earlier arithmetic, with no matched coding estimate. Cell composition and developmental context remain unresolved.

In [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) excitatory-enriched hippocampal nuclei the four gates in [365](contrast365.md) give 1.131–1.179. With state matching and minimum two positive markers, overlap 790, Grin2a 1.135 and Grin2b 0.963, while Grin1 is 1.545. Neither rise transfers to the coding tissue comparison. Nuclei have one pool per genotype. [Nuclear code](nuc367.py) OUT and [table](nuc367.tsv). Shared study family, different preparations.

In the [public postnatal guide comparison](https://cells.ucsc.edu/?ds=whole-brain-perturb), five depth bands and averaged control CPM, hippocampal excitatory Grin2a/Grin2b is 0.989 (1.008 versus non-targeting, 0.970 versus safe controls). In cortical Pvalb the corresponding values are 1.041, 1.052 and 1.029. The averaged estimate spans 0.991–1.104 omitting each litter in turn at fixed support. In these two populations Trpm4 alone gives 0.716 and 1.003. A shared shift in receptor composition sufficient to explain opposing responses is unsupported. No single subunit ratio estimates baseline charge.

[Analysis](nmda367.py) CACHE OUT, optional scratch file from [360](screen360.py), using public data checkout as in [346](transfer346.py) and [365](subunit365.py) with [additional input digests](nmda367.sha256). Omit one library within the same sex and genotype for P47T when possible. Keep zero-dependent ratios missing. The analysis checks agreement with earlier per-gene raw contrasts in [180](bulk180.tsv). These data neither measure triheteromeric receptors nor identify synaptic versus extrasynaptic current.
