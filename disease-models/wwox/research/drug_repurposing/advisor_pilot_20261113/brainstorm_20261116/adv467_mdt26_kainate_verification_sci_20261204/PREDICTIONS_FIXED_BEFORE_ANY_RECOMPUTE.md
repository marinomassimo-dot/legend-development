# ADV-467 predictions, fixed before any recomputation (SCI, 2026-12-04)

State of knowledge when written: I had read the MDT_26 report (sha256 043fa18b...ca49), the GEO series
matrix / SOFT metadata for GSE158681, GSE158682, GSE158684, GSE156243, GSE215425 (sample titles and design
only), the held perampanel_kainate_20261123 README, and the held PPxY/NETO2 files (ADV-100, B_WW1_PPXY, I8).
I had NOT computed any ratio, TPM or CPM. Numbers below that come from the report's own table are labelled
as such (report table "Abbondanza misurata", rows 49-56).

## Two explanations for "the report's numbers are right"

A. The printed values reproduce from the series' own processed files once transcripts are summed to genes
   (TPM tables are per TRANSCRIPT, column 1 = ENSMUST id, per the GEO data_processing text) and CPM is
   computed from the count tables.
B. The printed values come from a different aggregation (single transcript, different gene mapping, or a
   normalisation that is not plain CPM) and agree only in rank order (GRIK5 first), not in magnitude.

Predicted observables. A: gene-summed TPM of Grik5 in GSE158682 control/KO rows within about 5% of 182.4
(whichever arm the report averaged; arm not stated), and Grik5/Grik1 within the band the report prints.
B: more than 10% off, or off by an arm-dependent factor. My prior: A 0.65, B 0.35 (the held perampanel
package already summed TPM by gene from the same files and found the same dominance of Grik5).
Counterexample that would kill A: Grik1 gene-sum TPM in GSE158682 differing from 4.6 by more than 25%.

## Predictions on the four priority items

P1 (GEO metadata). Organism, tissue, age, library type reproduce as reported: mouse P17 whole cortex /
   hippocampus for GSE158681/2/4 (P17, not adult), human 15-week WiBR3 organoids for GSE156243, adult
   P47T for GSE215425 (age to be read from the record). The report omits age everywhere; the series
   matrix says P17 for all three mouse series. Not predicted to change any number, predicted to matter for
   interpretation (P17 is inside the myelination window; P47T is adult).

P2 (printed ratio claim). The report states GluK5 exceeds GluK1 "14 to 40 fold in every model examined".
   From the report's own table, the organoid ratio is 214.0/1.5 = about 143, outside the stated range,
   while the mouse rows give 13.9 to 40.5 and P47T rows 20.3 to 32.6. Prediction: the claim holds for
   the mouse rows and fails for the human organoid row at 1.5 CPM GRIK1 (low-count denominator).
   Counterexample: a recomputed organoid GRIK1 of 5 CPM or more would bring the ratio inside the range.

P3 (units). TPM (mouse series 1-2), a Salmon count table normalised by me to CPM (organoids), and a
   processed count matrix (P47T) are not on one scale. Predicted: GluK5-to-GluK1 ratios are insensitive
   to the unit within a series (same library-size factor cancels), but the absolute numbers are not
   comparable across the three models, and CPM ratios between two genes carry a gene-length term that TPM
   removes. Predicted size of the length term: below 1.5-fold for GRIK5 vs GRIK1 (check by transcript length).

P4 (independence). Unit of replication: GSE158681/2 = one animal per library, but the animal overlap
   between the cortex and hippocampus Syn-cKO series is NOT stated in the records (predicted: not
   checkable); GSE215425 = ten animals, with the same animal ID appearing in PFC, HPC, CTX columns
   (predicted: sample titles share M3/M2/M1/F5/F4 and M7/M6/F9/F8/F10 across regions, so "3/3
   concordant regions" is one animal set counted three times); GSE156243 = 4 KO and 2 WT organoids of one
   hESC line (WiBR3), clone and batch not recorded; GSE158684 = four pooled libraries per arm
   delivered as ONE aggregated matrix per arm (barcode suffix all -1), so per-nucleus Fisher tests
   treat nuclei as replicates: pseudoreplication, n = 1 pooled sample per arm.
   Counterexample: barcode suffixes -1..-4 would give library identity (checked: they do not).

P5 (Neto). Report: NETO1/NETO2 "fall most sharply and reproducibly" and are the only complex members
   carrying PPxY. Prediction: (i) PPHY at 390/395 supported (held UniProt check, ADV-100/B_WW1, I8),
   (ii) "fall sharply" supported only as a small, per-nucleus detection-fraction shift in ONE pooled
   snRNA experiment, with bulk Neto2 log2FC -0.42 and q = 0.074 NOT significant by the report's own
   table, and the held snRNA table giving a different Neto1 sign structure; (iii) no cited record shows
   WWOX binds NETO1/2 (held: absent from STRING and IntAct; I will recheck).
   Counterexample: a primary record reporting WWOX-NETO binding would move (iii).

P6 (GluK4/GluK5). Literature expectation: GluK4 and GluK5 are high-affinity subunits that do not form
   functional homomeric channels and assemble with GluK1-3; the report's pairing "GluK5 with GluK4 in
   hippocampus" is predicted to be a mis-statement, because a GluK4/GluK5 pair is not a documented
   functional assembly. Where this is only a transcript-level compatibility statement it says nothing
   about protein, assembly or current in these neurons. Counterexample: a primary record showing
   functional GluK4+GluK5 receptors without a GluK1-3 subunit.

## Predicted verdict mix (before reading any more)
Of about 25 checkable sentences: mostly "supported at record level" for numbers that reproduce;
"partly" for the replication/concordance statements (non-independent units); "not supported" for
(a) "14 to 40 fold in every model" (organoid), (b) the GluK5+GluK4 assembly wording if present, (c) the
per-nucleus q-values as population inference; "not checkable" for the report's own search counts (0 PubMed
hits, 40 knowledge-base nodes) and its Stouffer/BH implementation details.

## Effect on the perampanel card (predicted)
No change to the verdict that relative transcript levels do not establish receptor complexes. The only
candidate additions are limits (age P17; unit of replication; pooled snRNA), not new support. A GluK5-rich
mRNA profile is, if anything, compatible with the held recombinant finding that GluK5-containing
assemblies are the perampanel-sensitive kainate form, at mRNA level only.
