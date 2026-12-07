# Consumer delta — IT44-Q05 (2026-12-07)

| # | Consumer | Change | State |
|---|---|---|---|
| 1 | `batch_sci_20261105/map/open_questions_map.tsv`, IT44-Q05 | CONCLUDED for mouse; human class-resolved protein stays open | applied |
| 2 | same file, IT49-Q04 | narrowed for mouse only | applied |
| 3 | same file, IT49-Q09 | unchanged; rows recorded so they are not read again | applied |
| 4 | `ranking_it8_p9_20261029/investigations.tsv`, INV-07 `next_test` (the `[SCI44]` clause on the dominant kinase) | append: "[IT50 2026-12-07] mouse protein (PMID 26523646, PXD001250): PDK4 low and never largest in astrocytes (PDK2 largest); no single neuronal dominant isoform (cortical PDK1/PDK3, cerebellar granule PDK2); protein share is not activity share; human statements unchanged (pdk_protein_it50_20261207)." | **pending**: the ranking files derived from it are rewritten on the unlanded translation branch; apply and regenerate after that branch lands |
| 5 | read ledger | `research/receipt_staging/it50/FTR-20261207-26523646-01.json` | **pending**, same condition |

Lead, not queued: `extract_it44q05.py` takes any gene list, so a later row that needs a protein-per-class
premise in mouse cells can be answered from the same deposit. Membrane channels are poorly quantified there.
