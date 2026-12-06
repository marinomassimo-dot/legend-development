# ADV-571 pre-registration (SCI, 2026-12-06; written before any value of a NEW gene or of the developmental comparator was opened)

Research use only. Not medical advice. Reference genotype class only. No dose, regimen or exposure figure.

## What was already read before this file (disclosed, no prediction registered for these)
Existing held results, read in full in this window: `open_questions_map.tsv` rows WO-18, IT42-Q02, IT57-Q01; `ganaxolone_chloride_recovery_20261123/README.md`; ADV-065 result and its dated lines; ADV-070 result; dossier I6 (v1 to v4); RESULT_4C; RESULT_4D; the IT46 P8 chloride scoring; `regional_baseline.tsv` and `snuc_S_line_GSE158684_genes.tsv` rows for Slc12a5, Slc12a2, Gabra1, Gabra2 (bulk only), Gabra5, Gabrd, Gabrg2. So these genes are SEEN: Slc12a5, Slc12a2, Gabra1, Gabra5, Gabrd, Gabrg2 (per class and bulk); Gabra2 (bulk only, not per class). They carry no prediction.

## Duplicate check by content (done before this file)
The rows answer: E_GABA unmeasured (all three rows), bulk and per-neuron Slc12a5/Slc12a2 (I6 v4, ADV-070). They do NOT hold: (1) per-neuron GABA-A alpha2, alpha3, alpha4 and beta1/2/3, gamma1/3 in the S-line deposit; (2) bulk alpha3, alpha4, beta1, gamma1, gamma3, KCC3/KCC4 (Slc12a6, Slc12a7) and the WNK-SPAK chloride regulators; (3) any wild-type developmental comparator for the size of a transcript shift; (4) a corpus-wide search of held full texts for a published statement on chloride or GABA polarity in Wwox-deficient neurons. This window does (1) to (4) and nothing else.

## Question, comparator, unit
Does any held Wwox transcript datum say the native GABA-A driving force is depolarising, shunting or hyperpolarising, and is any shift large enough to matter?
- **Comparator for size (defined before comparing):** the wild-type whole-brain change between P14 and P28 (held E-MTAB-6798 mouse time course, whole brain, 4 replicates per age, RPKM) for the same gene, in log2; a Wwox shift "matters" for the chloride question only if |C| is at least 0.5 log2 AND at least the size of the wild-type P14-to-P28 step in the same direction of maturation AND outside the largest held control-versus-control background for that gene in the bulk table (P3a background). Anything else is "not large enough to matter at this resolution".
- **Units:** bulk P17 cortex and hippocampus, animal = one GEO column (assumed one animal per column; as in ADV-068/070), 2 to 4 per arm; single-nucleus GSE158684, hippocampus, P17, one pool per genotype, unit = nucleus (pseudo-replicated, no significance claimed); same class rule and code path as [4c] (marker-set argmax; classes excitatory, inhibitory, astrocyte, oligodendrocyte, microglia; readable if at least 30 expressing nuclei per genotype).
- Species: mouse for all numbers.

## Two explanations, predicted observable, counterexample
- **E1 (depolarising or shunting-leaning chloride state in neurons):** neuronal KCC2 (Slc12a5) lower and NKCC1 (Slc12a2) higher or unchanged, plus an immature-like GABA-A alpha composition (alpha2/alpha3 relatively higher against alpha1 than in control). Predicted observable: per-neuron Slc12a5 C at or below -0.4 log2; alpha1/alpha2+3 ratio lower in KO.
- **E2 (no neuronal chloride-handling transcript shift; any gradient defect, if present, is post-transcriptional or activity-driven):** per-neuron Slc12a5 C within +-0.4, NKCC1 not up, alpha composition not shifted beyond what the control-line background and the wild-type developmental step allow.
- **Counterexample to E2:** a per-neuron (or animal-separated bulk) Slc12a5 fall of 0.5 log2 or more that survives the stage covariate in two or more contrasts. **Counterexample to E1:** the existing per-neuron Slc12a5 C = +0.01 (excitatory, seen) already leans against it; a new alpha-subunit ratio shift in the immature direction would be needed to keep it.
- **Honest limit fixed in advance:** a transcript is not a gradient (ECl sets driving force; none of the held tables measures it). Even the strongest outcome here only re-orders hypotheses; it cannot sign the premise.

## Predictions for the NEW genes (bins on C = log2 KO over control, per class, S-line hippocampus P17; probabilities for at or below -0.4 / middle / at or above +0.4)
Excitatory nuclei: Gabra2 0.20 / 0.55 / 0.25; Gabra3 0.20 / 0.60 / 0.20 (readable only if at least 30 nuclei express it); Gabrb1 0.20 / 0.60 / 0.20; Gabrb2 0.15 / 0.65 / 0.20; Gabrb3 0.20 / 0.60 / 0.20; Slc12a6 (KCC3) 0.20 / 0.65 / 0.15; Wnk1 0.15 / 0.70 / 0.15. Inhibitory nuclei: Gabra2 and Gabrb3 0.20 / 0.55 / 0.25. Unreadable rows are reported as not readable, not as zero.
Alpha ratio R = log2(Gabra1 / (Gabra2 + Gabra3)) per class, KO minus control: prediction in excitatory nuclei, |delta R| below 0.5 with probability 0.7; the held Gabra1 excitatory +0.42 is seen, so a rise of R in KO is expected (not an immature-like shift).
Bulk (cortex S line, 3 v 4 animals; hippocampus S line, 3 v 2): Gabra3 and Gabra4 within +-0.5 log2 in both with probability 0.6; Slc12a6 and Slc12a7 within +-0.5 with probability 0.65.
Developmental comparator: Slc12a5 rises from P14 to P28 in wild-type whole brain by at least 0.3 log2 with probability 0.7; Gabra1 rises by at least 0.3 with probability 0.7; Gabra2 and Gabra3 fall from P14 to P28 with probability 0.7 (alpha1 up, alpha2/3 down is the usual maturation direction; the whole-brain table is a different preparation from layer II/III cortex and is a scale comparator only, not an age-matched curve).
Size rule: the number of new bulk or per-neuron rows that meet "matters" (see comparator) is at most 2 with probability 0.75.

## Published-statement search (check 3, recipe; fixed before the second reading)
Corpus: `files/fulltext` files that mention WWOX/Wwox/WOX1 (603 files, 2026-12-06); search terms: KCC2, NKCC1, SLC12A2..7, E_GABA, GABA reversal, chloride gradient/homeostasis/extrusion/equilibrium/transport/reversal, depolarising or excitatory GABA, gramicidin, perforated patch, bumetanide; a hit counts only if a WWOX term lies within 500 characters. Every hit in a paper centred on Wwox is opened at primary level. Written "not found after: strings, corpus, date", never "never".

## What each outcome changes
Support for depolarising/shunting in held data stays at: no measurement; transcripts do not sign it. If E2 holds, the premise stays an unmeasured premise with the named measurement (perforated-patch E_GABA in the same layer II/III cells, per-animal, two ages, with the control line). No card edited; consumers listed.
