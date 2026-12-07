# CHECKPOINT IT 52 — 2026-12-07 (context ~275k; successor needed)

**Worktree / branch:** `/home/desktop/legend-development/.claude/worktrees/it47-g01-it52q01-20261206`, `worktree-it47-g01-it52q01-20261206` (holds BATCH_005-025 of the English translation, unlanded; its `safe_push` is the operator's item: never run it, never work around the classifier refusal). Session 7676cafd-7d33-4b5a-9453-62c168cb4824 (it_52). Branch head before this checkpoint's own commit: `68b830acc` (main merged in). Do not delete the worktree. Start from checkpoint 50 plus this file; read `mandate_continuity.py guidance` and `status`.

## Done this window (all on `main`, gate PASS, small branches off main from a worktree OUTSIDE the shared checkout)
- IT50-Q08 closed: `092aaeceb` (RESULT + 2 staged receipts, independent check overturned "no n / no legends": legends and n are in the page HTML) and `47e2206b2` (figure-image depth, C10 evidence row, IT50-Q08 map row narrowed to the GPR17 half; levers_notes.md line 15 unchanged).
- Italian placeholder diagnosis `cb480b786`: `view_placeholder_it52_20261207/` (one cause: 16 replace texts in view/shareable_sources.json quote the Italian phrase; patch verified on a copy). The copy into the meeting folder was refused by the isolation guard and was not worked around; the `.patch` is on main for anyone with write access there.
- `5cd5bfee5` BATCH_20261207_002: DL-MECH-056 sentence reworded (allele-number qualifier removed, source silent); HE confirmed the widened rule passes (f78157ece).
- Recall cron `21ad8806` (`[IT59-RECALL ...]`, session-only) dies with this window; recreate only if CronList shows none with the mark.

## State
Mandate `ALL_BLOCKED` (2 blockers: ADV assignment; ADV-286 C1 closes UNRESOLVED 2026-12-12). No executable IT row: open IT literature rows are narrowed/blocked on plain routes, duplicated, or wet-lab (written to ADV). Standing: `Statement causale` stays Italian; RP-043 re-check 2026-12-21; no spend; no contact with authors; public routes only; a challenge page is the result.

## Owed after the translation branch lands (operator's push)
1. INV-07 `next_test` dated clause, regenerate ranking and views (`pdk_protein_it50_20261207/consumer_delta.md` row 4).
2. `fulltext_receipts.py record` in order: `receipt_staging/it50/FTR-20261207-26523646-01.json`, then `receipt_staging/it51/FTR-20261207-PPR1259441-01.json`, then `-PPR1047580-02.json` (the it51 files are already on main; `-01` was corrected to say the legends were not read by the producer).

## Pitfalls met
- Text extraction of a preprint page can drop figure legends: a "the page has no X" claim needs the saved HTML, not only the extracted text.
- Figure URL to figure number: titles sit before their asset in the page JSON; verify the mapping from the image content before dispatch (mine was off by one).
- A worktree-isolated session may not write into the shared checkout (meeting folder) and its git commands must be plain and single-purpose (`git -C <path>`, no pipes, no `git show ... | cmp`); a merge fails on untracked copies of landed files: compare `git hash-object` with `git ls-tree`, then remove the identical copy.
- Merging main into the translation branch can conflict on ledger lines it translated: keep the translated block, take main's changed line.
