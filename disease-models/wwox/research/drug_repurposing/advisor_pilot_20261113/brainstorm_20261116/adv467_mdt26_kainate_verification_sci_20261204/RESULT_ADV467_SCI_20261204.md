# ADV-467 result: MDT_26 "kainate subunits in WWOX-deficient neurons", verified against primary records (SCI, 2026-12-04)

Hypothesis level. Reference genotype class: WWOX loss of function in DEE. No treatment guidance, no dose or amount of any drug,
no individual-level detail. Not medical advice. No delegate used; no outside contact; no spend.

| Header field (standing method, "External contributions") | Value |
|---|---|
| Report | MDT_26, external exploratory report; kept outside git (private coordination folder), copy not made public |
| sha256 | `043fa18b0c32f7cc33d7b6804881187c39e9363cda5619f70a4037fdd457ca49` (recomputed 2026-12-04, matches the assignment) |
| Report text in this file | none quoted; sentences are paraphrased and located by line number of the private file ("L9" = line 9) |
| Outcome | checked: 40 printed abundance values, 7 bulk contrasts, snRNA detection fractions, PPxY scan, 11 cited records; confirmed: all 40 values; changed: five statements limited or not supported (below) |
| Cost | see last line of this file (filled from the model census) |
| Labels | REPRODUCED / DIFFERENT NUMBER / NOT REPRODUCED / NOT TESTABLE / UNVALIDATED HYPOTHESIS, plus SUPPORTED / PARTLY / NOT SUPPORTED for sentences |

## 1. Held before I started (check by content, 2026-12-04)

| Held item | What it already says about MDT_26's subject |
|---|---|
| `perampanel_kainate_20261123` (README, results/bulk.tsv, nuclei.tsv, class_weights.tsv) | Same four GEO series reanalysed from the TPM and count files; all mice P17; Grik5-vs-Grik2 contrasts; "relative transcript levels do not establish the number, composition or localization of receptor complexes"; no independent nuclear pools |
| `adv099_neuron_discovery_sci_20261120/out/nuclei_effects_excitatory.tsv` | Independent snRNA detection fractions and maturity-adjusted coefficients for Grik1-5, Neto1, Neto2 (Neto2 -0.58, Neto1 -0.60, same sign as the report) |
| `b_ww1_ppxy_first_pass_sci_20261119`, `adv100_interactome...`, `deepening_he_20261116/I8_PPXY_DOSSIER.md` | NETO2 PPHY at 395 (blind-verified), NETO1/NETO2 absent from STRING and IntAct on 2026-11-19; Neto branch closed as "no WWOX-NETO binding evidence"; NETO1 PPHY listed in I8 |
| `adv341_...RESULT` (E6) | a motif-absence argument cannot exclude a direct or adaptor-mediated link |
| ADV-382, ADV-383, ADV-396 and the perampanel card/dossier | perampanel's kainate arm is recombinant GluK5- and Neto-dependent; no WWOX perampanel arm exists; nothing was added for MDT_26 (ADV-464/466 confirm) |

So the report's headline is **not new in kind** (the held package already found the same dominance of Grik5 and the same P17 provenance), but **no recompute of its printed numbers, ratios, Neto statements or assembly sentences existed**. This window supplies that.

## 2. Predictions fixed before any value (file `PREDICTIONS_FIXED_BEFORE_ANY_RECOMPUTE.md`) and what happened

| Prediction | Outcome |
|---|---|
| A: printed values reproduce after summing transcripts to genes (prior 0.65) | **Confirmed**: 40 of 40 printed values match at one decimal (`check_printed.py`); explanation B rejected |
| P1: age omitted by the report; P17 for the three mouse series, 15 weeks for organoids | Confirmed (series matrices fetched 2026-12-04) |
| P2: "14 to 40 fold in every model" holds for mouse rows, fails for organoids | Confirmed, and it also fails for a fourth P47T region I had not predicted (cerebellum) |
| P3: ratios unit-insensitive within a series, absolute values not comparable across series | Confirmed; length term small (longest Ensembl r92 transcripts 4061 nt Grik5 vs 3655 nt Grik1) |
| P4: same animal IDs across P47T regions; snRNA one pool per arm | Confirmed: sample titles repeat M3/M2/M1/F5/F4 and M7/M6/F9/F8/F10 across PFC, HPC, CTX; barcode suffix is `-1` for all 3182 and all 2920 nuclei. The cortex/hippocampus animal overlap in GSE158681/2 stays not checkable |
| P5: PPHY supported; "fall sharply" only small and one pool; no WWOX-NETO record | Confirmed |
| P6: GluK4+GluK5 pairing is a mis-statement | Confirmed against the records read (section 5) |
| Verdict mix: mostly supported, a few not | Close; one surprise: the composition explanation of the Grik4 discrepancy has the wrong sign (section 4) |

## 3. Priority item 1: GEO metadata and reproduction of the printed values

Records: GEO series matrices and SOFT for each accession (fetched 2026-12-04 from the NCBI FTP; processed files already held under `files/`, SHA-256 in `perampanel_kainate_20261123/results/inputs.tsv`).

| Series | Organism / tissue | Genotype contrast (replicate unit, n) | Age | Library / processed file | Printed values reproduce? |
|---|---|---|---|---|---|
| GSE158682 | mouse, whole cortex | Syn-Cre Wwox deletion vs Syn control (one library per animal presumed; 4 ctrl, 3 KO) | P17 | polyA stranded, 75 nt single read, Salmon; **transcript-level TPM** (ENSMUST ids) | REPRODUCED after gene summation (Grik1 11 transcripts, Grik5 7); KO-arm means |
| GSE158681 | mouse, whole hippocampus | three separate contrasts in one series: germline WT 3 vs KO 2; Syn ctrl 2 vs KO 3; Nestin ctrl 2 vs KO 2 | P17 | same; DESeq2 text mentions batch correction "in some designs" | REPRODUCED (KO arm means) |
| GSE158684 | mouse, hippocampal nuclei | Syn ctrl vs Syn KO: 8 sample records (4 + 4) but **two aggregated matrices** (3182 and 2920 nuclei, all barcodes suffix -1) | P17 | 10x v3 nuclear RNA; sparse counts | direction REPRODUCED, numbers classifier-dependent (section 4) |
| GSE156243 | human cerebral organoids, hESC line WiBR3, CRISPR WWOX KO | 4 KO vs 2 WT organoids; the series text says 2 further WT failed QC and were left out; clone and batch not recorded | 15 weeks | polyA stranded; Salmon **gene count table** (non-integer) | REPRODUCED as CPM computed here (count / column sum x 1e6) |
| GSE215425 | mouse, 4 regions (PFC, HPC, parietal cortex "CTX", cerebellum) | Wwox P47T/P47T vs WT/WT; **5 vs 5 animals** (cerebellum 4 vs 3), both sexes | adult (held README; no age line in the characteristics I read) | processed integer counts file (named .csv, tab-delimited) | REPRODUCED as CPM computed here |

All printed values in the report's abundance table are the **KO / mutant arm** (the report does not say so). The control arms give the same hierarchy (for example cortex Syn control: GluK5 194.6 TPM, ratio to GluK1 40.4; KO 182.4, ratio 39.9). Dominance of GluK5 is therefore **not a WWOX-deficiency finding**; it is the baseline of these tissues.

GluK5-to-GluK1 ratio, mean of arm over mean of arm (min to max per sample in brackets), my recompute (`out/group_means_and_ratios.tsv`):

| Model (series, panel = row of the report's abundance table) | Unit | Ratio |
|---|---|---|
| Cortex Syn-cKO P17 (GSE158682) | TPM, gene sum | 39.9 (34.9-45.5) |
| Hippocampus Syn-cKO P17 (GSE158681) | TPM | 32.9 (26.7-42.1) |
| Hippocampus Nestin-cKO P17 | TPM | 40.6 (40.0-41.1) |
| Hippocampus germline null P17 | TPM | 13.8 (12.5-15.3) |
| Organoid KO 15 wk (GSE156243) | CPM | **143.3 (88.8-381)**; KO GRIK1 counts 25 to 82 reads per library; WT arm 22 and 3 reads |
| P47T PFC / CTX / HPC adult (GSE215425) | CPM | 32.6 / 25.9 / 20.4 |
| P47T **cerebellum** adult (fourth region of the same series, not tabulated by the report) | CPM | **3.6** (WT 3.9); Grik5 is not the top subunit there (WT Grik3 119 vs Grik5 105 CPM; P47T Grik2 91 vs Grik5 89) |

Verdict: the sentence "GluK5 exceeds GluK1 14 to 40 fold in every model" is **REPRODUCED for the six P17 mouse rows and the three P47T forebrain regions, NOT SUPPORTED as "every"**: the organoid ratio is 143 on a denominator of a few dozen reads, and the cerebellum of the series the report used is outside the band.

## 4. Priority item 2: units and independence

**Units.** Mouse series 1-2 report transcript TPM (gene sums needed; TPM sums to 10^6 per library, so a fall of oligodendrocyte genes raises every other gene by closure). Organoid and P47T values are CPM that I computed from count tables; CPM is not length-normalised and is on a different closure. Hence 182 TPM, 214 CPM and 401 CPM are three different quantities. Within one series the library-size factor cancels in ratios, which is why ratios are comparable inside a model and the absolute numbers are not comparable across models. The report's "TPM / CPM" labels are accurate; its cross-model comparison of absolute levels is not meaningful.

**Unit of replication per model, and independence.**

| Model | Unit | n | Independence problem |
|---|---|---|---|
| Mouse bulk P17 (4 contrasts) | one animal (library) | 2 to 4 per arm | contrasts have their own controls, but whether cortex and hippocampus Syn libraries, or Syn and Nestin controls, share animals or litters is **not stated** in any record (NOT CHECKABLE); the report's Stouffer over four contrasts assumes independence |
| Organoids | one organoid | 4 KO, 2 WT | single parental line, clone and batch unrecorded; 2 WT dropped at QC |
| P47T | one animal | 5 vs 5 (4 vs 3) | **the same ten animals appear in PFC, HPC and CTX columns** (inferred from identical sample-title suffixes; GEO does not say so in words). "Concordant in 3/3 regions" is one animal set seen three times, not three replications. With perfectly correlated regions my own z scores for Grik2 fall from -3.9 (treated as independent) to -2.2 (mean), a sensitivity analysis only |
| snRNA | **one aggregated pool per arm** | n = 1 | nuclei are not replicates; every per-nucleus Fisher test, odds ratio and q-value measures nuclei within one pool; the four sample records per arm cannot be separated (all barcode suffixes -1) |

**Mouse contrast recompute vs the report** (log2 fold change, KO over control, pseudocount 0.1; `out/stouffer_check.tsv`): Grik3 -0.553 (report -0.55; 4 of 4 negative), Grik2 -0.383 (-0.39; 4/4), Grik4 -0.285 (-0.27; 4/4), Neto2 -0.391 (-0.42; 4/4), Slc12a5 -0.353 (-0.33; 3/4), Grik5 +0.219 (+0.23; 3/4 positive), Grik1 +0.025 (+0.03). Means and signs: REPRODUCED within 0.03 (DIFFERENT NUMBER in the second decimal, pseudocount-dependent). The report's z, p and q values: **NOT TESTABLE** (the per-contrast test is not named; my Welch z on log2 values is larger and not comparable). The report itself says only Grik3 and Slc12a5 pass FDR; I add that the nominal p of 1e-4 rests on four contrasts of 2 to 4 animals with unestablished independence.

**snRNA detection fractions** (fraction of nuclei with at least one UMI; my simple marker rule, `snrna.py`, which is not the report's classifier; all 6102 nuclei pass the 500 UMI filter):

| Observable | Report (KO arm, control to KO where given) | My recompute (control to KO) |
|---|---|---|
| Wwox detection, excitatory | 31.9% to 5.3% | 30.0% to 5.2% |
| Grik2, excitatory / interneuron (KO) | 94.5% / 93.4% | 92.4% / 94.4% |
| Grik1, excitatory / interneuron (KO) | 10.2% / 59.6% | 10.3% / 70.0% |
| Neto2, excitatory | 33.4% to 20.9% | 25.8% to 17.0% |
| Neto1, excitatory | 64.6% to 56.0% | 61.9% to 52.8% |
| Grik4, excitatory | 59.3% to 69.0% | 57.1% to 66.9% |
| Oligodendrocyte-lineage share | 38.4% to 14.0% | mature-oligodendrocyte rule only: 11.6% to 3.8% (3.0-fold; report 2.7-fold) |

Directions all REPRODUCED; absolute fractions DIFFERENT NUMBER by 2 to 11 points because class assignment differs (excitatory/interneuron nuclei: mine 1505/250 in KO, report 1053/317). The held ADV-099 detection fractions agree with mine within about 1 to 5 points (for example Grik4 0.590 to 0.697). **The detection fraction is not abundance**, and the report acknowledges gene-length bias.

**Composition explanation of the Grik4 discrepancy: not supported as worded.** The report says bulk Grik4 falls because oligodendrocytes fall from 38% to 14%, so "the per-neuron value is right". Two problems. (i) By closure, losing oligodendrocyte transcripts (Mbp falls by 1.7 log2 in my recompute) raises the share of every neuronal gene in TPM, so composition predicts a bulk **rise** of a neuronal gene, not the observed fall (-0.29, 4 of 4 contrasts). (ii) Grik4 detection also rises in non-neuronal classes in my recompute (astrocyte 0.20 to 0.33, oligodendrocyte 0.18 to 0.39, OPC 0.49 to 0.53), which points to an arm-wide effect of the single pool (dissociation, ambient RNA, batch), not a neuron-specific change. Label: **UNVALIDATED HYPOTHESIS** in both directions; the bulk and nuclear Grik4 disagreement stays open.

## 5. Priority items 3 and 4: Neto, and GluK4/GluK5 compatibility (mRNA, protein, assembly, function kept apart)

Records read at abstract level, 2026-12-04 (no PDF requests): PMID 1373632 (Herb 1992, Neuron), 22509486 (Reiner 2012, Cell Rep), 26448475 (Watanabe-Iida 2016, J Neurochem), 35654603 (Taniguchi 2022, J Neurosci), 28235805 (Pressey 2017, J Biol Chem), 30770891 (Mennesson 2019), 23236500 (Tang 2012), 26277340 (Fisher 2015), 34634460 (Breton 2021), 37567438, 34375587, 41442931, 42397075.

**Neto (NETO1/NETO2).**
- *Sequence (REPRODUCED).* UniProt FASTA fetched 2026-12-04: GRIK1 918, GRIK2 908, GRIK3 919, GRIK4 956, GRIK5 980 residues, none with PPxY or LPxY; NETO1 533 residues, PPHY at 390; NETO2 525 residues, PPHY at 395 (`out/ppxy_scan.tsv`). The report's proteome enrichment (27 of 73 partners vs 1304 of 20429 proteins): not re-run; from its printed counts the sample odds ratio is 8.61, the report prints 8.77 (DIFFERENT NUMBER, minor, a conditional estimate may explain it).
- *"Direct interaction excluded at sequence level" (PARTLY).* Absence of the canonical motif removes one route; it does not exclude other WW-domain ligand classes, a second WW domain, or an adaptor (held ADV-341 E6). Bound motif on Neto: **no WWOX-NETO binding record exists**: PubMed title/abstract search `WWOX AND (NETO1 OR NETO2)` on 2026-12-04 returned 0 records (corpus: PubMed via the connector, title and abstract fields, no date limit); held STRING/IntAct absence from 2026-11-19. Absence of evidence, not evidence of absence.
- *"Neto1/Neto2 fall most sharply and reproducibly" (PARTLY).* mRNA only. Detection per nucleus falls in both neuronal classes in one pool (section 4); bulk Neto2 -0.39 in 4 of 4 mouse contrasts but not significant by the report's own table (q = 0.074); Neto1 3 of 4 (-0.21); P47T Neto2 -0.13 in 3 of 3 regions that share animals; held ADV-099 gives the same sign. "Most sharply" holds only against the other kainate-related genes in the same nuclear pool.
- *Chain Neto, KCC2, chloride, IPSC (UNVALIDATED HYPOTHESIS; the report draws it dashed).* The cited record (28235805): in cultured mouse hippocampal neurons overexpression of GluK2 and of Neto2 raised **total** KCC2, only GluK2 raised **surface** KCC2, GluK2 shifted E_GABA; nothing about WWOX or loss of function. The report's wording that ties Neto2 to surface KCC2 is stronger than the record. Cited 34634460 abstract supports EPSC increase, IPSC decrease, depolarised neurons, NMDAR- and gap-junction-dependent bursts; it does not test kainate receptors or chloride reversal.
- *Neto-null protein (context, not WWOX).* 30770891: adult Neto2-null mice have lower synaptosomal GluK2/3 and GluK5 in some regions; 23236500: cerebellar GluK2 at the PSD down by about 40% in Neto2-null; 26277340: Neto effects depend on the pore-forming subunit. They show that a **protein-level** Neto effect exists in normal mice; they do not show one in WWOX-deficient neurons.

**GluK4/GluK5.**
- *Assembly (SUPPORTED, abstract level, recombinant or adult WT mouse).* KA-2 (GluK5) alone gives no agonist-sensitive channel and gives currents with GluR5 or GluR6 (1373632); GluK5 homomers are retained intracellularly, GluK2/GluK5 assembles 2:2 (22509486); GluK4 and GluK5 are high-affinity subunits that **require co-assembly with GluK1-3** (26448475). So "GluK5 is an obligate heteromeric partner" is supported as an assembly rule.
- *Report pairing "GluK5 with GluK3 or GluK2 in cortex and with GluK4 or GluK2 in hippocampus" (NOT SUPPORTED for GluK4).* Both GluK4 and GluK5 need a GluK1-3 partner; a GluK4/GluK5-only pair is not a functional assembly in any record read. Co-detection of Grik4 and Grik5 mRNA in 68 to 69% of excitatory nuclei is compatible with each pairing with GluK2 and shows no co-assembly. The cortex/hippocampus split (Grik3 11 TPM in cortex vs 3.5 in hippocampus) is a transcript difference, not an assembly.
- *mRNA rank is not protein rank (new record for the card).* 26448475, adult WT mouse hippocampus and cerebellum, protein by quantitative western blot: GluK2 and GluK3 are the major subunits, GluK5 additional, **GluK4 very low, GluK1 below detection**; low-affinity subunits several times more abundant than high-affinity ones. In these P17 bulk series Grik5 mRNA is about 18 times Grik2 mRNA in hippocampus (Syn-cKO means 145 vs 8 TPM). Different age, no WWOX, but it shows by measurement that the mRNA hierarchy cannot be read as a receptor hierarchy.
- *Perampanel relevance.* 35654603: negative-modulator activity on kainate receptors requires GluK5 (heteromeric GluK1/GluK5 and GluK2/GluK5), auxiliary Neto also sensitises GluK2-containing receptors; native effects at mossy fibre-CA3 synapses. The report's GluK5-rich mRNA is a necessary-type compatibility at transcript level only; it gives no GluK5-containing receptor fraction, no surface expression and no current in WWOX-deficient neurons.

## 6. Sentence-level verdicts (private file line numbers)

| Report sentence (paraphrase) | Line | Verdict |
|---|---|---|
| All five GRIK1-5 are expressed; none silenced | 9 | **SUPPORTED at mRNA level** (bulk TPM/CPM above 1 in every arm of every model except GRIK1 in the organoid WT arm, 0.35 CPM; nuclear detection 10% to 95%). Bulk tissue is not "neurons"; protein not measured |
| GluK5 dominates, 14 to 40 fold over GluK1 in every model | 9, 58 | **PARTLY**: 40/40 values REPRODUCED (KO arm); range holds for mouse P17 and P47T forebrain; fails organoid (143 on few reads) and P47T cerebellum (3.6); dominance is also the control-arm baseline |
| GluK2 most widespread at nucleus level (94.5% / 93.4%) | 9 | **REPRODUCED** as detection fraction (92 to 94%); not abundance; length bias acknowledged |
| GluK1 confined to interneurons (59.6% vs 10.2%) | 9, 75 | **REPRODUCED** (70.0% vs 10.3% with my classifier); mRNA only; the UBP310/ACET inference about circuit selectivity is an **UNVALIDATED HYPOTHESIS** (the cited abstract 37567438 concerns CA3 excitatory connectivity) |
| None of these numbers existed before | 11 | **PARTLY**: printed numbers new as a table; same series, same P17 provenance and Grik5 dominance already in the held 2026-11-23 package |
| Zero PubMed/knowledge-base hits | 11 | PubMed side **REPRODUCED** (0 hits for WWOX with kainate/GRIK2/GluK2 and with NETO1/NETO2, 2026-12-04, title/abstract); knowledge-base counts **NOT TESTABLE** |
| Grik3 -0.55 and Grik2 -0.39, concordant 4/4; Neto2, Grik4 trends | 13, 85-91 | **REPRODUCED** (means and signs); z/p/q **NOT TESTABLE**; independence of the four contrasts **NOT CHECKABLE** |
| P47T replicates the direction in three regions | 13, 95 | **PARTLY**: direction REPRODUCED for Grik2, Grik3, Slc12a5; the three regions share animals (one replicate set); effects are about -0.2 log2 |
| Organoid: GRIK3 +0.18, GRIK5 -0.30; WWOX reads persist in KO | 93, 179 | **REPRODUCED** (+0.14, -0.30 with my pseudocount; WWOX CPM higher in KO than WT) |
| Single-nucleus tests (q 1e-4 to 1e-106) | 103-105 | **NOT SUPPORTED as population inference** (one pool per arm); direction REPRODUCED |
| Bulk Grik4 is a composition artefact | 99-105 | **UNVALIDATED HYPOTHESIS**; sign of the closure argument is opposite; Grik4 rises in glial classes too |
| Neto1/2 fall most sharply and reproducibly | 107 | **PARTLY** (section 5) |
| No GluK subunit has PPxY; Neto1 PPHY 390, Neto2 PPHY 395 | 117-119 | **REPRODUCED** |
| Direct WWOX-GluK binding excluded at sequence level | 111, 117 | **PARTLY** (canonical motif only) |
| WWOX-Neto binding unknown, to test by co-IP | 145, 181 | **SUPPORTED** as absence of evidence; consistent with held 2026-11-19 databases and 2026-12-04 PubMed |
| GluK5 forms no functional homomers, obligate heteromeric partner | 58 | **SUPPORTED** (1373632, 22509486, 26448475) |
| Compatible assemblies include GluK5 with GluK4 | 58 | **NOT SUPPORTED** (section 5) |
| Conserved repertoire means kainate receptors remain a pharmacological target | 58 | **NOT SUPPORTED as evidence** (mRNA only; the report's own limits paragraph says so) |
| GTEx baseline hierarchy (L35-37) | 35-37 | **NOT TESTABLE** at this depth (GTEx record not queried) |
| Mechanism chain Neto to KCC2 to chloride to bursting | 125-143 | **UNVALIDATED HYPOTHESIS** (the report itself marks the links dashed; 28235805 stronger than the record, see section 5) |
| Citation summaries 34634460, 28235805, 34375587, 41442931 | 153-163 | **SUPPORTED** at abstract level, except: 41442931 is a two-child case report ("further research warranted"), not evidence of a special drug sensitivity (**NOT SUPPORTED** inference); 42397075 reports radial glia as the preferentially affected cells in knockout organoids and hyperexcitability and delayed differentiation in patient lines (**PARTLY**, the report merges the two) |
| Age and species of each series | n/a | **omitted by the report**; added here (P17 mouse; 15-week human organoid; adult P47T) |

## 7. What this changes for the perampanel line and card

- **Nothing in the card's existing verdict changes**: relative transcript levels do not establish receptor complexes. The new records sharpen why.
- **Enter as limited, with three limits**: (1) mRNA only; (2) P17 bulk for the three mouse series, 15-week organoid, adult P47T (absolute TPM and CPM are not comparable across these; only the within-series ratio hierarchy holds in forebrain tissue); (3) replicate units as in section 4 (n of 2 to 5 animals; P47T regions share animals; snRNA one pool per arm).
- **Enter the new protein record (26448475)** as the direct reason the mRNA GluK5 dominance does not predict a GluK5-containing receptor share, and 35654603 as the reason GluK5 matters for perampanel at all. Neto statements enter as hypothesis (no binding record, no WWOX functional record).
- **Do not enter**: the GluK4-with-GluK5 assembly wording; the therapeutic-availability sentence; the composition explanation; the per-nucleus q-values; the Neto-to-KCC2 chain as supported.
- This window does not edit the card or the dossier (not named in the assignment); ADV decides the wording.

## 8. Validation rule (research decision only)

- **Decision:** whether MDT_26's headline numbers and its Neto and GluK4/GluK5 statements enter the perampanel card and the kainate line as supported, limited, or not at all.
- **Minimum useful result:** a verdict per sentence class and a reproduction test of every printed number. Met: 40 of 40 values reproduced; two quantitative claims shown to fail ("every model", composition sign); one assembly statement not supported.
- **GO action (taken as the recommendation):** enter the abundance table and the contrast signs as LIMITED mRNA facts with the three limits; enter Neto as hypothesis; enter the assembly rule from the three records and the protein record 26448475.
- **NO-GO consequence (not triggered):** had the values not reproduced, the report would have stayed out of the card entirely.
- **Inconclusive use:** the parts not checkable (the report's Stouffer implementation, the knowledge-base counts, the GTEx baseline, animal overlap between GEO series) stay out of the card and are listed here, not guessed.
- **Cheapest discriminating next measure (a design suggestion, not a request):** protein level and surface level of GluK2, GluK5 and Neto2 in Wwox-deficient versus control cortex at P17 (the report's own first experiment), because it is the only readout that separates "mRNA moved" from "receptor moved".

## 9. Limits of this verification

Abstract and record depth for all literature (no PDF requests); GEO values recomputed from processed files, not from reads; the snRNA recompute uses my own coarse marker rule, so class-level fractions differ from the report by 2 to 11 points and are shown as direction checks; the independence of cortex and hippocampus libraries in GSE158681/2 cannot be resolved from the records; P47T animal sharing across regions is inferred from sample titles. No delegate, no Codex contact, no ADV-407 material read.

## 10. Files

`PREDICTIONS_FIXED_BEFORE_ANY_RECOMPUTE.md`; scripts `recompute.py`, `snrna.py`, `ppxy_scan.py`, `check_printed.py`; `out/` (`group_means_and_ratios.tsv`, `long_values.tsv`, `contrasts_log2fc_welch_z.tsv`, `stouffer_check.tsv`, `length_term.tsv`, `snrna_detection_by_class.tsv`, `snrna_class_composition.tsv`, `ppxy_scan.tsv`). Re-run: `python3 -I recompute.py FILES_ROOT out`, `python3 -I snrna.py FILES_ROOT out`, `python3 -I ppxy_scan.py out`, `python3 -I check_printed.py out`.

---
Cost (session_model_census.py --json, this window, 48 turns at census time, model claude-sonnet-5-5, effort high): peak context 206767 tokens, cache read 5,114,790, output 63,171, cache creation 196,062. No delegate. Figures are measured at census time, before the final landing turns.


Dated ruling (ADV host, 2026-12-04, from ADV-468; the text above is kept): the allowed items of this verification were integrated into the perampanel dossier delta (section 5) and the register row by ADV-468 (0c2637086), each with its source and limit; the not-to-enter items stayed out; the card verdict is unchanged; the content is not live until the deploy.
