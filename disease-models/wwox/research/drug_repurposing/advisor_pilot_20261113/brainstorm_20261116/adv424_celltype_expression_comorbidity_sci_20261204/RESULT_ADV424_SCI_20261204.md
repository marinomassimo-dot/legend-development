# RESULT ADV-424: Wwox/WWOX expression by cell type in retina, optic nerve, hypothalamus and brainstem (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Public aggregates only; no individual-level record, no dose or amount of any drug in this folder. Codex dossiers not opened, SCI_CODEX not contacted, no mandate bound or touched, no outside contact, no spend, the held ADV-407 worktree not read. Order: `assignments/ADV-424.md` (main 554abccb7). Method was mine. Predictions: `PREDICTIONS_ADV424_FIXED_BEFORE_ANY_VALUE.md` (committed b0c2cc0a1 before any expression value was read).

Cost (`session_model_census.py --json --dir <own project folder>`, this window, before the closing message): 94 turns, model claude-sonnet-5-5, peak context 220,926 tokens, cache read 10,718,650, output 86,071. One delegate (legend-delegate, sonnet, effort medium, blind recompute): 41,866 tokens, 10 tool uses, about 187 s.

Labelling used for every figure: **C** = computed here from the source's own summary counts (n expressing, class size) of the saved response; **C-raw** = computed here from a raw count matrix; **Q** = quoted from a source table without recomputation. Unit = cells or nuclei (stated); a "donor id" count is a count of public dataset identifiers, not a person. "Detection" = fraction of cells or nuclei of the class with expression above 0 in that source; it depends on sequencing depth, which differs between sources and classes, so a detection value is compared across classes only inside one source and with the matched-control rule below. Source depth label for all rows: table level (an API summary or a deposited matrix); no paper full text was read for this act and no reading receipt is claimed.

## Decision first

1. **Not held before; computed now.** The duplicate check by content (below) found no cell-type-resolved table for these tissues. Open data were reachable on 2026-12-04 (in September 2026 the same surfaces were egress-blocked), so a first table exists: `TABLE_WMG_CLASS_DETECTION_ADV424.tsv` (about 570 class rows, 10 source groups), two Campbell arcuate tables, quoted Human Protein Atlas rows, dataset metadata.
2. **WWOX/Wwox is detected in every major class of every tissue examined; no tissue is a null.** Human: retina 0.33 to 0.87, optic nerve atlas 0.49 to 0.90, hypothalamus 0.58 to 0.91, brainstem 0.54 to 0.93 (detection range of classes with at least 200 cells; all human sources UNMATCHED to controls, so only the positive statements are used). Mouse: retina 0.07 to 0.69 (class sizes at least 400), hypothalamus 0.04 to 0.10 in a low-depth atlas. No domain's direct-role arm is closed by absence of expression.
3. **Human: broad. Mouse retina: not broad.** Human retina classes lie within a factor 2.6 of each other (Müller 0.867, retinal ganglion cell 0.611, amacrine 0.558, photoreceptor 0.468, bipolar 0.390; 8 adult and child datasets, 5.5 million cells or nuclei in the datasets). Mouse retina (one unified atlas, 324,244 cells) spreads 3.5-fold or more: rods 0.584, cone bipolar 0.471, Müller 0.307, GABAergic amacrine 0.176, retinal ganglion cell 0.169, RPE 0.025; with five matched controls the ganglion-cell value is 0.31 of the controls and rods 2.66 times, so the pattern is not a depth effect inside that atlas. Human and mouse disagree on the ganglion cell (0.611 against 0.169); this table does not explain why (candidates: the mouse ganglion cells come from an enriched sub-dataset; species; annotation), so it is a stated open point.
4. **Oligodendrocyte lineage (ADV-419 section 5): the lineage expresses; precursor and mature stages are equal in human, and the mouse sources disagree.** Human OPC/oligodendrocyte detection ratio 0.92 to 1.09 in five human sources (optic nerve atlas 0.736 against 0.797; brainstem 0.790 against 0.723; hypothalamus 0.796 against 0.765; whole-brain 0.815 against 0.773; HPA nCPM 1,502 against 1,420). Mouse ratio 0.54 (brain-wide), 1.57 (hypothalamus atlas), 0.68 to 0.96 (arcuate). So expression permits a cell-autonomous oligodendrocyte-lineage role at both stages and does not favour the myelin arm over the direct arm or the reverse.
5. **Feeding neurons express.** Arcuate AgRP-class neurons 170 of 1,747 cells (0.097, Wilson 0.084 to 0.112) and POMC-class 54 of 512 (0.106) and 59 of 369 (0.160), mouse, Drop-seq, raw-matrix computed; in a low-depth atlas (overall 0.081) with 1 of the 3 required matched controls, so UNMATCHED: this is an existence statement, not a ranking of classes.
6. **Sleep-related nuclei: nothing separates a class.** Only coarse human brainstem classes (neurons 0.678 of 138,159 nuclei) and quoted nCPM for monoaminergic, serotonergic, noradrenergic, cholinergic and orexinergic classes (about 470 to 760 nCPM) exist here; no detection fraction or class size for them, and no mouse region-resolved table was obtained.
7. **What the table cannot do, stated once:** it cannot tell a direct role from expression everywhere, because the gene is detected nearly everywhere (human 0.33 to 0.93). It narrows the choice of cell type for a restricted knockout only to "every candidate expresses", with the one exception that in mouse retina the ganglion-cell class is a low expresser and a ganglion-cell-restricted deletion would be the weaker prior of the two vision arms in mouse (human ganglion cells do express).

## Duplicate check by content (2026-12-04; Three checks, clause 5)

Searched by topic words, not by PMID, in `analysis/`, `research/` and the five named results: `wwox_subfield_celltype_expression_20260922.md` (hippocampal and cortical subfield and neuron-class statements, second-hand through a review of DropViz and Allen; HPA, Allen, Hipposeq and GTEx per-cell routes recorded egress-blocked then), ADV-147 (human fetal cortex lineage detection only), ADV-179, ADV-241, ADV-369, ADV-419 (map section 2: "No Wwox conditional or cell-type-specific knockout in retina or optic nerve was found; an oligodendrocyte-lineage deletion was not queried"), `purkinje_cerebellar_celltype_wwox_census_20260922.md`, `wwox_myelin_oligodendrocyte_census_20260921.md`. Held and consistent with this act: cerebellar Purkinje and Bergmann expression (here mouse brain-wide Purkinje 0.427 of 34,660 and Bergmann glia 0.541 of 17,697 cells, mixed regions, C). Not held: any cell-type table for retina, optic nerve, hypothalamus or brainstem. The window did not stop.

## Predictions scored (file frozen before any value)

| P | Prediction | Outcome |
|---|---|---|
| P1 (80%) | a per-cell-type table exists for retina and hypothalamus in at least one species; optic nerve and brainstem 50% each | **Held** for retina and hypothalamus (both species); optic nerve human only (no mouse optic nerve dataset); brainstem human, coarse classes only; no mouse region-resolved brainstem or sleep-nucleus table |
| P2 (70%) | H-broad in retina (no class below one third of the top, at least 100 cells) | **Refuted in mouse** (ganglion 0.169 against rod 0.584 = 0.29; type 1 cone bipolar 0.069; RPE 0.025). **Held in human** (lowest 0.328 flat midget bipolar against Müller 0.867 = 0.38; UNMATCHED) |
| P3 (60%) | precursor-stage oligodendrocyte lineage at least equal to mature | **Held in human as equal** (ratio 0.92 to 1.09, not elevated); **split in mouse** (0.54, 1.57, 0.68 to 0.96) |
| P4 (65%) | Müller and/or ganglion/amacrine not the lowest; rods at or below the median | **Partly refuted**: human Müller highest (held); mouse ganglion and GABAergic amacrine are among the lowest neural classes and mouse rods are the highest, not low |
| P5 (60%) | hypothalamic neurons above non-neuronal classes | **Refuted in human** (neurons 0.584 and 0.612 against oligodendrocyte 0.826 and 0.765, astrocyte 0.909 and 0.822); weakly held in a mouse atlas (0.097 against oligodendrocyte 0.057, OPC 0.089, astrocyte 0.084) with 1 of 3 controls |
| P6 (95%) | no table distinguishes direct role from expression everywhere | **Held** |
| P7 (55%) | mouse and human agree on the oligodendrocyte-lineage ordering | **Refuted** (human equal; mouse direction depends on the atlas) |

Two explanations: H-broad held in human, failed in mouse retina; H-restricted is supported only by the mouse retina pattern (photoreceptor and bipolar high, ganglion, GABAergic amacrine and RPE low). Counterexample defined beforehand (a class below one third of the top with at least 100 cells) occurred in the mouse retina, not in the human tables.

## Tables (class size = cells or nuclei in the class; E = expressing; D = detection; interval Wilson 95 percent, in the TSV)

**A. Mouse retina. Source: CZ CELLxGENE WMG v2 snapshot 1762972271, the unified mouse retina atlas (Li 2024, iScience; 4 datasets; cells; 324,244 cells in the tissue; mouse, ages from 2 weeks to 25 weeks plus unspecified postnatal and adult labels, ages not separable here; 10x v2, v3 and Drop-seq; 61 donor ids). C. Tissue-level D 0.356; 5 matched controls (Hprt, Ywhaz, Arf1, Tmem59, Rab7), MATCHED. Ratio = D over the median control D in the same class.**

| Class | n | E | D | ratio |
|---|---|---|---|---|
| retinal rod cell | 31,790 | 18,575 | 0.584 | 2.66 |
| rod bipolar cell | 42,029 | 18,545 | 0.441 | 1.85 |
| cone bipolar (all) | 102,810 | 48,458 | 0.471 | 1.73 |
| retinal cone cell | 4,725 | 2,432 | 0.515 | 2.22 |
| Müller cell | 7,924 | 2,429 | 0.307 | 1.91 |
| amacrine cell (all) | 43,146 | 8,623 | 0.200 | 0.61 |
| GABAergic amacrine | 29,460 | 5,183 | 0.176 | 0.47 |
| glycinergic amacrine | 9,738 | 2,570 | 0.264 | 0.83 |
| retinal ganglion cell | 81,442 | 13,798 | 0.169 | 0.31 |
| retina horizontal cell | 200 | 36 | 0.180 | 0.34 |
| microglia | 6,081 | 1,312 | 0.216 | 0.61 |
| astrocyte | 1,959 | 576 | 0.294 | 1.30 |
| RPE | 360 | 9 | 0.025 | 0.08 |

Caveat: the ganglion-cell class comes from a ganglion-cell-subclass dataset of the atlas, so class and dataset are confounded; the matched-control ratio (0.31) is the guard against depth, not against batch.

**B. Human retina. Source: WMG v2, collection "Single cell atlas of the human retina" (8 datasets; 5,517,112 cells or nuclei in the datasets; human ages 3 to 89 years; 124 donor ids; 10x v3 and v2). C. Tissue-level D 0.527; UNMATCHED (0 controls within 25 percent), so no low value is interpreted.**

| Class | n | E | D |
|---|---|---|---|
| Müller cell | 207,081 | 179,490 | 0.867 |
| retinal ganglion cell | 387,941 | 237,100 | 0.611 |
| amacrine cell (all) | 513,308 | 286,529 | 0.558 |
| photoreceptor (rod 964,087 and 442,465: 0.459; cone 115,294 and 62,897: 0.545) | 1,079,381 | 505,362 | 0.468 |
| retina horizontal cell | 68,787 | 29,968 | 0.436 |
| bipolar neuron (all) | 633,881 | 247,027 | 0.390 |
| flat midget bipolar | 131,323 | 43,099 | 0.328 |

**C. Optic nerve, human. Source: WMG v2, collection "Single cell atlas of the human optic nerve" (5 datasets, nuclei; tissue term eye; 258,094 cells in the tissue after the WMG filter; ages from newborn to 90 years and over; 83 donor ids; 10x v3). The samples carry nerve, optic disc and adjacent retina, so retinal classes also appear; oligodendrocytes occur in the myelinated nerve only, so the two oligodendrocyte-lineage rows are attributed to the nerve by cell identity, the others are mixed. C, UNMATCHED.**

| Class | n | E | D |
|---|---|---|---|
| oligodendrocyte | 37,629 | 30,007 | 0.797 |
| oligodendrocyte precursor | 2,756 | 2,029 | 0.736 |
| astrocyte | 72,859 | 65,494 | 0.899 |
| retinal astrocyte | 12,521 | 10,881 | 0.869 |
| Müller cell | 10,640 | 9,498 | 0.893 |
| microglia | 7,544 | 4,133 | 0.548 |
| Schwann cell | 837 | 409 | 0.489 |
| retinal ganglion cell | 2,418 | 1,423 | 0.589 |
| neuron (all) | 61,874 | 33,726 | 0.545 |

**D. Hypothalamus. C unless stated.**

| Source, species, age, unit | Class | n | E | D |
|---|---|---|---|---|
| HYPOMAP (Tadross 2025, Nature), human, 29 to 94 years, 11 donor ids, nuclei, 311,710 in tissue; UNMATCHED | neuron | 69,487 | 40,566 | 0.584 |
| | oligodendrocyte | 160,684 | 132,703 | 0.826 |
| | astrocyte | 56,153 | 51,036 | 0.909 |
| Human Brain Cell Atlas, hypothalamus dissections only (3 datasets; Siletti 2023, Science), human, 29 to 42 years, 2 donor ids, nuclei, 55,506; UNMATCHED | neuron | 50,011 | 30,609 | 0.612 |
| | oligodendrocyte | 3,025 | 2,314 | 0.765 |
| | OPC | 569 | 453 | 0.796 |
| | astrocyte | 1,100 | 904 | 0.822 |
| HypoMap (Steuernagel 2022, Nat Metab), mouse, 1 week to 2 months plus juvenile, 18 donor ids, 384,906 in tissue, mixed chemistries; 1 of 3 controls, UNMATCHED | neuron | 219,356 | 21,368 | 0.097 |
| | oligodendrocyte | 48,804 | 2,764 | 0.057 |
| | OPC | 19,865 | 1,768 | 0.089 |
| | astrocyte | 61,922 | 5,215 | 0.084 |
| | tanycyte | 9,737 | 881 | 0.091 |

The WMG summaries of the two hypothalamus atlases roll neurons into one class. Neuron classes of feeding relevance come from the raw arcuate matrix:

**E. Mouse arcuate and median eminence, Campbell 2017 (GEO GSE93374; Drop-seq; 21,086 cells; mouse, adult by the source, age not read here; both sexes, chow, fasted, refed and high-fat conditions pooled; C-raw from the deposited counts; overall D 0.081, 1,716 cells; matched controls 1 of 3 required: UNMATCHED; median counts per cell by cluster 1,700 to 8,900, listed in the TSV).**

| Class (source label) | n | E | D | Wilson 95% |
|---|---|---|---|---|
| neuron subcluster n13 Agrp/Gm8773 | 1,747 | 170 | 0.097 | 0.084 to 0.112 |
| n12 Agrp/Sst | 539 | 46 | 0.085 | 0.065 to 0.112 |
| n14 Pomc/Ttr | 512 | 54 | 0.106 | 0.082 to 0.135 |
| n15 Pomc/Anxa2 | 369 | 59 | 0.160 | 0.126 to 0.201 |
| n21 Pomc/Glipr1 | 310 | 21 | 0.068 | 0.045 to 0.101 |
| n10 Ghrh | 504 | 40 | 0.079 | 0.059 to 0.106 |
| n20 Kiss1/Tac2 | 657 | 57 | 0.087 | 0.068 to 0.111 |
| tanycyte 1 and 2 | 1,184 and 3,504 | 90 and 255 | 0.076 and 0.073 | |
| ependymocytes | 467 | 75 | 0.161 | 0.130 to 0.197 |
| astrocyte | 99 | 8 | 0.081 | 0.042 to 0.151 |
| NG2/OPC | 627 | 23 | 0.037 | 0.025 to 0.054 |
| Oligodend 1, 2, 3 | 224, 131, 392 | 12, 5, 22 | 0.054, 0.038, 0.056 | |
| PVM/microglia | 330 | 6 | 0.018 | 0.008 to 0.039 |

Median counts per cell differ between classes (Agrp/Gm8773 4,526; Pomc/Anxa2 4,913; Oligodend 1 to 3 2,708, 4,961 and 2,597), so class differences here are not depth-adjusted and no low value is interpreted.

**F. Brainstem. Source: Human Brain Cell Atlas dissections, 9 datasets (medulla afferent and efferent nuclei, medullary and pontine reticular formation, pontine tegmentum and nuclear group, dorsal tegmental nucleus, inferior olivary complex; Siletti 2023, Science; nuclei, 265,490; human 29 to 50 years; 3 donor ids). C, UNMATCHED.**

| Class | n | E | D |
|---|---|---|---|
| neuron (all) | 138,159 | 93,690 | 0.678 |
| oligodendrocyte | 82,648 | 59,749 | 0.723 |
| OPC | 13,401 | 10,583 | 0.790 |
| astrocyte | 14,818 | 13,268 | 0.895 |

**G. Quoted, Human Protein Atlas (RNA single-nuclei brain clusters, nCPM; human adult; cells per class and donors not in the file; WWOX rows are in `QUOTED_HPA_*.tsv`).** Q. orexinergic 760.6, monoaminergic 725.4, hypothalamic vglut2+ neurons 685.4, brainstem vglut2+ excitatory 568.4, serotonergic 534.4, cholinergic 529.3, neurosecretory 512.7, noradrenergic 502.0, dopaminergic 473.9, against astrocytes 2,015.2, oligodendrocyte precursor 1,502.3, oligodendrocytes 1,419.8, microglia 970.8, ependymal 2,961.1. Retina (single-cell-type file, nCPM): Müller 961.3, retinal ganglion 812.2, amacrine 692.2, cone 682.4, rod 566.2, bipolar 442.8, horizontal 324.1, RPE 320.6. Bulk regions (nTPM, `rna_brain_region_hpa`): hypothalamus 28.6, pons 28.1, medulla oblongata 32.1, midbrain 31.2, cerebral cortex 39.0. In nCPM the neuron classes sit at 0.25 to 0.5 of the glial classes, the same ordering as the human detection fractions above.

## What the tables would and would not distinguish

- **Would distinguish:** whether a cell type expresses at all (a zero would have closed a restricted-knockout arm for that class); whether one class is a clear low expresser inside one source (mouse retina ganglion and GABAergic amacrine, type 1, 2 and 4 cone bipolar, RPE; matched controls support it there).
- **Would not distinguish:** a direct role from a myelin-mediated or seizure-secondary effect (E1 against E3 against E2): expression is present in all of them, and detection is not protein, not function and not necessity; a low detection is not absence of function; a class difference of less than about two-fold between sources of different depth.
- **Cell type a restricted knockout would need to target, per domain:** vision, E1: a ganglion-cell-restricted deletion that spares oligodendrocytes (human ganglion detection 0.611; mouse 0.169, the weaker prior); vision, E3: an oligodendrocyte-lineage-restricted deletion, with the stage as a design variable, precursor and mature both express; Müller glia (human 0.867) and photoreceptors (mouse 0.584) are further candidates the held map did not name. Feeding: AgRP-class or POMC-class arcuate neurons express (mouse), tanycytes and ependymal cells express as well, so a feeding-neuron-restricted deletion is eligible and a glial one is not excluded. Sleep: none can be named from this table (no class-resolved detection for sleep nuclei).

## Absence sentences (query, corpus, date)

- Not found after: the CELLxGENE curation collections list (410 public collections, 2026-12-04), dataset tissue labels matching `optic`, `nerve`, `cranial nerve II` for Mus musculus: no mouse optic nerve dataset (a human optic nerve atlas of 5 datasets exists and was used).
- Not obtained, therefore not "absent": a mouse region-resolved class table for brainstem or sleep-related nuclei (the mouse nervous-system census, Zeisel 2018, includes pons, medulla, midbrain and hypothalamus but returned HTTP 500 from WMG for a single-dataset query; the whole-brain spatial atlas datasets are in the list but the WMG summary does not split regions; neither was downloaded, budget); human fetal and early-postnatal hypothalamus and medulla (the first-trimester atlas, Braun 2023, has hypothalamus, pons and medulla datasets, 9 to 14 weeks post-fertilization and Carnegie stages 18 and 20 for the medulla, but WMG returned HTTP 500 for the medulla dataset and the UCSC `dev-brain-regions` whole-brain matrix is 1.14 GB, over the 200 MB budget; route stopped); mouse early-postnatal against adult splits inside the retina and hypothalamus atlases (ages are mixed inside each source; the WMG development-stage filter was not retried after ADV-147's 500).
- Not reachable by design: a detection fraction in the Human Protein Atlas bulk files (nCPM only). The HPA gene page lists one antibody and, for protein, only keratinocytes as the cell-type-enriched protein signal; no brain protein cell-type datum.
- ADV-147's fetal cortex detection (0.09 to 0.23 at TPM scale in 4,261 cells) is not comparable with the adult values here (different depth); no fetal retina, optic nerve, hypothalamus or brainstem detection exists in this file.

## Blind check

One delegate of a different model (legend-delegate, sonnet, effort medium, one pass) recomputed the headline rows from the saved responses and the Campbell matrix, briefed in plain words (definitions of the response fields, the control rule, the class names), without my scripts or my numbers (`delegate_blind/RESULT_BLIND_ADV424.md`, `delegate_blind/blind_recompute.py`). **Every figure reproduces exactly:** mouse retina classes (rod 18,575 of 31,790; ganglion 13,798 of 81,442; amacrine, Müller, microglia, bipolar, RPE 9 of 360, horizontal 36 of 200), mouse brain-wide and hypothalamus-atlas oligodendrocyte lineage rows, human optic nerve rows, human brainstem and hypothalamus rows, the five qualifying controls (Hprt, Ywhaz, Arf1, Tmem59, Rab7) and the ratios 0.312 (ganglion) and 2.656 (rod), and the Campbell counts (overall 1,716 of 21,086; NG2/OPC 23 of 627; Agrp/Gm8773 170 of 1,747; Pomc/Anxa2 59 of 369; the other listed clusters; median counts per cell). Limits of the check: the delegate took the Campbell cluster codes from the brief and did not verify them against the metadata name columns (my own run read the names from those columns); it did not recompute the human retina collection, the HYPOMAP human atlas, the Campbell neuron clusters beyond the four listed, or the HPA quotes; the origin of the data is the same saved responses, so the check tests the arithmetic and the label choices, not the source.

## Validation rule (research decisions only)

- **Decision:** whether a tissue-restricted knockout or staining arm is named for the vision, feeding or sleep domain in a brief, as a labelled extra, never a gate.
- **Minimum useful result:** the candidate class expresses (detection with at least 100 cells) in the species of the model; reached for vision (human and mouse), feeding (mouse arcuate classes) and the oligodendrocyte lineage (human, mouse); not reached for sleep (no class-resolved detection).
- **GO action:** name as extra arms, feasibility UNCONFIRMED, investigated-only unless the readout discriminates: (vision) a ganglion-cell-restricted and an oligodendrocyte-lineage-restricted deletion as a pair, because the pair is what separates E1 from E3 (the ADV-419 counterexample); (feeding) an AgRP-class or POMC-class restricted arm. Add protein-level or in-situ confirmation of the candidate classes before an animal arm, since detection is transcript-level.
- **NO-GO consequence:** had a candidate class shown no expression, its arm would have been closed; none was, so no arm is closed. For sleep no arm is named and the DL-MECH-013 lead stays as held.
- **Inconclusive use:** the mouse ganglion-cell low value, the mouse oligodendrocyte-lineage disagreement and every UNMATCHED row are recorded as investigated only; none is read as support or as absence.

## Limits

One day's open-route reachability, not a systematic survey; WMG pools datasets, chemistries and ages inside a tissue, and its class labels are the sources' own; nuclei and cells are mixed across sources; cross-class detection differences are depth-sensitive and only the mouse retina (5 matched controls) has the matched-control guard; human WMG sources have deeper data than any pool gene allows, so every human row is UNMATCHED; no paper full text, supplement or receipt was read, so nothing here changes a reading debt; ages and donor counts come from dataset metadata, not from the papers; the Campbell age was not read. No shared file was edited: the roadmap, portfolio, registries and the ADV-419 map are unchanged, so any dated line (RP-049, RP-031) is left to the owner of those files.
