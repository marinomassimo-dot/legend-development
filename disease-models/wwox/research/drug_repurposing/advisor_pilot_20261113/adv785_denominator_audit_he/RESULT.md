# ADV-785 (HE): which load-bearing rates rest on a denominator nobody verified

Seat: Harness (he_succ_b_20261220). 2026-12-21. Repository and held sources only; no retrieval, no portfolio or ranking edit, no dose figure. Files here: `audit_arithmetic.py` (+ `.out`, re-derivations from printed numbers), `audited_figures.tsv` (25 figures).

## Answer first

1. **Not a one-off, and not a general failure. It is one chain.** Of 25 audited figures, 21 are load-bearing. Cross-tab (load-bearing = Y):

   | denominator status | load-bearing Y | load-bearing N |
   |---|---|---|
   | STATED in the cited source | 4 | 0 |
   | DERIVED by the programme (rule and counts recorded) | 10 | 3 |
   | ASSUMED (labelled as such in the row) | 1 | 0 |
   | NEITHER stated nor derived | **3** | 1 |
   | NOT RE-CHECKED by me | 2 | 0 |
   | not a rate (magnitude threshold) | 1 | 0 |

   All 4 NEITHER cases are abstract-depth literature percentages in the RP-016 baseline chain (ADV-753). Three are load-bearing. The programme's own counts (RP-064, RP-049, RP-059, RP-080) carry their denominators and rules in the row or in a result file; none of those failed.
2. **The finding inside the chain.** ADV-753's pre-registration item 3 says a percentage with no printed n is "recorded but not used for the stop". The sentence pasted into RP-016 ("six T3 values range 0.25 to 0.82, crossing both stop lines") uses three values that item excludes (0.82 AFG2A, 0.57 ALG13, "one-third" SYNGAP1). On the usable set (7/28 = 0.25, 10/14 = 0.714, 7/9 = 0.778) the range is 0.25 to 0.78 and **crosses 0.6, not 0.8**. The only value at or above 0.8 is AFG2A 82.35%, whose label denominator is not in the abstract (it fits 42/51, 34 or 17 equivalents). **The verdict does not change**: no T1 value exists, so "not estimable" holds under the rule either way. The sentence changes, not the stop.
3. **A second kind of gap is not a denominator gap.** "12 of 13" has its denominator printed (Oliver 2023: "all patients except Patient 5"), but no case definition (T3). A row that records n but not the definition looks verified and is not comparable. Rows need both fields.
4. **One load-bearing figure is stated in the source but loses its population in the row.** RP-049 "33/33 not walking, 33/33 not speaking, so milestones have no range" is the Piard 2019 S4 WOREE stratum only. The same table prints 0/4 not walking and 1/4 not speaking in the SCAR12 stratum, and Oliver counts 11 of 13 nonverbal with 2 single words. True for WOREE, not for the disease.
5. **Decision rule answer.** Load-bearing figures are *not* disproportionately unverified across the sample (3 of 21), but the unverified ones concentrate where the programme leans on abstract-depth literature rates (3 of the 6 RP-016 baseline values had no n). I found one pre-registered rule that cites such a baseline (the RP-016 stop). I cannot say whether others exist beyond my sample; this is a sample of 25 of 249, chosen by judgement.

## How the 25 were chosen (not blind)

Candidate list by rule: the 42 live rows (waiting + active), sentences with an n-of-N, decimal or percent figure that co-occur with a decision word (floor, ceiling, stop, baseline, pre-fixed, pre-registered, threshold, bar, gate, rule needed, unreachable, reopen, resume, cut-off), 25 sentences (n-of-N only) and 74 (wide). I wrote that rule after seeing a first printout, and the final subset is my judgement of which figures a decision rests on. 20 of the 42 rows hold the 249 figures; only RP-037 carries figures in `resume_when`, and fields are 15 to 32 thousand characters of dated log, so most decisions sit in `next_action`.

## Sources actually opened

Oliver 2023 full text (held XML, Table 3 and Results); ADV-753 RESULT and PREREGISTRATION; ADV-413 map table and RESULT; ADV-620 RESULT; ADV-616 RESULT and families table (42 rows); the INV-05 audit on burst frequency; the File013 extract in job tmp. **Not opened:** the abstracts behind ADV-753's six values (I used ADV-753's reading of them, so those rows are depth "second-hand abstract"); Piard S4 itself (I used ADV-413's table, whose Piard lines a blind recompute matched 72 of 80 per the row); Breton 2021; RP-012, RP-015 and the RP-064 9/56, which are NOT RE-CHECKED. No CC1 figure appears among the audited set, so the Repudi receipt defect does not touch this audit.

## What the record format can and cannot tell you

- **Stated versus derived is distinguishable only where a row names its result file.** Where a row says "ADV-620" or "ADV-413" the denominator can be traced and its rule read. Where the row says "six T3 values range 0.25 to 0.82" nothing in the row tells you which have n. I recovered that from the ADV-753 RESULT, one hop away.
- **A row sentence drops the qualifiers of its source** (stratum, depth, tier, whether n belongs to the label or the cohort). Three of my corrections are qualifier drops, not wrong numbers.
- **Rows should carry, for any rate that feeds a rule:** numerator and denominator; denominator kind (printed / arithmetic / programme count / assumed); whether the n belongs to the label or the cohort; definition tier; source depth (abstract or full text); stratum.
- **Arithmetic held everywhere I could test it:** binomial tail, 7/28 and 7/24, 13/46 and ratio 0.85, 38/102, 51 events in 22.3 and 60.7 min, SE of AUC 0.076 to 0.078, 46.2 per arm (row says "about 47"). No figure failed on arithmetic.
- **Oliver Table 3 is internally odd:** genotype classes 50/33/17 percent against "n = 13" are not whole fractions of 13 (6.5, 4.3, 2.2) and fit 12. The row's counted 2/7/4 sums to 13. I did not re-count patients.

## Paste lines (ADV applies; I edit nothing)

- **P1, RP-016:** "ADV-785 (HE, 2026-12-21) correction to the W52 range: pre-registration item 3 excludes percentages with no printed n. Usable T3 values are 7/28 = 0.25 (label denominator unprinted; 7/24 = 0.29 if the 24 with DEE), 10/14 = 0.714, 7/9 = 0.778 (derived from 77.8%). No printed n: AFG2A 82.35% (fits 42/51), ALG13 57.1%, SYNGAP1 'about one-third'; recorded, not used. On the usable set the range is 0.25 to 0.78 and crosses 0.6, not 0.8; the only value at or above 0.8 has no printed n. Verdict unchanged: no T1 baseline, not estimable."
- **P2, RP-016/RP-048:** "12 of 13 (Oliver 2023, 'all except Patient 5') has its denominator printed and no case definition (T3). 97% for 62 published cases is a percent only (60/62 by arithmetic). P(at least 12 of 13) at baseline 0.5/0.6/0.7/0.8/0.9 = 0.0017/0.013/0.064/0.23/0.62, re-derived, 13 treated as independent draws with no ascertainment model."
- **P3, RP-049:** "33/33 not walking and 33/33 not speaking are the Piard 2019 S4 WOREE stratum only; the SCAR12 stratum of the same table prints 0/4 and 1/4, and Oliver counts 11 of 13 nonverbal (2 single word). 'No range' holds for the WOREE stratum, not the disease."
- **P4, RP-049:** "Oliver Table 3 prints genotype classes 50/33/17 percent at n = 13; these are not whole fractions of 13 and fit 12. ADV-413's per-patient count 2/7/4 sums to 13 and was not re-counted by HE; missense/missense = 2 either way."
- **P5, RP-045:** "AUC SE 0.076 to 0.078 at AUC 0.7 with 15 positives re-derived (Hanley-McNeil); the count of 15 positives not re-derived; the 0.15 gap is a planning value."
- **P6, RP-059:** "2.29/min is 60/26.2 s, a conversion of a median inter-burst interval, not a counted frequency; Table S1 prints 0.84/min [0.57 to 1.53]; the source does not reconcile them. The 51-event sizing is arithmetic from either (22.3 or 60.7 min re-derived); the 51 itself not re-derived."
- **P7, RP-080:** "132 genes, 46 oligodendrocyte-lineage, 45 falling re-derived by HE from top132_grp.json (job 855f793c, still the only copy; no tracked path cites it); '46 of 46 in File012' not re-derived."

## Limits

25 of 249 figures, chosen by judgement after a first look. Four sources I did not open (above). "Load-bearing" is my reading of the row text, not a recorded dependency. Pre-registration item 3 itself was written by SCI; I applied it as written.
