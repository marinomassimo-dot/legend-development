# COMMIT CANDIDATE — CC-20261206-ORCHESTRATOR-ADV566-CORPUS-CLOSE-01

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-06 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (ten status lines; no PAPER record, claim or grade changed). Hypothesis level; nothing here is medical advice.
**Origin:** `unread_gold.py . --all` (2026-12-06) lists 149 CORPUS placeholders never deep-dived; 37 of them it flags ALREADY READ. ADV (2026-12-06) asked to close the stale ones only where a complete read receipt is verified, and to list the rest.
**Verification:** each of the ten records was matched in `fulltext_read_receipts.jsonl` by event id and PMID: a `complete_fulltext_read` event exists (ids in the edit) and a countable PAPER record carries the same PMID (PAPER 057, 058, 310, 426, 247, 387, 368, 360, 569, 119).
**Old:** `**Status:** screened — corpus placeholder` (with, for P295, P363, P370, P253, no "Promoted to" line).
**New:** `**Status:** read — corpus placeholder resolved: complete read <receipt>, record [[paper_registry_current#PAPER NNN]]; kept as history (dated 2026-12-06 ...)`, and a "Promoted to" line for the four that lacked one.
**Not changed (27 of the 37):** P291 already reads "processed — read"; P022, P027, P113, P123 already read "read — corpus placeholder resolved" (the script lists them because the words "corpus placeholder" remain); 22 rows have only partial or abstract receipts (P318, P372, P229, P231, P237, P239, P277, P278, P283, P287, P289, P299, P304, P307, P313, P316, P325, P348, P357, P360, P361, P379) and stay open.
**Tool note:** `unread_gold.py` still flags the ten as ALREADY READ because its test matches "corpus placeholder" in the status; the count (149) is unchanged by this edit by design, the flag is what carries the reading.

## BATCH DISPOSITION — `BATCH_20261206_002` (2026-12-06, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only
**Status:** PROPAGATED (paper registry, ten record-scoped ops, exact-once). MINOR.
