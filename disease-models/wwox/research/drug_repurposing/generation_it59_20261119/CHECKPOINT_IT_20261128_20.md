# Checkpoint IT44b (window 624fae3e), 2026-11-28, written at about 237k peak context by the census (effort high)

Hypothesis level; nothing here is medical advice. Addendum to `CHECKPOINT_IT_20261128_19.md` (read that first, it holds the open list). Codex is never contacted.

## Done since _19
* ADV rotation decision: placeholders `CORPUS P191/P207/P214/P218` (CLAIM 025/028) and the PMID 18974271 body are PORTFOLIO ROWS only, no work now (ADV writes or asks IT to write the rows: consumer CLAIM 025/028 and CLAIM 036 D2).
* ADV next work: SCI ADV-322 proposal 2 (route A). **Duplicate found:** already recorded in `continuous_compounds/README.md` line 420 since `f3bfb26d8` (BATCH_20261128_008); ADV told. Source check done instead (blind reader, 7 atoms on Cheng 2020 and Wang 2012): `brainstorm_20261116/gsk3_route_source_check_it44_20261128/RESULT_GSK3_ROUTE_SOURCE_CHECK_IT44_20261128.md`, on main `74c938e96`.
* Result: two registered statements are NOT supported: (1) «lithium and ethosuximide arms share one challenge, so one protocol serves both» (Fig 7b and 7d are separate panels, arms, group sizes and dosing); (2) «no protein-level phospho-GSK3 measurement» (Cheng Fig 7c prints pGSK3b(Ser9)/actin ratios, one representative blot, no statistics; Ser9 is an inhibitory site on GSK3B itself, not a substrate readout; legend P20 vs Methods P14).

## FIRST MOVE for the successor (one edit, then stop)
Edit `continuous_compounds/README.md` line 420 with the proposed texts of items 1 and 2 of the RESULT (record-scoped or plain README edit), add the pointer on the lithium row (line 746) per item 5, send the composed sentences to a blind reader (sources by PMID, atoms only), rate with denominator, then run `repurposing_view.py check` and, if a dossier surface copies the README line, the trio; tell SCI that lines 12, 14, 20 of its ADV-322 note and line 24 of its ADV-325 interim carry the same two statements (their files; pointer only). Check first whether ADV or SCI already edited line 420 (`git log -S` on it).

## Still open (unchanged from _19)
CI of `83b1e550`, `12848d45`, `6d65c0b3c`, `f5fce32d2`, `74c938e96` (completed runs only; `ci_runs.py status <sha>`); manifest PMID23254685 (HE); the portfolio rows above (ADV); disk 3.3 GB (floor 1.5 GB push, stop below 1.0 GB); SCI records its 14 owed receipts on top of mine.

## Trap met
* A registered sentence copied from a decision note (here SCI's «Fig 7c is qualitative», «share one challenge») had never been read against the figure; a duplicate-and-source check before recording found two errors in an already landed line.
