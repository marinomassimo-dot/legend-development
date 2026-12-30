# Reproducing LL4-REACID-20261230

Public series only. Numerical outputs are technical reanalyses. Reference controls, simulated windows and sensitivity envelopes are not new observations. Scripts write tables in the working directory. Work in a scratch copy of this folder and compare there. Use absolute paths. Python 3.12, NumPy, xlrd, ImageMagick convert, a C++17 compiler and zlib. Use the same version of [vesicle_loading](../vesicle_loading/reproduction.md) for shared helpers and its public P17 input layout.

* ROOT is a checkout containing the cited public data under files. OLD is the absolute checkout path of the neighboring vesicle_loading directory. PREV is a scratch folder containing the public nuclear.npz rebuilt with its matrix.py. CACHE holds external inputs and intermediates. FLY holds the public fly inputs.
* [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682), author TPM in files/geo by accession. [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684) two public filtered hippocampal count matrices in the prior layout. See [annotation inputs](annotations.tsv) and [bulk inputs](mixture_inputs.tsv). The mouse expression table identifies transcripts by ID and version. Release 92 is our matched mouse annotation, not a claim that the submitters stated a release. Ensembl GRCm38.92 GTF under files/coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz and GRCm38.cdna.all.fa.gz under files/reference_ensembl_r92 with the Mus_musculus prefix.
* [GSE52564](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE52564) sample SOFT text from GEO acc.cgi with targ=self, form=text, view=full saved as CACHE/ref/GSMxxxx.soft. Keep the corresponding [original gzipped workbooks](pure_input.tsv) as CACHE/ref/GSMxxxx.xls.gz. Save NCBI nuccore GenBank text for NM_001243051.1, NM_016920.1, NM_001243050.1, NM_001243049.1, NM_016920.2 and NM_016920.5 in order in CACHE/ref/nm.txt. Classification uses only the two inserted peptides. No claim that all sequence versions match the original aligner.
* For RA10 and the pooled coat check use [mouse source workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC8032687.1/41467_2021_22389_MOESM6_ESM.xlsx) and [pooled MS](https://pmc-oa-opendata.s3.amazonaws.com/PMC5935483.1/elife-32569-supp1.xlsx) in CACHE, original basenames. Only the two mouse electrophysiology sheets and one vesicle sheet are analyzed.
* For [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243) retain the GEO family SOFT gzip and Salmon gene count table gzip in files/geo/GSE156243. Use the [release 99 annotation](https://ftp.ensembl.org/pub/release-99/gtf/homo_sapiens/Homo_sapiens.GRCh38.99.gtf.gz) as CACHE/gtf.99.gz and [release 99 cDNA](https://ftp.ensembl.org/pub/release-99/fasta/homo_sapiens/cdna/Homo_sapiens.GRCh38.cdna.all.fa.gz) as CACHE/cdna.99.gz. [ENA manifest](runs.tsv) is the run list of the six public WiBR3 libraries, SRR12453540–45. Use HTTPS followed by the fastq_ftp host/path and retain the original compressed basenames in CACHE. MD5, numbers of bases and reads are required. The initial reconstruction streamed data through the same counter with checksum verification before accepting a file. Replay uses local complete files. No sequences or sample-level human records are redistributed.
* For RA2–3 save [the supplement](https://pmc-oa-opendata.s3.amazonaws.com/PMC13684411.1/fcag385_supplementary_data.zip) as CACHE/fly.zip. The plotted values are approximate. [RNA inputs](fly_inputs.tsv) are the public files of [E-MTAB-14948](https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-14948) and [E-MTAB-14949](https://www.ebi.ac.uk/biostudies/arrayexpress/studies/E-MTAB-14949), ENA PRJEB87283 and PRJEB87284 run reports, Ensembl 105 fly GTF. Use the paths listed relative to FLY. Place [MTBLS12344](https://www.ebi.ac.uk/metabolights/MTBLS12344) assay and metabolite annotation tables in FLY, retaining the relative [derived mass spectra file paths](mz_inputs.tsv) under FLY/flyms, including FILES/DERIVED_FILES/FRAG for the two fragmentation files. Positive mode files can alternatively be read from ALT by basename.

~~~bash
export PYTHONPATH="$OLD:$ROOT/framework/scripts"
export OPENBLAS_NUM_THREADS=1
python3 fly_atp.py "$CACHE/fly.zip"
python3 fly_rna.py "$FLY"
python3 traces.py "$FLY" "${ALT:-$FLY/flyms}" "$CACHE/spectra"
python3 peaks.py "$FLY" "$CACHE/spectra"
python3 assign.py "$FLY" "$CACHE/spectra" "$CACHE/fly.zip"
python3 spectra.py "$FLY"
python3 ion_effects.py "$FLY"
python3 annotation.py "$ROOT/files" "$CACHE"
python3 iso.py "$ROOT/files" "$CACHE"
python3 pure.py "$CACHE"
python3 mixture.py "$ROOT/files"
python3 gauge.py
python3 "$OLD/matrix.py" "$ROOT" "$PREV"
python3 nuclear.py "$PREV"
python3 ambiguity.py
python3 miniatures.py "$CACHE"
python3 coated.py "$CACHE"
python3 probes.py "$CACHE"
g++ -O3 -std=c++17 -Wall -Wextra count.cpp -lz -o "$CACHE/count"
"$CACHE/count" "$CACHE/candidates.txt" ref "$CACHE/cdna.99.gz" >"$CACHE/keys.txt"
python3 validate.py "$CACHE"
python3 libraries.py "$CACHE"
python3 organoids.py "$ROOT/files" "$CACHE"
~~~

**Verification.** Replayed 49 derived tables in a separate scratch directory, including extraction of all 116 MS profiles, the electrode source sheets, compiled counter controls and marker selection. All 49 matched byte for byte. The P17 nuclear matrix was reused, not independently re-sequenced or remapped. This check is distinct from repeating the raw study read counts. It caught an ordering dependency in the replay instructions. Generate a1_tpm.tsv with iso.py before mixture.py.

**Interpretation.** Original junction and expression markers are exact transcriptome sequence matches, without UMI information or genome-wide alignment. Co-occurring junctions count once per feature. Genes and two nearby junctions on a single read are not independent. Pseudocounts are not used. Deleting single libraries tests leverage, not generalization. Read depth does not change the number of libraries, stem cell lines, donors, animals or study families.

## Additional analyses and checks

Use the same inputs and working directory as above. The GSE215425 processed matrix belongs in ROOT/files/deepening_downloads/gse215425. For the mosaic sensitivity reuse the public index, routes and gene blocks from the [prior reproduction](../vesicle_loading/reproduction.md) under PREV/mosaic. Missing expression blocks are requested by range in cargo.py. The corresponding script checks block length and the read matrix dimensions. See [loaded genes](cargo_guide_inputs.tsv). For the following inputs preserve the given basenames under CACHE.

* [Microexons S1](https://pmc-oa-opendata.s3.amazonaws.com/PMC7821500.1/13059_2020_2246_MOESM2_ESM.tsv), [S6](https://pmc-oa-opendata.s3.amazonaws.com/PMC7821500.1/13059_2020_2246_MOESM6_ESM.tsv) and [input hashes](micro_inputs.tsv).
* [Pump occupancy workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC13728143.1/41467_2026_78028_MOESM4_ESM.xlsx) and [hash](occupancy_input.tsv).
* PXD048771 [Set 1](https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD048771/Set1-Fr-plus-human-database.xlsx) and [Set 2](https://ftp.pride.ebi.ac.uk/pride/data/archive/2025/05/PXD048771/Set2-Fr-plus-human-database.xlsx) and [protein and peptide controls](protein_coverage.tsv).

~~~bash
export ROOT
export PYTHONPATH="$OLD:$ROOT/framework/scripts:$OLD/../../axonal_reserve_20261225"
python3 organoid_checks.py
python3 compression.py
python3 cargo.py "$ROOT/files" "$PREV" "$CACHE"
python3 reference_stress.py "$ROOT/files"
python3 neighborhood.py "$ROOT/files" "$CACHE"
python3 development.py "$ROOT/files" "$CACHE"
python3 split.py "$ROOT/files" "$CACHE"
python3 occupancy.py "$CACHE"
python3 protein_paths.py "$CACHE"
python3 synj.py "$ROOT/files" "$CACHE"
python3 synj_peptides.py "$CACHE"
python3 redox.py "$FLY" "${ALT:-$FLY/flyms}" "$CACHE/redox"
python3 redox_check.py "$FLY" "$CACHE/fly.zip"
python3 joint_redox.py "$FLY"
python3 sites.py "$CACHE"
python3 stages.py
python3 review.py
~~~

The last step needs Git history for 68ce5503581419550a0177bc323c2ec5a787cc89. Blank positions are holds. It verifies both numerical orders and holds separately. The timing example uses no empirical input. The intervention names are not model parameters.

**Conflict check.** Run `python3 geometry.py "$ROOT/disease-models/wwox/research/vesicle_recovery_20261230"` using the other public analysis integrated by revision 68ce55035. It verifies all six read depths and run order, recomputes both centered differences from the integer counts and compares three read rules. This is a new arithmetic analysis of the same public libraries. No independent repetition of the other group's sequence extraction.

**Cumulative replay.** Across staged replays the final 121 TSV files were compared byte for byte to the working copy. Of these, 120 were regenerated and one (runs.tsv) is the copied input manifest. Later stages reused the same deposited matrices, cached expression blocks, reference inputs and six accepted raw-read count outputs. Only the original stream processed all 252,931,601 reads. Replaying summaries does not reverify that stream. The separate redox extraction repeated all 116 acquisition files from verified inputs. The timing example has a second numerical implementation check. No full-article coverage credit is claimed from reading selected passages, legends or datasets.

### Independent check of the delivered summaries

Run `python3 verify_recovery.py` from the tracked tables alone. Assertions must be enabled. It reads treatment labels from the assay route in mapping.tsv, checks both polarities and uses a different way of counting matches to verify [RA27](RA27.md). Instead of enumerating partial permutations, restrict each of the 120 full assignments to eligible pairs and remove duplicates. Every partial matching can be extended to a full assignment before the restriction. Every maximum matching therefore occurs once after restriction and deduplication. Recompute the threshold for each cardinality from the ordered costs of full assignments.

Results at reconciliation, using only committed tables:

* All 180 minimum thresholds and 108 matching summaries agreed, including counts and extrema of relative GSH signal. For the primary non-amyloid contrast, no joint ATP and ratio match survived **all six** extraction settings at a maximum ratio of 1.10. One of the six settings supplied one pair. At 1.20 two pairs survived every setting, among four unique eligible pairs across settings. The two retained pairs had opposing signs in the primary extraction, with GSH-compatible signal ratios of 5.57 and 0.39 in negative mode and 6.26 and 0.37 in positive mode ([individual pairs](joint_edges.tsv)). This is an analysis sensitivity check on ten pools, with no inference about neuronal redox status at equal energy. The extraction settings are correlated.
* [RA29](RA29.md) had all six assignments at all ten times. Exchanging the first two rates preserved gradient completion. All six assignments preserved loaded fraction at each time. This tests the worked example only.
* [RA31](RA31.md) gave the same 36 library fractions, six contrasts and one-library omission ranges when recalculated directly from the inclusion and skipping counts by sample label. This verifies the arithmetic, without validating either rule as ground truth.

The numerical test reads the archived signal tables, not new spectra or reads. Its six extraction modes are the primary area, 2 and 10 ppm windows, two retention-window variants and normalization to total ion current. They do not address isobaric interference or subcellular localization.
