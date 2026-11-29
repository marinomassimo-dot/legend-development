# ADV-351 predictions and rules, fixed before any own computed value (SCI, 2026-11-29, drafted 21:50Z)

Reference genotype class only. Not medical advice. Hypothesis level.

## What was already seen when this was written (not blind)

The external report MDT_11 (sha256 576d48f289fa99f618feda7a19913e5dd35d348678b2ee8cf6082986dd7ece36; read in full, so its numbers are known to the author), the ADV-099 result note and its excitatory rows for Cntn1, Nfasc, Nrg3, Dtx1, Hmgcr, and the IT14 p1a note. No matrix has been opened by this window. The predictions are therefore not blind to the report; the rules, lists and criteria below are fixed so that the outcome cannot be chosen afterwards.

## Declared gene sets (mouse symbols; human orthologues by upper-casing, CYP51 to CYP51A1)

- STEROL_REPORT19 (the list the report names): Hmgcr Hmgcs1 Mvd Mvk Pmvk Idi1 Fdft1 Sqle Lss Cyp51 Tm7sf2 Msmo1 Nsdhl Hsd17b7 Ebp Sc5d Dhcr7 Dhcr24 Acat2
- STEROL_CANON22 (own): REPORT19 plus Fdps Lbr Srebf2
- PRE_SQUALENE: Acat2 Hmgcs1 Hmgcr Mvk Pmvk Mvd Idi1 Fdps Fdft1; POST_SQUALENE: Sqle Lss Cyp51 Tm7sf2 Msmo1 Nsdhl Hsd17b7 Ebp Sc5d Dhcr7 Dhcr24 Lbr
- UPTAKE: Ldlr Vldlr Lrp1 Insig1 Srebf2; EXPORT: Apoe Abca1 Abcg1 Nr1h2 Nr1h3 Cyp46a1
- External list not chosen by this window or the report: all 50 sets of the held file MSigDB_Hallmark_2020.gmt (the "search space" test)
- MYELIN: Mbp Plp1 Mog Mag Mobp Cnp Ugt8a Cldn11 Mal Opalin Myrf
- Composition marker sets (declared for nuclei assignment): excitatory Slc17a7 Slc17a6 Camk2a Neurod6 Satb2; dentate granule Prox1 C1ql2 Dsp; inhibitory Gad1 Gad2 Slc32a1; astrocyte Aqp4 Aldh1l1 Gja1 Slc1a2 Agt; OPC Pdgfra Cspg4 C1ql1; committed or newly formed OL Bcas1 Enpp6 Tcf7l2 Bmp4; oligodendrocyte Mog Mobp Plp1 Mag Opalin; microglia C1qa Cx3cr1 P2ry12 Hexb; endothelial Cldn5 Flt1 Pecam1; vascular mural Pdgfrb Vtn Acta2
- Assignment rules: R1 = per-nucleus mean of log1p(UMI per 1e4) z-scored per gene over both pools, argmax set, unassigned if the maximum is below 0.25 or if it does not exceed the second by 0.05; R2 = number of detected markers (at least 2, unique maximum), else unassigned.
- Ligand to OPC-receptor pairs: Cntn1>Notch1, Cntn1>Notch2, Cntn1>Ptprz1, Cntn6>Notch1, Jag1>Notch1, Dll1>Notch1, Nrg1>Erbb4, Nrg1>Erbb3, Nrg3>Erbb4, Bdnf>Ntrk2, Pdgfa>Pdgfra, Nfasc>Cntn1, Ncam1>Fgfr1, Apoe>Lrp1, Apoe>Ldlr, Psap>Gpr37l1, Wnt7a>Fzd3. Note: the mouse symbol F3 is coagulation factor III, not F3/contactin; F3/contactin is Cntn1.

## Statistics and decision rules

- Bulk transcript tables are summed to genes with the held Ensembl r92 cDNA map; value log2(TPM+1) or log2(CPM+1) with library-size scaling for counts. Gene filter: mean TPM at least 1 (counts: mean CPM at least 1).
- Gene effect = difference of group means. Set statistic S = rank-biserial of the set's effects against all other filtered genes (negative = lower in knockout), plus median effect and number negative.
- The replicate unit is the animal (GSE158682, GSE158681) or the library (GSE156243). Sample-label permutation is exact: all assignments of the group sizes (C(7,3)=35; C(5,2)=10 or C(5,3)=10; C(6,2)=15). The one-sided rank of the observed S among them is the replicate-unit test. Gene-label (competitive) p values are reported only as set-versus-genes descriptions, never as replication.
- Nuclei (one pool per arm): descriptive effect sizes, intervals by resampling nuclei, labelled "nucleus-level, not biological replication". No inferential p value is quoted for a genotype contrast.
- Concordance: genes measured in both bulk systems, fraction negative in both, magnitude-matched and separately expression-matched resampling (20 bins, 10,000 draws, seed 351).

## Claims: two explanations, predicted observable, counterexample, prediction

1. Sterol enzymes lower in cortex knockout and knockout organoids. E1: a WWOX-dependent loss of SREBP-2 programme output. E2: composition or maturation (fewer sterol-rich or more immature cells). E1 predicts the fall in several cell classes in nuclei, survival of composition arithmetic and an extreme rank under sample permutation; E2 predicts composition accounting for at least half of the bulk fall and tracking with a lineage or maturity proxy. Counterexample for the claim: no fall in hippocampal bulk of the same deletion (GSE158681, S arm), which the report did not use. PREDICTION: direction (median below 0) reproduces in both of the report's bulk systems; sample-permutation rank is not the single most extreme in both; GSE158681 S arm shows a smaller or no fall; composition explains less than half of the cortical sterol fall but most of the myelin fall.
2. Sterol is the only class concordantly down. E1: specific; E2: curated choice among many testable classes. Observable: rank of the sterol sets among the 50 Hallmark sets by the joint statistic. Counterexample: several unrelated Hallmark sets as concordant or more. PREDICTION: sterol is among the top few but not unique.
3. Astrocyte-selective sterol fall. E1: astrocyte supply deficit; E2: background, normalisation or detection-level artefact in one pool. Observable under E1: survives a detection-matched background and a second normalisation. Counterexample: other lipid or housekeeping sets show an equal astrocyte-selective shift. PREDICTION: it weakens under at least one reasonable background.
4. Composition (oligodendrocytes down, OPCs up). E1: arrest before the oligodendrocyte stage; E2: loss of formed cells, nuclear capture or class-calling in one pool. Observable under E1: committed or newly formed cells do not increase in proportion to OPCs. Counterexample: the rule choice reverses the direction. PREDICTION: direction reproduces under R1 and R2; exact percentages move by several points.
5. Cntn1 lower in neurons. E1: a specific neuronal ligand loss; E2: part of a broad downward shift or of seizure state in one pool. Observable under E1: lower also in bulk cortex and hippocampus beyond expression-matched genes. Counterexample: flat bulk. PREDICTION: reproduces in nuclei; bulk cortex change is small (absolute log2 below 0.3); organoid change small.
6. Neuregulins, Nfasc, Ncam1, Bdnf "refuted". E1: no ligand deficit; E2: transcript increase is compensation or does not report protein release or presentation. PREDICTION: signs reproduce in nuclei, are not consistent in bulk; "refuted" is not licensed by sign in either case.
7. Uniform suppression selects intermediate-accumulating drugs. E1: uniform flux reduction; E2: transcript uniformity says nothing about flux control or intermediate pools. A non-significant pre versus post difference with about nine genes each is not evidence of uniformity. PREDICTION: NOT TESTABLE FROM THE DEPOSIT.
