# Atlas prototype: ranked search and bounded pack, measured (HE, 2026-12-07)

Asked by ADV after the operator's Atlas evaluation. Code: `atlas_pack.py` (frozen at `0e42459b6`, before any key was seen) and `measure.py`. It imports the graph loader and edits no existing file; delete this folder to remove it. Adoption is ADV's decision. Research navigation only; not medical advice.

## 1. The finding that matters most for the Atlas

**No one-hop view from a claim or a card can show an objection.** All 130 `contradicts` and all 468 `qualifies` links join two source locators of the same paper. A reader on a claim, a card or a question sees none of them unless the tool walks record, paper, locator. The pack does that walk.

## 2. The second finding: the graph misses citations

The loader links a paper only when the text says `PMID <number>`. A citation written as a PubMed web address is not linked: **914 (file, paper) pairs** among the graph's own source files are cited that way only (70 are cited both ways). It explains all 3 reachable misses of T1 and 4 of the 9 unlinked keys of T4. The other 5 of T4: four folders name the paper only in a read-receipt JSON, which is not a graph source; one early card is a source but is not linked (not examined). The fix belongs to the loader (a second pattern), which HE does not edit.

## 3. Numbers

Keys: ADV's word-grep at main `7d2825130`; T4 lines mapped to record ids by their heading (18 record ids, the same count as the evaluation's key; 3 grep lines sit under no record). Recall means the id or path is printed anywhere in the output. Tokens are characters divided by 4. "Short" is a query fixed before the keys; "verbatim" is the task text. The current tool is compared as `search` followed by `open` of each hit, on a copy of the graph with the crash fixed.

| task, query | keys reachable | current, 10 hits | new search, 10 / 25 hits | pack 3000 | pack 12000 |
|---|---|---|---|---|---|
| T1 short | 3 of 4 in graph, none linked | 0 of 4, 2,998 tok | 0 / 0 (429 / 1,504 tok) | 0 of 4 | 1 of 4 |
| T3 short | 2 of 2 | 2 of 2, 2,487 tok | 2 / 2 (654 / 1,686 tok) | 2 of 2, 2,899 tok | 2 of 2 |
| T3 verbatim | 2 of 2 | 0 hits | 2 / 2 | 2 of 2 | 2 of 2 |
| T4 short | 25 of 29 in graph, 16 linked | 0 of 29, 3,664 tok | 1 / 2 (403 / 1,281 tok) | 3 of 29, 2,891 tok | 16 of 29, 11,887 tok |
| T4 verbatim | same | 0 hits | 4 / 16 (418 / 1,191 tok) | 14 of 29, 2,920 tok | 16 of 29 |

- Current search: crashes unfixed on every query tried; with the verbatim task text it finds nothing on all six tasks.
- Pack never exceeds its budget (48 packs, largest 0.987 of it); one absent word no longer empties a result and is named.
- T4 reaches every linked key (16 of 16): what is missing is missing from the graph, not from the ranking.

### T2, T5, T6 (no key), short query, pack 3000

| task | what surfaces | ! and ~ shown | HE reading |
|---|---|---|---|
| T2 parvalbumin counts | CLAIM 041, three paper records, two locators of PMID 35079122, a glycine dossier | 10 / 0 | weak: PMID 30290271, which the minocycline dossier describes as reporting these cell counts, does not surface; most pairs shown are off topic |
| T5 chloride and GABA-A | open questions WO-18, IT42-Q01 to Q03, IT46-Q10, IT47-Q04, IT57-Q01, card F03, DL-MECH-149, the strand node | 1 / 1 | good |
| T6 GSK-3 and myelination | the GSK3B need, the myelination strand, DL-MECH-066, then many bare paper records | 2 / 5 | mixed: bare `PAPER nnn` records crowd the page |

No contrary link exists in reach of the T3 short query (0 pairs).

## 4. What the prototype gets wrong

- For a query that is only an identifier, its neighbours tie and are ordered alphabetically, so claims and ledger entries come late (T4 short: 3 of 29 at 3,000 tokens against 14 with the task text).
- A contrary pair counts as relevant when it shares any query word, including common ones.
- Paper records labelled only `PAPER nnn` score high and say little.

None was changed after the keys arrived.

## 5. HE recommendation

1. Ask the owner of the loader for two small changes, in this order: link PubMed web addresses (914 citations) and the crash fix already proposed. Both help every reader of the graph, with or without this prototype.
2. Keep from the prototype: ranked search that survives a missing word, status and one sentence per hit, and the record-paper-locator walk for objections.
3. Do not adopt `pack` as it is: fix the three points of section 4, then rerun `measure.py` on new tasks, not on these six.

Limits: two keyed tasks with more than two items, one graph revision per run, token counts are estimates, recall counts printing an id and not a reader using it.
