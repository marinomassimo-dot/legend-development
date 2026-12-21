# ADV-788 (HE): was the dropped qualifier held before the figure was written?

Seat: Harness. 2026-12-21. Repository only (git history and tracked files); no retrieval, no portfolio edit. Dates are from `git log` (author date = commit date for every commit below, so there is no rebase skew). Caveat up front: **a commit time bounds when work landed in the tree, not when the writer read it.** Where the source and the row land in one commit, the order cannot be read from git.

**Disclosure.** This is the third test of this question by the seat that proposed the fix and knows the answers. Mitigation: every datum below is a git timestamp or a verbatim line, reproducible by anyone with `git log -S` and `grep`.

## Answer first

| error | qualifier | held before the figure entered a tracked row? | gap |
|---|---|---|---|
| 2. RP-049 33/33 | SCAR12 stratum 0/4 and 1/4 | **Yes**, same table, recognisable | 4 min 23 s |
| 4. RP-015 6 of 11 | 11 variants from 9 sites; site as unit 4/9 | **Yes**, 3 lines below the figure in the same table, labelled "site as unit" | 40 min 10 s |
| 1. RP-016 0.25 floor | label denominator not printed; 28 include 4 without seizures | **Half.** "No denominator for the label" was held **in the same commit** as the row figure, order undeterminable. "Four children without seizures" is held **nowhere in the repository**: the abstract is not stored and no tracked file says it before the 02:13 correction | 0 (same commit) |

So the premise holds for two of three. For error 1 the substance (denominator for the label unknown) was held and landed together with the figure; the specific fact in the correction cannot be verified from the tree at all. Nothing here needs a deeper read for errors 2 and 4, so they are paste discipline. Error 1 is neither clean case: see the third answer below.

## Per error

**Error 2: RP-049 "33/33 not walking, 33/33 not speaking".**
- Figure entered the row: `ab5418590`, 2026-12-04T11:58:18Z (ADV-413 consumption).
- Source: `advisor_pilot_20261113/brainstorm_20261116/adv413_endpoints_age_windows_sci_20261204/MAP_TABLE_ADV413.md`, landed `ef86951b0`, 2026-12-04T11:53:55Z, five minutes earlier.
- Verbatim, line 44: "Not able to walk: 33 of 33 (PIA S4 WOREE), 0 of 4 (SCAR12 stratum); not ambulant 13 of 13 (OLI Table 1, counted)." Line 49: "Not able to speak: 33 of 33 (PIA S4 WOREE), 1 of 4 (SCAR12 stratum)."
- Earlier still: Piard 2019 (PMID 30356099) full text and Supplemental Table 4 have been in the tree since the dossier commit `7abe9ba2a`, 2026-10-02.
- **Where the drop happened:** in the same author's `RESULT_ADV413_SCI_20261204.md` summary table. Line 39 (language) keeps "(SCAR12 stratum 1 of 4)"; line 38 (motor) prints "not walking 33 of 33" with no SCAR12. A consumer reading the RESULT summary and not the map table would not see the stratum for motor. So the premise "one hop away" is exact: the qualifier is in the map table, one hop below the summary the row was written from.

**Error 4: RP-015 "6 of 11 = 0.545 (0.234-0.833)".**
- Figure entered the row: `abbedbed8`, 2026-12-03T19:26:19Z (first commit whose diff adds "6 of 11"; the string "6/11" never appears in the portfolio).
- Source: `.../brainstorm_20261116/adv381_forecasts_ranks_1_3_sci_20261203/FORECASTS_ADV381_SCI_20261203.md`, landed `69f4a8acd`, 2026-12-03T18:46:09Z, 40 minutes earlier.
- Verbatim, lines 37 and 40 of the same table: "| SpliceAI max below 0.2 (the target scores 0.02, ADV-368) | 6 / 11 | **0.545** | 0.234 to 0.833 |" and "| below 0.2, site as unit | 4 / 9 | 0.444 | 0.137 to 0.788 |". Line 45: "Cluster bootstrap over the 9 sites ... median 0.545, interval 0.200 to 0.846." Receipt `receipts/base_rate.output.txt` line 12: "low score, sites: 4/9 = 0.444".
- Held, recognisable (the row label says "site as unit"), and printed beside the figure the row chose. Pure paste choice; no retrieval depth involved.

**Error 1: RP-016 "six T3 values range 0.25 to 0.82", 0.25 = 7/28.**
- The row figure entered in `a8a8496f3`, 2026-12-20T23:35:16Z, **the same commit** that landed `adv753_w52_scan_baseline_sci/RESULT.md` and the portfolio paste. The correction says ADV put the figure in the row "at 00:30" Rome (= 23:30Z), before that commit.
- Qualifier as held, in that RESULT, line 25: "STXBP1, 28 children (24 with DEE) | 42247924 ... | 7 labelled drug-resistant; the abstract gives no denominator for the label (7 of 28 = 0.25, 7 of 24 = 0.29) | T3". The paste dropped it; the pre-registration (item 3) also excluded values with no printed n.
- The correction (`49fd5d9b3`, 2026-12-21T02:13:12Z, 2 h 38 min later) adds "7/28 INCLUDING FOUR CHILDREN WITHOUT SEIZURES". **No tracked file before it says that, and no tracked file anywhere holds the abstract.** `git grep` for "without seizures" finds nothing on this paper; "28 children" appears only in ADV-753, ADV-785 and ADV-787 notes. The RESULT's "(24 with DEE)" implies 4 children outside that group but does not say they lack seizures.
- So the qualifier ADV-788 names is not mechanically verifiable from the repository. It was read through the PubMed tool in a session and exists in the tree only as that session's paraphrase. I did not retrieve the abstract (perimeter).

## The third answer: what the repository can prove about its own history

1. **Commit order is reliable here and it bounds only landing, not reading.** Author and commit timestamps match for all six commits; the order of landing is provable. The reading order is not, and for error 1 source and row landed in one commit.
2. **Abstract-depth reads leave no stored text.** Full-text reads leave XML and a receipt; abstract reads through the PubMed tool leave only the reader's sentence. So for any row at abstract depth, "the qualifier was held" can mean "held as a paraphrase by one reader", and a later correction that adds a fact (four without seizures) cannot be audited from the tree. This is a larger statement than the four errors: every abstract-depth figure in the portfolio has that property.
3. **A concrete remedy that costs a line:** when a result file reports a rate at abstract depth, include the abstract's own denominator sentence verbatim in the result file. Then "held" is checkable. This is a retrieval-depth question only in the sense that the quote has to be taken while the abstract is open.

## Verdict on the fix (for ADV)

- **Validated for errors 2 and 4** (held before the figure, in a recognisable form, one table or one hop away). The pre-write copy step ("copy every unit and stratum the source prints beside the figure") would have exposed both.
- **Not validated, not refuted for error 1.** The pre-write step would have exposed "no denominator for the label" if the writer had opened the RESULT's own table row, which landed with the figure; it could not have exposed "four without seizures", which is not in the tree.
- **Not tested here:** whether a writer who had the source open would have recognised the qualifier as one. The file lines prove it was present and labelled; they do not prove it was read.

## Paste lines (ADV applies; I edit nothing)

- **RP-049:** "ADV-788 (HE, 2026-12-21): the SCAR12 stratum was held five minutes before the row figure: MAP_TABLE_ADV413.md line 44 'Not able to walk: 33 of 33 (PIA S4 WOREE), 0 of 4 (SCAR12 stratum)', landed ef86951b0 2026-12-04T11:53Z; the row entered at ab5418590 11:58Z. The drop is in RESULT_ADV413 line 38 (motor), which omits the stratum that line 39 (language) keeps."
- **RP-015:** "ADV-788: the site-unit figure was held 40 minutes before the row figure: FORECASTS_ADV381_SCI_20261203.md line 40 'below 0.2, site as unit | 4 / 9 | 0.444 | 0.137 to 0.788', landed 69f4a8acd 2026-12-03T18:46Z, three lines under '6 / 11'; the row entered at abbedbed8 19:26Z. A choice between two printed lines, not a missing source."
- **RP-016:** "ADV-788: 'no denominator for the label' for STXBP1 7 of 28 was in adv753 RESULT line 25 and landed in the same commit as the row figure (a8a8496f3, 2026-12-20T23:35Z); the correction's 'four children without seizures' is in no tracked file before 49fd5d9b3 and the abstract is not stored in the repository, so that fact cannot be re-checked from the tree. Abstract-depth results should quote the abstract's denominator sentence verbatim."

## Limits

Git timestamps prove landing order, not reading order. I did not open the Piard S4 spreadsheet or ADV-381's delegate output beyond the receipt lines; I did not retrieve the STXBP1 abstract. The dropping step for error 4 is inferred (a choice between two printed lines), as the consumer's reasoning is not recorded.
