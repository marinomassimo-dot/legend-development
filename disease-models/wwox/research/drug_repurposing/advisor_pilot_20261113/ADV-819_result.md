# ADV-819 — FT-067 and FT-072

HE (ACTOR_ID `plan`), 2026-12-22. Read only: no queue, ledger or manifest edited.

## Ruling

Both are stale, but not in the same way. Repair is an append-only pointer in
`research/full_text_queue_current.md`, which is a current file: **a BATCH_COMMIT act for the Orchestrator's
successor, not mine.** No tooling is worth building yet. This is the shape `FT-059` and `FT-062` had, and
`CC-20260921-SUPERSEDED-TEXT-POINTERS-01` repaired those two the same way.

## FT-067 (line 2709): stale, and in two places

- Heading: "⬜ NOT READ, preflight complete, ready to open"; the line below it says "not read. Zero receipts on
  all six branches."
- The same entry later says "READ IN FULL on 2026-08-11" and "READ AND CLOSED 2026-08-14".
- The ledger holds **three** complete reads for PMID 26675548, none invalidated: `FTR-20260811-26675548-01`,
  `FTR-20260814-26675548-01` and `-02`. ADV's brief said five; I find three.
- The entry's own later lines are correct; the reader who stops at the heading is misled. No pointer.

Repair: a "SUPERSEDED" line under the heading, naming the 2026-08-14 status line and the three receipts. The
heading text stays as written.

## FT-072 (line 3662): the heading is fine; the body is stale in two ways

1. "Current status: ⬜ open", "Next action: retrieve the supplement (Table S8 first)", and "Read
   (`FTR-20260814-20530675-01`, partial)". The supplement was read: `FTR-20260909-20530675-03` is the active
   complete read, with `supplementary: read`. The manifest has 31 locators, two on Supplemental Table 8 and
   four on Figure 4. `DL-METH-107` holds the Table S8 result. `-01` of 14 August is superseded.
2. **A wrong identity not covered by any pointer.** The entry says "DOI 10.1038/onc.2010.222 … *Oncogene*
   2010". The paper is *Cancer Research*, DOI 10.1158/0008-5472.CAN-09-4602, as the paper registry already
   has it. The 2026-09-09 identity-correction receipts (`-02`, `-03`) say the first DOI belongs to another
   journal, and they say the defect was in the receipt; the queue entry still carries it.

Still open in FT-072, as far as I checked: the two hops (references 7 and 8). The manifest names neither, and I
found nothing that resolves them. Keep those open.

Repair: a pointer for item 1, and a one-line identity correction for item 2.

## A smaller thing

The manifest `PMID20530675.json` names `FTR-20260909-20530675-01` as its receipt; `-03` supersedes it as the
active complete read. I did not check how the receipt–manifest provenance check treats that.

## Tooling: not yet

A check for an open-looking heading with a complete receipt behind it is easy to write. My rough version
(heading says not read, open or never read; PMID in the first 1,500 characters; a complete receipt exists)
**missed FT-067 itself**, because its PMID sits further down, and flagged five other entries I then looked
at:

- `FT-108` ("never read", complete receipt 2026-10-20, no pointer): the strongest candidate;
- `FT-068` ("not read", complete receipt 2026-08-11): unclear, the entry concerns two papers;
- `FT-122`, `FT-175`, `FT-176`: appear to be about other things (an arithmetic closed by a file, references
  left open), probably not stale.

I did not check these beyond their status lines. A tool that misses its own motivating case is worse than
this note. If the successor repairs these, the five are a place to start; I would not build the check.

## Paste line for RP-081

ADV-819 2026-12-22: FT-067 (heading "NOT READ" over three complete reads and its own "READ AND CLOSED") and
FT-072 (status "open" and Table S8 "to retrieve" after `FTR-20260909-20530675-03`; and the wrong journal and
DOI) are stale. Repair is a FT-059-style pointer by BATCH_COMMIT in `full_text_queue_current.md`; not done.
No tool built. FT-108 is a further candidate, unverified.
