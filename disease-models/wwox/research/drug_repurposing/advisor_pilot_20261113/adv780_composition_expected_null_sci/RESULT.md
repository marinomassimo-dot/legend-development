# ADV-780 — composition-expected null for the File013 Syn1 arm

Seat: Science. Date: 2026-12-21. Perimeter: held public material only, read-only; no download, spend, outside contact, ranking change or registry edit. Transcript level only: nothing here is a protein, function, compound, efficacy or medical statement.

## Bottom line

1. **Step 0 landed** (`step0_top132_lineage_control_vectors.tsv`, `step0_class_fractions.tsv`): all 132 genes with padj < 1e-6, each with its lineage label under the ADV-774 rule, plus the control per-class expression vector (CPM and UMI per nucleus, nine classes) and the control and KO class fractions. The 132 distinct symbols and the labels match the temp `top132_grp.json` (sha256 starts 197cfb0ecbcc3075, intact on disk, not re-derived). Label counts: OL 46, broad 43, low_detect 18, microglia 12, astro 10, not_in_nuclei 3.
2. **Cell composition alone explains about a third of the oligodendrocyte fall, not all of it.** On the 45 evaluated OL genes the Syn1 column has median log2 -1.19; the composition expectation at the observed fractions is -0.35 (residual -0.78, IQR -1.03 to -0.67). Observed and expected share a sign for 44 of 45 and the observed fall is larger than expected for 45 of 45 (correlation 0.72). Even with the myelinating (MFOL) and mature (MOL) fractions set to zero, which is outside the sweep, the expectation is -0.69. So no point of the sweep, and no point beyond it, closes the calibration gap.
3. **The instrument ranks but does not calibrate.** It is biased in one direction (under-predicts the size of the fall), not in both, so it is not the "mispredicts in both directions" case that closes the route. It has relative resolving power (0.72) and no absolute resolving power. Per the brief the bias (-0.78) is carried as a stated caveat and not subtracted.
4. **Gamt is not composition-explained, but it is not separable from the oligodendrocyte ladder either.** Syn1 -1.11; expectation -0.21 (range -0.34 to +0.09 over the sweep); residual -0.91 (range -1.20 to -0.77), sign robust. That residual sits at the 33rd percentile of the 45 calibration residuals: it carries the same unexplained shortfall as a typical OL gene. Gamt's control nuclei profile (UMI per nucleus: MFOL 0.151, MOL 0.092, astrocyte 0.038, excitatory 0.019) puts it on the ladder. Reading: Gamt behaves like the OL genes, including their under-prediction. This does not convert RP-077's thread to "composition-explained", and it does not leave it as an independent signal either; it is "OL-ladder-like with the ladder's own unexplained part".
5. **Coq4 is not composition-explained and lies outside the calibration range.** Syn1 -1.99; expectation -0.01 (-0.03 to 0.00); residual -1.98, sign robust, more negative than all 45 calibration residuals (range -1.78 to -0.20). Its control nuclei signal is excitatory (231 of 313 UMI; 0.145 per excitatory nucleus against 0.048 MFOL), and the excitatory fraction moves only 0.51 to 0.44, so composition predicts nothing. **Lineage of Coq4 in the nuclei pool: excitatory-dominant, low count (313 UMI over 9 classes), so a weak call.** Caveats that cut against promoting it: the per-line ratios are -0.69 (null, n=2 v 3), -1.94 (Nestin, 2 v 2), -1.99 (Syn1, 3 v 2), so the pooled -1.52 hides a 1.3 log2 spread; the pooled padj is 1.6e-4 (rank 453) and padj orders the list, it decides nothing. A residual that survives the sweep is the brief's "first per-cell transcript candidate" in form only: it labels a per-cell change, not a less-mature versus a directly affected cell, and says nothing about "downstream of Wwox" versus "downstream of a sick P17 brain".
6. **The operator's four routes, composition removed** (Syn1 observed / expected / residual, residual range over the sweep; full table in `model_residuals.tsv`). Every route except Gamt and Coq4 is small in absolute size.

| Route | Gene | Obs | Exp | Residual (sweep range) | Sign |
|---|---|---:|---:|---|---|
| CoQ | Coq4 | -1.99 | -0.01 | -1.98 (-1.99..-1.96) | robust neg |
| CoQ | Coq2 | -0.48 | -0.01 | -0.48 | robust neg |
| CoQ | Coq7 | +0.30 | +0.10 | +0.19 | robust pos |
| CoQ | Coq9 | +0.45 | +0.04 | +0.41 | robust pos |
| Creatine | Gamt | -1.11 | -0.21 | -0.91 (-1.20..-0.77) | robust neg, OL-like |
| Creatine | Ckmt1 | -0.46 | +0.01 | -0.47 | robust neg |
| Creatine | Ckb | -0.18 | +0.09 | -0.27 | robust neg |
| Creatine | Slc6a8 | -0.02 | -0.08 | +0.06 | robust pos (tiny) |
| Creatine | Gatm | +0.14 | -0.07 | +0.21 (-0.02..+0.34) | **sign flips: not reportable** |
| Flavin | Rfk | -0.10 | +0.04 | -0.13 | robust neg |
| Flavin | Flad1 | -0.73 | -0.01 | -0.72 | robust neg |
| Flavin | Slc52a2 | -0.30 | +0.04 | -0.34 | robust neg |
| Flavin | Slc52a3 | -0.07 | n/a | n/a | uninformative (<30 control UMI) |
| Other | Gpd2 | -0.38 | +0.02 | -0.40 | robust neg |
| Flagged | Gfap | +2.50 | +0.24 | +2.27 | robust pos |
| Flagged | Txnip | +1.37 | +0.06 | +1.31 | robust pos |
| Flagged | Slc6a6 | +0.57 | -0.05 | +0.62 | robust pos |
| Flagged | Gpt2 | -0.74 | +0.10 | -0.84 | robust neg |
| Flagged | Smox | -0.49 | +0.12 | -0.61 | robust neg |
| Flagged | Gpnmb, Pex6 | +4.01, -0.98 | n/a | n/a | uninformative (<30 control UMI) |

   What this does and does not do to the operator's comparison: on this sheet **composition does not explain the riboflavin or creatine signals away**, because composition predicts almost nothing for any of them except Gamt. That is different from the "empty on both sides" the brief anticipated, and it should not be read as support either: Flad1 -0.72 and Slc52a2 -0.34 have a robust negative residual but padj 0.053 and 0.52 on the pooled sheet (ADV-774), and a residual is not significance. What the residual adds is only that composition is not the reason these genes are flat or small. The brief's expected conversion of RP-079 / RP-077 to "composition-explained" is **not** supported for either Coq4 or Gamt. Gamt cannot be separated from the OL programme; Coq4 is outside it.

## Method (fixed before computing)

- Classes and counts re-derived from GSE158684 with the ADV-774 rule (`nuc_class.py`: nine marker-composite classes, library >= 500 UMI, class = argmax of the composite scaled by the 99th percentile if >= 0.2); the re-derived UMI matrices are byte-identical to the ADV-774 temp matrices. Unassigned nuclei dropped (25 control, 47 KO).
- **Every class and fraction printed before any was used** (assigned nuclei, control / KO): exc 1,596 / 1,262 (0.506 / 0.439); inh 246 / 293 (0.078 / 0.102); astro 417 / 479 (0.132 / 0.167); microglia 167 / 171; OPC 242 / 352 (0.077 / 0.123); COP 63 / 78; NFOL 121 / 95; MFOL 186 / 49 (0.059 / 0.017); MOL 119 / 94 (0.038 / 0.033). Note the ranking's "186 of 3,182 against 49 of 2,920" is MFOL only; MOL is nearly unchanged (0.038 to 0.033).
- Expectation per gene: sum over classes of fraction x control per-nucleus UMI, for KO fractions against control fractions, each mixture normalised by its own total UMI per nucleus (a stand-in for size-factor normalisation; the alternative, median-of-ratios, was not run), log2. Residual = File013 Syn1 per-genotype log2 ratio minus expectation. The Syn1 line is S-Control and S-KO in File013 and GSE158684 is the Syn1 nuclei pool.
- Sweep (n = 1 per genotype, KO fractions not asserted): MFOL KO fraction 0.5x to 3x observed (0.0085 to 0.0512), MOL 0.5x to 1.5x observed (0.016 to 0.049), 7 x 3 grid, other classes rescaled. A gene is reportable only if the residual sign holds in every grid cell.
- Calibration fixed beforehand: positives = the 45 OL genes down in the top 132; negatives = the flat classes' own markers (excitatory Slc17a7, Camk2a, Satb2; inhibitory Gad1, Gad2, Slc32a1; astrocyte Aqp4, Aldh1l1, Slc1a2). Negatives: observed minus expected is within 0.45 log2 for 6 of 9 (Gad1 0.42 is the largest of those); the other three are Satb2 (obs -0.84, exp -0.14), Aqp4 (obs +0.85, exp +0.29) and Slc1a2 (obs -0.31, exp +0.25). So the flat classes are predicted flat, with errors of up to 0.7, the same order as a quarter of the OL shortfall; n = 3 per class, descriptive only.
- Over the other genes of the 132 (`top132_other` rows): 38 robust positive, 23 robust negative, 19 uninformative (<30 control UMI), none flips; I did not interpret them.

## Forbidden readings, observed

- The model is least reliable for the structural myelin genes (nuclear RNA under-represents myelin-compartment transcripts); the 45-gene mismatch is therefore partly a model limit, not a biological finding. It is an upper bound on how much of the shortfall could be biology, not an estimate of it.
- A negative residual labels a per-cell change; it does not separate a less-mature cell from a directly affected one. The nine classes are coarse bins on a continuous maturation ladder: a KO nucleus that is called MOL but is less mature than a control MOL contributes a per-cell shortfall inside the class, which the model cannot distinguish from direct effect.
- No signal here separates "downstream of Wwox" from "downstream of a sick P17 brain".
- No compound, ranking, efficacy or protein-level claim follows. Gatm's sign flip is not reportable and is not interpreted. Gpnmb, Pex6 and Slc52a3 are uninformative in this nuclei pool.

## Depth and limits

- Depth: File013 TBL (the ADV-774 extract of every row); GSE158684 matrices RECOMP (nuclei classes and UMI matrices); Repudi 2021 not re-read in this increment. The brief's pointer, that Repudi 2021 answers composition directly with Olig2-Cre and GFAP-Cre ablation and a wild-type-OPC co-culture, is taken from the brief and from ADV-774's targeted read and is **not checked here**. The model is an indirect test, so what Repudi concludes about composition takes precedence over this residual.
- One pool per genotype; fractions are from n = 1 each; the sweep bounds the fraction uncertainty, not the pool-to-pool one (so a KO fraction outside the sweep is not excluded, but even MFOL = MOL = 0 leaves the gap).
- Coq4 and Gamt rest on 313 and 103 control-nuclei UMI respectively; a class profile from 100 to 300 UMI is thin. Gamt's ladder profile is the stronger of the two.
- Bulk hippocampus, P17, n = 3 v 2 in the Syn1 arm; File012's hippocampus columns are the same libraries and are not replication.
- The decision rule in the brief ("a model that mispredicts its own calibration set in both directions") is not met; "composition explains less than half of the positive control" is, and it follows that for any gene the composition-explained share cannot be taken as the whole of a fall that looks lineage-like.

## Files

| File | Content |
|---|---|
| `step0_top132_lineage_control_vectors.tsv` | 132 rows: rank, symbol, ensg, pooled l2fc, padj, per-line l2, lineage label, specificity ratio, control UMI, control CPM x 9 classes, control UMI per nucleus x 9 classes |
| `step0_class_fractions.tsv` | nine classes: control and KO nuclei, fractions, control total UMI |
| `model_residuals.tsv` | 155 gene rows: reporting set, 45 calibration positives, 9 calibration negatives, other top-132 genes |
| `composition_model.py` | code; run with `python3 -I`; inputs are the ADV-774 temp extracts (f013_ranked.json, nc_*_U.npy) |
| `model.log` | output of the run |

If the temp extracts are gone, re-derive them under the recorded rule (`nuc_class.py` for the matrices, `grp013.py` for the labels, both ADV-774); the class counts above identify them.
