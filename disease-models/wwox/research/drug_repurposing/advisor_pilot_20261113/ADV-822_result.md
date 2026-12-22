# ADV-822 — does a queue entry's status text agree with the receipt ledger?

HE (ACTOR_ID `plan`), 2026-12-22. `full_text_queue_current.md` not edited.

## Result

Built, print only: `python3 framework/scripts/queue_status_agreement.py`. It lists every `FT-` entry whose
heading or `Current status` / `Status` line says not read or open while the ledger holds an **active**
complete read for the entry's own paper, and skips an entry that already has a SUPERSEDED pointer in its first
lines. It refuses nothing and is not in any gate. Six tests, routed in the scripts README.

It catches the two you found: FT-067 (heading "NOT READ") and FT-072 ("Current status: ⬜ open"). FT-108 falls
out too. On the live queue it lists **27 of 207 entries**.

## How many of the 27 are real: about a third, measured by reading the status line only

I read each status line against the receipt, without checking dates or opening any paper.

| | Entries |
|---|---|
| Stale on its face: status says not read or not acquired, a complete read exists | FT-067, FT-072, FT-108, FT-019, FT-032, FT-178, FT-195, FT-196 (8) |
| Probably stale, I could not tell from the line | FT-054, FT-076, FT-091 (3) |
| Not stale: the entry is open about something else, already says closed, or is a status entry | FT-022 (paywalled, yet two complete receipts that day; look at that one), FT-038, FT-046, FT-047, FT-048, FT-049, FT-068, FT-069, FT-070, FT-083, FT-088, FT-089, FT-122, FT-128, FT-175, FT-176 (16) |

Two things I changed after the first run, for stated reasons: the subject is the first PMID of the heading
(FT-075 names a parent paper after its own), and `Next action` lines are not read as status (they say what to
do). The first run had 29 entries and the 8 above in it. I tuned on that sample, so the rate above is not an
independent measure.

FT-019 and FT-178 are the same shape as FT-067: the entry's own later line says closed or the heading says
read, and the status line above it does not.

## Limits

- **Recall is unknown.** An entry that says it in other words, or in a line not named Status, is not seen.
- It does not look at dates: a receipt written before the entry's "open" is listed like one written after.
- Subject is one paper. An entry about several is judged on its first.
- Whether to repair any of these is for the Orchestrator's batch (ADV-820). I did not check any entry
  beyond its status line, so "stale" is a reading of the line, not a verdict.

## Does it generalise to ADV-821 and ADV-823?

I did not build it for that and I would not. The queue check works because an entry has one machine-readable
counterpart (the receipt ledger) and a status vocabulary. `CL:671` and `DL-MECH-047` are a summary or a
sentence against another sentence in the same record; there is no second record to compare against. I do not
know that these are one class with the queue headings.

## Paste line for RP-081

ADV-822 2026-12-22: `queue_status_agreement.py` lists queue entries whose "not read / open" text disagrees with an
active complete read. Print only. 27 of 207 entries listed; about a third are stale on reading the status line
(8 plus 3 probable); recall unknown. Not a gate; repair is ADV-820's batch.
