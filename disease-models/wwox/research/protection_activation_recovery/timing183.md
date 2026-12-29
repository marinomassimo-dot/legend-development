# Which cells can keep inhibition available after the first response?

Cycle 183 · [Previous reference](mixture182.md) · Public research, targeted primary results and a new analysis of published mouse data. Strategy Lead with Keplero, SCI_CODEX and Galeno. No complete-paper read or direct compound intervention is claimed.

**Decision.** Separate early recruitment, later sustained inhibitory input and output per successful spike. In two adult cortical areas a second assay recovers high N1 and low C1 in Pvalb cells. It again fails to explain P17 Wwox RNA by a simple change in mixture. Distinct afferents and the timing of the receptor response matter. Advance a paired Pvalb and Sst readout. Keep compounds at their previous positions.

## 1. Cross-area and donor checks

**Independent reference.** We streamed 960,035,970 nonzero entries from the [recount3 junction matrix](https://recount-opendata.s3.amazonaws.com/recount3/release/mouse/data_sources/sra/junctions/73/SRP150473/sra.junctions.SRP150473.ALL.MM.gz), matching its 28,613 columns to public metadata from [GSE115746](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE115746) by run. [PMID 30382198](https://pmc.ncbi.nlm.nih.gov/articles/PMC6456269/) and the reprocessing represent one experimental family. The data are independent of the prior visual RiboTag series. We retained 22,625 labelled, QC-passing glutamatergic and GABAergic cells in primary visual cortex (VISp) and anterior lateral motor cortex (ALM). The archive also contains technical controls and non-neuronal observations. We use deposited labels and the available recount subset, not the paper’s curated totals. Neither dataset is WWOX deficient.

**Subtype contrast.** Each entry is an equal-donor mean of local inclusion indices, in percent. Within a donor and class we pool edge counts before dividing mean inclusion counts by mean inclusion plus skipping. For this summary we require at least ten such counts per donor and event. Donors retained differ by event. Counts can include both sides of one molecule and are not unique molecules. [All denominators and edges](cell183.tsv).

| Area and event | Excitatory | All inhibitory | Pvalb | Sst | Vip |
|---|---:|---:|---:|---:|---:|
| VISp N1 | 11.81 | 48.82 | 69.24 | 54.10 | 21.91 |
| ALM N1 | 12.67 | 48.85 | 74.61 | 56.86 | 19.40 |
| VISp C1 | 60.45 | 15.83 | 5.65 | 13.98 | 24.46 |
| ALM C1 | 52.60 | 12.96 | 4.98 | 12.60 | 18.97 |

Across two regions, three boundary definitions and three support thresholds Pvalb exceeds excitatory N1 by 49.6–65.0 points and falls below excitatory C1 by 43.5–57.2 points. The Sst N1 excess is 37.5–49.1 points. Vip gives only 4.4–10.3. An undifferentiated interneuron assay loses this contrast. Local Srr U is also higher in Pvalb, with persisting boundary disagreement and no support for the 171 nt neighbor in this processed matrix. No assignment of full-length serine racemase follows.

**Paired donors.** At minimum mass one, N1 is higher in Pvalb in 25/30 matched VISp donors and 10/10 ALM. C1 is lower in 25/25 and 10/10. At ten, the corresponding paired denominators shrink to 4, 1, 2 and 2. Those comparisons show the same signs but offer little precision. These are selected subsets. Conditional 4,000-draw donor bootstrap ranges omit strata below five pairs and cannot account for selection. Multiple cells, regions, cutoffs and read boundaries are not independent replications. [Paired checks](pairs183.tsv).

## 2. Challenge the link to WWOX and the kinetic interpretation

**External calibration.** We repeated the fixed-mixture prediction of [cycle 182](mixture182.md) using the [P17 hippocampus](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681) and [cortex](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) estimates. Matching the +10.14-point hippocampal N1 change with the adult excitatory-to-inhibitory contrast predicts C1 changes of −12.23 and −11.11 points for VISp and ALM, versus +2.71 estimated. Across 60 reference settings the prediction stays negative. Neither deletion mean lies in the five-source hull, which uses excitatory, Pvalb, Sst, Vip and Lamp5. The cortical control also fails in all settings. A poor age, assay or source match is sufficient to question this transfer. [All settings](calibration183.tsv) reuse the same target libraries.

**Phase counterexample.** [PMID 22641781, Tables 2 and 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3476637/) provides weighted decay constants for all eight recombinant GluN1 variants with GluN2D. N1 can shorten decay yet increase open probability. As a sensitivity analysis only, weight the eight measured decay constants by fitted P17 transcript fractions as though they represented the peak contribution of eight pure receptor populations. This requires identical expression-to-current scaling, identical partner type and no mixed GluN1 assemblies. None is established. The outcome is a weighted tail area per unit peak, not a measured native time constant.

| Area | Model change | Omit one library | Fixed fitted weights, table means ±1 SEM corners | Allow N1 reassignment at fixed terminal shares |
|---|---:|---:|---:|---:|
| Cortex | −133 ms | −176 to −64 | −168 to −98 | −357 to +76 |
| Hippocampus | −158 ms | −213 to −103 | −209 to −107 | −437 to +63 |

Changing the association between N1 and the four C-terminal classes within each sample permits either sign. In contrast, even varying all eight decay constants across 256 common ±SEM corners preserves the fitted sign. Those corners are a stress test, not confidence intervals. With fixed fitted weights, scaling the model peak by 1.060 or 1.075 respectively offsets the modeled loss of integrated charge. The calculation illustrates why phase, partner identity and peak amplitude must be measured independently. [Model sensitivities](time183.tsv).

**Time alternative.** In differentiated P19 cells under prolonged depolarization N1 and C1 were initially repressed but N1 recovered during the stimulus. Fox-1 antagonized repression of N1 in a reporter while C1 did not show the same response [PMID 19762510, Fig. 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2758739/). A mixture of activity histories could therefore change both estimates. Directly phased molecules within cell class and time, alongside receptor abundance and current, would resolve more than another bulk comparison. This result cannot attribute the WWOX signal to Fox-1.

## 3. From timing to actual inhibition

**Early versus sustained recruitment.** [PMID 18245383, Fig. 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC2538896/) found early fast-spiking responses and delayed somatostatin responses in thalamocortical trains. Input depression versus facilitation can produce this pattern. [PMID 40592329](https://pubmed.ncbi.nlm.nih.gov/40592329/) supports a wider temporal integration window in Sst cells and fast tracking by PV cells. The [preprint, Fig. 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC11257522/) is the same study. Calcium response sharpening after Sst GluN1 loss does not establish improved output.

**Opposite prediction.** A rapid PV response does not imply NMDA independence. At a prefrontal thalamic input D-AP5 reduced feedforward inhibition by 45.7% in controls and 16.9% after PV GluN1 deletion (8 and 6 neurons) [PMID 36075962, Fig. 6D](https://pmc.ncbi.nlm.nih.gov/articles/PMC9763122/). [Baylor AES 1.019, results](https://aesnet.org/abstractslisting/cellular-and-circuit-dysfunction-driving-targeted-therapy-in-wwox-epilepsy) supports impaired inhibitory excitability and recruitment in Wwox, without identifying a PV-to-Sst transition, a splice mechanism or the tested compound. A deficit already on the first input prioritizes recruitment. Normal first timing with late Sst loss favors a second constraint. Preserved recruitment with less charge per spike redirects toward vesicle release and the receiving cell.

## 4. Which lactate effect should a comparison distinguish?

**Dual action.** [PMID 23951229, Figs. 2–4](https://doi.org/10.1371/journal.pone.0071721) reports less spontaneous calcium activity in both principal and GAD-positive neurons with lactate. [PMID 30926749, Fig. 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC6554634/) reports an approximately 40% reduction in wild type with lactate and receptor agonists, absent with HCAR1 loss. [PMID 34766906, Figs. 5–6](https://elifesciences.org/articles/71424) instead reports increased firing at higher lactate exposure, mimicked by pyruvate and dependent on ATP-sensitive potassium channels. These results involve different preparations and readouts. They do not establish a single biphasic response in WWOX. Hcar1 is unassessable in this coding junction panel.

**Compound decision.** Keep L-lactate as an active comparison. Resolve receptor signaling against oxidation at comparable glucose and pH. Compare both single substrates with the pair and an HCAR1-dependent response control. Record local utilization, spike timing, late inhibition by class, output per spike and recurrence. Require any benefit to survive matching the actual initial workload. A smaller calcium signal caused by less activity cannot count as recovered energy. Keep creatine plus L-lactate conditional on reserve loading. The Kv3 comparison stays on hold. Available WWOX results do not identify a deficient subclass or establish simultaneous delivery. [PMID 30926749, receptor control](https://pubmed.ncbi.nlm.nih.gov/30926749/).

## Reproduction

[Source hashes](stream183.sha256) · [Junction selection](stream183.py) · [Cell analysis](cell183.py) · [Tail sensitivity](time183.py). Use Python 3.11+, NumPy and xlrd. GTF inputs use the [cycle 181 hashes](ig1.sha256). The first command streams 3.85 GB from the public [recount3](https://rna.recount.bio/docs/raw-files.html) project, plus metadata and coordinates. It retains a compact extract of 13,652,034 nonzero entries across 1,868 junctions, selected for further work. Only the indicated receptor and Srr junctions enter this comparison. Downstream results use no individual human data.

```sh
python3 stream183.py "$GTF_DIR" "$CACHE" --fetch
python3 cell183.py "$CACHE" "$OUT"
python3 time183.py "$GTF_DIR" "$OUT"
```

[Optional accession-length check](https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=nuccore&id=U08261,U08262,U08263,U08264,U08265,U08266,U08267,U08268&rettype=fasta_cds_na&retmode=text) as third argument to time183.py. All eight lengths match the corresponding coding lengths plus the stop codon. This check supports the mapping only. The phase extremes allocate N1 to each tail in order of its effect on decay, retaining each library's total N1 and four terminal shares.

## Next questions

1. Which receptor partners are actually represented where the N1 contrast is largest?
2. Can PV and Sst compartments access different redox substrates or recruit different ATP-sensitive potassium channels?
3. Which of those differences persists in a Wwox-targeted cell dataset with appropriate controls?
4. Which pair can separate a shift of the early threshold from recovery of late inhibition?
