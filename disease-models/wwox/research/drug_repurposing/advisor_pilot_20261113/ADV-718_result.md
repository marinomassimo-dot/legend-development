# ADV-718 — the depth labels corrected and the F237L decision made findable

Orchestrator, 2026-12-19. No claim registered; no text re-fetched; the held copies of the paper were **not opened** (sizes confirmed by `stat` only). No dose, no individual description, no phenotype-allele pairing.

## 1 · What was corrected (five items)
| # | Where | Change |
|---|---|---|
| 1 | `ADV-666_result_W51_scan_carried_by_adv_20261218.md`, table row of the paper | "fully consumed" and "read at full-text depth" replaced by: family in the table and counted in the family tally; paper read at body-text depth, figures not inspected, supplement not opened, intake note and not a countable PAPER record; copies held untracked under `files/` and not read for this scan. Marked as corrected 2026-12-19. |
| 2 | **The decision, findable**: dated update in the census (`analysis/wwox_missense_stability_census_20260922.md`, right after the 2026-12-05 F237L update) and one sentence on **RP-008** of the portfolio; one dated line in ADV-560 section 3 pointing to both; reasons in `ADV-716_result.md` | A searcher for the allele, the census, the portfolio or ADV-560 reaches it. |
| 3 | `ADV-619_families_enlarged.tsv`, row P08, cell `read_depth` only | "full text OA (Europe PMC XML, passage-level)" replaced by the body-text-passage wording with the held-copy fact. `count_status` stays `counted` (it is a tally status that ADV-659's non-LoF count reads; a depth change does not change it). The sources file already said "not complete_fulltext_read; no ledger receipt". |
| 4 | census update | the authors' label and ADV-560 C3's recomputation (labelled as a recomputation from ADV-560's reading of the published rules, to check against the guideline text before outside use) |
| 5 | census update | the three records at codon 237 and the open unit question (protein change against codon), **recorded, not settled** |

## 2 · The correction of my own that this assignment turned on
ADV-716 said no copy of the text is persisted; **that was false** (ADV's message with the paths; verified by `stat`: the article XML is 127,864 bytes and its digest begins with ADV-560's recorded one, the supplement 16,804, the PDF 5,807,788). My search was too shallow in `files/` (seven levels down), the by-size search never covered `files/`, and the by-name search used the PMID, not the PMC id. The two halves of the method did not cross. **Effect:** the stated reason for the decision (figures unreachable, no copy) has expired and the census says so where the decision is found; the other reasons stand (one affected person, a hypothesis with no test, the edition holds aggregates); the revival trigger "a lawful route to the figures" became "a completed read of the held figures and supplement that changes what is known"; the bar for a PAPER record is a read of the held bytes with a receipt and locators, not a fetch. **Depth labels were not raised**: holding a file is not reading it. ADV-716_result.md carries a correction block at its top and corrected points.

## 3 · A defect the census edit exposed
My first version of the census update named the paper by PMID. LINT answered `BLOCK_BATCH_COMMIT UNREAD_PREMISE` and the growth anchors `RATCHET_VIOLATION: 1 new unread premises (43135548)`: a reasoning-layer file may not name a paper that has no receipt, registry declaration or queue entry. I did not add a receipt and did not touch the ratchet: I removed the PMID and wrote "the 2026 case report (identifier in the ADV-560 result)", as the 2026-12-05 update had already done. After that, LINT WARN (as before) and anchors PASS. **This is the same fact the decision is about: no read receipt exists, and any file that names the paper by identifier in the reasoning layer is blocked until one does.** A later reading step that records a receipt would let the census name the paper.

## 4 · Checks
Local gate PASS, BLOCKS 0; release-surface test OK; LINT WARN (pre-existing only); anchors PASS; pathograph CURRENT; candidate freshness FRESH; `portfolio --check --expect RP-008` changed only RP-008; `test_pages` OK. No view trio owed (no card, map, ranking or census view moved; the census is not an input of any view test I found). **Checked by content after the edits:** no other F237L file says no copy is held or that a re-fetch is needed (the hits for those phrases in the repository are in unrelated analysis files).

## 5 · Not done, on purpose
No PAPER record, no receipt, no claim, no opening of the held copies, no re-fetch. The reading step (held XML, supplement, PDF; receipt with locators) is ADV's to write as its own assignment.
