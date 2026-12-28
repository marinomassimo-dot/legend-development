# Calcium recovery can diverge from receptor recovery

Cycle 98 · [Starting evidence](ig1.md) · [Paired combination reviews](../resilience_combinations/README.md) · Research only

**Decision.** Add a second question to the Baylor comparison. If a restored spike reaches the terminal, is inhibition arriving in the useful time window? Test calcium clearance separately in the sending terminal and the receiving cell. A change in the long neuroplastin isoform may have a different consequence on each side.

**Starting point.** Cycle 97 separated the neuroplastin Ig1 cassette from total Nptn RNA. We then looked for another developmental cassette affecting calcium pumps and asked what would persist if Np55 compensated for Np65. A free comparison and a second Explore First 3.5 reading with Keplero, SCI_CODEX and Galeno led to four checks. The calcium cassette and its background filters were identified after exploration. They need validation in new samples. Only targeted results, abstract passages, legends and public tables were used.

## 1 · An alternative end of the calcium pump

**Atp2b3.** A 154-nt cassette at GRCm38 X:73559864–73560017 changes the predicted C terminus. The included RNA is longer but encodes a shorter protein (1,173 vs 1,220 aa). Its annotated path is consistent with the C-site a form of PMCA3. The skipped form is b-like. A third annotated product with another terminal exon encodes 1,144 aa. In release 92, 226, 72 and 183 ideal 75-nt windows respectively are unique among the three cDNAs. These counts do not measure actual read assignment. [Coding check](pump_coding.tsv).

**P17 screen.** We re-read [GSE158682](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158682) and [GSE158681](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE158681). The group mean of each library's included TPM divided by included plus skipped TPM is shown below. [By library](pump_libraries.tsv) · [Contrasts](pump_shift.tsv).

| Tissue, same study | Control → loss | Difference in points | Single-library omission range | Absolute allocation tail |
|---|---:|---:|---:|---:|
| S cortex, 4/3 | 72.25 → 49.68% | −22.57 | −35.91 to −11.15 | 4/35 |
| S hippocampus, 2/3 | 76.46 → 45.98% | −30.48 | −37.00 to −22.24 | 2/10 |
| N hippocampus, 2/2 | 82.12 → 66.71% | −15.41 | −22.55 to −8.26 | 2/6 |
| Constitutive loss hippocampus | 78.57 → 66.49% | −12.08 | −23.07 to −1.09 | 4/10 |

**Reciprocal changes.** Included mean TPM fell from 20.54 to 11.56 in S cortex and 28.59 to 13.78 in S hippocampus. Skipped mean TPM rose from 7.89 to 10.56 and 8.47 to 15.37. Including the third annotated end in the denominator left differences of −20.47 and −25.07 points. Competition for shared reads can generate anticorrelated estimates. The allocation tails are exploratory and assume exchangeability. The available P17 metadata did not establish sex matching. Variable Y-marker signals and zero Xist in the input table are insufficient to assign sex. Control sex and cell type prospectively, particularly for an X-linked gene.

**Countercheck.** Among 907 matched coding cassette events measurable in both S regions, Atp2b3 and Hdac7 met both observed decreases. Of 301 events with at least 10 combined TPM in every library only Atp2b3 met those exact cutoffs. That apparent uniqueness is fragile. Iqsec2 changed by −23.73 and −28.99 points, missing one cutoff by about 1.49 points. These are exploratory ranks with post hoc thresholds. Neither a statistical discovery claim nor independent replication follows. The normal cortical Atp2b3 reference increases by 12.20 points from P7 to P15 [developmental Dataset 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC5989265/). This leaves maturation and cellular composition open. [Background](pump_background.tsv).

**Functional counterexample.** In HeLa cells, wild-type PMCA3a and 3b each reduced a calcium transient. During store-operated entry the peak was 1.48 and 1.65 µM respectively versus 2.00 in controls [PMID 22912398, Fig 4](https://pmc.ncbi.nlm.nih.gov/articles/PMC3437887/). The paper studied a distinct pump mutation. No direct comparison here establishes that a switch to the b form impairs a neuron. Measure protein at the membrane, localized extrusion and repeated activity before trying to reverse this change.

## 2 · P47T in the parietal cortex

**Direct check.** Reuse the first six million read-one sequences of the first technical run per library from [GSE215425](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE215425). All ten prefixes, 60 million reads, match the cycle 97 hashes and Nptn counts. A second set was incomplete after interrupted transfers and excluded in full. In release 92 cDNA the two inclusion signatures only hit the included reference and the skip signature only hit the b-like reference. [Counts](pump_reads.tsv) · [Sensitivity](pump_junctions.tsv).

**Sparse signal.** Atp2b3 inclusion in adult cortex averaged 77.45% vs 74.77% after equal weighting of the sexes, five WT vs five P47T. The difference of −2.68 points changed sign across single omissions (−15.18 to +9.82) and across boundaries (−7.60 vs +4.76). There were just seven skip hits per group, and 86/100 sex-constrained assignments were at least as extreme. The mean of the two inclusion counts across boundaries was 20.5 vs 22.5 when summed over libraries. These observations cannot establish preservation, equivalence or a difference from P17. The raw P17 junctions remain unavailable.

**Different questions.** The public [WWOX intron 8 check](../intron8_20261227/README.md) detected distal WWOX splice junctions in organoids with exon 1 disruption. Residual distal transcription, functional WWOX protein and cassette selection in another gene are separate questions. Do not infer direct regulation of Atp2b3 from a junction within WWOX.

**Total RNA.** Against the geometric mean of SYN1, SNAP25, SYT1 and MAP2, ATP2B3 is 0.748 of control in S cortex and 0.951 in adult P47T cortex. Relative to SLC17A7, CAMK2A and SATB2 the corresponding ratios are 0.861 and 0.974. S hippocampus changes from 0.874 to 1.342 when changing denominators. In [human organoids](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE156243), both references give ratios above one (1.549 and 1.241, one line). No conserved total deficit or estimate of human splice selection follows. [Panel](pump_panel.tsv).

## 3 · Could the short neuroplastin compensate selectively?

**Compensation.** In stimulated mouse dendrites the 90% decay time decreased with Np65 expression (1,724 to 1,359 ms) and in a separate Np55 comparison (2,034 to 1,123 ms). The controls differ. Neither arm shows that endogenous Np55 rescues Wwox loss [PMID 42387534, Fig 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13321906/). In contrast, Np55 did not prevent the evoked inhibitory deficit in the Nptn deletion comparison [PMID 43099216, Fig 5](https://pmc.ncbi.nlm.nih.gov/articles/PMC13812217/). Test the two outcomes in the same cells before invoking branch-specific compensation.

**Partners.** Basigin upregulation only partially offsets neuroplastin loss. Reducing both in cultured cortical neurons left about 9% of PMCA protein and slowed calcium clearance [PMID 29056295, Figs 4–6 and 8](https://pubmed.ncbi.nlm.nih.gov/29056295/). BSG ratios of 0.951 and 1.094 in S cortex against the two references do not establish compensation. Check BSG, Np55, Np65 and PMCA at the surface at equal calcium entry. The result with complete Nptn loss does not predict the result with altered Ig1 use.

**Timing.** In cerebellum, PMCA2 loss increased spontaneous inhibition onto Purkinje cells with changes in circuit anatomy and firing [PMID 23568408, abstract](https://pubmed.ncbi.nlm.nih.gov/23568408/). In rat CA3, acute pump inhibition shortened mean miniature excitatory event intervals from 635 to 396 ms with no clear parallel inhibitory change (271 to 228 ms, p=0.27) [PMID 17170045, Figs 3–4](https://pmc.ncbi.nlm.nih.gov/articles/PMC2075377/). PMCA2 is distinct from PMCA3. Region, chronic adaptation and excitation could reverse the interpretation.

**Delayed inhibition.** In fast-spiking interneuron to pyramidal pairs, a strong train with asynchronous release reduced spike reliability in the next 200 ms from 88.4 to 18.9%, followed by recovery to 91.9% in the subsequent control (n=4) [PMID 20927409, Fig 8](https://doi.org/10.1371/journal.pbio.1000492.g008). This experiment did not manipulate PMCA. A temporal mismatch predicts poor early inhibition during the train and excessive late suppression after it. Another explanation is reduced recruitment throughout [Baylor AES 1.019](https://aesnet.org/abstractslisting/cellular-and-circuit-dysfunction-driving-targeted-therapy-in-wwox-epilepsy).

## 4 · Which energy comparison earns a place?

**Local fuel.** In cerebellar granule neurons, inhibiting glycolysis prolonged calcium half-decay by 65 ± 15% (eight fields). Adding lactate left a 73 ± 17% increase (five fields) [PMID 20510449, Figs 2–3](https://pmc.ncbi.nlm.nih.gov/articles/PMC2900537/). The study did not compare creatine with pyruvate. Under high potassium and hypoxia, guinea-pig hippocampal synaptic layers lost ATP while whole-slice ATP remained stable. Creatine preloading raised local phosphocreatine approximately fourfold and delayed evoked failure [PMID 6286944, abstract](https://pubmed.ncbi.nlm.nih.gov/6286944/). This supports local measurement. Delayed failure does not establish faster recovery.

**Decision.** With comparable starting responses, actual axonal spikes and calcium input, separate ATP near the membrane, surface pumps, calcium decay, time-locked inhibitory charge, delayed charge and the next correct output. If local ATP recovers while calcium stays high, test pump capacity before adding fuel. If Np55 restores calcium handling while direct GABA responses remain weak, prioritize the recipient. If arrival, release and GABA response recover but inhibition becomes ineffective, measure the native chloride gradient. Count failed responses.

**Compounds.** Compare creatine preloading and pyruvate with glucose retained. Only if a local energy defect remains does testing their combination against both singles address it. Keep nicotinamide pairs conditional on a separate NAD limitation. An intervention that increases late inhibition while worsening timely output fails. No new joint brain delivery or pediatric efficacy evidence supports reranking.

## Reproduction and follow-up

Use the [cycle 97 inputs, acquisition limitations and replay](ig1.md) and original [P17 study](https://pubmed.ncbi.nlm.nih.gov/33914858/). From this directory use Python 3 and NumPy. The first command checks the supplied event panel and deposited RNA matrices against reference structure. The second uses the supplied count tables. The last two commands optionally rebuild them from the same public read prefixes in a new directory. Check both the hashes and Nptn counts against the first technical set. The two measurements use the same material.

```sh
python3 -B pump.py "$CACHE" "$OUT"
python3 -B compare_junctions.py . "$OUT" --pump
python3 -B junctions.py "$CACHE" "$OUT" --pump --verify --fetch
python3 -B compare_junctions.py "$OUT" "$OUT" --pump
```

**Next questions.** Does the Iqsec2 event affect the encoded product? Do the X-linked shifts survive a comparison with other X-linked events? Can altered excitatory receptor traffic change recruitment of inhibition? Can preferentially reducing excitation also impair the next useful response?
