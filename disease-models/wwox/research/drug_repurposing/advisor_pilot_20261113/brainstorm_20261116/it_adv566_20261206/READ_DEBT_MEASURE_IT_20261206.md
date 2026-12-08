# Read-debt measure and open-question queue check (IT, 2026-12-06)

Hypothesis level; nothing here is medical advice. Counts are from `framework/scripts/unread_gold.py` (read-only, run on this branch on 2026-12-06) and from `open_questions_map.tsv` by field; the open-question screen is regex level.

## 1. CORPUS placeholders never deep-dived (`unread_gold.py . --all`)

| Group | Count | Note |
|---|---|---|
| Placeholders on the registry | 151 | `unread_gold.py` default view (Tier A and relevance HIGH): none unread |
| Never deep-dived | 149 | `--all` |
| of which already read by a receipt (registry row stale, reading exists) | 37 | script says "close the row; do not re-dispatch" |
| of which truly unread | 112 | 107 Tier C LOW, 5 Tier B |
| Truly unread, Tier B | 5 | P301 (PMID 27121845), P362 (25403906), P225 (38407561), P309 (31669195), P327 (32037574): all case reports of WWOX variants, 2015 to 2024 |

Access of the five (Europe PMC `search`, `EXT_ID` by PMID, 2026-12-06): all five `isOpenAccess` N, `inEPMC` N, no PMCID; abstracts present (748 to 1546 characters). No lawful full-text route was found by this query alone (publisher and PubMed Central copies were not otherwise probed); per the standing rule no PDF is requested from anyone, so they can be worked at abstract depth only, and labelled so.

Stale rows (37): the registry rows of P295, P318, P363, P372, P395, P253 (Tier B) and the Tier C ones P229, P231, P237, P239, P270, P277, P278, P283, P287, P288, P289, P291, P299, P304, P307, P313, P316, P325, P330, P341, P348, P353, P357, P360, P361, P370, P379 and P022, P027, P113, P123 (the four with "not applicable" tier) carry "no deep-dive performed" while a receipt exists. Closing them is a record-scoped edit of `paper_registry_current.md` through BATCH_COMMIT (one candidate, 37 records); not done here because it cannot land until the landing route is available.

## 2. Open-question queue: is an executable literature row left? (regex level)

`open_questions_map.tsv`, kind `literature_executable`, status OPEN: 36 rows. By `blocking_reason`: 14 name an access limit (bot check, not held, no lawful route, closed); 22 do not. Rows from the 22 that I checked by content before choosing (two-pass rule) and why none was taken:

| Row | Found by content |
|---|---|
| RS-R6 | closed by pilot case A (ORCS extraction done; open part is a design page, RP-023) |
| WO-32 | literature half answered by ADV-043 (MIXED) |
| IT45-Q07 | narrowed 2026-11-21: only the authors or a second laboratory can settle |
| IT49-Q09 | composition note ADV-030 already exists; Pruss 2005 not held |
| IT43-Q01 | ACCESS-LIMITED (PRESIDIO-003) |
| IT50-Q09 | measured by ChEMBL release 37 (ADV-113): no EBP datum for any disclosed M1 antagonist |
| IT52-Q01 | narrowed today (ChEMBL by-molecule) |
| WO-14 | needs the source laboratory's per-genotype recordings |

Conclusion: the executable queue at abstract or open-access depth is nearly exhausted by earlier narrowing; the remaining debt is access (14 rows, 5 Tier B case reports) and stale registry status (37 rows). The 15 unchecked rows of the 22 were not opened; their status is unknown, not "closed".

## 3. Proposals (for ADV, none done)

1. One BATCH_COMMIT candidate to close the 37 stale placeholder rows by record-scoped edit, citing each receipt.
2. The five paywalled case reports at abstract depth, labelled abstract level, as a variant-by-phenotype table (a documentary, no new reading depth claimed).
3. Re-screen the 14 access-limited rows only if a lawful route appears (revival triggers are already in the rows).

## 4. Addendum, same day: the other literature_executable rows opened by content (regex screen then field read)

Opened: IT30-CQ1, IT30-CQ3, IT41-Q04, IT44-Q05, IT48-Q04, IT50-Q07, IT45-Q04, IT45-Q08, IT49-Q06, WO-25, IT56-Q02, WO-23, IT47-Q01, IT47-Q02, IT48-Q01, IT59-Q05, IT49-Q04, IT30-CQ6, ADV-MDT11-NQ1 (19 rows; with 7 of the 8 rows of section 2 that are in the 36 (WO-14 has kind data_access_blocked and is outside the 36) that makes 26 of the 36 read by their last evidence and blocking text; 10 not opened, unknown).

| What the last text says | Rows | Count |
|---|---|---|
| Narrowed or access-limited, revival condition stated (no free route, source not held, abstention after stated queries) | IT45-Q04, IT45-Q08, IT49-Q06, IT47-Q02 (one more attempt allowed by SCI's pre-registration), IT48-Q04, IT44-Q05, IT59-Q05 (supply list: Song and Moyer 2018, Routh 2022, Wang 2016, Huggenberger 2009 unreached), IT49-Q04, ADV-MDT11-NQ1 | 9 |
| Needs a new measurement or source data, not a reading | IT41-Q04, IT47-Q01, IT50-Q07 (partly executed), IT56-Q02 (watch only), WO-23 (partly answered, not re-searched since 2026-11-01), WO-25 | 6 |
| Conditional questions queued by IT30, published only on the IT30 task branch; neither qualify nor rank | IT30-CQ1, IT30-CQ3, IT30-CQ6 | 3 |
| Row text stale | IT48-Q01: the blocking_reason says "route not run" but the evidence says two string sets ran and the juvenile Ba2+-sensitive share was not found (not an absence claim) | 1 |

Result: none of the 19 is a clean, open, executable literature row today. Suggested follow-ups (for ADV, none done): fix the IT48-Q01 blocking_reason text; for WO-23 a re-search is the one row not touched since 2026-11-01; for IT59-Q05 an open-access check of the four unreached supply-list papers (Europe PMC `isOpenAccess` by PMID) is cheap.
