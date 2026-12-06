# ADV-563 pre-registration (written and committed before any matrix of GSE158684 was opened by this window)

Not medical advice. Reference genotype class only. No dose or exposure figure anywhere.

What this window knew before writing: the ADV-562 result (strict rule 46/58 inhibitory nuclei, Pvalb-positive 1/2; A2 rule 246/293, Pvalb-positive 18/9, Pvalb UMI 30/10), the delivered script `recompute_inhibitory_rules.py` (read, not edited) and its tsv, and earlier work found by the content check (IT13b `snrna_it13b_pv_20261031` and IT14 p1b `gse158684_verify_it14_p1b_20261101`: producer 3 vs 5 and verifier 4 vs 2 Pvalb-defined PV nuclei in the inhibitory class, rules R0/R1, Pvalb UMI in all nuclei 70 vs 37; 36 of 70 control Pvalb UMI sit in nuclei flagged as doublets against 11 of 37 in knockout). No ladder cell below was computed or seen before this file.

Deposit: GSE158684, mouse hippocampal nuclei, P17, neuron-targeted deletion; two matrices (ctrl 3182 nuclei, ko 2920 nuclei); one pooled library per genotype, library of origin lost. Replicate unit: one pool per arm (n = 1 per genotype); nuclei are not replicates. No test, no p-value, no direction claim about biology.

## Question
Does any Pvalb direction (Pvalb-positive fraction among inhibitory nuclei, KO versus control) survive a ladder of inhibitory-identity rules on the same files?

## Ladder (fixed now)
Counts are raw UMI per nucleus, all barcodes (no library filter: ADV-562 showed library >= 500 removes none).
Inhibitory-evidence axis (Pvalb and Sst never enter an identity rule):
- G1: Gad1 >= 1; G1b: Gad1 >= 2
- G2: Gad2 >= 1; G2b: Gad2 >= 2
- V1: Slc32a1 >= 1
- S1, S2, S3, S5: Gad1+Gad2+Slc32a1 UMI sum >= 1, 2, 3, 5
- T2: at least two of the three genes with >= 1 UMI
- L1, L2: lineage panel disjoint from the GABA-synthesis/transport genes: Dlx1+Dlx2+Dlx5+Dlx6+Arx+Erbb4 UMI sum >= 1, >= 2 (genes missing from the feature table are listed and dropped, not replaced)
Excitatory-exclusion axis (E = Slc17a7+Camk2a+Satb2 UMI sum, as in the strict rule; E+ = E plus Slc17a6+Neurod6+Neurod2):
- X0 none; X1 inhibitory evidence sum > E; X2 E <= 1; X3 E = 0; X4 E+ = 0.
(For L1/L2 the "inhibitory evidence sum" in X1 is the Gad1+Gad2+Slc32a1 sum.)
Anchors, reproduced for continuity: STRICT (= S2 x X3) and the A2 rule of ADV-562 (taken from the delivered script's output, not re-derived).
Reported per rule and per arm: inhibitory nuclei, Pvalb-positive nuclei, Pvalb UMI, Pvalb-positive fraction, Sst-positive nuclei, Sst UMI, Sst-positive fraction, median total UMI of the inhibitory set; per rule: sign of (KO fraction minus control fraction) for Pvalb and for Sst, and the KO/control ratio of the fractions where both are defined.
Also reported: among Pvalb-positive nuclei of the most permissive rule per arm, how many carry any E UMI (a doublet/ambient pointer, not a classification).

## Decision rules (fixed now)
- A rule is evaluable for Pvalb if the two arms together have >= 5 Pvalb-positive nuclei in the inhibitory set; otherwise it is "thin" and carries no sign.
- Sign of a rule: KO-lower, KO-higher or tie (equal fractions).
- Reading S (stable): >= 90 percent of evaluable rules share one sign.
- Reading C (classification-driven): both signs each in >= 25 percent of evaluable rules.
- Anything else: intermediate, reported as such.
- Sst is run as contrast with the same thresholds.

## Predictions (before the matrices are opened)
P1. Reading C for Pvalb. Sign KO-higher or tie at the strictest exclusion (X3, X4) with evidence sum >= 2, and KO-lower at X0 and X1; the flip tracks the excitatory exclusion more than the evidence threshold. Rationale: more than half of control Pvalb UMI sits in nuclei that carry both neuronal classes (IT13b), which the strict exclusion removes and the relaxed rules keep.
P2. The number of evaluable rules under X3/X4 is small (<= 40 percent of the ladder cells there), because Pvalb-positive nuclei are 3 in the strict rule.
P3. Sst is stable KO-higher (Reading S) across evaluable rules (IT14 p1b: 3 vs 9 and 3 vs 14 of 56 to 69 inhibitory nuclei; addendum: 5 vs 10).
P4. The set definitions disagree strongly: the Gad1-only and Gad2-only sets differ from each other and from S2 by more than 2-fold in size.
Two readings of the result, stated for either outcome: if Reading S holds, the A2 direction is not an artefact of the rule but is still one pool per arm and no Wwox datum; if Reading C holds, the sentence "Pvalb down in inhibitory nuclei" cannot be carried from this deposit.

## Counterexamples
- To P1: one sign in all evaluable rules with excitatory exclusion varied from none to strict (Reading S).
- To P3: Sst changes sign across evaluable rules.
- To the independence of the lineage-panel rules: L1/L2 reproduce the S-rule sets (overlap > 90 percent); the overlap is reported.
