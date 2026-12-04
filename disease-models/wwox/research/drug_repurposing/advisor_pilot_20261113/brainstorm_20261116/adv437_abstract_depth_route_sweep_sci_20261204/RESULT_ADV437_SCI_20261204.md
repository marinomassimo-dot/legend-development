# RESULT ADV-437: decision-bearing sources held at abstract depth, lawful routes tried once each (SCI, 2026-12-04)

Hypothesis level. Not medical advice. Reference genotype class and published aggregates only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug in this folder (the one source read in full prints some; none copied, `[amount omitted]`). No mandate bound or touched, mandate_watch not touched, Codex dossiers not opened, SCI_CODEX not contacted, no outside contact beyond the public routes named, no spend, no PDF or full text requested from the operator, the held ADV-407 worktree not read or cited, frozen RP-045 and sealed ADV-174/ADV-175 untouched, no e-mail sent to any service (generic client name only). Order: `assignments/ADV-437.md` (main 80722cc44). Method was mine. No external report is involved.

Files: `PREDICTIONS_ADV437.md` (written before any route), `CENSUS_ADV437.md` (part a), `ROUTES_ADV437.tsv` (part b, one row per source), `PMC_DEPOSITED_ABSTRACT_DEPTH_LIST_ADV437.tsv` (36 PMC-deposited abstract-depth sources, the next batch), this file. Working copies of pages and the scripts stayed outside git (job tmp).

## Decision first

1. **Of the 15 most decision-bearing abstract-depth sources, one reaches full text by a lawful route: Dohare 2016 (PMID 26985043, preterm rabbit, intraventricular haemorrhage, perampanel and NBQX), on the PMC article page.** Thirteen end at abstract or landing page; one (Fannon 2015, 25739948) gains only a second-hand table row from an open review. The abstract depth of this set is therefore **closure for 14 of 15** (no PMC deposit; publisher refuses or sells), and **a route error for 1 of 15** (a PMC deposit that Europe PMC's XML route fails on with HTTP 500, as for Piller in ADV-433). My prediction was 9 of 15 (E1, route error); the outcome is E2 (closure) for this list. Not a reason to stop looking for route errors: of 112 label-bearing sources with no receipt (or abstract_only) cited in at least two assignments, **36 (32%) have a PMC id**; those are where a route error can hide. They are listed in `PMC_DEPOSITED_ABSTRACT_DEPTH_LIST_ADV437.tsv` (PMIDs and PMC ids only).
2. **No held claim, matrix cell or brief sentence is reversed.** Dohare confirms the held ADV-396 line and adds four scope items (section 3). Proposed dated lines are in section 6; no other assignment's file was edited.
3. **One triage rule from the route table (section 4):** resolve the PMC id first (`convert_article_ids` or NCBI idconv). With a PMC id, open the PMC article page; do not conclude from Europe PMC `fullTextXML` HTTP 500 or from the abstract-only tool. Without a PMC id, the publisher routes gave no full text in 12 of 12 tries here (9 HTTP 403, 3 landing pages with a purchase wall); stop at abstract and record the exact statuses.

## Predictions against outcomes (failures first)

| # | Prediction (written 2026-12-04T14:25Z, before any route) | Outcome |
|---|---|---|
| P1 | 9 of 15 upgrade (range 6 to 12) | **REFUTED: 1 of 15** (plus 1 second-hand partial). Not in range. |
| E1 vs E2 | E1 (route error) if at least 8 of 15 have a success; E2 if at most 4 | **E2.** 1 of 15 with a full-text success. |
| Counterexample | at least 8 of 15 fail on every route with paywall or 403 | **Met**: 13 of 15 fail on every route. E1 is not the main cause for this list. |
| P2 | 2 upgraded sources change a held claim (range 0 to 4) | Holds only at the low end: **0 changes of a held claim**; 1 source adds scope to a held line. |
| P3 | route ranking PMC page, Europe PMC render, publisher, preprint, citing papers; closed society or Elsevier or Wiley journals fail | **Partly**: the PMC page was the only success and Europe PMC XML failed on the same id; publisher pages: Springer and Nature served landing pages (abstract plus purchase), every Elsevier, Wiley, Taylor and Francis, BMJ and Society for Neuroscience path was 403; preprints 0 of 14; open citing papers gave one partial. |

## 1. Census (part a)

`CENSUS_ADV437.md`: 702 PMIDs carried a depth label in files committed since 2026-11-20; after the ledger check and a decision test, the 15 below were ranked by the number of assignments that cite them with the label. Six are the human-variant papers of RP-015 (one decision family counted six times, stated in the census). Piller 2021 (33975920) is the positive control, already upgraded in ADV-433.

## 2. Route outcomes (part b), exact statuses

Order tried once each: (1) PMC article page, (2) Europe PMC render (`fullTextXML`; a source without a PMC id has no render), (3) publisher open page through the DOI, (4) preprint search (Europe PMC, `SRC:PPR`, title), (5) open citing papers (Europe PMC `CITES:` with `OPEN_ACCESS:y`, then the citing paper's body searched for a table row naming the source). One retry only on a pure connection timeout (recorded as `attempts=2` in the working log; it occurred on two metadata calls). 403 and challenge pages were not retried. Full per-source table: `ROUTES_ADV437.tsv`.

| Source (PMID) | PMC page | Europe PMC XML | Publisher page | Preprint | Citing papers | Result |
|---|---|---|---|---|---|---|
| 25403906 Ben-Salem 2015 | no PMC id | n/a | Springer: HTTP 200, abstract plus "Access this article / Buy" | 0 | citation search HTTP 500 | **abstract** |
| 42721537 Guevara 2026 (Seizure) | no PMC id | n/a | doi.org 200 to an Elsevier interstitial, target HTTP 403 challenge | 0 | 0 citers | **abstract** |
| 25411445 Mignot 2015 (J Med Genet) | no PMC id | n/a | HTTP 403 | 0 | 35 open, 0 rows | **abstract** |
| 34034642 (Neurol Res 2021) | no PMC id | n/a | HTTP 403 | 0 | 3 open, 0 rows | **abstract** |
| 32037574 (Int J Dev Neurosci 2020) | no PMC id | n/a | HTTP 403 | 0 | 5 open, 0 rows | **abstract** |
| 31669195 (Int J Dev Neurosci 2019) | no PMC id | n/a | HTTP 403 | 0 | 4 open, 0 rows | **abstract** |
| 15126504 Sze 2004 (JBC) | no PMC id | n/a | interstitial, jbc.org target HTTP 403 challenge | 0 | 24 of 40 open citers read, 0 rows | **abstract** |
| **26985043 Dohare 2016 (J Neurosci)** | **HTTP 200, full HTML (about 92,600 characters; Methods, Results, Discussion)** | **HTTP 500** | HTTP 403 | 0 | not run (route 1 had succeeded) | **FULL TEXT (PMC page)** |
| 25739948 Fannon 2015 (Glia) | no PMC id | n/a | HTTP 403 | 0 | 25 of 40 open citers read; 1 row (a 2023 review's table) | **abstract plus one second-hand row (section 3b)** |
| 14695174 Watanabe 2003 (Cancer Res) | no PMC id | n/a | no DOI in either record; aacrjournals 403 challenge recorded in ADV-302, not repeated | 0 | citation search failed (HTTP 0) | **abstract** |
| 19465938 Bouteille 2009 (Oncogene) | no PMC id | n/a | Nature: HTTP 200 landing with access wall | 0 | 25 of 38 open citers read, 0 rows | **abstract** |
| 24691545 (Mol Neurobiol 2014) | no PMC id | n/a | Springer: HTTP 200 landing with access wall | 0 | 10 open, 0 rows | **abstract** |
| 12514174 Chang 2003 (JBC) | no PMC id | n/a | interstitial, jbc.org target HTTP 403 challenge | 0 | 25 of 35 open citers read, 0 rows | **abstract** |
| 16219768 Chang 2005 (JBC) | no PMC id | n/a | doi.org to the interstitial 200; jbc.org not requested (same host gave a 403 challenge twice here; stopped) | preprint query not run (record call returned HTTP 500 twice; DOI taken from PubMed) | 25 of 40 open citers read, 0 rows | **abstract** |
| 33276084 Wang 2021 (Neurobiol Dis) | no PMC id | n/a | interstitial, ScienceDirect target HTTP 403 (no challenge marker) | 0 | 5 open; one string match was a different paper and was rejected | **abstract** |

A challenge appeared late: after about 170 requests to `pmc.ncbi.nlm.nih.gov` (citing-paper pages) a "Checking your browser / reCAPTCHA" page was returned for one further PMC page. The PMC route was stopped there, not retried; the one citing review needed was read through Europe PMC `fullTextXML` instead (a different host, HTTP 200). Citing-paper counts above are therefore a floor: pages served after the challenge began could not be told from empty pages by the status code alone, and up to 15 open citers per source were not opened (list capped at 25 pages per source).

## 3. What the one upgrade and the one partial change (part c)

### 3a. Dohare 2016, PMID 26985043 (PMC4792944), read on the PMC article page 2026-12-04

Labels: preterm rabbit pups (animal = unit), glycerol-induced IVH, intramuscular perampanel against saline, readouts at day 14 (D14); NBQX arm separate. First-hand lines (verbatim locators; panel and species stated):

| Item | What the page text says | Panel or section |
|---|---|---|
| Perampanel myelin readouts | MBP volume fraction in corpus callosum and corona radiata higher than vehicle, p = 0.004; Western MBP and MAG higher than vehicle, p = 0.001 each | Results "Effect of FDA-approved perampanel", Fig. 8A to C |
| n | n = 5 per group for 8A, 8B, 8C (each lane one brain) | Fig. 8 legend |
| Astroglia | perampanel did not change GFAP or vimentin in IVH pups (n = 5) | Fig. 8D to F legend |
| Behaviour | perampanel against saline pups with IVH, n = 8 each; all perampanel pups neurologically normal; "all glycerol-treated pups without IVH were neurologically normal" | Results, behaviour paragraph |
| Comparison group | the "no IVH" group is glycerol-treated pups without haemorrhage | Results; Statistics (three groups: no IVH, vehicle, NBQX or perampanel) |
| Timing | perampanel started 18 to 20 hours after IVH induction, once daily; NBQX from day 1, twice daily for 7 days | Methods; Discussion |
| OPC measures in the perampanel passage | none: strings `apoptos`, `cytokine`, `TNF`, `Olig2`, `CNPase`, `O4`, `Iba1`, `STAT`, `Ki67`, `electron` not found in the perampanel Results passage (about 5,200 characters), saved page text of PMC4792944, 2026-12-04 | search record |

Against the held lines:

- **ADV-396 source line A383:33 (and `perampanel_20261122/README.md`): CONFIRMED.** Readout D14, MBP area, MBP and MAG protein higher than vehicle, n = 5 per group, GFAP and vimentin unchanged, apoptotic-OPC and cytokine lowering NBQX-only.
- **ADDS four scope items not in the held line:** (i) the perampanel contrast has one age (D14), one injury model and one marker family (MBP, MAG; no myelin ultrastructure, no CNPase, no OPC-stage marker) in the perampanel arm; (ii) the paper's Discussion sentence that inhibition "enhanced OPC maturation" is generic "AMPA-kainate" inhibition and rests on the NBQX arm, so **no perampanel measurement of OPC survival or maturation exists in this paper**; (iii) the "without IVH" comparator is glycerol-treated, not naive, and there is still no healthy-treated group; (iv) the perampanel start (18 to 20 h after injury, once daily) differs from the NBQX schedule, so the two arms are not a like-for-like pair.
- **ADV-386 point (the "BODY-held" label has no receipt): the label is now supported at passage level by this window's read**, but no receipt was recorded here (parallel packages hand receipt JSONs to the integrator; none written for one panel-level read). Receipt state of the PMID stays "none" until the integrator records one.
- **ADV-341 P2** ("block helps in rabbit IVH, match at abstract level only"): now matches at full text for the perampanel arm on myelin and gait; the OPC-survival half of P2 stays NBQX-only.
- Earlier windows recorded for this same paper a PMC challenge page (ADV-383, 2026-12-03), Europe PMC HTTP 500 and a Cloudflare challenge at the journal page (ADV-386, 2026-12-03). Today: the PMC page (path `pmc.ncbi.nlm.nih.gov/articles/PMC4792944/`) returned 200, Europe PMC XML 500, journal 403. **The PMC route is intermittent, not closed.**

### 3b. Fannon 2015, PMID 25739948: partial, no upgrade

No full text by any route. A 2023 review (PMID 37564376, PMC10410458; read in its Europe PMC XML, HTTP 200) reproduces a row: table "Effects and molecular mechanisms of neuronal activity on remyelination", columns "Targets / In Vitro / In Vivo demyelination models", row "AMPA receptors: Proliferation↓ and differentiation↓ (Fannon et al., 2015)". The Fannon abstract says blocking AMPAR or activity "promoted proliferation and differentiation" and reduced MBP and myelination. The two agree only if the review's arrows give the effect of receptor activity, and the caption and column heads do not say so. **The row cannot be used as a direction for the held Fannon line (ADV-396 row 7, "MIXED, leaning UNFAVOURABLE for myelination"); the held line is unchanged and stays at abstract depth.** The myelination and MBP reduction is not in the review row at all.

### 3c. Everything else (13 sources)

No change: nothing new was read. The census rows keep their labels, now with the exact route outcome above and the date 2026-12-04.

## 4. Route lesson by publisher class (part d)

| Class (examples here) | What worked | What failed (exact) | Rule |
|---|---|---|---|
| PMC-deposited, any publisher (J Neurosci, Dohare) | PMC article page, new path `pmc.ncbi.nlm.nih.gov/articles/<PMCID>/`, HTTP 200 full HTML | Europe PMC `fullTextXML` HTTP 500 on the same id (same as Piller, ADV-433); journal page 403; earlier windows saw a PMC challenge page on the same id | Resolve the PMC id first; try the PMC page before concluding "abstract only"; read the Europe PMC XML failure as a route result, not as closure. Intermittent: retry in a later window is legitimate, inside a window it is not |
| Open citing review with a PMC id | Europe PMC `fullTextXML` of the citing paper, HTTP 200 (about 224 KB with the table) | the PMC page for the same citing paper returned a reCAPTCHA page after the request volume of this sweep | Use Europe PMC XML for citing papers; cap the PMC page requests per window |
| Springer, Nature (Ben-Salem, Bouteille, 24691545) | DOI landing page HTTP 200 | landing page = abstract plus "Access this article / Buy"; no Methods or Results | counts as abstract depth; record "landing, purchase wall" |
| Elsevier family (JBC, Seizure, Neurobiol Dis) | DOI reaches a linkinghub interstitial (HTTP 200, JavaScript refresh) | refresh target 403 on jbc.org and seizure-journal.com (challenge page) and ScienceDirect 403 | stop at the target; do not follow with a browser emulation |
| Wiley, Taylor and Francis, BMJ, Society for Neuroscience | none | doi.org then HTTP 403 | stop; no PMC id means abstract |
| Preprint servers | none | Europe PMC `SRC:PPR` title query: 0 of 14 | not a route for clinical case series and 2000s biochemistry |
| Open citing papers | one table row (Fannon, partial) | 0 rows for 13 sources | useful only when a review tabulates the source and states what its arrows mean |

## 5. Validation rule (research decision only)

- **Decision named:** whether to spend a further reading increment on the 36 PMC-deposited abstract-depth sources, or to stop and treat abstract depth as closure for the sources without a PMC id.
- **Minimum useful result:** a table of PMC-page outcomes for those 36 sources with at least a third reaching full text, and each upgrade stating one held line it confirms, adds to or changes.
- **GO action:** run that pass in one window (no mandate needed), PMC page requests capped and spaced to avoid the challenge seen here, receipts handed to the integrator as JSON; the 14 closed sources of this list go to the operator-independent record "abstract depth, route failure recorded 2026-12-04" and are not asked of the operator.
- **NO-GO consequence:** if fewer than a tenth of the 36 upgrade, abstract depth is closure across the programme and the reading-debt problem is a paywall problem (consistent with ADV-367); no further route sweep is justified.
- **Inconclusive use:** if the PMC route is challenged before 10 of the 36 are tried, record the count tried and the challenge time, and repeat in a later window.

## 6. Proposed dated lines (not applied; owners edit their own files)

- For ADV-396 (owner), row A383:33 and for ADV-386 (owner), row A386:42: "ADV-437 (2026-12-04, SCI): Dohare 2016 (PMID 26985043) read on the PMC article page. Confirms D14, n = 5 per group, MBP area and MBP and MAG protein higher than vehicle (p = 0.004; 0.001 each), GFAP and vimentin unchanged. Adds: no perampanel measurement of OPC survival or maturation exists in the paper (the 'enhanced OPC maturation' sentence rests on the NBQX arm); the 'no IVH' comparator is glycerol-treated; perampanel start 18 to 20 h after injury against NBQX from day 1; behaviour n = 8 per group. The 'BODY-held' label is supported at passage level; no receipt recorded."
- For ADV-341 (owner), P2: "ADV-437: perampanel myelination in preterm rabbit IVH now matches at full text (MBP, MAG, D14, n = 5 per group); OPC-survival and cytokine claims remain NBQX-only."
- For ADV-427 and ADV-386 (owners), Piller row: the ADV-433 correction stands; the same route lesson applies (PMC page, not Europe PMC XML).
- For ADV (RP-008, RP-017, RP-049): "ADV-437: of the 15 most decision-bearing abstract-depth sources, 1 reached full text (PMC page), 13 stay at abstract with exact statuses recorded, 1 gained a second-hand row only; 36 PMC-deposited abstract-depth sources remain as the next batch (list in the folder). Abstract depth for sources without a PMC id is closure, not a route error."
- Absence sentences carried by label: a PMC full text for PMIDs 25403906, 42721537, 25411445, 34034642, 32037574, 31669195, 15126504, 25739948, 14695174, 19465938, 24691545, 12514174, 16219768, 33276084: **not found after** Europe PMC core record and NCBI idconv, 2026-12-04 (no PMC id); a preprint version: **not found after** Europe PMC `SRC:PPR` title query, 2026-12-04, 14 sources (16219768 not run).

## 7. Blind reader: NOT RUN (classifier refusal recorded)

The assignment asked for one blind reader (one sonnet delegate, medium) given the extracted lines of two upgraded sources and the claims they change. The file prepared for that reader (`delegate_in/LINES_AND_CLAIMS.md`: the Dohare and Fannon lines, held statements HA1 to HB1, eleven statements to check) was refused by the auto-mode classifier at the Write step (reason given: "Destructive or Unwanted Actions"). **Per the standing rule it was neither retried nor re-created by another tool; no delegate was dispatched.** Consequence: the Dohare comparison in section 3a is the producer's own, unverified by a second reader; the only independent checks are the verbatim quotes taken by script from the saved page text and the string search that supports the "no perampanel OPC measurement" sentence. Only one upgrade exists, so the "two upgraded sources" design was not reachable in any case (the second would have been the partial Fannon row).

## 8. Limits

One of 15 upgraded; the 15 are ranked by assignment count with the label on the same line (a floor; a label-free citation is missed); six of the 15 are one decision family. Figures of Dohare not viewed (text and legends only); the paper's n for the human tissue and the NBQX arm statistics were not part of the contrast read. Citing-paper reads capped at 25 per source and degraded after the PMC challenge. Europe PMC and NCBI flags are those of 2026-12-04. No reading receipt recorded; no registry, roadmap, portfolio or card edited. Nothing here is medical advice.

## 9. Cost (session_model_census.py --json --dir <own project folder>, taken before this file was written)

80 turns, claude-sonnet-5-5 on every turn, effort label high, peak context 194,941 tokens (no checkpoint needed), cache read 9,139,279, cache creation 184,235, output 62,742. No delegate was run, so no delegate cost.
