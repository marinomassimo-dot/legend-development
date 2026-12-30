# Replay of the terminal RNA comparison

Same [raw libraries](PRJNA657175.tsv) and [Ensembl 113 checksums](ensembl.sha256) as K3–5. Use Python with NumPy and SciPy, plus PyMuPDF only for the separate [volley check](volley.py). Define absolute paths to the read folder with Ensembl GTF, K4 index folder, empty RefSeq cache, and Ensembl cDNA, ncRNA and DNA archives. Work from this directory. Public data only, no individual export.

1. [RefSeq protein A](https://www.ncbi.nlm.nih.gov/protein/NP_001035049.1) and [protein B](https://www.ncbi.nlm.nih.gov/protein/NP_004849.2) point to [NM_001039960.3](https://www.ncbi.nlm.nih.gov/nuccore/NM_001039960.3) and [NM_004858.2](https://www.ncbi.nlm.nih.gov/nuccore/NM_004858.2). CDS from 158 through 3439 and 179 through 3313, respectively, including stop. The script checks translation and local GRCh38 [reference](https://api.genome.ucsc.edu/getData/sequence?genome=hg38;chrom=chr12;start=51490000;end=51518000). No need to store sequence in the report.
2. Count a read once per compatible feature, allowing different features of the same form to overlap. Remove words shared with other Ensembl genes and primary genomic multimatches. Require the three long-form junctions to have no contiguous genomic match. For the coding cassette first 51 bases, count only exact words fully within that region. A junction word has at least 10 bases on either side. Trailer windows are 600 bases. Intronic windows start 150 bases downstream of the short transcript and are spaced 750 bases apart. Their numbers of available 31-mers differ. Compare direction, avoid inferring absolute expression from raw window sizes. Require all four nucleotides in each marker. Coverage thresholds refer to observed read counts in each library, never new replicates.
3. For the expanded comparison, use [Kallisto 0.48.0](https://github.com/pachterlab/kallisto/releases/tag/v0.48.0), original single-end reference assumptions and the first-order competitor method from K4. The extra contiguous competitor is a sensitivity probe for RNA retained across an intron. It cannot represent every precursor. The sequence begins before the divergence of coding ends and includes the intervening genomic region, with 120 bases on each side.

```bash
python3 terminal_reads.py make "$cache" "$reads"
python3 termini.py "$reads" "$quant/panel.fa" "$cache" .
g++ -O3 -std=c++17 terminal_mask.cpp -lz -o "$reads/tmask"
g++ -O3 -std=c++17 decoys.cpp -lz -o "$reads/decoys"
cat "$reads"/*.terms > "$reads/terms.list"
"$reads/tmask" mask "$reads/terms.list" "$cdna" "$ncrna" "$genome" > "$reads/terms.masked"
for f in "$reads"/SRR1245354[0-5].fastq.gz
do
  "$reads/tmask" scan "$reads/terms.masked" "$f" > "${f%.fastq.gz}.terms.counts"
done
python3 terminal_reads.py collapse "$reads" .
for name in short compete
do
  d="$parent/ext_$name"
  python3 extension.py "$d" "$cache" "$name"
  cat "$ncrna" "$d/add.fa.gz" > "$d/all.gz"
  "$reads/decoys" "$d/genes" "$cdna" "$d/all.gz" > "$d/panel.fa"
  kallisto index -i "$d/tx.idx" "$d/panel.fa"
  ONLY_SETTING=raw LC_ALL=C python3 quantify.py "$reads" "$d"
done
```

[Expression sensitivity](marker_model.py) and [reference resampling](sample_model.py) use the HNOCA cache from K4 and the [main series](quant_qc.tsv). Use `python3 quant_summary.py "$quant" .` for the five original configurations, `python3 attrition.py .` for the missing-control thresholds, then `python3 marker_model.py "$hnoca" .` and `python3 sample_model.py "$hnoca" .`. The latter accepts an optional environment variable RESAMPLE_CACHE pointing to an existing empty scratch folder for checkpointing. Use the same input files on resume. Run `python3 volley.py "$pdf" .` with the [primary PDF](https://pure.au.dk/ws/files/384331061/1-s2.0-S000689932300375X-main.pdf) for the separate CA1 calculation.
