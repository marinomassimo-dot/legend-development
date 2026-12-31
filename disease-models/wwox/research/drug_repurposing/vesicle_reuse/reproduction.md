# Reproduction and limits

Run in a disposable copy of this directory in the same checkout layout. Commands write derived tables. No operation here changes underlying observations. Python 3.12, NumPy, SciPy with HiGHS and GNU C++17 are used. Set OPENBLAS_NUM_THREADS and OMP_NUM_THREADS to 1. The input paths below are absolute. Keep calculations from different code versions in separate cache directories. The listed commands are for reconstruction from known public inputs, without a network harvester for the whole archive.

## Functional and transcript evidence

* ROOT has the public GEO mirrors under files, including GSE158681, GSE158682, GSE156243 and the Ensembl release 92 annotation. Check names and SHA256 in [supply_sources.tsv](supply_sources.tsv). VGT is the public [loading study](../vesicle_loading/README.md) cache with nuclear.npz and mosaic/. PREV is the [mode study](../vesicle_modes/reproduction.md) cache (including public mosaic vectors). The human organoid observations use public experimental cultures only. The biological units and overlap differ across datasets. See [VR4](VR4.md), [VR6](VR6.md), [VR16](VR16.md) and [VR18](VR18.md).
* CACHE is a local scratch directory holding the public xlsx files named in [transporter sources](source_books.tsv) and [physiology sources](doc2_sources.tsv). Verify their hashes against those files. For the added mosaic vectors, [adaptor inputs](adaptor_inputs.tsv) links exact ranges and hashes. The upstream public inputs may change, and network availability is independent of replay. Use the same mapped caches as the previous analysis. No private data are inputs.
* THIOL is the [assembly study](../vesicle_thiol/reproduction.md) cache with modes.xlsx. The four lists come from pre-exposure completed intervals of one source. They are alternative empirical clocks. Repeated simulation seeds test numerical stability. Neither adds biological replicates.

~~~bash
python3 source.py "$CACHE"
python3 surface.py "$CACHE"
python3 doc2.py "$CACHE"
python3 adaptor_inputs.py "$CACHE" "$VGT/mosaic" "$PREV"
python3 adaptor.py "$CACHE" "$PREV" "$VGT"
python3 supply.py "$ROOT/files"
python3 counterparts.py "$ROOT/files"
python3 syt_overlap.py "$VGT"
python3 sv2a.py "$PREV"
python3 sv_breakdown.py "$PREV"
python3 sv_held.py "$PREV" "$VGT"
python3 timed.py
python3 portfolio.py
~~~

## Simulations and numerical controls

[First reuse](VR1.md) uses earlier selected configurations. [Scope](scope.md), [feasibility](affine.md), [history](history.md), [timing](moments.md), [synchrony](synchrony.md), [heterogeneity](heterogeneity.md), [separation](separable.md) and [priority](priority.md) define distinct follow-ups. For the slower computations the runners check per-block signatures against code, data and settings. Reuse an interrupted cache only with the same version. The history build includes the paired clock with a renamed unused entry point. The compiler warning for that unused function and SciPy's notice that the one-thread setting is passed to HiGHS have no bearing on the computed values. Exact last digits and LP optima in ties may vary with solver versions.

~~~bash
python3 prepare.py "$THIOL/modes.xlsx" "$CACHE/inputs"
g++ -O3 -std=c++17 first.cpp -o "$CACHE/first"
"$CACHE/first" "$CACHE/inputs" 262144 912809 > first.tsv
python3 first_check.py
for mode in original coat mix both
do
  for stage in paired_run paired_summary gate boundary
  do
    python3 "$stage.py" "$CACHE" "$mode" 131072 520176
  done
done
for mode in mix both
do
  python3 affine.py "$CACHE" 131072 520176 "$mode"
  python3 margins.py "$CACHE" 131072 520176 "$mode"
done
for stage in history_run policy joint simple uniform
do
  python3 "$stage.py" "$CACHE" 65536
done
python3 moments.py "$CACHE" 65536 compute
python3 moments.py "$CACHE" 65536 analyse
for stage in synchrony sync_timing heterogeneity frontier separable priority early preserve variability preserve_time fixed matched
do
  python3 "$stage.py" "$CACHE" 32768
done
python3 reverse.py "$CACHE"
python3 display.py
python3 verify.py
~~~

Original outcomes are the exported values in the articles and public source files. Normalized cargo, hypothetical rule fits, interval envelopes and decision thresholds belong to LEGEND. A fulfilled command in the simulation is an available vesicle opportunity. It does not guarantee a spike, adequate calcium, transmitter release or inhibition of a postsynaptic spike.

[Isolated pause change](preserve.md), [variable availability](variability.md) and [held numerical histories](fixed.md) are downstream sensitivity tests. Each temporary runner inserts the specified change into the same clock, writes code and signatures only in CACHE and checks them when recovering. Study IDs and licenses are those of the original providers. The analytical summaries and scenario choices are credited to LEGEND SCI_CODEX.
