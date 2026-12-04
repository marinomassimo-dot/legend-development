# RESULT ADV-444: the 36 PMC-deposited abstract-depth sources, PMC route stopped at the first challenge (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class and published aggregates only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug in this folder. No mandate bound or touched, mandate_watch not touched, Codex dossiers not opened, SCI_CODEX not contacted, no outside contact beyond the public routes named, no spend, no document requested from the operator, the held ADV-407 worktree not read or cited, frozen RP-045 and sealed ADV-174/ADV-175 untouched, no e-mail sent to any service (generic client name only). Order: `assignments/ADV-444.md` (main fdff20499). Method was mine. No external report is involved. No other assignment's file was edited; no receipt and no card were added (so no derived-view check was owed).

Files: `PREDICTIONS_ADV444.md` (written 2026-12-04T15:05Z before any route), `ROUTES_ADV444.tsv` (one row per source, counts and route outcome), this file. Page copies and scripts stayed outside git (job tmp).

## Decision first

1. **The PMC route stopped at its second request.** Request 1 (order 1, PMID 22071891, PMC3283189): `https://pmc.ncbi.nlm.nih.gov/articles/PMC3283189/` HTTP 200, full HTML body. Request 2 (order 2, PMID 36893203, PMC9997918): `https://pmc.ncbi.nlm.nih.gov/articles/PMC9997918/` **HTTP 200 with a "Checking your browser - reCAPTCHA" page** (21,434 bytes, 23 words after tag removal; strings `recaptcha` 28 times, `Checking your browser` twice). Recorded as the stop. Not retried, not worked around. Count reached: **2 of 34** sources tried on the PMC page, 1 full text, 1 challenge; **32 sources not attempted**. Because the order stops "the whole PMC route", Europe PMC `fullTextXML` and the PMC open-access bucket were not tried for any source either (reading of the order: all three listed routes are the PMC route; if ADV reads it as the PMC host only, Europe PMC is a different host and a later window can run it).
2. **The one full text is not an upgrade.** 22071891 (White 2012, Eur J Hum Genet) was already read at body level on the same PMC page in ADV-370 (2026-12-02; `TABLE_NINE_ADV370.md` row, RESULT_ADV370 section 3, ADV-375 C8). This window's re-read **confirms** every held line (section 2). The abstract-depth label in the ADV-437 list was stale for it.
3. **A finding from held files, no request needed:** of the 36, **6 already have a body-level read in held files** (22071891 ADV-370; 18579741 and 12743362 ADV-349 TABLE_D1; 29596047 ADV-378 delegate notes; 26985043 ADV-437; 33975920 ADV-433). The first four are new to the ADV-437 list's own notes; none has a ledger receipt, which is why the ADV-437 census (ledger check) could not see them. The list therefore holds at most 30 sources whose abstract depth is not already contradicted by a body read in held files (a floor of stale labels: the search was by the string patterns in section 4, not exhaustive).
4. **No held claim, matrix cell or brief sentence is reversed or narrowed.** One is confirmed (section 2). No proposed dated line changes a claim; one proposed dated line records the stale labels (section 5).
5. **The blind reader was not dispatched:** the order asks for it only "if a claim changed" and for two upgraded sources; one source was reached and no claim changed. No delegate was used.

## Predictions against outcomes (failures first)

| # | Prediction (written 2026-12-04T15:05Z, before any route) | Outcome |
|---|---|---|
| P1 | 14 of 34 reach full text (range 5 to 25); probability 55 percent that the first challenge falls before the 34th source | **REFUTED on the count: 1 of 34 reached, 0 new.** The probability clause held (challenge at source 2 of 34). The prediction had the stop rule in view but not that it would fall at request 2: in ADV-437 about 170 requests passed before a challenge. |
| P2 | 1 upgraded source changes a held claim (range 0 to 3) | Holds at 0 (in range): 0 changes; the one source confirms. |
| P3 | PMC page works most often; Europe PMC XML fails for a share of the same ids; bucket only for supplements | **NOT TESTED beyond one id**: PMC page 1 success, 1 challenge; Europe PMC and bucket not tried (stop rule). For the one source, ADV-300 recorded Europe PMC XML HTTP 500 for the same id (`ROUTE_TEST_ADV300_SCI_20261128.tsv` row P349), consistent with the pattern, not a new test. |
| E1 / E2 | E1 (stale label or one failed route) if at least 70 percent of those reached return a full body; E2 if at most 30 percent | **NOT TESTABLE on the 36**: 2 sources reached, 1 full body, 1 challenge. The counterexample to E1 (at least 3 of the first 10 return a stub or challenge) was not reachable. What the held-file check adds is a third explanation that the predictions did not carry: **(E3) the label was never refreshed after a body read that left no receipt**; it explains 4 of the 36 that nobody had to fetch (section 3, item 3). |

## 1. Order and counts

The ADV-437 list has no counts of its own, so they were recomputed by the ADV-437 method (`CENSUS_ADV437.md`): number of assignments that name the PMID on a line carrying a depth label (strings `abstract depth|abstract only|abstract level|HTTP 500|NOT_READ|access-limited|paywall|no free full|403|not read|not reached`), over tracked `.md`/`.tsv` under `disease-models/wwox/` committed since 2026-11-20 (`assignments/`, session evaluations and raw receipts excluded; 4,274 files), one count per assignment; ties broken by the number of assignments that name the PMID at all. Both columns are in `ROUTES_ADV444.tsv`. Order of the 34: 22071891 (7), 36893203 (5), 42485389 (5), 28608780 (4), 40540154 (4), 15128855 (4), 18579741 (4), then 3 each (37428632, 43115778, 21880926, 39627316, 19036979, 21706018, 34058792, 38374232), and so on to 1. Excluded: 26985043 (Dohare 2016, read in ADV-437; count 8) and 33975920 (Piller 2021, ADV-433; count 4). Limits: counts are a floor and the same-line rule counts a PMID cited inside a long mixed-list line; the six human-variant-style families are not involved here.

## 2. The one full text: White 2012, PMID 22071891 (PMC3283189), read 2026-12-04

Labels: human; one index case (unit: one patient; cDNA from one person's lymphocytes); heterozygous deletion of exons 6 to 8 (767 kb on the arrays, Fig. 2a legend); a second family member is reported to carry the deletion by DNA only. No individual-level detail beyond what the held ADV-370 lines already state is repeated here.

| Held line (where) | What the page says (verbatim locator) | Result |
|---|---|---|
| Exon 5 spliced onto exon 9 in the cDNA of the index case (ADV-370 section 3 and TABLE_NINE row; ADV-375 C8) | Abstract: "cDNA analysis confirmed that the deletion maintained the reading frame, with exon 5 being spliced directly onto exon 9."; Results: "This alternative transcript was verified by sequencing cDNA derived from matched lymphocytes (Figure 2b)." | **CONFIRMED** |
| RNA source and method: lymphocytes, random hexamers, one primer pair across the junction, Sanger (ADV-370) | Methods "RNA extraction, cDNA generation and breakpoint PCR": "RNA was extracted from lymphocytes obtained from the index case ... cDNA generated using random hexamers"; Fig. 2 legend (B): "primers were designed to amplify a PCR product across the predicted breakpoint" | **CONFIRMED** |
| MLPA, a probe per exon, restricted to exons 6 to 8, "data not shown" (ADV-370) | Results: "MLPA analysis confirmed that the deletion was restricted to these three exons (data not shown)" | **CONFIRMED** (no data to check; the held line already says so) |
| No wild-type or family-member cDNA control is printed (ADV-370 TABLE_NINE) | not found after: strings `control` and `wild` (0 hits each) in the page text (23,385 characters after tag removal, 2026-12-04); the Methods name RNA from the index case only and the second carrier is typed on DNA (MLPA of parental DNA) | **CONFIRMED** as "not found after: these strings, this page text, 2026-12-04" |
| Says nothing on the exon-5 acceptor (where c.410G>A sits) | the transcript described is exon 5 spliced onto exon 9 (the exon 5 donor side is the site in use, by inference from the junction); strings `acceptor`, `donor`, `splice site` not found (0 hits each), same page text, 2026-12-04; no statement on the exon-5 acceptor | **CONFIRMED** |

Character counts differ (ADV-370: 21,589; here 23,385) because of tag-removal method on the same page; no content difference was found in the sections read. Not read: Fig. 2b as an image (an electropherogram, not text). Proposed dated line: none (nothing changes). Receipt: not recorded here; the receipt state of the PMID stays with the integrator.

## 3. What the held-file check adds (no request, content search)

For each of the 36 the content search `PMC-BODY|BODY-held|body read|read from PMC|PMC article page|full text read|read in full|complete full text|full-text read|read at body|body text` on the same line as the PMID or PMC id, over the 4,274 files, returned lines that mark a body read for these four, none of which has a receipt in the ADV-437 census:

| PMID | Where the body read is recorded | Depth as recorded |
|---|---|---|
| 22071891 | ADV-370 `TABLE_NINE_ADV370.md`, RESULT section 3 | PMC article page body; re-read here |
| 18579741 | ADV-349 `TABLE_D1_ADV349_AS_DELIVERED.md` row 1 | "Full text via PMC web page ... Read in full" (supplementary figures not opened) |
| 12743362 | same file, row 13 | PMC web page, targeted windows; Figs 3 to 6 text not read in full (partial) |
| 29596047 | ADV-378 `delegate_scan/notes.md` "Reading depth" | PMC body via Europe PMC `fullTextXML`, grepped |

I did not re-read 18579741, 12743362 or 29596047 (route stopped), so these are statements about held files, not about the papers. The ADV-137 producer report's lines for 32033960 and 42615842 sit under "Abstract only" and are not stale. Corpus and date: files committed since 2026-11-20, 2026-12-04; the patterns above; a floor.

## 4. Route outcomes per source

`ROUTES_ADV444.tsv`: 1 success (22071891), 1 failure with HTTP 200 and a reCAPTCHA body (36893203), 32 not attempted, 2 excluded. Observation not tested: earlier windows met a PMC challenge page for PMC6671804 (ADV-360 `SOURCE_RECEIPTS_AND_QUERIES.md`) and PMC4792944 (ADV-383), and ADV-437 met it after about 170 requests; this window met it at request 2, within about 12 minutes after ADV-437's burst on the same host. **UNVALIDATED HYPOTHESIS:** the challenge state is per-client and carries over from a recent burst, so the first request of a window can pass and the next may not; the counterexample would be a window that gets 5 consecutive pages after a quiet hour. A rule for the route table that follows from three windows (ADV-360, ADV-437, this one): a PMC page is one attempt per source with spacing, and no sweep of 30 should be planned on the PMC page alone.

## 5. Proposed dated line (for the owner of the ADV-437 folder; not edited here)

> **Dated note (ADV-444, SCI, 2026-12-04).** `PMC_DEPOSITED_ABSTRACT_DEPTH_LIST_ADV437.tsv`: 22071891 (body read in ADV-370, 2026-12-02), 18579741 and 12743362 (ADV-349 TABLE_D1 rows 1 and 13) and 29596047 (ADV-378 delegate notes) carry a body-level read in held files; their abstract-depth label elsewhere is stale or applies to another file. The PMC page challenge came at the second request of the ADV-444 window (HTTP 200, reCAPTCHA page); 32 of the 34 sources were not attempted.

## 6. Validation rule (research decision only)

- **Decision named:** whether the remaining PMC-deposited, abstract-depth sources justify a further full-text pass before any decision that cites them is relied on; and whether the abstract-depth label is trusted without a held-file body-read check first.
- **Minimum useful result:** at least 5 of the remaining sources reach a full body and at least 1 held claim, matrix cell or brief sentence is confirmed, narrowed or reversed by it; or a stale-label check by content that removes sources from the list without a request.
- **GO action (named research decision, existing authority):** a later window runs the remaining 32 on Europe PMC `fullTextXML` first (different host, one request per source), then the PMC page for ids the render fails on, one request per source with spacing, stopping at the first challenge; and ADV adds the stale-label content check as the first step of any depth sweep.
- **NO-GO consequence:** treat abstract depth of the 32 as the working depth for their decisions, state it in each decision line, and stop spending windows on the PMC route.
- **Inconclusive use (this result):** the one source reached confirms a held line and no claim moved; the route stopped at request 2. The result is used as (a) a measured stop point for the route table (request 2, HTTP 200 reCAPTCHA body), (b) the stale-label finding, and (c) no change to any decision. Observed disposition: inconclusive for the 32; stale-label finding positive for 4.

## 7. Cost and checks

Cost (`session_model_census.py --json --dir <own project folder>`, taken before the final landing turns, so a floor): main session only, no delegate; 35 turns, model claude-sonnet-5-5 on all 35, effort high; peak context 104,787, cache read 2,325,980, output 27,687, cache creation 94,081. Checks: no receipt and no card added; no `repurposing_view.py` run owed. Predictions file written before the first request (15:05Z; first request after it).
