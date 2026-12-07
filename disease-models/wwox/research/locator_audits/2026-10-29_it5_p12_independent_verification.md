# Independent verification of the redesigned physician view (P12), 2026-10-29

Producer: scientist-d. Verifier: independent subagent with its own DevTools-protocol client (no sandbox-bypass flag). Verdict: viewport measurements reproduce exactly (360/360 and 390/390 with mobile emulation; scrollbar-only differences without); funnel, access and letters match the data; four medium and four low defects and a list of Italian wording fixes sent to the producer.

# P12 independent verification (scientist-c), 2026-10-29

Read-only. Own CDP client (stdlib; Chromium /snap/.../chrome --headless --remote-debugging-port=0, NO sandbox-bypass flag; it starts fine here). Scripts and raw dumps are in .../scratchpad/v/ (cdp.py, t3.py = viewport measurement, t8.py = letters check, exp_*.pdf/txt = exports).

## 1 Viewports (own measurement, both index.html and index_shareable.html, identical results)

Method: Emulation.setDeviceMetricsOverride (mobile true for 360/390 rows marked mob), then window.innerWidth and document.documentElement.scrollWidth after load + 0.4 s. Scenarios: first screen; thread filter (hash `#c=thread:Network%20excitability`, and `#c=thread:Symptom-level` by clicking "Explore this thread"); comparison (`#compare=C01_aav9_wwox,C02_splice_aso`; also 4 cards at 360); export (`#export=C01_aav9_wwox`, and two-card export); technical drill-down (`#technical` opened plus every inner details opened).

| Requested | Mobile emu | innerWidth / scrollWidth | Scenarios (5/5 each, both files) | Overflow |
|---|---|---|---|---|
| 360 | yes | 360 / 360 | first, thread, compare, export, export x2, tech | none |
| 360 | no | 360 / 345 | same | none (scrollbar 15) |
| 390 | yes | 390 / 390 | same | none |
| 390 | no | 390 / 375 | same | none |
| 1280 | no | 1280 / 1265 | same | none |

Verdict: the producer's table reproduces exactly (360/360, 390/390 mobile; 345 and 375 non-mobile; 1280/1265). scrollWidth never exceeds innerWidth. Element-level check at 360 mobile: no element protrudes past the viewport outside a scroll container. Contained inner scrollers only: wide tables in the (closed) technical details (TABLE.tbl 362/438/400 > 288) and the 4-card comparison wrapper (328 > 306). Acceptable.

## 2 Content vs data

Funnel (page, data-k attributes and visible text) vs coverage/coverage_summary.json: records 44,211 (units.catalogue_records), families 40,268 (units.families), families target listed 1,180 (families_target_listed), families with stated action 594 (families_with_stated_action_on_a_need_target), cards 33, record-level 1,218 (records_target_listed) and 630 (records_with_stated_action_on_a_need_target): ALL MATCH. Percentages 2.9% (1180/40268) and 1.5% (594/40268) correct. The page labels the units on each row, says "cards are a separate count from families" and "a family count does not equal a count of distinct drugs": records, families and cards are never conflated.

Access vs catalog/catalog_stats.json (access_category_overlapping_counts): supplement 238, OTC 906, prescription 2,101, experimental 13,021, unknown/unverified 28,234; denominator 44,211: ALL MATCH. Note: unknown is 63.86%, the page prints 63.9% (the brief said 64.0%; 63.9 is the correct rounding). Overlap is stated (bars do not sum), "US evidence only" and "unknown means availability data were not retrieved" are stated.
- Low: the access note says the US-only evidence comes from "openFDA, NIH DSLD, ChEMBL, MATRIX". ChEMBL (the source of "experimental", 13,021) and MATRIX are not US-specific, so "US" is imprecise for that category. Smallest fix: wording "access evidence from openFDA/DSLD (USA) and ChEMBL/MATRIX (not country-specific)".

Priority letters vs `repurposing_view.py positions` (LEGEND_CATALOG_CACHE set): for all 33 cards, in both files, the multiset of letters in the profile "Why it has this letter" equals the positions output (0 mismatches); the needs x interventions tables hold 48 cells with F1 2, F2 5, F3 7, C1 1, C2 2, C3 4, P1 16, P3 11 = exactly the 48 positions. Thread tiles (e.g. Restoration: F1x2 F3x2 P1x6 P3x1; Symptoms: C2x2 C3 F2x3 F3 P1x4 P3x2) match the positions grouped by need family.

Defect D1 (medium, counts): the goal tiles ("Reason for priority" under "Broad recovery" F x4 P x7; "Partial benefit" F x10 C x5 P x18 = 11 + 33 = 44) omit 4 of the 48 positions: cross-goal links (card goal differs from need goal): A51 on MYC C1, AAV9 endpoint families on glycaemia C2, and a P1 and a P3. Two of the four are counter-evidence. Nothing says so. Smallest fix: count positions by need goal (deep F4 P7 + C1 C2 P1 P3 ...) or add the line "4 candidate–need links cross between goals and are omitted here".

No pathway counts are shown as efficacy: charts section says explicitly "charts do not measure clinical efficacy, and the number of biological pathways contributes to no priority"; observation counts per scope are labelled "observation counts, distinct from evidence strength".

Low: view/README.md revision-3 history line still says "630 records / 603 families"; the data and page say 594 families.

## 3 Wording for clinicians

This archived review evaluated an Italian interface. Exact historical labels are preserved at Git commit `5e938f97d`. The legend explained F/C/P as reasons to study a compound, and F1 as a reading-quality check.

1. For the C legend, replace the emotional wording with a neutral statement that the uncertainty must be resolved before considering the hypothesis.
2. In every P3 profile and tooltip, make the two conditions explicit. There is no outstanding external counterevidence to clarify, and either no favorable support has been recorded for this need or there is no relevant observation in a WWOX system.
3. Use a term that clearly denotes contrary evidence. The previous label could imply a verification step. Apply this to C1-C3, section 4 and its 14 entries.
4. Distinguish evidence, a test and an experiment. Apply this to the section 5 heading, evidence-type labels and the export, and describe the missing evidence and next experiment separately.
5. Call the thread unit a summary tile and reserve “candidate card” for the 33 candidates.
6. Fix singular agreement when reporting 1 contrary finding, 1 outcome in WWOX systems or 1 exported card. Place the qualifier after the count of 7 abstentions. Use the correct indefinite article for a treatment indication. Clarify that there are 5 needs under broad recovery. Remove the duplicated goal label from the comparison table.
7. Make grammatical agreement consistent for vigabatrin and the ketogenic diet.
8. Keep the three target phrases internally consistent in the comparison. The examples concern inhibitory drive onto pyramidal neurons, seizure or spasm burden, and myelin formation or maturation.
9. Use “Missing evidence leaves the biological question open.”
10. Keep DGIdb, STALE_EXPORT and PARTIAL in technical details. In the header, use wording such as “outdated export” and “partial.”
11. Define “biological objective” on first use and use a neutral label such as “Why it is listed.”
12. Explain abstention as missing data needed to design a test. Use an experimental-access label that clearly identifies trials where applicable.
13. Remove or complete the stray “need” label at the start of section 4 entries.
14. Make F3 read “Target-based hypothesis” and F2 read “Hypothesis with weak WWOX outcome evidence.” Keep C for contrary evidence and P for a missing premise.

## 4 Safety of claims

- No dose, mg, schedule, route found in the body text (regex over the whole shareable and full pages). Cards say "no dose, route or schedule" explicitly. No "effective", "recovery", "cure" (only "treating clinical team"), no score or cure ranking; "the label indicates the study rationale" is on the first screen and in the priorities text.
- "Research use" is visible without scrolling: at 390x844 the header line "Research material. Treatment recommendations and rankings are outside its scope" is at y=66-119 and the fuller "Da tenere presente" paragraph at y=603; at 360x780 header y=66-137 and the fuller paragraph at y=621-656 (inside the 780 fold); at 1280x900 y=304. OK on all three.
- Source-state warning (DGIdb STALE_EXPORT, DSLD PARTIAL) is compact and above the fold (y=129-144 at 390), but shown as English codes (fix 10).
- Letters legend: F at y=745 (390x844) is on the first screen, C and P below the fold; at 360x780 even F is below it (y=783). Low: the first thread cards start at y=1091. Smallest fix: put the one-line "F / C / P = reason to study" right under the disclaimer.
- Residual risk (low): drug names appear next to "F1/F3" immediately in thread tiles. Disclaimers are close and the legend defines F as a reason to study; the 'favorevole' word in matrix cells (fix 14) is the stronger risk: "favorevole" next to a drug name for an F3 cell, where no WWOX observation exists.
- Counter-evidence is not hidden: C cells, "Controprove" sections, safety signals (VABAM for vigabatrin) are present in profile, export and comparison.

## 5 Paths (walked at 390x844 mobile, CDP clicks/hash)

1. First screen -> thread "Sintomi" (partial benefit: "Goal: 0 broad-recovery needs and 2 partial-benefit needs") -> click "Explore this thread": hash `#c=thread:Symptom-level`, 13 candidate cards visible, scroll to the navigation block; innerWidth/scrollWidth 390/390. Works.
2. Click candidate link `a[data-open=EB-VGB-01]` (vigabatrin, C2 + P3): profile opens at the six numbered answers (1 Perché lo studiamo, 2 Risultato in WWOX, 3 Precedente esterno o previsione, 4 Controprove, 5 Prova mancante, 6 Prossimo passo), then "Why it has this letter, bisogno per bisogno" and the closed technical block. The six answers are present and short enough; details are one click away ("5 altre nei dettagli tecnici").
3. Main counter-evidence: section 4 shows the safety signal (VABAM, harm on an endpoint other than the pursued one) and the prose "Pro/Contra" line. Works. Defect D2 below.
4. External precedent vs WWOX result: section 2 lists WWOX rows (scope glyph + label: "WWOX case report (uncontrolled)", "WWOX experiment in a DEE system") and says "tested in a WWOX system"; a separate "Observations on linked needs ... may concern other interventions" is folded in a details. For a card with outside-WWOX data the difference is carried by the scope glyph/label only. Defect D3 below.
5. Export: "Export this card" -> `#export=EB-VGB-01`. Printed to PDF via Page.printToPDF (A4, CSS page size): pdfinfo says A4 (595x842 pt), pages: EB-VGB-01 4, C01_aav9_wwox 3, E01_isr_modulators 4, EB-ETX-01 3, D01_a51 3 (matches the producer's "4 PDF pages"). Export at 390 and 360 has no horizontal overflow. Links: 2-12 per export, all https to pubmed.ncbi.nlm.nih.gov, doi.org, www.ebi.ac.uk (ChEMBL); zero non-http hrefs, no repo-relative path in the visible text (regex for `../`, `disease-models/`, `*.md/json/tsv` found none). Banner says "The links use public identifiers and resolve outside this folder". Same in the full and shareable files.

### Defects (severity, smallest fix)

- D1 (medium) goal tiles drop 4 of 48 positions (see section 2). Fix: count by need goal or print the note.
- D2 (medium) Export and profile are not self-contained off-folder: card prose carries unexplained internal tokens ("CLAIM 001", "CLAIM 031", "A-VGB-5", "T1", "the bridge", "blind audit", "no receipt in the ledger", "DR-AAV-GFAPAREA-LD"). The export itself admits it (last Limitations line: "public identifiers appear in the source table") but a recipient cannot decode them. Fix: a one-line gloss in the export footer ("CLAIM n, A-xxx-n, DL-..: internal references that are optional for understanding the card") or strip internal ids from the exported prose. Also the Limitations list mixes Italian and English lines (three English sentences: "Technical comparison is not efficacy...", "Sources and receipt references are retained...", "Shared sources are not independent confirmations; scores are not pooled").
- D3 (medium) For vigabatrin section 3 "Precedente esterno o previsione" contains WWOX human case reports (developmental outcome at two years, seizure control on vigabatrin with the ketogenic diet; "human, WWOX-null class") and WWOX organoid computations, i.e. WWOX material under a heading that reads as "external precedent", with the scope shown as "– Tipo di prova non registrato a livello di affermazione". The WWOX/external distinction the page promises is therefore blurred for this card. Fix: where the scope is unrecorded but the system tag says WWOX, show it in section 2; or rename the heading "Altro (precedente esterno, previsione o tipo non registrato)".
- D4 (medium) Matrix cell wording "favorevole" for F3 (and the legend sentence in fix 14): can be read as a favourable result for the drug in WWOX. Fix: "ipotesi dal bersaglio".
- D5 (low) Italian number/grammar/mixed-language items (section 3 items 2, 6, 7, 8, 13) and English status codes in the header warning.
- D6 (low) Letters legend (C, P) below the fold at 390x844; at 360x780 F as well.
- D7 (low) Access note calls ChEMBL/MATRIX evidence "US".
- D8 (low) view/README.md history line says 603 families (now 594).
- Not defects: raw overflow numbers, A4 page counts and links all hold. The shareable file's graphic 4 is empty by design and says so.
