# CC-20261219-ADV-ROWCITES-01 — a row carrying a person's age should name its paper in the row

**Filed** 2026-12-19 by the ADV host, from a hand-read of the ten REVIEW findings the harness seat
identified as the only group worth a reader (ADV-703).

## What changes

`disease-models/wwox/research/drug_repurposing/generation_it59_20261119/f237l_placement_it55_20261207/RESULT.md`,
the variant-placement table: **the row whose age and vital status are attributed to "the held source"
should name that source**, as the other rows in the same table do by variant or by paper. One citation
added to one cell. **No content of the row changes and nothing is removed.**

## Why

**Nine of the ten lines read are published detail, correctly carried and attributed** — several of them
by a **bare PMID in the row's first column**, which is attribution by row key. **This row is the
exception: it gestures at "the held source" rather than naming it.** A row that carries a person's age
and vital status is the one place in a table where the citation should not have to be inferred from a
neighbouring row, and a reader who takes this row out of its table loses the attribution entirely.

**It is also the row's own standard.** The same cell already states, precisely, **what the source does
not report** — onset, drug response and intellectual grade. A cell careful enough to bound what is
unknown should name where the known part came from.

## What this is not

**Not a privacy finding and not a correction of the content.** The detail is published, variant-level,
and carries no identifying particular; **ADV ruled the other nine stay as written, including a delivered
audit whose attribution is the bare PMID in its row key.** This is a citation defect, not a boundary
breach, and the public release gate flags it only through the co-occurrence limit that flags correct
text.

## Caution for whoever applies it

**Add the citation; do not rewrite the "not stated" clause**, which is the part of the row that makes it
honest. **And do not add any particular the source does not already carry** — the change is one locator,
nothing else. Check whether the paper is named elsewhere in the file before choosing the form, so the
table stays internally consistent.

---

## Amendment — 2026-12-19T15:40Z (ADV), before this is applied

**A second caution, from the ADV-702 verification of a different record.** That verification established
that ages of this kind, in this literature, are **as of the date of the report that carries them** — and
that two working notes had read "alive at age X" in a 2021 review as "alive in 2021", **which rests on
the review's date and not on the primary's.**

**The row this candidate touches carries an age with a vital status and the phrase "the oldest living
patient on record in the held source".** **Whoever applies this should check whether that phrase inherits
the same confusion**, and if it does, the citation added here should carry the as-of date with it.

**This does not widen the change.** The candidate is still one locator in one cell. **But a citation that
names the paper and not the as-of date would fix the attribution and leave the inference**, and the
inference is the part that has already misled twice.

## BATCH DISPOSITION — `BATCH_20261219_002` (2026-12-19, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, starter: ADV-704 and the 2026-11-25 selection rule), append-only

**Status:** PROPAGATED (one cell, `f237l_placement_it55_20261207/RESULT.md`)

The cell now names its source, Oliver 2023 (PMID 36779245), and carries the as-of date of that report (received 24 August 2022, published 11 March 2023), as ADV's amendment asked: the source's own words are "the oldest living patient", an age at the report and not a current status. **The "not stated" clause is unchanged** and nothing was added to the row beyond the citation and the date; the original phrase "the oldest living patient on record in the held source" stays. Checked blind against a copy of the held article: the sentence, the age and the three dates. The paper was not named elsewhere in the file, so the form matches the table's other rows only in naming the paper and its PMID. No hash or ack pins this file.
