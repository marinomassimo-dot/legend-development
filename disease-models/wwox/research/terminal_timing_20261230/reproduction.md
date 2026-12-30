# Reproduction and analytical boundaries

Use the repository directory containing this file. The delivered offline package also includes the two upstream organoid tables needed by the small check. Python 3.12, NumPy and requests suffice for that check. Use the same software versions for byte comparisons. The full route uses LEGEND, GNU tools, ImageMagick 6, zlib, a C++17 compiler and public reference and sequencing data. The acquisition route transfers large files. It writes into a separate scratch directory. The offline check does not access the network.

## Small offline check

```sh
python3 -B portable.py
```

[Portable script](portable.py) rebuilds summary tables from aggregate inputs, checks the totals and tests limiting cases of the analysis. It cannot certify original specimen identity, completeness of public deposits or uniqueness of fragments. Do not mix the number of tables re-derived with the number read from disk.

## Source-based replay

Start with two absolute paths. CACHE is a prepared input directory following the layout below. OUT must not yet exist. Use the command from this directory. The [coverage audit](audit.py) requires a full LEGEND checkout containing the loop4_checks module.

```sh
python3 -B replay.py "${CACHE:?}" "${OUT:?}"
python3 -B audit.py "$OUT"
```

[Replay order](replay.py) is fixed. It checks the hashes of intermediate inputs where available and compares output bytes. The cached tables are [public availability](access.tsv), [GEO mapping](geo.tsv), [hippocampal ENA metadata](public_hpc.tsv), [other-region metadata including hippocampal controls](outside.tsv) and the [independent exact string test](flag.tsv). The last one needs retained compressed files for regeneration. No refreshed metadata or raw file acquisition is counted as part of this replay. The tables are historical measurements under the labels in force at retrieval. Public access and links may change.

### Mouse adult P47T research inputs

1. Place the [GSE215425 count matrix](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE215nnn/GSE215425/suppl/GSE215425_processed_data.csv.gz) at CACHE/GSE215425_processed_data.csv.gz. It is tab-delimited. Match the GSM labels using [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425) and the corresponding experiments in [ENA](https://www.ebi.ac.uk/ena/browser/view/PRJNA890254). Preserve read order, labels, bytes and MD5 for each run. Each pair of acquisitions belongs to one library. The lower SRR number defines the first by convention.
2. In CACHE/reads put the first four files in [reference.sha256](reference.sha256) from [Ensembl release 92](https://ftp.ensembl.org/pub/release-92/), mouse GRCm38. Use the primary assembly, cDNA, ncRNA and gene models. The scanner compares exact words and their reverse complements. An accepted word need not be unique against unmodeled transcripts or every strain. Verify each generated file against the checksums. Create new scratch directories, never reuse an unfinished acquisition as a verified result.

```sh
export PYTHONHASHSEED=0
a="$CACHE/reads"
b="$CACHE/repeat"
m="$CACHE/mates"
mkdir -p "$a" "$b" "$m"
g++ -std=c++17 -O3 ../evoked_recovery_20261229/scan.cpp -lz -o "$a/scan"
python3 -B reference.py "$a"
python3 -B allele.py "$a"
python3 -B augment.py "$a" "$b"
cp "$a/scan" "$b/scan"
cp "$a/scan" "$m/scan"
cp "$b/combined.tsv" "$m/combined.tsv"
sha256sum "$a/combined.tsv" "$b/combined.tsv"
```

3. Check [primary hash](combined.sha256) and [second hash](second.sha256). The first Wwox codon check is invalid as explained in [cycle 8](n8.md). Keep this panel for reproducibility of the other sites. Retrieve only public files subject to source terms. The default scans and removes a newly downloaded file after verification. [Alternative streaming route](pipe_reads.py) verifies the whole stream before accepting a table. To rerun [flag.py](flag.py), separately retain the first mates of SRR21892155 and SRR21892156 under their ENA names in a different directory and run the script with the reads folder, that directory and an empty output directory. It verifies both files.

```sh
python3 -B acquire.py "$a" primary
python3 -B acquire.py "$b" repeat
python3 -B outside.py "$CACHE/extra" prepare
for tissue in CB CTX PFC
do
    python3 -B outside.py "$CACHE/extra" "$tissue"
done
python3 -B mates.py "$m" WT
python3 -B mates.py "$m" P47T
```

R2 files cover a deliberately selected subset only. They are never appended to R1 denominators. Only site rows are used for their entrance comparisons. A tag can overlap another site on the same fragment. The technical allocation calculation assumes exchangeable observations conditional on library totals. It is a sensitivity analysis. The genomic coordinates here are exonic edge bases, one-based and inclusive. The long-read BED input has zero-based starts and exclusive ends.

### Other inputs and overlap

- Download the two [listed TPM tables](tpm_inputs.tsv) under CACHE/geo/GSE158681 and CACHE/geo/GSE158682 from the corresponding GEO supplementary pages. These are author estimates by transcript, with no reassembly. For the [human aggregate comparison](org.py) use the upstream [counts](../inhibitory_charge_20261230/counts.tsv) and [library map](../inhibitory_charge_20261230/libraries.tsv) from [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243).
- Place the [published figure](https://pmc-oa-opendata.s3.amazonaws.com/PMC8609180.1/gr4.jpg) at CACHE/gr4.jpg. [Geometry](geometry.py) verifies the hash and extracts conditional bounds from the original raster. A different raster cannot be substituted without recalibrating the axes and bands. The package contains derived numbers only.
- Populate CACHE/jog with [fetch195.py](../protection_activation_recovery/fetch195.py) and [model195.py](../protection_activation_recovery/model195.py), each accepting the destination path. Verify [aggregate](../protection_activation_recovery/long195.sha256) and [model](../protection_activation_recovery/model195.sha256) digests. These, [NeMO BED](bedwindows.py) and the [AllInfo extracts](allinfo.py) represent different views of the same reference project. Use the following from this directory after creating the caches. Replay is fixed to seven completed labelled inputs and eight BED inputs. The interrupted P56 M2 labelled extraction is omitted even if available later.

```sh
mkdir -p "$CACHE/jog" "$CACHE/bed" "$CACHE/cells"
python3 -B ../protection_activation_recovery/fetch195.py "$CACHE/jog"
python3 -B ../protection_activation_recovery/model195.py "$CACHE/jog"
python3 -B bedwindows.py "$CACHE/bed" Atp2b2 Atp6v0a1 Nptn Gabrg2
python3 -B allinfo.py "$CACHE/cells"
```

- In CACHE/mosaic use the exact [manifest](mosaic.sha256) from the [UCSC project](https://cells.ucsc.edu/whole-brain-perturb/), including dataset.json, exprMatrix.json saved as index.json, metaFields/NAME.bin.gz saved as NAME.gz, and compressed gene rows at the indexed offset and length in exprMatrix.bin as SYMBOL.bin. Table S3 is [media-3.xlsx](https://pmc-oa-opendata.s3.amazonaws.com/PMC13108593.1/media-3.xlsx). [Reader](paired_state.py) and [mouse/litter decoding](../axonal_reserve_20261225/mosaic.py). Use the exact source version. Nested cell measurements are not mouse or litter replicates. Perturbation assignment does not verify a null.
- See [plan](plan.md) for expectations and [lineage plan](lineage_plan.md) for conditional extensions. Single omissions, alternative references, read quality, acquisition order, selected mates and mixture models reuse observations. None provides a second animal study. All estimates are descriptive and preclinical.
