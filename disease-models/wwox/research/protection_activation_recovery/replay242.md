# Replay 242

[Entry](plan242.md) · [Results](state242.md). Public research. The Atlas lookup at the start of this window did not establish the latest local evidence. Follow the [local comparison](recovery241.md) and its source records. Same GEO families as cycle 241. Targeted results, captions and methods only, with abstract-only items labeled in the note. No full-paper claim.

Run in a complete checkout with Python 3.11 and NumPy. Use the same public pinned inputs as [241](replay241.md) for the two GEO families. Fetch the [original workbook](https://pmc-oa-opendata.s3.amazonaws.com/PMC7545092.1/41467_2020_18756_MOESM4_ESM.xlsx) accompanying [Theparambil et al.](https://doi.org/10.1038/s41467-020-18756-3) under its public license. Pass its path as the first argument of the second script. Only derived summaries are redistributed.

```bash
P=disease-models/wwox/research/protection_activation_recovery
O=$(mktemp -d)
python3 "$P/ion242.py" "$O"
python3 "$P/ph242.py" "$WORKBOOK" "$O"
for f in ion242 region242 ph242 reporter242; do cmp "$P/$f.tsv" "$O/$f.tsv"; done
```

- Pooled P17 profiles use the original and alternative markers as in [241](glial241.py), including the oligodendrocyte and vascular exclusions. Each shared stratum contributes the smaller count to both means. Weight individual UMI-per-million values. No ratios per cell. Totals report unweighted UMI in shared bins. Identity matching on detection can bias comparisons. P47T bulk ratios compare means of within-tag log ratios without offsets.
- Fig. 7f uses B–O for induced reduction and P–V for oil. The plotted stimulation is approximately 10–30 seconds. Intervals exclude the right endpoint. Center each trace before averaging the window. Fig. 7g uses B/D/F versus C/E/G and assumes alignment by the animal row within each arm for power overlap only. No subject linkage across sheets. No adjustment for treatment-induced changes in activity. The figure reports 3 Hz stimulation. A 1 Hz search stimulus is mentioned in electrode placement. Peak and integral are the deposited values, with sign. No use of repeated time points as independent animals.
- Reporter illustration assumes fluorescence proportional to deprotonated fraction, no pH-dependent affinity change, zero background and fixed free or bound endpoint. The observation came from a different preparation. No kinetic constant is inferred.
- Analysis by Strategy Lead. A separate public reader checked ion channel alternatives. A reader using the Blind Reviewer method saw the abbreviated RNA table with targets encoded A–D and without our interpretation or prior publications. The reader declined a selective mechanistic call before any reveal. A separate Galeno 2.0 method reader checked delivery plausibility. These are checks on interpretation and share evidence with the lead. No result is attributed to a registered specialist session.
