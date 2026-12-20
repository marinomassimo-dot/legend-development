# ADV-776 pre-registration (written before any contrast was computed)

Seat: Science (`scientist`). Date: 2026-12-20. Brief: `assignments/ADV-776.md` (root checkout). Perimeter READ_ONLY on held files; no download, spend, outside contact, publication, ranking change, timer or new tool.

## Corrections to the brief's premises, found before computing

1. The TPM header prints **14 libraries in 6 groups**, not 12 and not 5: S_Ctrl 2, S_KO 3, N_Ctrl 2, N_KO 2, KO 2, WT 3 (full print in `step0.txt`). The structure matches `crosscheck.py` and `processing.md`; no correction to the code path is needed.
2. The "Wwox transcript loss" values the brief quotes from `crosscheck.tsv` (Nestin-HPC total -0.494, major_record -0.654) are the **ALPL** panel rows of that script, the same numbers as the ALPL column of `processing.md`. They are not Wwox. The calibrator in this result is computed here for Wwox itself.
3. The 46-gene set is not in a landed artefact. It exists only in the previous Science seat's job temp file (`top132_grp.json`, column `grp == "OL"`). Rule as recorded in `FILE013-UNBIASED-RANKING.md`: genes with padj < 1e-6 in File013 (132 distinct symbols); `OL` if the oligodendrocyte-lineage nuclei classes (OPC, COP, NFOL, MFOL, MOL) show at least 2.5-fold higher per-CPM expression than the other classes in the GSE158684 control nuclei pool, with at least 30 control UMI. That set is reused unchanged, not re-ranked, and printed in the result.

## Unit, scale and groups (fixed)

- Gene value per library: sum of transcript TPM over the gene's Ensembl r92 transcripts, then log2(1 + TPM). Same mapping and scale as `crosscheck.py`.
- Arm effect for a gene: mean(KO or mutant) minus mean(control), in log2 units. Arms: Syn1 (S_Ctrl 2 vs S_KO 3), Nestin (N_Ctrl 2 vs N_KO 2), global null (WT 3 vs KO 2). Groups taken from the printed header, not by prefix guessing.
- Arm summary: the median over the set of per-gene effects; the per-gene effects are printed. Leave-one-library-out: remove each library of the arm in turn, recompute the median; report min and max.
- Calibrator: Wwox total transcript effect in each arm, same procedure.
- Cross-source check: the same 46 genes' per-arm ratios from File013 DESeq2 normalised counts (previous seat's `nul/nes/syn`), reported beside, not pooled.
- Exact floor: with 2 v 2, 2 v 3 and 3 v 2 libraries, the smallest library-label permutation p is 1/6, 1/10 and 1/10 one-sided. I report where the observed set median sits among all label permutations of that arm and state that floor; nothing is called significant at library level.

## How the three patterns will be read (fixed now; S = Syn1 median, N = Nestin median, both negative if the fall is present)

- **P1, comparable (neuron-mediated, non-cell-autonomous):** N has the same sign as S, N/S between 0.67 and 1.5, and the LOO range of N excludes zero.
- **P2, clearly larger in Nestin (a lineage-intrinsic component added):** N/S > 1.5 and the LOO range of N does not overlap the LOO range of S.
- **P3, absent or reversed in Nestin while present in Syn1 (driver, background or litter artefact leading):** N/S < 0.2 or opposite sign, with S itself present (LOO range of S excludes zero).
- Anything between these is reported as **not classifiable** and left there.
- A Nestin arm with all LOO values on one side of zero but N/S between 0.2 and 0.67 is "present but smaller", not P1 and not P3.

## Forbidden readings (from the brief, plus two of mine)

- A null in the 2 v 2 Nestin arm is not evidence of absence.
- A Nestin-minus-Syn1 difference attributes to neuroectodermal non-neuronal cells, not specifically to oligodendrocytes.
- Global > Nestin is uninformative alone: the global null is FVB, the conditional lines are mixed C57BL6/J;129sv, and it has systemic confounds.
- A shared sequencing batch cannot be established from the deposit, so cross-arm magnitudes are ordinal at best; the within-arm contrast is the reportable unit. The ratio rules above are therefore applied as an ordinal reading, and a P1/P2 result is not a measurement of the ratio.
- Mine: the 46 genes were chosen by padj in File013, which contains these same libraries. The set is selected on the signal, so a fall in the TPM table is not an independent test of the fall; only the Nestin-versus-Syn1 comparison and the global-null arm are informative about arm differences, and arm-level agreement with File013 is expected by construction.
- Mine: nuclei results (n = 1 pool per arm, four sample records each) do not transfer to these bulk libraries and are used here only for the lineage label.
- No clinical inference; nothing here is medical advice.
