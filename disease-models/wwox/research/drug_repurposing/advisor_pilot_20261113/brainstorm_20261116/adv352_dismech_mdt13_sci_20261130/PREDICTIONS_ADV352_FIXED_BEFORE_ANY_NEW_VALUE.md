# ADV-352: gene lists, statistics, criteria and predictions fixed before any new value is computed (SCI, 2026-11-30)

Not blind to: the ADV-351 values (the 19 sterol genes fall in all five bulk contrasts; Ldlr falls in mouse bulk; Srebf2 falls in all five), and the external report MDT_13 (read, dose lines withheld). Everything about the lipogenic (SREBP-1-type) list, Srebf1, Fbxw7, Insig1/2, Scap, Mbtps1/2, the acetyl-CoA list and the Wnt/GSK-3 transcript readouts is new to the author. Hypothesis level; not medical advice; reference genotype class only.

## Gene lists (mouse symbols; human by upper-casing, Cyp51 to CYP51A1, Qk to QKI)

- SREBP2_TARGETS: Hmgcs1 Hmgcr Mvk Pmvk Mvd Idi1 Fdps Fdft1 Sqle Lss Cyp51 Msmo1 Nsdhl Sc5d Dhcr7 Dhcr24 Ldlr Insig1 Pcsk9 Stard4
- SREBP2_NOT_SYNTHESIS: Ldlr Insig1 Pcsk9 Stard4
- SREBP1_LIPOGENIC: Fasn Acaca Acly Scd1 Scd2 Elovl6 Gpam Me1 Fads1 Fads2
- ASSIGNMENT_EXAMPLE_SREBP2 / SREBP1 (reported beside, not tuned): Hmgcr Hmgcs1 Ldlr Insig1 / Fasn Acly Scd1
- ACETYL_COA (per gene): Aacs Acss2 Acly Slc25a1 Acat1 Acat2 Bdh1 Oxct1 Slc16a1 Hmgcs2
- REGULATORS (per gene): Srebf1 Srebf2 Fbxw7 Gsk3a Gsk3b Insig1 Insig2 Scap Mbtps1 Mbtps2 Nr1h2 Nr1h3 Mlxipl Myrf Qk
- WNT_TARGETS (transcript proxy of beta-catenin output, not of GSK-3 activity): Axin2 Lef1 Sp5 Notum Nkd1

## Statistics

Same loaders, filter (mean at least 1), log2(x+1) KO minus control and rank-biserial against all other filtered genes as `adv351_reproduce.py`; five bulk contrasts (cortex S 4v3 animals; hippocampus S 2v3, Nestin 2v2, null 3v2 animals; organoid 2v4 libraries). Set tests by exact sample-label permutation. The set difference rb(SREBP2_TARGETS) minus rb(SREBP1_LIPOGENIC) is computed with the same labelings. Nuclei: one pool per arm, per-class values descriptive only; composition-only arithmetic as in ADV-351; organoid per-library scores against the neuron and astrocyte panels of ADV-351.

## Criteria

- "SREBP-2-type programme": rb(SREBP2) at or below -0.2 in at least 4 of 5 contrasts AND lower than rb(SREBP1) by at least 0.2 in at least 3.
- "pan-SREBP" (the shape a GSK-3/Fbw7 route would give, since both isoforms carry the phosphodegron): both sets at or below -0.2 in the organoid and in at least 3 mouse contrasts.
- "lipogenic": rb(SREBP1) lower than rb(SREBP2) by at least 0.2 in at least 3.
- Transcripts cannot test nuclear SREBP-2 protein degradation: a lower Srebf2 mRNA does not exclude it (SREBP-2 activates its own gene), and an unchanged mRNA does not show it.
- Composition: a set counts as composition-explained if composition-only arithmetic gives at least half of the observed hippocampal-S median fall.

## Claims, explanations, predicted observable, counterexample

1. The sterol fall is SREBP-2-specific. Explanations: (a) lower SREBP-2 output; (b) general fall of lipid genes with lineage or composition. Observable: lipogenic set at background. Counterexample: lipogenic set falls as much. PREDICTION: SREBP-2 set lower than background in all five; lipogenic set lower in mouse (weaker, carried by Scd2 and Fasn) and near background in the organoid; criterion "SREBP-2-type" met only in some contrasts, no clean call.
2. The SREBP-2 non-synthesis targets follow. PREDICTION: Ldlr down in mouse only; Insig1 down; Pcsk9 and Stard4 mixed.
3. A GSK-3/Fbw7 route leaves a transcript trace. Explanations: degradation of the nuclear protein; lower transcription. PREDICTION: Srebf2 down in all five (known), Srebf1 down in mouse bulk, Fbxw7, Gsk3a, Gsk3b, Scap, Mbtps1, Mbtps2 flat (absolute log2 difference below 0.3): no trace either way.
4. Wnt target transcripts report high GSK-3 activity (lower in knockout). PREDICTION: no consistent sign; Axin2 not lower in at least 2 of 5.
5. Acetyl-CoA route genes. PREDICTION: Aacs down with the sterol genes (it is an SREBP-2 target); Acss2 down; Oxct1 and Bdh1 flat.
6. Composition: PREDICTION: composition-only arithmetic explains a larger share of the lipogenic fall than of the sterol fall.
