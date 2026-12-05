# Soticlestat: source-reviewed additions of 2026-12-05

Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written here, and nothing here guides any individual. Nominal administered levels are named only by order or by the medium (diet).

**Basis.** The claims below were reviewed against their primary records by an independent source-level check (ADV-522, `advisor_pilot_20261113/ADV-522_result.md`) and each entered sentence was re-read against its primary source in the integration window (ADV-526, 2026-12-05). Depth is stated per row. Claims whose source is closed to this laboratory are listed at the end as open and are not entered as numbers. This note adds facts and limits. It does not change the disposition, the comparison or the next step of the [oxysterol pretest](oxysterol_pretest_20261127.md) and the [disposition note](occupancy_and_disposition_20261127.md), which stay ADV's call. The frozen pretest is not edited.

## 1 · Identifiers resolved on 2026-12-05

| Short name | PMID | DOI | PMC |
|---|---|---|---|
| Hawkins et al. 2022, Scn1a+/- mice, spontaneous seizures and premature death | 34510432 | 10.1111/epi.17062 | PMC9291096 |
| Wei et al. 2019, 24S-hydroxycholesterol and native NMDA receptors | 30594698 | 10.1016/j.neuropharm.2018.12.028 | PMC6424632 (NCBI PMC efetch carries the body; the Europe PMC full-text route returned a server error on the review date) |
| Salamone et al. 2022, acquired-epilepsy mouse model | 35932989 | 10.1016/j.nbd.2022.105835 | none (publisher page returned HTTP 403 with a captcha; abstract only) |

Absence statement (Three checks, clause 1): the three PMIDs and the two PMC ids are not found in the continuous_compounds files, the receipts and the registries other than the places named below, on 2026-12-05 (corpus as in the bexicaserin note of the same date). Held elsewhere: Wei 30594698 was read at full text for ADV-354 (`advisor_pilot_20261113/brainstorm_20261116/adv354_dismech_mdt16_sci_20261201/`, receipt FTR-20261201-30594698-02), which reports the granule-cell tonic current and its GluN2B sensitivity; row S3 below therefore points to it and enters only what that result does not carry.

## 2 · Entered facts

| # | Fact | Source, locator, depth | Replicate unit and species | Limit and what it does not change |
|---|---|---|---|---|
| S1 | In juvenile Scn1a+/- (Dravet-model) mice primed by one hyperthermia seizure and given the compound through the diet, the paper prints 60% seizure-free against 33% in vehicle (text and Fig. 4C legend, 20 treated and 22 vehicle mice) and lower spontaneous generalized seizure frequency (legend 0.7 against 2.5 per day; text median 0 against 2.2 per day). The paper's own Fig. 4E legend counts mice with at least one seizure as 8 treated and 17 vehicle, which gives 12 of 20 and 5 of 22 seizure-free (22.7%, not 33%); the earlier review counted the same five vehicle seizure-free mice in the supplementary Fig. S2 (read there as a picture, not re-read here). Own exact test on 12 of 20 against 5 of 22: P = 0.027 (the text's "p < 0.03" agrees with this count); with the printed 33% (about 7 of 22) it would be P = 0.12. The diary count is the better-supported denominator; the printed percentage is internally inconsistent. | Hawkins 2022, Results, Figs. 4C and 4E legends, Fig. S2 (full text read) | mice (both sexes), one mouse = one unit; juvenile; one hyperthermia-primed Dravet model | A genetic-epilepsy model with spontaneous events, not WWOX. It is the Dravet-class spontaneous-seizure evidence for the compound at open depth. It does **not** change the disposition or the comparison. |
| S2 | In the same paper brain 24S-hydroxycholesterol in treated mice was 49.6 ± 7.8% of vehicle (Table 2, 48 treated mice, brain measurement, juvenile Scn1a+/- on the diet), about half. This is a **second depletion magnitude** beside the card's: the same quantity (brain 24S-hydroxycholesterol, treated against control) and a similar unit (percent of control), but a different model class (juvenile Dravet-model mouse brain) and a different design from the 26 to 37% lower of the uninjured 8-week-old mouse brain homogenate after repeated exposure (3 animals per group, percent of a control peak area) already in the [disposition note](occupancy_and_disposition_20261127.md). The two are **not the same number** and are not pooled. | Hawkins 2022, Table 2 (full text read); card side: disposition note, source-discrepancy paragraph | mice, animals; Dravet-model juvenile (here) against uninjured adult ICR (card) | The card's sentence "no portable percentage threshold" stands. A second magnitude in a different model sits beside the first, it does not replace or average it. The round's own post-status-epilepticus hippocampal depletion (mass per tissue weight in a separate cohort) is **not entered** as a number: its source is abstract-only here (S4). |
| S3 | Adding the sterol itself to adult mouse hippocampal slices raised the APV-sensitive tonic NMDA-receptor current in dentate granule cells (183 to 354 pA at +40 mV, 9 cells; the text gives 193% of control at +40 mV and 220% at -70 mV). A GluN2B-selective blocker prevented the enhancement (133 to 168 pA, 9 cells, described by the paper as blocked) and a GluN2A-selective blocker did not (136 to 244 pA, 9 cells); in mice lacking the synthesising enzyme the sterol slightly lowered the tonic current. Evoked NMDA-receptor responses of granule cells were unchanged. In parvalbumin interneurons the tonic current did not change (88 to 104 pA, 7 cells, the paper's "no effect") and the sterol lowered the two evoked responses (Fig. S7). This is sterol **addition** in the mature slice, not endogenous depletion and not a WWOX preparation. | Wei 2019, Results, Fig. 3d and Fig. 5b legends, Fig. S7 (full text read); the granule-cell result is also held in the ADV-354 result | mice (male, 10 to 16 weeks), cells; single-cell recordings | It supplies a readout (tonic NMDA-receptor current) and a blocker arm for the add-back half of the card's comparison; it says nothing about the juvenile WWOX pool. Does **not** change the verdict or the next step; whether the arm enters the comparison is ADV's later call. |
| S4 | At abstract depth only: in a mouse model of acquired epilepsy, treatment begun in the early disease phase delayed onset and lowered seizure number about 3-fold during treatment, with the effect maintained 6.5 weeks after withdrawal (seizure number about 4-fold lower, duration about 2-fold lower), neuroprotection of two hippocampal populations, and a lower seizure number in chronic epileptic mice treated during established epilepsy. | Salamone 2022, Abstract (efetch record without a body; publisher page 403 captcha) | mouse; units not stated in the abstract | Every numeric detail the round carried (group sizes, minutes, hippocampal 24S-hydroxycholesterol values, the survivors-only late recording) is **not checkable** here and is not entered. |

## 3 · What these facts do not change

- **Disposition.** Exposure-conditional comparator, no pediatric WWOX trial priority: unchanged by S1 to S4.
- **S2 and the threshold sentence.** Two magnitudes in two model classes are listed side by side; no threshold is derived from either.
- **S3 and the comparison.** It adds a tonic-current readout to the add-back arm; it does not show an excess pool in WWOX.

## 4 · Open, not entered (missing access)

| Claim | Missing access |
|---|---|
| Salamone's group sizes, seizure counts, the survivors-only late recording and the hippocampal 24S-hydroxycholesterol values of the round | Publisher page returned HTTP 403 with a captcha; no PMC copy; route stopped |
| The round's own post-status-epilepticus depletion value (mass per tissue weight) | Same source |
| Fig. S2 supplementary counts (the vehicle seizure-free symbols) | Counted by the earlier review from the supplement picture; not re-read here |

## Wording corrections of 2026-12-05 (ADV-530, after the blind reading of ADV-528; dated addition, rows above unchanged)

Each correction was re-checked against the primary record first. No number changed.

- **Seizure-free counts.** The 20 and 22 mice belong to the separate video-EEG cohort of the Dravet-model paper (Fig. 4C legend: 60% and 33% seizure free; Fig. 4E legend: 8 and 17 mice with at least one generalized tonic-clonic seizure, so 12 of 20 and 5 of 22 seizure free); the 48 treated mice of Table 2 belong to the larger video cohort of Fig. 2. The P value of 0.027 is computed here; the paper's text gives p < 0.03. The card now keeps the two cohorts apart and says it is a mouse-model result.
- **Depletion magnitude.** The front block now names the model and age of the 26 to 37% range (uninjured adult mouse brain) and points to the second magnitude in juvenile Dravet-model mice, not pooled. The 49.6 is printed as a mean with its SD (Table 2, "Mean", "SD"), as percent of vehicle.
- **Sterol addition.** The slices are from adult male mice.

The numeric extractions, recomputations and interpretation are original notes. The underlying papers remain with their providers.
