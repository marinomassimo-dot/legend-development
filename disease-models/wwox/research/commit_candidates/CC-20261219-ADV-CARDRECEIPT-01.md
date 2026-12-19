# CC-20261219-ADV-CARDRECEIPT-01

- **Class:** ORDINARY (record navigability; **no new evidence, no claim changed, no ranking touched**). **target_wm_version:**
- **Source:** ADV-676 (campaign `advisor_pilot_20261113`), delivered by the Orchestrator 2026-12-19, result `ADV-676_result.md` with `ADV-676_panel_attestation.tsv`. **The finding is the Orchestrator's**, produced while answering a different question.
- **NOT a correction of any number.** Every one of the 13 decisive-proxy assertions **is** attested at panel level. The defect is in where a reader is sent to find that out.

## What is wrong

**For 10 of the 13 driving assertions, the receipt cited on the card does not itself name the panel.**
The attestation exists — in a different receipt, or in the deep-dive manifest entry the locator cites —
but **a reader who follows the card to its cited receipt concludes "paper-level declaration only", and
is wrong.**

- In **8 of the 9 `C04` assertions**, the cited receipt is the supplementary-debt one (S1–S5), while the
  Figure 3 panels are attested by a receipt those assertions **do not cite**, and by manifest entries.
- For **`E02`** and **`G01`**, the cited receipt lists page renders or bare labels; the panel naming
  lives only in the manifest.

**The attestation is one hop away, and nothing tells the reader to take the hop.**

## Proposal for the integrator

**Point each driving assertion's receipt field at the receipt that actually names its panel**, or add
the manifest entry beside it where no receipt does. **Nothing else changes**: no number, no status, no
ranking position.

## What "attested" means here, carried so it is not overstated

Three cautions from the same delivery, kept verbatim in substance:

1. **`D01`**: the receipt gives roughly 72→50 % and the card note roughly 73→51 — **two readings of one
   plot, a point apart** — and the manifest anchors the page, not the panel letter.
2. **`C04` GLU10**: the anchor names panels **E–H together**; the letter E comes from the card's own
   dated annotation.
3. **Every value is read off a plotted chart by the repository's own reader** — the S4 entry states that
   pixels cannot be quote-matched. **"Attested" therefore means located and read, not measured to the
   printed digit.**

**Independent re-verification by a second reader is a different job and is deliberately not proposed
here**: on these plots a one-point difference changes no decision the programme has named.

## BATCH DISPOSITION — `BATCH_20261219_001` (2026-12-19, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, starter: ADV-698 and the 2026-11-25 selection rule), append-only

**Status:** PROPAGATED (variant stated; no number, status or ranking position changed)

The 10 driving assertions whose cited receipt does not name the panel (8 of the 9 `C04`, `E02`, `G01`) now carry, in the `locator` of their card and packet, the manifest entry that names the panel (artefact on disk in every case) and, where one exists, the receipt that names it. **Variant:** the `receipt` field was not repointed, because the join and the card checker read it as one receipt id (`receipt_in_ledger`), so a second value would be read as an unknown id; the pointer sits in the locator beside it. A blind reader re-derived the same ten and the same manifest entries; where only a range of panels is named (`C04` `GLU10`, `WT`) or no receipt names it (`E02`, `G01`) the note says so. The three cautions of the candidate are unchanged: "attested" means located and read off a plot, not measured to the printed digit. Cards rebuilt by the bridge; coverage, join, ranking (order unchanged), the view in five languages and the shareable package regenerated.
