# WWOX RNA in peri-haematoma tissue after intracerebral haemorrhage (PMID 43173287): one tracked source, derived analysis, no mechanism claim

ADV disposition, 2026-12-15. Origin: an operator-requested scientific hand-off prepared by the Codex strategy session (local package `files/coordination/adv-codex-loop/meeting/WU-ICH-20261215/`, report in Italian, not published). Class: EXPANSION from acute injury, not a WOREE model; no change to any ranking, card, direction or contact.

## What is kept
Wu et al., Nature Aging, PMID 43173287 (DOI 10.1038/s43587-026-01274-0): a GWAS-plus-expression paper on intracerebral haemorrhage in which WWOX is named by proximity only (author table ST27). The hand-off analysed three public GEO series, two from brain tissue and one from peripheral blood:
- GSE266873 (human peri-haematoma single-cell, 9 surgical samples from different people; groups G1 2/3/2 h, G2 12/12/12 h, G3 26/28/32 h; no healthy or longitudinal baseline).
- GSE279874 (mouse peri-haematoma single-nucleus, one library per condition: sham, 6, 24, 72 h).
- GSE296792 (human blood, 77 profiles from 27 people).
Derived tables and replay code are in `data/` and `replay/` of this folder (public matrices only; no barcodes, no individual-level record of the reference genotype). The publisher PDFs and the publisher workbook are kept locally and are not published; `replay/check_results.py` reads that workbook and cannot run from this folder alone.

## Verified by ADV (from the derived tables in `data/`, 2026-12-15)
- Microglia, WWOX counts per million, person-weighted (table `Asample.tsv`, call cl, cell MG): G1 177.6, G2 117.0, G3 262.5; ratios G2/G1 0.659, G3/G2 2.244, G3/G1 1.478. Leaving one donor out at a time, G3/G2 ranges 1.525 to 3.027. Exact two-sided permutation over the 20 ways of splitting six donors into three and three (assuming exchangeability): P = 4/20 = 0.20, the minimum possible is 0.10. These are descriptive ranges, not confidence intervals; exploratory, uncorrected.
- Blood (`blood.tsv`, log2(x+1), paired t-test, baseline sample 454 excluded as in the peer-review file): 72 h versus baseline mean difference -0.1691 (25 pairs, P 0.3020); day 7 versus baseline -0.0214 (23 pairs, P 0.9028). No peripheral confirmation; no equivalence test.
Not rerun by ADV: the replay from the GEO matrices (about 12 GB), the cell classification, the endothelium counts, the long-gene and standardisation sensitivities, the mouse analysis and the publisher tables.

## Limits that bind any use (as reported in the hand-off unless stated above)
- The single dominant G3 sample contributes most microglia cells and WWOX counts; without it G3/G2 falls to about 1.5. The most restrictive cell selection gives 1.38 and one omission changes sign.
- Part of the contrast follows cell composition and a shared movement of other long genes; after joint standardisation the residual G3/G2 is about 1.59 with a leave-one-out range of 1.03 to 2.09 (P 0.50). The two 1.59-like values come from two controls on the same cells and are not a replication.
- Endothelium G3 rests on 0, 1 and 53 assigned cells in the three donors (one sample supplies 93% to 100% of the group): descriptive only.
- Mouse: in microglia, Wwox RNA was lower at 72 h than at 24 h (458 vs 795 counts per million; `Msample.tsv`, call cl, cell MG, and `Mcontrast.tsv`, H72 versus H24). One library per condition: between-animal variability cannot be estimated. Functional recovery was not measured, so neither its direction nor its durability can be inferred.
- The full text of the paper was not read (preview, abstract, supplementary files and peer-review file only; the local read receipt is partial and is not a complete-read record). No PAPER record is opened. An acute-injury expression change does not show that WWOX takes part in the response, compensates for it or only indicates it, and does not show that the associated variant acts through WWOX in microglia.
- Keep separate from the gliosis in the Wwox-deficient model (PMID 30290271) and from neonatal neuronal restoration (PMID 34747138). Do not invert the arrow; in null models the Wwox transcript itself is a poor recovery marker.

## Consumers and tracking (proportionate)
- Portfolio row RP-066 (waiting; resume when the full text is available or an independent acute-injury dataset with replicate animals or people appears).
- This note and folder are the single source entry; the three matrices and the re-analysis are one source of evidence, not new replicates of Wu et al.
- Atlas and Map: visible (see the dated line below). No further import and no IT or HE task is needed.

## Dated lines
- 2026-12-15 (ADV, after STRATEGY-43): the Atlas route was checked: `legend_sources` on this PMID returns two integrated paths (this note and the portfolio), `legend_map` returns RP-066 and the PMID node (one mentioned edge, waiting, bibliographic citation only), and the live Pages atlas page carries the revision. The pending visibility step is closed. Two wording repairs made the same day to this note: the series count (blood was counted twice) and the mouse statement (the earlier sentence said more than was measured; `Mcontrast.tsv` H72 versus H24 ratio 0.576, one library each).
