# ADV-776 result — the oligodendrocyte-lineage fall in three hippocampal arms

Seat: Science (`scientist`). Date: 2026-12-20. Brief: `assignments/ADV-776.md`. Pre-registration: `PREREGISTRATION.md` (sha256 `c44929f9f1ea222c…`, written before any contrast was computed). Perimeter: READ_ONLY on held files; no download, spend, outside contact, publication, ranking change, timer or new tool. Transcript-level only. Nothing here is medical advice.

## Bottom line

1. **Pattern P1 (comparable), by the rule fixed in advance.** The oligodendrocyte-lineage set falls in all three arms. Median log2(1 + TPM) difference, mutant minus control: Syn1 **-1.37**, Nestin **-1.18**, global null **-1.25**. N/S = 0.86, same sign, and the Nestin leave-one-out range (-1.49 to -0.90) excludes zero. P2 (Nestin more than 1.5 times Syn1) and P3 (absent or reversed in Nestin) are not met.
2. **What that reading allows, and no more.** It is consistent with a neuron-mediated, non-cell-autonomous fall, because the Syn1 deletion is neuronal and the fall is as large there. It does not exclude a small extra lineage-intrinsic component: Nestin is not larger than Syn1 here, but the 2 v 2 range overlaps the 2 v 3 range, so a difference below the 1.5-fold bar is not resolved.
3. **A driver, background or litter artefact is not the leading explanation in this table.** P3 would have been Nestin at or near zero with Syn1 present; Nestin is -1.18 with 44 of 45 genes negative. That does not remove the confounds below, which act on all three arms alike.
4. **Cross-arm magnitudes stay ordinal.** A shared sequencing batch cannot be established from the deposit (below), so the three medians are an ordering, not a measured ratio.

## Step 0 — every group, as the table prints it (`step0.txt`)

`GSE158681_Wwox_mutant_Hippo_RNA_TPM_Table.txt.gz` (sha256 `52ff4f078fc3d760…`): columns Name, Length, EffectiveLength, then **14 libraries in 6 groups**.

| Group (as printed) | n | Columns (position, name) | Arm contrast used |
|---|---:|---|---|
| S_Ctrl | 2 | 4 S_Ctrl_1, 5 S_Ctrl_2 | Syn1 control |
| S_KO | 3 | 6 S_KO_1, 7 S_KO_2, 8 S_KO_3 | Syn1 mutant |
| N_Ctrl | 2 | 9 N_Ctrl_1, 10 N_Ctrl_2 | Nestin control |
| N_KO | 2 | 11 N_KO_1, 12 N_KO_2 | Nestin mutant |
| KO | 2 | 13 KO_1, 14 KO_2 | global null mutant |
| WT | 3 | 15 WT_1, 16 WT_2, 17 WT_3 | global null control |

The group structure agrees with `crosscheck.py` and `processing.md` (Syn 2/3, Nestin 2/2, null 3/2), so the code path is unchanged. The brief's "12 libraries" is wrong: 14. Groups were taken from this print, not guessed from prefixes (a bare `KO_` prefix would not have matched the `S_KO_` or `N_KO_` columns in any case, since the match is on the start of the name).

## Premise corrections found before computing

| In the brief | What the held files show |
|---|---|
| "Wwox transcript loss (`crosscheck.tsv`: Nestin-HPC total -0.494, major_record -0.654)" | Those rows are the **ALPL** panel (`processing.md` prints the same -0.494 under ALPL). The Wwox calibrator is computed here (below). |
| The 46-gene set is "in a landed artefact" or can be re-derived | It is in no landed file. It survives only in the previous Science seat's job temp (`top132_grp.json`, column `grp = OL`, sha256 `197cfb0ecbcc3075…`). Reused unchanged and saved here as `set46.tsv`; not re-ranked. |
| 46 genes | 46 in the set (45 down, 1 up: **Rbm3**). **Cnksr3 has no transcript in the r92 symbol map**, so 45 are evaluated; Rbm3 is among the 45. Not worked around. |

## The set and the rule

Rule as recorded in `FILE013-UNBIASED-RANKING.md`: genes with padj < 1e-6 in File013 (132 distinct symbols); labelled `OL` if the oligodendrocyte-lineage nuclei classes (OPC, COP, NFOL, MFOL, MOL) show at least 2.5-fold higher per-CPM expression than the other classes in the GSE158684 control pool, with at least 30 control UMI. The list is `set46.tsv`. **The set was selected on File013's own signal, which contains these same 14 libraries** (the GSE158681 and File013 libraries match by name, 14 of 14; `SCI-xreview2.md`). So a fall in this table is expected by construction and is not an independent test of the fall; the informative part is the comparison between arms.

## Method as run (`contrast.py`, `contrast.log`, `summary.json`, `per_gene.tsv`)

Per library: summed transcript TPM per gene (Ensembl r92 `gene_symbol`), then log2(1 + TPM). Effect = mean(mutant) minus mean(control). Arm summary = median over genes. Leave-one-library-out = drop each library of the arm in turn and recompute the median. The Wwox calibrator uses the same steps.

## Results

| Arm | Control / mutant | Median effect | LOO range of the median | Genes negative | Inter-quartile range of genes | Wwox total effect (LOO range) |
|---|---|---:|---|---:|---|---|
| Syn1 | 2 / 3 | **-1.372** | -1.464 to -1.190 | 44 / 45 | -1.68 to -1.21 | -1.562 (-1.686 to -1.492) |
| Nestin | 2 / 2 | **-1.182** | -1.487 to -0.898 | 44 / 45 | -1.57 to -0.97 | -1.918 (-2.102 to -1.735) |
| Global null | 3 / 2 | **-1.253** | -1.350 to -1.052 | 44 / 45 | -1.52 to -0.97 | -1.875 (-1.934 to -1.816) |

- The one non-negative gene in every arm is Rbm3 (+0.19 Syn1, +0.88 Nestin, +1.17 null), the one upward member of the set, so it moves the other way in all arms and more in the arms with the larger Rbm3 rise.
- Per gene, Nestin is more negative than Syn1 in 19 of 45 genes; median per-gene Nestin-minus-Syn1 = +0.16 (Nestin smaller). Null is more negative than Syn1 in 8 of 45; median +0.21. Among 44 genes with a Syn1 fall below -0.2, the median per-gene ratio Nestin/Syn1 is 0.90.
- **Largest differences** (Syn1 versus Nestin, log2 units): Mog -2.31 vs -1.08, Mbp -2.24 vs -1.38, Mobp -2.65 vs -1.57, Plekhh1 -1.71 vs -0.97, Fa2h -1.68 vs -0.93, Tspan2 -1.81 vs -1.07, Cers2 -1.35 vs -0.75 (all smaller in Nestin); Josd2 -1.44 vs -1.99 and Cnp -2.18 vs -2.11 are among the few larger or equal in Nestin. The highest-expressed myelin genes, where the TPM is least affected by the log compression, are smaller in Nestin than in Syn1 in this table.
- **Exact floor.** In each arm the observed median is the most extreme of all library-label permutations (rank 1 of 10 for Syn1, 1 of 6 for Nestin, 1 of 10 for null). That equals the floor of a 2 v 3 or 3 v 2 comparison (one-sided 0.10) and of a 2 v 2 comparison (one-sided 0.167). Nothing is significant at library level and none of these arms can be; the evidence is the effect size and its consistency across 45 genes, which are not independent (they co-move as one programme).
- **Cross-source check, File013 DESeq2 normalised counts** (the previous seat's per-arm ratios, pseudocount 1, same 45 genes): median Syn1 -1.19, Nestin -1.21, null -1.15; 44 of 45 negative in each; correlation of the per-gene vector with the TPM effects 0.83 (Syn1), 0.91 (Nestin), 0.92 (null). On that scale the three arms are about equal, which agrees with P1 and is consistent with the same libraries read two ways. This is one set of libraries seen twice, not two replicates.

## Wwox as calibrator

The deletions are visible in the bulk transcript, in the expected direction in all three arms: Syn1 -1.56, Nestin -1.92, null -1.87 (log2(1 + summed TPM)). The log compression at a few TPM understates the loss (File013 DESeq2 puts null at about -3.3 and Syn1 at about -2.4). Two readings follow, both descriptive: the Syn1 neuronal deletion removes most of the bulk Wwox signal (0.81 of the Nestin fall), and the oligodendrocyte-lineage fall tracks neither the arm's Wwox loss nor the deletion cell type (-1.37 against -1.56 in Syn1, -1.18 against -1.92 in Nestin). Per unit of Wwox loss the Nestin arm is not larger. The calibrator confirms the genotype contrast exists in each arm; it cannot say what drives the fall.

## Reading against the pre-registered patterns

| Pattern | Rule fixed in advance | Observed | Met |
|---|---|---|---|
| P1 comparable | same sign, N/S 0.67 to 1.5, Nestin LOO range excludes zero | N/S = 0.86; Nestin LOO -1.49 to -0.90 | **yes** |
| P2 clearly larger in Nestin | N/S > 1.5 and LOO ranges do not overlap | 0.86; ranges overlap (-1.49 to -0.90 against -1.46 to -1.19) | no |
| P3 absent or reversed in Nestin | N/S < 0.2 or opposite sign, with Syn1 present | 0.86 | no |

I accept the three-pattern framing as workable on this contrast. It can only separate gross differences: at N = 2 a Nestin median would have had to fall below about -2.06 to meet P2, and at the other end it would have had to lie within about -0.27 of zero to meet P3.

## What this does not support

- The forbidden readings fixed in the pre-registration hold: no absence from the 2 v 2 arm, no oligodendrocyte-specific attribution of any Nestin-minus-Syn1 difference, no weight on global versus Nestin alone (global null is FVB; the conditional models are C57BL6/J;129sv mixed, so only Syn1 versus Nestin is a usable cross-geometry comparison), and no cross-arm ratio as a measurement.
- **Bulk RNA cannot tell fewer oligodendrocytes from less expression per oligodendrocyte.** The nuclei pool (one matrix per arm, four sample records each, no animal field) shows a smaller myelinating-oligodendrocyte fraction in the knockout pool, and the compartment-shift reading from the round concerns that, but one pool per arm does not transfer to these bulk libraries. This table adds that the same direction appears with a neuronal-only and a pan-neuroectodermal deletion; it does not add which cell-level change underlies it.
- **Shared batch not established.** The deposit shows no run, lane or batch field: the SRA experiments behind GSE158681 are all `hup` (no runs), the sample records carry tissue, age and genotype only, and there is no animal or litter field. All three arms are P17 hippocampus, which fits a common processing run but does not show one. A same-batch or same-litter artefact acting on all three arms equally is not excluded and would not produce a difference between arms. Colony background is stated in no open source (ADV-777).
- The three-arm agreement of the fall is the same finding File013 already printed, now seen in a second file derived from the same libraries; it adds no replicate.

## Depth declared

| Point | Depth |
|---|---|
| TPM table (all 14 libraries, transcript rows summed over the r92 map) | TBL, values read for 46 genes + Wwox |
| Ensembl r92 cdna headers | REPO, `gene_symbol` field only; Cnksr3 absent |
| 46-gene set and File013 per-arm ratios | REPO-derived temp from the previous seat's job; reused, hash given |
| Nuclei lineage label | taken from the recorded rule; not recomputed |
| Colony, batch, litter | none: not recorded in any deposit read |

Files in this folder: `PREREGISTRATION.md`, `step0.txt`, `contrast.py`, `contrast.log`, `summary.json`, `per_gene.tsv`, `set46.tsv`, this file. About 40 KB. Nothing committed.
