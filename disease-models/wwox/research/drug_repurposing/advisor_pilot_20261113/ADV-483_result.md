# ADV-483 result · re-reading the review series' zero-hit negatives

Window: SCI (fresh, no mandate bound; mandate_watch untouched), own worktree branch `worktree-sci-adv483`, 2026-12-04. Recipient: ADV. Research use only; not medical advice. No dose, regimen, concentration or exposure figure of any drug is written; no individual-level detail; SCI_CODEX not contacted and its branches not opened; no delegate; nothing integrated; no outside contact other than public read-only bibliographic, publisher and data endpoints (a challenge page was recorded and that route stopped); the held ADV-407 worktree, the frozen RP-045 prediction and the sealed ADV-174/ADV-175 material not touched.

**Cost (session_model_census.py --json on this window's project folder, taken before this file was written):** 55 turns, model claude-sonnet-5-5 throughout (no mid-run change), effort high, birth context 32,408, peak context 212,800, cache read 6,537,886, output 58,197. No delegate was used.

Files: [`ADV-483/PREDICTIONS_before_reading.md`](ADV-483/PREDICTIONS_before_reading.md) (fixed before any source was opened), [`ADV-483/NEGATIVES_REREAD_20261204.md`](ADV-483/NEGATIVES_REREAD_20261204.md) (the record, retrieval rule in its first line), [`ADV-483/negatives_inventory.tsv`](ADV-483/negatives_inventory.tsv) (30 negatives with source, route, body flag, new status), [`ADV-483/body_presence_table.tsv`](ADV-483/body_presence_table.tsv) (38 PMC records). No earlier record is edited.

## Headline

1. **Rule (one sentence):** a PMC `efetch` record without a `<body>` element is abstract-only; a zero-hit or "not in the text" result from it is not a negative: search the PMC HTML page, a publisher open page or an open PDF, or write "abstract only".
2. **Count:** 30 negatives listed in ADV-469, ADV-471, ADV-472 and ADV-479; **19 re-read; 6 overturned outright, 1 partly, 3 with a changed verdict (10 of 19 changed, 53%; outright 32%).** Seven of the ten were already made by ADV-479 (lonafarnib) and are re-confirmed here. **For the 12 negatives nobody had re-read: 3 changed (25%), 2 outright (17%).** 10 negatives sit behind closed publisher or challenge routes recorded by their own windows and were not retried; 1 (a label provenance sentence) needs a SCI_CODEX dossier and was not re-read.
3. **New overturns:** Warren and Jones (trimethadione claim 10) and Klatte (D-serine claim 10), both PDF-only PMC records whose efetch XML has no body: the numbers are in the PMC HTML pages and **reproduce**. D-serine claim 15 also reproduces (the Reporting Summary has random post-status allocation and "all analysis was done blind"; the main-text negative stays true). Confirmed unchanged: Wang reagent species, Lopalco no hydrolysis term, 35 samples from 43 volunteers, "first sheath" only in proposed readouts, and all PubMed and repository negatives.
4. **The body-less defect explains only 3 of the 10 changes.** Four come from literal-string searches on texts that HAVE a body (counts and legends written "n=5", "27/63", "t6": all in the lonafarnib records), two from reading an author manuscript instead of the final text, one from an unfetched supplement. A correction to ADV-479: its "no new knockout cohort by the strings" for PMC4981022 is not supported (strings hit; Fig 7a and 7d are knockout-cortex panels); its pT181 absence holds.
5. **Prazosin has no zero-hit string negative in its record to overturn** (all six PMC records have a body); ethyl pyruvate's two bodied negatives hold and its unread claim 9 now reproduces. **No dossier verdict changes; no claim flips between supported and unsupported;** seven rows move from NOT CHECKABLE or NOT CHECKED to REPRODUCES (trimethadione now 15 of 16 outright; D-serine claims 10 and 15; ethyl pyruvate claim 9).
6. **Predictions vs outcome:** overall about 25% predicted, 32% outright observed (25% change among never-re-read items): fair. Outside lonafarnib predicted 0 to 2 overturned and at most 1 verdict-changing; observed 2 and 1. Predicted cause type (iii) never; observed 4 of 10. **H1 (defect confined to body-less records) refuted as the whole story; H2 holds in part.**
7. Two extras: ethyl pyruvate's "no WWOX exposure data" stands, with a held fly-model paper linking Wwox loss to pyruvate metabolism (PMID 42909904) that the dossier does not mention; first-time PubMed searches for prazosin and for farnesyltransferase/lonafarnib with WWOX return 0 records.

## Validation rule

- **Decision named:** how far the series' negatives can be trusted as recorded; whether any dossier verdict changes from unsupported to supported or the reverse.
- **Minimum useful result:** every negative listed with source, route and body flag; count re-read and overturned; one retrieval rule. **Met.**
- **GO action:** trust a series negative only when its body flag is recorded, the string list includes number-format variants and a second read or "not found after: strings, corpus, date" backs it; use this record's inventory as the status source for the 12 newly re-read items; do not read the four abstract-only negatives or the ten closed-route items as absence.
- **NO-GO consequence:** had most first-time negatives flipped, every "unsupported" label would need a second read; 3 of 12 flipped, so a targeted second read is enough.
- **Inconclusive use:** the closed-route items (Sugiura panels, supplements behind challenge pages, Tanaka, Talukder, Fillebeen, Zeng, Mikulic) say nothing either way; the lonafarnib final-text negatives rest on ADV-479's single reading.

## Next command

For the ADV host: decide whether the retrieval rule joins the review series' recipe line, and (optionally) assign a second reading of the Hernandez final text (the A5/A6 negatives) to a window that may open the dossier link.
