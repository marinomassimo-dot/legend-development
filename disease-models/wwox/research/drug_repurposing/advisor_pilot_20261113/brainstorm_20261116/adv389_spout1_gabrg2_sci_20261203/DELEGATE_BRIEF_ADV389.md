# Verifier brief, ADV-389 (sonnet, effort medium; one delegate)

You are an independent verifier. Two source texts, converted from XML to plain text, are the only evidence:

- `/home/desktop/.claude/jobs/90c6689e/tmp/src/spout1.txt` (a peer-reviewed article on missense variants of one gene, in patient fibroblasts)
- `/home/desktop/.claude/jobs/90c6689e/tmp/src/gabrg2.txt` (a preprint on truncating variants of one gene, in HEK293T cells and mice)

For each numbered claim below, answer exactly one of CONFIRMED, NOT SUPPORTED BY THE TEXT, or WRONG (state what the text says), and give the line number and a short verbatim quote (under 25 words). Figures are not available; do not guess what a figure shows. Do not read other repository files. Do not carry any drug amount, dose or concentration into your answer (the texts print some; skip them). No individual-level detail beyond what a claim needs.

Claims on the first text (SPOUT1):
1. The qPCR primer positions within the transcript are not stated (only sequences are listed).
2. The replicate statement for the Fig. 3 legend is "triplicates of controls n = 2, patients n = 2", and the two patient lines are both from one family (check the Fig. 3 legend and which family each patient belongs to).
3. No cycloheximide chase, pulse-chase, proteasome inhibitor, lysosome inhibitor, or soluble/insoluble (pellet) split appears anywhere in the Methods or Results.
4. The only cell-based assays for the third variant (the one in the third family) are none: the text cites reduced protein levels for it by pointing to Fig. 3, but the methods name no patient cells for that variant.
5. The Discussion contains the sentence that mRNA levels show "no alterations of the mRNA stability".
6. The antibody was raised against the full-length protein and no epitope is stated.
7. For the second variant, protein was measured in "total protein extracts" (Fig. S1), and the nuclear/cytosolic fractionation was used only for the first variant.
8. The immunofluorescence result is a REDUCTION of nuclear foci in patient cells relative to controls, and no counts or n are given in the Fig. 4 legend.

Claims on the second text (GABRG2 preprint):
9. No transcript (mRNA) measurement is reported anywhere in Methods or Results.
10. No translation inhibitor, chase, or proteasome or lysosome inhibitor is applied to the variant subunit's abundance; the only inhibitor named is used inside the proteasome-activity assay as a specificity control.
11. No detergent-solubility split (soluble against insoluble pellet) is described; the fractions are sucrose-gradient compartments and microsomes.
12. The cell-temperature experiment text gives lysate proteasome activity for wild-type-subunit cells at 0, 0.5, 1 and 2 h at 31 C as 2907, 1691.8, 1467.8, 1173.1, and for the mutant-subunit cells as 4010.6, 3849.8, 3049.4, 2875.0; at 40 C wild type 2303, 2864.4, 3634.2, 4789.2 and mutant 4066.4, 4811.8, 3608.2, 2295.2. Check each number against the text and say whether units are stated.
13. The Results text and the Figure 1 legend assign different panel letters to the same graphs (text: alpha1 in C and E, gamma2 in D; legend: alpha1 graph D, gamma2 graph E).
14. The key point that the compound "facilitate[s] the mutant protein degradation" is stated in the abstract, and no experiment in the Results measures degradation of the mutant subunit (no chase, no inhibitor on the subunit).
15. After co-expression of the chaperones, the text reports a change in the high-molecular-mass complex band (0.63, 0.41, 0.20 of the empty-vector condition) and does not report the monomer level.
16. The number of independent units is stated as "N = 5 batches" for the HEK293T panels of Fig. 1, 4 and 6 and "n = 4 mice" for the microsome panels of Fig. 2.
17. Placeholder citations such as "(XX)" remain in the Discussion.

Also list, in a short paragraph, anything in the two texts that is a separating assay for synthesis versus degradation versus solubility that these claims overlook (a perturbation, a fraction, a transcript or half-life measure). If none, say none, and say which sections you read.

Write your answer as a markdown table (claim number, verdict, line, quote) to `/home/desktop/legend-development/.claude/worktrees/sci_adv389_20261203/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv389_spout1_gabrg2_sci_20261203/DELEGATE_TABLE_ADV389_AS_DELIVERED.md` and return a three-line summary.
