# ADV-298 addendum, 2026-12-18: two single-patient MRI sources not in the 2026-11-28 table

Hypothesis level; reference genotype class only; nothing here is medical advice. Both sources are published patient reports from the held literature. The class rule, the search terms and the prediction are the frozen ones in `PREREG_ADV298_IT_20261128.md`; this addendum does not change them.

**No count, no share and no decision in `RESULT_ADV298_IT_20261128.md` changes.** Both rows are STRUCTURAL single-patient MRI statements. The 11 sources with a functional row, the 5 with a stated conduction or latency direction, the 83.5 percent structural share and the rejecting branch are as delivered. The blind check was not re-run for these two rows: each quote was checked as a substring of the held full text by the IT Orchestrator on 2026-12-18 and by a separate producer delegate (sonnet, medium).

Why it exists: on 2026-12-18 the assignment was dispatched a second time and both the Orchestrator and a delegate re-extracted rows that this table already held. The two sources below were the only ones missing; the rest of that independent rerun agreed with the table (same two animal conduction sources, Repudi 2021 Brain callosal-slice latency and Cheng 2020 Tc-MEP; same patient evoked-potential rows; no functional readout with a rescue or drug arm).

| source | preparation | age as stated | genotype as stated | readout | class | n | as the source states it | locator | quote | access |
|---|---|---|---|---|---|---|---|---|---|---|
| Dong 2023, PMID 37974179 | patient, male proband | died at 2.5 years; MRI age not stated | compound heterozygous WWOX deletions (an exon 6/8 deletion and a discontinuous deletion, one on each allele) | MRI: white matter hyperintensity | STRUCTURAL | 1 patient | white matter hyperintensity | Case presentation | "showed white matter hyperintensity and delayed myelination in the brain" | FULL TEXT |
| Dong 2023, PMID 37974179 | same patient | as above | as above | MRI: delayed myelination | STRUCTURAL | 1 patient | delayed myelination | Case presentation | same sentence | FULL TEXT |
| Sapuppo 2026, PMID 42193054 | patient, female infant | 10 days | two heterozygous pathogenic WWOX variants (CNV deletion plus frameshift); inheritance not determined | MRI: myelination | STRUCTURAL | 1 patient | incomplete myelination, normal for age; no other abnormalities of cerebral, cerebellar or brainstem parenchyma | Figure 1 legend | "showing incomplete myelination, normal for age (10 days)" | FULL TEXT |

Reading note: the Sapuppo statement is a normal-for-age finding at 10 days, so it is a structural row that states no abnormality; the Dong rows state an abnormality without an age. Neither carries a conduction readout.

Delegate census (session_model_census.py, read from the transcripts, 2026-12-18): a57ac325698793727, asked sonnet/medium, ran claude-sonnet-5-5 on 49 of 49 turns, effort medium read back; a6879b2beeab2e986 (stopped), asked sonnet/high, claude-sonnet-5-5 on 4 of 4 turns, effort high read back.
