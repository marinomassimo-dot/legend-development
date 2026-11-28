# GSK3 route A: source check of the registered conditional comparison (IT44, 2026-11-28; hypothesis level; not medical advice)

ADV asked IT44 to record SCI's proposal 2 (lithium as direct comparator, tideglusib as pathway tool) after a source check. Duplicate check first:
the route is ALREADY recorded in `continuous_compounds/README.md` line 420 (tideglusib entry; landed in `f3bfb26d8`, `BATCH_20261128_008`):
three-genotype lithium evidence, missing observation, slot below the two leaders, condition on Wwox-null tissue at P14 and P20. Not re-recorded.

## Source check (blind reader, sonnet, effort high; atoms and PMIDs only; sources `files/fulltext/PMID32000863_Cheng2020_PMC_r2.xml` and `PMID22193544_Wang2012_PMC.xml`)
| atom | verdict | what the source says |
|---|---|---|
| L1 lithium lowers PTZ stage in Wwox-null (Cheng Fig 7d) | SUPPORTED | text and legend: LiCl "suppressed" seizure in -/-; the figure adds a significance bracket (****, undefined in the legend) |
| L2 same in +/+ and +/- | SUPPORTED, figure only | text names only -/-; time-course shows all three genotypes with a bracket; values are visual reads (early peak about 1.2 vs 0.3 +/+, 1.1 vs 0.4 +/-, 3.5 vs 1.3 -/-), not text values |
| L3 lithium and ethosuximide arms share one challenge experiment | **NOT SUPPORTED** | Fig 7b (ethosuximide) and 7d (LiCl) are separate panels with separate PTZ arms and different group sizes (PTZ +/+ 20 in b, 12 in d; +/- 18 and 12; -/- 6 in both); different doses and timing (ethosuximide 150 mg/kg 45 min before; LiCl 60 mg/kg three times within 1 h before); a saline control in 7b (4/5/4), none in 7d |
| L4 age at PTZ challenge | UNSETTLED | not stated in the Methods; other ages in the paper are unrelated (motor tests 18-20 days, blots P14 in Methods and "day 20" in the Fig 7c legend) |
| L5 no quantified phospho-GSK3 in Wwox-null tissue | **NOT SUPPORTED as worded** | Fig 7c is one representative blot ("four independent experiments") of +/+, +/-, -/- cerebellum, hippocampus, cortex with PRINTED densitometry ratios of pGSK3b(Ser9) to actin, no error bars or statistics: cerebellum 2.7, 3.1, 1.3; hippocampus 3.6, 3.5, 2.0; cortex 3.9, 3.8, 2.5; total GSK3b 2.2-2.6. Ser9 is an inhibitory site on GSK3B itself, not a substrate readout. No substrate or Tau phosphorylation in Wwox-null tissue found. Legend says P20, Methods say P14 |
| W1 WWOX binds GSK3b in cells and mouse brain (Wang 2012) | SUPPORTED | co-IP in SH-SY5Y, mouse brain extract co-IP (Fig 2e), GST pull-down with domain mapping |
| W2 WWOX changes GSK3 substrate phosphorylation | SUPPORTED for Tau in cells, **NOT SUPPORTED in Wwox-null or knockdown brain tissue** | pTau S396/S404 lowered by WWOX overexpression, raised by siRNA, in SH-SY5Y; mouse brain appears only in the co-IP |

Rate with denominator: 7 atoms, 3 supported as worded, 1 supported with a figure-only caveat, 2 not supported as worded, 1 unsettled.
Limits: figures read at one crop; the Wang supplementary file and Cheng supplementary figures not opened; Fig 7d values are visual reads.

## Registered text that this contradicts (not yet edited; a one-edit repair, then a blind reader on the composed text and the view check)
1. `continuous_compounds/README.md` line 420: «the lithium and ethosuximide arms of the published figure share one challenge, so one protocol serves both». Proposed: «the lithium (Cheng 2020 Fig 7d) and ethosuximide (Fig 7b) arms are separate panels with separate PTZ arms, group sizes and dosing schedules, and the age at challenge is not stated; one new protocol could serve both only by design».
2. The same line, «no held WWOX-deficient table carries a protein-level phospho-GSK3, substrate or Tau measurement»: keep «substrate or Tau», and add that Cheng 2020 Fig 7c prints pGSK3b(Ser9)/actin ratios (lower in Wwox-null cerebellum, hippocampus and cortex; one representative blot, no statistics; the legend says P20, the Methods P14), which sit in a figure, outside the tabular search of 2026-11-24.
3. SCI's note `RESULT_ADV322_COMPOUND_PRIORITY_NOTE_SCI_20261128.md` lines 12, 14, 20 carry «Fig 7c is qualitative» and the shared-challenge reading: pointer from IT, not edited (SCI's file).
4. `adv325_gsk3_phosphosite_census_sci_20261128/RESULT_ADV325_INTERIM…md` line 24 repeats the same-animal panel with both arms on one protocol: check against item 1 when it is next opened.
5. Lithium table row (README line 746) still says only «acute Wwox model comparison»: add a pointer to the line-420 entry after item 1.
Consumer: RP-026 and the next-slot decision (ADV-322 route A); the condition «Wwox-null tissue at P14 and P20 with a same-animal challenge protocol» stays.

## Applied (IT44, 2026-11-28, after ADV's decision to keep the window)
`continuous_compounds/README.md`: line 420 corrected (items 1 and 2; the old wording is kept inside the dated correction notes) and the lithium table row (item 5) now says lithium also lowers the stage in +/+ and +/- in the same figure and points to the tideglusib entry. Blind reader on the composed text (a second reader, atoms only, no earlier grade): **7 of 7 atoms supported** (M1-M7; M3 supported on the paper's own equation «dephosphorylation of GSK3B at Ser9 (active GSK3B)», the word «inhibitory» is not in the paper; values read from the figure image, not pixel-measured). `repurposing_view.py check`: current (full and shareable), so no surface copies the README line. Items 3 and 4 (SCI's own files) are routed by ADV to SCI as dated correction lines.
