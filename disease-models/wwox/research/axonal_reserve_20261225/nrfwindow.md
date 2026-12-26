# Which cell responds, and at which developmental stage?

26 December 2026 · WOREE research · Review 6 · [Prior sulforaphane analysis](sfn.md) · [Decision history](../resilience_combinations/README.md)

**Decision.** Separate short astrocyte conditioning from sustained neuronal NRF2 activation. Challenge the assumption that a stronger antioxidant signature guarantees a larger usable energy reserve. Keep the two sulforaphane combinations in research, with a maturation and output check before interpreting less excitation as protection. The public Atlas entry on NRF2 led back to the competing uses of NADPH. The comparisons below revisit the original data. No intervention here establishes benefit in WOREE.

## Three different timescales

**Cell identity.** In cortical cultures, tBHQ and Keap1 loss failed to elicit the tested Hmox1, Srxn1 and xCT responses in neurons. A mixture containing only 10% astrocytes responded strongly ([PMID 25967870](https://pmc.ncbi.nlm.nih.gov/articles/PMC4441249/), Fig. 1e–i). A mixed preparation can give a misleading impression of neuronal induction. In embryonic mouse single-cell references, basal Nfe2l2 declined across the precursor, neuroblast and neuron classes ([PMID 37544245](https://pmc.ncbi.nlm.nih.gov/articles/PMC10428127/), Fig. 3). Class comparisons cannot determine inducibility.

**Timing matters.** Forced neuronal Nrf2 expression during days 4–7 in vitro impaired branching and approximately halved the AMPAR/NMDAR current ratio. Starting the three-day expression period at day 14 yielded no detected change in AMPAR current or capacitance ([PMID 25967870](https://pmc.ncbi.nlm.nih.gov/articles/PMC4441249/), Fig. 4b–n, Supplementary Fig. 3e,h as discussed in Results). The early-to-late continuous exposure and the late-only exposure must be distinguished. Genetic overexpression cannot predict a child's response to sulforaphane.

**Acute energetic counterexample.** In 12-day-old rats with provoked status epilepticus, sulforaphane pretreatment produced no detectable separation in cortical PCr, ATP, glycogen, glucose or lactate at 30 minutes. Only ten animals in total were used for that assay. Glucose tracer uptake improved later, with the same nine animals at day one and week three. No detectable seizure severity benefit was reported ([PMID 35370554](https://pmc.ncbi.nlm.nih.gov/articles/PMC8965559/), energy methods, Figs. 5–6 and Supplementary Fig. 1). The previously noted complex I benefit ([PMID 36598650](https://pmc.ncbi.nlm.nih.gov/articles/PMC9984354/), Fig. 3B) concerns a closely related model. No independence of animals across reports assumed. A single time point cannot resolve PCr refill.

**Persistence warning.** Sustained astrocytic Nrf2 in an adult mouse demyelination model impaired the cholesterol response and remyelination. Oligodendrocyte loss appeared in lesions, without a corresponding deficit detected in unlesioned controls ([PMID 37291151](https://pmc.ncbi.nlm.nih.gov/articles/PMC10250470/), Fig. 3d–o). Developmental myelination in WWOX loss remains a separate question.

## Independent human references without WWOX perturbation

**Spheroid contrasts.** [GSE99951](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE99951), PMID 28817799. Among 22 bulk files we compared approximate age windows within the same line. Ratios of median FPKM in HepaCAM-enriched versus Thy1-enriched samples were as follows.

| Day window | Libraries | NFE2L2 | SLC7A11 | PGD |
|---|---|---|---|---|
| 90–110 | 2 vs 1 | 3.69 | 28.42 | 0.927 |
| 150–180 | 1 vs 2 | 3.79 | 19.14 | 0.676 |
| 220–300 | 2 vs 1 | 6.89 | 47.75 | 1.014 |

In the same line, late versus early HepaCAM profiles (four vs four) gave NFE2L2 1.116, NQO1 2.241, GCLM 1.397 and PGD 0.546. Strong enrichment of xCT alongside NRF2 does not require corresponding PGD enrichment. The windows are approximate, isolated populations are enriched rather than pure and temporal samples do not establish donor replication.

**Human direction challenge.** [GSE118697](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE118697), PMID 36202854. We used the four unmerged H9 libraries, two per age. In GAD-enriched and VGLUT-enriched profiles respectively, month 1 divided by month 5 was 0.218 and 0.381 for NFE2L2, yet 1.773 and 1.849 for PGD. Common support was 188 and 79 per library after matching depth and marker detection. This compares two stages within neuronal gates, distinct from comparing progenitors with differentiated cells. Neither age is a proxy for the mature human brain.

**Mixture sensitivity.** Removing profiles with at least two of six glial or two of five precursor markers kept NFE2L2 at 0.187 and 0.423 and PGD at 1.726 and 1.685. Support fell to 51 and 48 per library. Requiring at least three neuronal markers and no detected glial marker left only 7 and 16. The VGLUT PGD contrast then collapsed to 0.933. Large FOS and HSPA1A shifts in opposite directions leave stress and handling as alternatives. Age and library preparation cannot be disentangled. No cell-level significance tests or longitudinal inference.

## What transfers to WWOX?

**Bulk denominator check.** [GSE156243](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), PMID 34268881. Four KO and two WT organoid libraries, one background. NFE2L2 KO/WT geometric CPM ratio 0.753 (single omissions 0.710–0.798) becomes 1.082 relative to the geometric mean of SYN1, SNAP25, SYT1 and MAP2. SLC7A11 shifts from 0.632 to 0.909. This sensitivity check cannot correct for missing cell labels.

**Mouse clue.** [GSE158684](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158684), PMID 33914858. P17 neuronal Wwox deletion, one hippocampal pool per genotype. In astrocyte-enriched profiles matched by depth and marker pattern, KO/control Nfe2l2 was 0.482 (47 and 22 supported UMIs in control and KO) and Slc7a11 0.391 (433 and 179). Pgd at 1.710 rests on only 8 and 12 UMIs. Nqo1 is unusable at 1 and 3. Excitatory Pgd ranged from 0.850 to 0.917. A shift in the surrounding glia after neuronal loss deserves a cell-state challenge before assigning an astrocyte defect.

## Decision that can change

**Two clocks.** With glucose present, compare brief glial conditioning and sustained exposure against matched controls at early and later stages. Resolve neuronal and glial NRF2 activity, new GSH, extracellular glutamate, NADPH recovery, PCr refill and the next absolute evoked response. Preserve initial recruitment and actual delivered work. Later check dendritic maturation and inhibitory output. A lower response caused by delayed maturation fails. If glia alone restore redox recovery without improving ATP or repeat function, keep pyruvate as a separate metabolic comparator. Test NAC plus sulforaphane against both singles only with a cysteine-use readout. Neither pair has passed this WWOX comparison.

## Reproduction and scope

Targeted primary passages and figures, with dataset reanalysis. Use the [existing cache](pgd.md) and [H9 checksums](h9.sha256). D is this directory, OUT an empty output directory and CACHE a local directory for the 22 GEO files and series metadata. In the replay directory run

```sh
python3 -B "$D/nrfwindow_fetch.py" "$CACHE" > "$OUT/input.sha256"
diff "$D/nrfwindow.sha256" "$OUT/input.sha256"
python3 -B "$D/nrfwindow.py" "$CACHE" age "$OUT"
python3 -B "$D/nrfwindow_check.py" age "$OUT"
```

[Glial reference](nrfwindow_glia.tsv) · [Age and library support](nrfwindow_h9.tsv) · [Exclusion sensitivity](nrfwindow_check.tsv) · [WWOX transfer](nrfwindow_transfer.tsv). The [age reader](stage.py) matches common depth deciles and detection of GAD1, GAD2, DCX or SOX11, SNAP25 and MAP2 across all four libraries. GAD and VGLUT double calls excluded. The [WWOX reader](redox_fork.py) reuses the same prior public samples. All ratios descriptive. Derived analyses on shared material count once.
