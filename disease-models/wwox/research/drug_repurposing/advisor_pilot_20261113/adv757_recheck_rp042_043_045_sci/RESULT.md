# ADV-757 result: the 2026-12-21 look at RP-042, RP-043 and RP-045

Seat: Science (sci_xr_20261220). Looked 2026-12-20 about 23:00 to 23:20 UTC, which is 2026-12-21 00:00 to 00:20 in Rome.
Depth: **metadata and abstract depth only, and only for the routes listed as reached.** Nothing was fetched at full-text depth in this look.
This is a date to look. A negative is a result. Every "not reached" below is an access failure, not an absence.

## Duplicate check (done before looking)

- ADV-748 asks the same RP-042 and RP-043 availability question. I found no result file for it in the package, so I did not rely on one.
- ADV-682 states that neither row covers a metabolite measurement. It is not a re-check of these conditions.
- The previous looks are in the rows themselves: RP-042 on 2026-12-07 (IT54), RP-045 on 2026-12-06. This is the next scheduled look.

## What was reached and what was not

| Route | Result | Depth |
|---|---|---|
| BioStudies API, `studies/E-MTAB-14792` | HTTP 403, `{"errorMessage":"Study not accessible"}` | Response body, complete |
| BioStudies API, `studies/E-MTAB-14792/info` | HTTP 403, same message | Response body, complete |
| BioStudies web page for E-MTAB-14792 | HTTP 200, 49 KB, a generic application shell titled "BioStudies". The study was not rendered, so this says nothing about public status | First 300 characters only |
| Old ArrayExpress URL | HTTP 302, redirect not followed | Status only |
| PubMed: "WWOX interneuron seizure Nappi" | 0 records | Search result |
| PubMed: "WWOX 2026 epilepsy" | 8 records, none a Nappi, Jiang or Aldaz manuscript (below) | Titles, journals, first authors |
| PubMed: "WWOX organoid Steinberg" | 4 records, only PMID 42397075 (Brain, Jul 2026) is from 2026 | Search result |
| PubMed: "WWOX chloride GABA reversal potential" | 0 records | Search result |
| PubMed: "Wwox knockout burst neocortex" | 1 record, PMID 34634460 (Breton 2021, already held) | Search result |
| Open web, three standard searches (poster, preprint, accession) | Nothing from the programme in 2026. Only the older Aldaz-group papers and the Steinberg preprint appeared | Search snippets |

**Not reached, and why**
- A later probe batch for the AES abstract search, AES gallery, SfN abstract PDF, OUP supplement page and the EBI FTP path was **blocked by the auto-mode classifier** before it ran. It sent a browser-style header and followed redirects. I did not retry it, reword it or split it. None of those routes was looked at in this window.
- The AES virtual gallery was recorded as attendee-only on 2026-12-07. I did not re-test it.
- The OUP supplement and Table EV1 route was not tested in this look.
- No PDF or full text was requested from the operator.

The eight 2026 records from "WWOX 2026 epilepsy" are PMIDs 42190144 (burst-suppression cohort, Neurology), 43036373 (commentary "A Window Into WOREE", Epilepsy Curr, Nov 2026), 41510857, 42193054, 41442931, 42721537, 43135548 and 42991897. All are clinical, cohort or commentary items. None is a primary mouse EEG or electrophysiology report. I did not read 43036373 beyond its title and metadata. The repository already references that PMID in other files.

## Per row

**RP-042 (L1/L2/L3 anchor).**
Looked at: PubMed, open-web searches for the poster and a preprint. The SfN, AES and gallery routes were not reached.
Found: no Nappi, Jiang or Aldaz manuscript or preprint indexed in PubMed, and no AES 1.019 document in open-web results.
Could not reach: AES gallery, AES abstract search, SfN slides or recording (blocked or not tested, see above).
Reading: nothing new at the depth reached. L1 and L2 stay unanchored and L3 stays not met, as recorded on 2026-12-07. This is a negative at limited reach, not proof that nothing exists. The next date, 2027-03-06, is already in the row.

**RP-043 (per-line source table or public E-MTAB-14792).**
Looked at: BioStudies API and page, PubMed and web search for a table, correction or accession record.
Found: the API still returns 403 "Study not accessible", the same message as 2026-12-06. No public record of the accession turned up in web search.
Could not reach: Table EV1 and the OUP supplement (not tested), and any rendered BioStudies study view (the page returned only an application shell).
Reading: the condition is not met at the depth reached. The 403 is an access state, not a statement about the deposit's content or release date. The Fig. 6 correction of 2026-11-21 (AAV9-SynapsinI-WWOX rescue, not a baseline comparison) was applied in the framing and nothing here touches it.

**RP-045 (first of conditions i to iv).**
Looked at: (i) PubMed for chloride, GABA and reversal potential with WWOX: 0 records. (ii) as RP-042. (iii) PubMed for burst reports in Wwox knockout neocortex: only Breton 2021, which is the held source and shares the Aqeilan laboratory lineage, so it is not a second independent report. (iv) as RP-043.
Found: none of (i) to (iv) is met at the depth reached.
Could not reach: the same routes as above. Condition (i) was searched with one query only, so it is a thin negative.
Reading: nothing starts the circuit pilot, which also needs a built structural rival re-fitted to the held numbers. **P-SCI-1 was not scored**, because the per-line week-16 table is not public at any route I reached.

## One line per row for the portfolio (ADV to paste)

- **RP-042:** 2026-12-21 look (SCI, ADV-757, metadata and abstract depth): no Nappi, Jiang or Aldaz manuscript or preprint found in PubMed or open-web search, and no AES 1.019 document; AES gallery, AES abstract search and SfN slides were not reached (classifier block on the probe, not retried), so L1 and L2 stay unanchored and L3 stays not met at limited reach; next look 2027-03-06.
- **RP-043:** 2026-12-21 look (SCI, ADV-757): BioStudies API for E-MTAB-14792 still returns 403 "Study not accessible" (same as 2026-12-06), no public accession record found elsewhere, Table EV1 and the OUP supplement not tested; condition not met at the depth reached, and the 403 is an access state, not an absence.
- **RP-045:** 2026-12-21 look (SCI, ADV-757): conditions (i) to (iv) not met at the depth reached (E_GABA in a Wwox system: one PubMed query, 0 records; burst reports: only Breton 2021, same laboratory lineage; AES material and per-line week-16 table not reached or not public); P-SCI-1 not scored; circuit pilot not started.

## Limits to keep attached

- PubMed searches were short queries on a tool that ANDs every term. A relevant record could sit outside what a query returned.
- A preprint server or a conference site could hold a document that PubMed and the open-web searches do not show. Those routes were not reached directly.
- Nothing here changes a ranking, a portfolio row or a candidate. The paste lines above are for ADV to apply.
