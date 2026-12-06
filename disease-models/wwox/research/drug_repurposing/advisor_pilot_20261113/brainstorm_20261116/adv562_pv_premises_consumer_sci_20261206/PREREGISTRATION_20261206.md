# ADV-562 pre-registration (written before any matrix was opened by this window)

Question of the side check: the same deposit (GSE158684, mouse hippocampal nuclei, P17, Syn-Cre deletion, one pool per arm) is quoted twice for inhibitory nuclei and Pvalb.
Two committed tables disagree on the size of the inhibitory class:
- RP-019 addendum (strict rule: Gad1+Gad2+Slc32a1 UMI >= 2 and Slc17a7+Camk2a+Satb2 UMI = 0; all barcodes): control 46 inhibitory nuclei, knockout 58; Pvalb detected 1 and 2.
- Card tables (continuous_compounds/*/cell_types.tsv, A2 classifier in ganaxolone_20261123/analyze.py: library >= 500 UMI, argmax of normalised marker scores, floor 0.2): control 246, knockout 293; Pvalb positive nuclei 18 and 9, Pvalb UMI 30 and 10.

Explanation E1 (classification rule): the two numbers differ because the strict rule excludes nuclei carrying any excitatory-marker UMI and requires >= 2 inhibitory UMI, while the argmax rule does not.
Explanation E2 (not the rule): the difference comes from the nucleus universe (barcode filter) or from an error in one table.

Predictions fixed before running:
1. Strict rule on all barcodes reproduces 46 / 58 and Pvalb 1 / 2 (addendum correct).
2. A2 rule reproduces 246 / 293 and Pvalb positive 18 / 9.
3. Under E1 the strict rule applied to the library >= 500 subset stays near 46 / 58 (within a factor 1.5), and most A2-inhibitory nuclei carry at least one excitatory-marker UMI.

Counterexample to E1: the strict rule on the library >= 500 subset gives >= 100 inhibitory nuclei per arm, or fewer than half of A2-inhibitory nuclei carry an excitatory-marker UMI.
Counterexample to "both are tables of one deposit": either table is not reproduced from the deposit.
Replicate unit: one pooled specimen per genotype (nuclei are not replicates). No test is run.
