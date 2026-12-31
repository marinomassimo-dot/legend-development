# Reproduction and limits

Run from the repository root with Python 3, assertions enabled. [Portable checks](portable.py) require only the standard library and the included tables. They verify the template totals, trace-block counts, joint signs, five Doc2 ratios and paired site arithmetic including single omissions from the exported site pairs. They do not reconstruct single traces, raw reads or sample provenance.

For a replay in LEGEND use Python 3.12 with NumPy, SciPy, requests, h5py and the public inputs below. Set F to this folder, B to a separate working directory and PUBSUP to the extracted public supplementary tables of [Repudi et al.](https://doi.org/10.1093/brain/awab174). Keep all raw data in scratch. Processed tables are the review outputs. No redistribution of the raw databases, licensed figures or supplementary workbooks.

* [Nuclei](n4.md). Put the two features and two matrix files of GSE158684 in B/nuc ([checksums](nuc.sha256)). Use the reader from LEGEND presynaptic_nad_20261229. A cached matrix for replay contains the arrays genes, counts, ko in the same row order. The scripts check dimensions and totals. [Bulk inputs](bulk.sha256) go in B/bulk. Use the indicated GRCm38 cDNA, processed GEO summaries, and File012/013. [Normalization](normalized.py) and [transcript audit](iso.py) address different quantities.
* [Syn2 end](n7.md). Run windows.py on B/bed to acquire the targeted NeMO ranges. [Local sequence and polyA data](n8.md) go in B, including the UCSC sequence response as dna2.json, the tables and the mm10 to mm9 chain under [these names](pas.sha256). [Figure tables](n23.md) use the four public eLife workbooks in B, see [extractor](figures.py).
* [Allen Institute Synaptic Physiology](https://registry.opendata.aws/allen-synphys/), r2.1, mouse subset only. Use the small database in B/syn via LEGEND protection_activation_recovery/synapse279.py. Set PYTHONPATH to include that folder, then F. [Selection](choose.py) uses one high-yield pilot and 100 nonpilot labels. [Retrieval](obtain.py) takes the database directory and inclusive indices 1–100. Verify the SHA256 in the block file tables. Repeat with current.py for voltage clamp, branch.py for simultaneous recipients, relay.py for additional PV targets and sham.py for shared controls, using each script's own enumeration. Create the current subdirectory first. Each step retains separate small trace arrays, audit records and identifiers locally. Use a separate temporary area for SYNPHYS_TEMP with room for one recording plus reserve. These selections overlap. The recording order in one sweep and the absence of an annotated connection do not imply an inactive network.
* [GSE215425](n20.md) uses the deposited GEO labels and accession order only. Reuse the panel and hippocampal first-end aggregates from LEGEND terminal_timing_20261230, matching [the panel digest](../terminal_timing_20261230/second.sha256). Build the reader from LEGEND evoked_recovery_20261229/scan.cpp with g++ -O3 -std=c++17 and -lz. Place scan and combined.tsv in B/mates and B/cortex. Use the accession tables with [stream](stream.py), [resumption](resume.py), [cortical R1](cortex.py) and [cortical R2](cortex_mate.py). The archived FASTQ bytes and compressed-file digests are checked before accepting run aggregates. Counts for each SRR end must match total reads and length 101. Retain the .counts and .r2.counts tables locally. Same library across acquisitions and same paired fragments across ends. [Position audit](scan_plan.md) uses only artificial words from this panel.

With caches populated, the replay regenerates derived tables into a separate directory. Compare bytes with the frozen versions. The two frozen cortical accession and input lists are source metadata. A replay from cached extracts tests the transformations after acquisition. It cannot certify original annotation, new downloads, molecule counts or biological replication.

```sh
F=disease-models/wwox/research/inhibitory_window_20261231
python3 -B "$F/portable.py"
bash "$F/replay.sh" "$B" "$PUBSUP" "$B/check"
for p in "$F"/*.tsv; do
    case "${p##*/}" in ctxmap.tsv|public_ctx.tsv) continue ;; esac
    cmp "$p" "$B/check/${p##*/}" || exit 1
done
```

## Later checks

Use [rehydrate.py](rehydrate.py) with B/nuc to create the cache from the four compressed sparse inputs, or to verify a pre-existing cache element by element. Run [choose.py](choose.py) on B/syn to create draw.tsv. After the other extracts, [reverse.py](reverse.py) on B/syn with an explicit future UTC acquisition cutoff selects the reciprocal eligibility set. Replay uses [the locked acquisition table](reverse_files.tsv) to keep incomplete retrieval separate even if other files later become available. New time cannot fill in the original comparison. The Doc2 analysis requires the release 92 GTF in B/bulk as well as cDNA. No credentials or private inputs enter these comparisons.
