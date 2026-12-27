# H-RS-03 | Inside the interval

**Internal signal.** Masked reverse-orientation distinct starts in KO (6, 5, 7, 5) and WT (5, 7). KO quartile totals 9, 4, 7, 3 and WT 2, 5, 3, 2. At Q20 across all 64 bases, KO 13 and WT 8. These are pooled within-library site counts in the orientation of all exon 8 to 9 matches. Each library contributes the first two million reads, a fixed nonrandom subset. No biological replication is added to the [junction analysis](README.md).

**Opposite orientation.** KO (0, 0, 0, 0) and WT (0, 0). KO quartile totals 0, 0, 0, 0 and WT 0, 0, 0, 0. At Q20 across all 64 bases, KO 0 and WT 0. A strand imbalance can support RNA over symmetric genomic background. It cannot establish when transcription occurred or identify the complete transcript. No strand-specific transcription assay was performed here.

**Sensitivity.** Before excluding annotated gene overlaps and alternative exons, reverse counts in KO (8, 8, 9, 6) and WT (5, 7). KO quartile totals 15, 5, 8, 3 and WT 2, 5, 3, 2. At Q20 across all 64 bases, KO 15 and WT 8. A zero in a quarter or orientation is uninformative about absence of transcription. Counts cannot link nonadjacent positions to the same molecule or cell. These are exploratory checks after seeing the junction results. No result is a direct measurement of fork encounters or double-strand breaks.

**Equal input.** At two million reads per library the masked mean is 5.75 starts in KO versus 6 in WT. The corresponding unmasked means are 7.75 versus 6. Excluding ambiguous regions removes 8 of 31 KO starts and none of 12 WT starts. These data support persistence without showing an excess. They do not measure nascent RNA in replicating progenitors. Each physical quarter retains at least one KO start in the pooled Q20 subset (8, 1, 2, 2). The evidence is sparse and does not imply continuity in any cell.

## Method

[Steinberg et al., PMID 34268881](https://pmc.ncbi.nlm.nih.gov/articles/PMC8350905/). The same six [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) runs as in [the full scan](junction.tsv), 2 million single-end reads per run. Each prefix was independently retrieved twice. Compare SHA256 on the concatenated sequence and quality strings without line endings, in order. Range checks and identical prefix hashes guard retrieval. No claim that these prefixes were random samples. See [results](inside.tsv), sorted by accession. For each mask and orientation a central exact 64-base window at read offsets [11,75) is counted once per distinct matching start per library. The high quality subset requires every base in this window at Q20 or above for at least one match at the site.

Reference chromosome 16 GRCh38 [78432752,79211607). Divide by the start of the 64-base window into equal physical quarters. Remove the terminal 1,000 bases at each end, soft-masked sequence, N and duplicated window keys in the search interval. Require the whole window inside a single [Umap k36 interval](https://bismap.hoffmanlab.org/raw/hg38/k36.umap.bed.gz), with an additional 36-base margin on either side. Umap provides a mappability filter, no exhaustive genome-wide verification for every internal 64-mer. Available starts by quarter are 110841, 92412, 101557, 115370 before masking gene overlaps. The strict view excludes the full annotated spans of other genes including WWOX-AS2 and the exons of all WWOX models in the two annotation tables. Remaining starts are 71534, 54689, 91381, 93906. Unequal search space precludes interpreting raw differences as spatial peaks. Alternative unannotated transcripts and DNA carryover remain possible.

## Reproduction

In a clean directory, use hum.json as described in [the main analysis](README.md), ena.tsv, the linked Umap file as hg38umap.gz, [RefSeq](https://api.genome.ucsc.edu/getData/track?track=ncbiRefSeq;genome=hg38;chrom=chr16;start=78432752;end=79211607) as overlap.json and [GENCODE v47](https://api.genome.ucsc.edu/getData/track?track=wgEncodeGencodeCompV47;genome=hg38;chrom=chr16;start=78432752;end=79211607) as genc.json. Umap file SHA256 70493447bf50d445b35824805b91a8e71477bb70d99e07d53bd2e542008541f3. The scanner uses Linux multiprocessing. Run both masks in the same folder and retain only aggregate outputs.

~~~sh
python3 internal.py inside
python3 internal.py strict
python3 inside_summary.py
~~~
