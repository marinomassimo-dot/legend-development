# Replay and scope · healthy visual responses

Public [Allen Institute Visual Behavior Neuropixels](https://allensdk.readthedocs.io/en/stable/visual_behavior_neuropixels.html), mouse recordings only. [Design](vb_plan382.md) · [decoding plan](decode_plan382.md) · [subsequent count sensitivity](budget382.md). Independent archive suggested in consultation about the two empty landmarks in cycle 381. No model of congenital visual impairment or treatment. The selected animals do not identify a molecule or a cell type responsible for the results.

## Reproduction

Use an external scratch directory Q and an empty output directory OUT, both supplied by the researcher. From this folder, use Python 3 with numpy, requests and h5py. Set OPENBLAS_NUM_THREADS=1. Download ecephys_sessions.csv as sessions.csv and gzip units.csv as units.csv.gz from the public [session metadata](https://visual-behavior-neuropixels-data.s3.us-west-2.amazonaws.com/visual-behavior-neuropixels/project_metadata/ecephys_sessions.csv) and [unit metadata](https://visual-behavior-neuropixels-data.s3.us-west-2.amazonaws.com/visual-behavior-neuropixels/project_metadata/units.csv). Uncompressed SHA256 respectively a82b94ad52d7403fe9a84aa2e35a5e02a1a78c9ec80107fde265045e6e611738 and 819fbc6a1067e28d13edefe3eb3c1b4e8bbafcc7311918e2869c58426b2e3552. Verify [session IDs and ETags](vb_coverage382.tsv) against the release. The reader checks unchanged ETags during each range read. ETags are object version checks, not whole-file digests. Network byte counts can vary with HDF5 versions and are operational only.

```bash
export OPENBLAS_NUM_THREADS=1
mkdir -p "$Q/folds" "$Q/subsamples"
python3 vb382.py batch "$Q"
python3 vb_read382.py "$Q" "$OUT"
python3 vb_compare382.py "$OUT" "$OUT"
python3 history382.py "$Q" "$OUT"
for i in {1..17}; do python3 decode382.py "$Q" "$Q/folds" "$i"; done
python3 decode382.py "$Q" "$Q/folds" "$OUT"
python3 null382.py "$Q" "$OUT"
for i in {0..1900..100}; do python3 budget382.py "$Q" "$Q/subsamples" "$i" "$((i+100))"; done
python3 budget382.py "$Q/subsamples" "$OUT"
```

The published summaries permit vb_compare382.py and history382.compare to be checked offline. Decoding and thinning use local extracts of public spikes. Accuracy compares two periods from each mouse. Trials can overlap in neighboring images and share visual history. Intervals describe animal resampling, with no adjustment for multiple outcomes. Label permutations preserve matches and blocks but remove temporal dependencies, so serve as a reference only.

## Definitions

- Select the eligible sequence in the active block, require identical image and omission arrays during replay. Exclude changes near an omission by requiring identical images on both sides for two presentations each way. Use sorted event order and prefer the closest earlier repeat count, then proximity in time, when matching to uninterrupted sequences without replacement. Positions −1, 0, 1, 2 are the image before, scheduled event, next image and second following. Record nominal times as provided. No photodiode correction for the omitted event. A longer interval without a new image can change adaptation and expectation.
- [Counts](vb_hits382.tsv) include one opportunity per unit and matched event within a condition. [Rates](vb_compare382.tsv) compare ordinary minus omission, with no deduction of an estimated spontaneous firing rate from an individual spike. Only equal-width probabilities are reported. For count windows of different widths the reference count is scaled linearly assuming stationary background. [Within-pair counts](history382.tsv) and [summaries](paired382.tsv) instead use omission minus ordinary. Restrict on two pre-event counts in disjoint 80 ms windows, not the exact time of the last spike.
- [Decoding totals](decode382.tsv), [accuracy](accuracy382.tsv), [permutations](null382.tsv) and [matched count](budget382.tsv) use gap minus ordinary for change. Index 1 is −80 to 0 ms, 3 is 40–120, 4 is 120–200, 5 is 200–280. Each centroid uses only the remaining blocks with edge buffers. Classes are eight familiar images. At a missing image, accuracy refers to the identity of its neighbors. The nearest-centroid rule tests readout of identity on withheld presentations of those same images. No prediction of a new visual class or a held-out animal.
