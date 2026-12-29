# Cycle 241 replay and evidence boundaries

[Decision record](recovery241.md) · [Initial plan](plan241.md). Independent reproduction of selected public tables and recording summaries. Article coverage limited to the results, methods or captions cited in the record. The KCNQ disconnection paper was used at abstract level. No new full-paper claim. The map query for `finding:par-co240` returned no entry at 2cd4d2b26. The [cycle 240 file](shared240.md) and its pinned readers supplied the missing context. Read a graph connection as navigation.

## Inputs and run

Use the repository root with Python 3.11+, NumPy and h5py. The GEO comparison uses the [existing file list and SHA256](../drug_repurposing/redox_lipid_recovery_20261225/inputs.tsv) and the [pinned P47T matrix](variant178.py). Place the publicly deposited files in the locations listed there. The shared GEO reader validates all its inputs even though only the hippocampal nuclear counts and features enter the P17 computation.

Use the original [Hardy et al. S1 Data](https://doi.org/10.1371/journal.pbio.3002075.s001), CC BY, as `S1.xlsx` in a cache folder. Obtain `Indiv_organoids.zip` from [Itatani and Zavaglia](https://doi.org/10.5281/zenodo.22755004), CC BY 4.0, in that folder. SHA256 is checked by [cx241.py](cx241.py) and [neuro210.py](neuro210.py) with [210.sha256](210.sha256). Only the spike-time archive from the latter pair is required. No publisher code is run.

```bash
P=disease-models/wwox/research/protection_activation_recovery
O=$(mktemp -d)
python3 "$P/glial241.py" "$O"
python3 "$P/within241.py" "$O"
python3 "$P/balance241.py" "$O"
python3 "$P/cx241.py" "$CACHE/S1.xlsx" "$O"
python3 "$P/recruit241.py" "$CACHE" "$O"
for table in "$O"/*241.tsv
do
  diff -q "$table" "$P/$(basename "$table")"
done
```

Floating point last digits may vary by platform. Numeric summaries use the same unit order as the input tables.

## Estimands

- [glial241.py](glial241.py) uses the geometric mean of within-library adult RNA contrasts and omits complete tags. For the juvenile comparison [glia176.py](glia176.py) supplies identity markers. Swap only the astrocyte gate for Sox9, Glul, Aldoc and Fgfr3 in the second panel. Require two or three markers with no competing panel meeting the same threshold. Optionally exclude any detected excitatory or inhibitory identity marker. Match on one, five or ten pooled depth bins. Each bin gets the smaller group size as its weight. Ratio of means of nuclear UMI per million, followed by mutant/control. No pseudocounts. The sensitivity grid reuses the same pools.
- [within241.py](within241.py) and [balance241.py](balance241.py) are post hoc. Detection codes 0, 1, 2 and 3 indicate neither, Gja1 alone, Gjb6 alone and both. In the first analysis compare codes within each genotype. In the second balance the four categories jointly with depth across genotypes. Compare with simple restriction to bins present on both sides. Exchange the two gene pairs as a sensitivity check. Read only the non-matching pair as the outcome.
- [cx241.py](cx241.py) reads numeric fields in the authors' workbook. Fig2 C54:D64. Fig3 D8:J12 and L8:S12. Fig6 D21:K25 and M21:V25. Fig6 AHP C7:F15 and miniature frequency AS8:AV13. For two groups the contrast is second minus first. For four groups it is the drug increment under Cx30 gain minus the drug increment under GFP. Use all supplied numeric cells per step, including the column labelled GFPcre in the miniature panel as the caption's treated GFP comparator with uncertain labelling. No imputed values. Input curves average within a column before averaging columns. Column omission and paired endpoint spans assume columns track the same slice. No animal linkage is available. The blank and ambiguous cells in the Fig6 plasticity series were not used.
- [recruit241.py](recruit241.py) uses each electrode in turn as time reference. After 200 ms silence on that electrode count other-electrode events within 100 ms. Of 97,700 reference windows, 45,234 had no other spike, 27,451 had 2–20 and 25,456 contributed to within-count comparisons. Compare every unequal-participation pair within one reference and exact count. Weight each pair equally within a recording. The contribution of a window equals the number of narrower windows minus the number of broader windows times its readout, divided by total comparable pairs, with the subtraction performed before multiplication. The separate next window is 100–200 ms after the reference. Repeat with equal stratum or reference weights, different early cutoffs and after dropping near-synchronous events and rematching counts. Reverse time as a sensitivity check with different eligible anchors. These overlapping contrasts are descriptive. No spike or channel is an independent biological replicate.

## Independence

The two GEO models, the hippocampal Cx30 intervention and the organoid archive answer different questions. No pooled effect across them is defined. The 40 identical baseline values in two panels contribute one comparator. The human CSF observation and culture result use different species, samples, matrices and endpoints. All combination decisions concern comparative research value.
