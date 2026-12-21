# ADV-789 (HE): does any held source carry a Wwox-model ECoG or EEG recording?

Seat: Harness. 2026-12-21. Held corpus (`files/fulltext`, `files/supplement`) and the tracked tree only; no retrieval, no portfolio edit. Script `ADV-789_sweep.py` (rules fixed in its header before the first run; stdlib + pdftotext, run with `python3 -I`), denominators `ADV-789_sweep_denominators.json`, candidate list `ADV-789_sweep_candidates.tsv` (ids and counts only; the verbatim sentence file is not committed, third-party text). Nothing medical; no seizure-management inference.

## Answer first

1. **Yes, recordings exist: three in vivo Wwox-mouse recordings, one second-hand rat recording, and in-vitro field potentials. None is the quantity NQ-A needs.** The sweep adds nothing beyond ADV-232 (IT, 2026-11-25), which had already tabulated the same held sources and reached disposition (b). I read ADV-232 before sweeping, so this is a confirmation, not an independent discovery.
2. **RP-048's wording is the defect, not its ranking.** The row says NQ-A "needs a Wwox ECoG datum". A Wwox ECoG datum is held, three times over. What NQ-A needs, per ADV-232 and the ADV-232 brief, is a **panel-comparable** recording: two-channel prefrontal field recording, same state and age window as the CSNK2B template, with per-animal band power, ratios, coherence and Granger strength, n at least 6 per group. 0 of the 4 panel families has a counterpart in any held Wwox source. "Whether a held source can answer it" was applied correctly by ADV-232; the row compressed it to a sentence that reads as "no recording held".
3. **So NQ-A is blocked on raw files held by others, not on a missing experiment kind.** The raw recordings behind Hussain 2023 (adult P47T, bilateral subdural, 24 h sessions) and Obeid 2026 (neonatal single-channel wireless ECoG) are named by ADV-232 as the nearest holders; computing the panel from them is a data-access step, which is a contact decision and not mine or ADV's. Whether those raw files are obtainable is the question ADV-236 (data statements and repositories of the same papers) already asks; I did not open any data statement and this note does not pre-empt it.

## Denominators (documents, not files; reproducible with the script)

| step | count |
|---|---|
| files under `files/fulltext` + `files/supplement` | 5,221 |
| text-bearing, after 67 with no text layer and 206 exact text duplicates | 2,804 |
| distinct document keys (PMID, then PMC, then DOI, then path) | 1,388 (ADV-668 reports 1,386) |
| keys with an ECoG/EEG/field-potential term | 391 |
| keys naming WWOX/Wwox/WOX1 | 424 |
| both, WWOX mentioned at least 1 / 5 / 15 times | 99 / 81 / 64 |
| candidate keys (at least 5 WWOX mentions and a sentence with a recording term and an implant/electrode/recorded/anaesthesia-type word) | 37 |
| **distinct documents among the 37 after merging copies by title** | **22** |

- **The key rule does not merge copies.** The 37 keys are 22 papers: the PMID, PMC, "scratch_gold" and "raw html" copies of one paper carry different keys (Obeid 2026 appears as three keys, Teplyshova 2024 as three, Yang 2022 as three). The 1,388 total carries the same overcount, as ADV-668's 1,386 does. I did not re-key the corpus.
- **I cannot reproduce ADV's 643 documents / 733 files.** My ECoG/EEG/field-potential count is 391 keys. My regex is case-insensitive and so also catches the oncology "ECOG performance status" (seen in PMID36530994 and PMID26857392, both WWOX-polymorphism cancer papers); a count built on "ECoG" alone could include such papers. I did not find the source of the difference.
- 37 PDFs under the two folders have no text layer (scanned or figure-only supplements); a recording shown only in a figure of those would not be seen. None is named like a Wwox recording paper.

## The 22 documents, by what they hold

**A. In vivo recordings in Wwox-genotype animals (counted as recordings):**

| document | species / model | preparation | genotype | verbatim sentence |
|---|---|---|---|---|
| Obeid 2026, PMID 42422765 (+ PMC13343157, scratch copy) | mouse, Wwox-null, neonatal gene therapy | single-channel wireless epidural ECoG, P14 for 7 days, with dam | WT and Wwox-null pups | "Continuous ECoG monitoring was performed in WT and Wwox-null pups beginning at approximately P14 after ICV administration" (text-extraction garble removed); "animals were implanted with a single-channel ECoG transmitter" |
| Hussain 2023, PMID 36828035 (+ PMC10835625) | mouse, P47T hypomorph | bilateral subdural electrodes over frontal and parietal cortex, video-EEG, free-moving, adult | WwoxWT/WT n 3 and WwoxP47T/P47T n 3 | "Simultaneous video-EEG and behavioral monitoring ... was performed during 24-hour sessions in adult (aged >6 weeks) WwoxWT/WT (n = 3) and WwoxP47T/P47T (n = 3) mice of either sex." |
| Repudi 2021 Brain, PMID 33914858 | mouse, neuronal deletion (S-KO, N-KO) | in vivo cortical LFP under anaesthesia, one electrode, P13 to P17 | S-Control, S-HT, S-KO | "We passively recorded at varying depths of the cortex with a LFP electrode containing saline." (state and n from ADV-232's reading; anaesthesia stated in "In vivo preparation Mice were injected intraperitoneally with ketamine-xylazine") |

**B. Second-hand only:** the Wwox lde/lde rat (13 bp deletion in exon 9). PMID 34831305 (Steinberg 2021 review): "Electroencephalography (EEG) recordings revealed low wave complexes at low-frequency ranges (5-6 Hz) during clonic convulsions, and sporadic interictal spikes (at about 10 Hz), which were greater in the occipital than in the frontal electrodes." The primary report (Suzuki 2009) is **not held**; this is a review sentence, not a recording I can read.

**C. In vitro field potentials, not a panel candidate (slice or organoid):** Breton 2021 (PMID 34634460, Wwox S-KO mouse neocortical and hippocampal slices, "We recorded local field potentials (LFPs) from 13 to 17 day old S-KO, S-HT, and S-WT littermate mouse neocortical and hippocampal slices"); Steinberg 2021 (PMID 34268881, WWOX-KO human cortical organoid slices, "we performed local field potential recordings (LFP) on 7-week CO slices"); Steinberg 2026 (PMID 42397075) and the 2025 preprint (PPR960425), organoid papers with intracellular recordings only; two organoid reviews (PMID 41898755, 41135097) that cite them.

**D. Human clinical EEG in patient series, reported separately (not what NQ-A needs):** Piard 2019 (30356099), Oliver 2023 (36779245), Ehaideb 2018 (30746283), Teplyshova 2024 (39507621), Burgess 2019 (31618474), Yang 2022 (35715422), Turkish DEE cohort (41153369), Mori 2019 (31353122), Spagnoli 2021 (33919646), Rim 2018 (29390993), Abdygalyk 2025 (41470225), Karaer 2026 (42394473). Another set of Wwox papers with at least 5 WWOX mentions and an EEG mention but no recording-methods sentence (case reports, reviews, WWOX oncology cohorts) is in the script's `_ww5_rec.tsv` output, which I read for titles and saw no animal recording. The held Repudi 2021 EMBO Mol Med (PMID 34747138) names recordings once and has no recording-methods sentence.

Not held, so not counted: the Aldaz mouse papers' and Suzuki 2009's EEG, and Wwox-null EEG from Tanna 2018 / Cheng 2020 (both held, zero recording terms).

## What the third answers say

- **Ranking criterion:** correct as ADV-232 applied it; mis-compressed in the row. Do not re-rank the other ten on this evidence.
- **Row wording to correct:** "needs a Wwox ECoG datum" should read "needs a panel-comparable Wwox recording (two-channel, matched state and age, per-animal band powers); three single-channel or event-count recordings are held (Obeid 2026, Hussain 2023, Repudi 2021); raw files not held."
- **Same dependence ADV-232 noted:** Repudi 2021, Breton 2021 and Steinberg 2021 share one laboratory's preparations, so "three in vivo" is two laboratories (Aqeilan's and the P47T group's) plus the Obeid group.
- **Depth:** all recordings above are read at the sentence level from methods and results text; I did not re-open figures. The sweep is a term search over held full text, not over the literature.

## Paste line (RP-048, ADV applies)

"ADV-789 (HE, 2026-12-21): corpus sweep of 1,388 distinct documents (391 with an ECoG/EEG/field-potential term, 99 also naming WWOX, 22 distinct candidate papers after merging copies) confirms ADV-232: three held in vivo Wwox-mouse recordings exist (Obeid 2026 neonatal single-channel ECoG, Wwox-null; Hussain 2023 adult bilateral video-EEG, P47T n 3 v 3; Repudi 2021 anaesthetised cortical LFP, S-KO), plus the lde/lde rat EEG at second hand only (Suzuki 2009 not held). None carries the CSNK2B panel (0 of 4 families). The row's 'needs a Wwox ECoG datum' means a panel-comparable recording; the nearest raw files are held by others, so NQ-A is blocked on data access, not on an unrecorded experiment. No re-rank."

## Limits

Not blind to the ADV-232 answer. The 643 / 733 figures were not reproduced. 37 PDFs have no text layer. The key rule leaves copies unmerged. I did not open any data-availability statement (ADV-236's question) or any figure.
