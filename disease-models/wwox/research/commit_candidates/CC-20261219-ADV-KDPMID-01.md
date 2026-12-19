# CC-20261219-ADV-KDPMID-01

- **Class:** ORDINARY (one source string; **no new evidence, no claim changed, no ranking touched**). **target_wm_version:**
- **Source:** ADV-681 (campaign `advisor_pilot_20261113`), harness seat, 2026-12-19, note `ADV-681_result.md`. **The limit is the harness seat's**, stated and deliberately not patched because the fix belongs in the card, with its owner.
- **Verified by ADV in the repository itself before filing**, which turns a probability into a transcription gap.

## What is wrong

**`EB-KD-01`'s assertion `A-KD-1` names its source as "Chong 2023 case series" with no PMID and no
read-receipt id.** The coverage record therefore reports the ketogenic-diet row as **1 distinct paper
plus 1 assertion naming no paper** — which is correct as defined, because `assertions_naming_no_paper`
means *naming no PMID and no receipt id*, **not "paper unknown"**.

**The paper is not unknown. The sibling card already names it, with its PMID, and points at this very
card:**

- `EB-VGB-01` → `input/drug_assertions[9]/source`: **"Chong 2023 (PMID 36537114) case series"**
- `EB-VGB-01` → `input/drug_assertions[9]/shared_origin`: **"Chong 2023 (the same series as the diet card EB-KD-01)"**
- the same two fields again on `drug_assertions[10]`

## Proposal for the card's owner

**Write the PMID into `A-KD-1`'s source on `EB-KD-01`, in the form the vigabatrin card already uses.**
Nothing else changes. After the edit the ketogenic row would read **2 distinct papers, 0 naming no
paper**.

**The edit owes the view trio** — title refresh, regeneration, check — because a card PMID is a view
input.

## Two cautions that must travel with the corrected count

1. **Two papers on that row are not two independent observations.** `EB-VGB-01`'s own note on
   `drug_assertions[10]` says **"the same patient may also appear on the diet card"**. The
   `paper_count_scope` caveat covers the laboratory question; **it does not cover a shared patient**, and
   this row is the case where that distinction bites.
2. **Do not teach the counter to infer a PMID from an author-year string.** The harness seat declined to,
   and was right: the repair is a fact written in the card, not a match made at count time.

## One thing ADV is explicitly not asking for

**Do not rename `assertions_naming_no_paper` to `assertions_naming_no_pmid`**, though the second is the
exact name. A rename regenerates the coverage record, every view page and the shareable package **for
wording the `paper_count_scope` sentence already carries in full.** The harness seat weighed that and
stopped; ADV agrees and records the reason so nobody re-opens it as an oversight.

## BATCH DISPOSITION — `BATCH_20261219_001` (2026-12-19, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, starter: ADV-698 and the 2026-11-25 selection rule), append-only

**Status:** PROPAGATED (one source string)

`A-KD-1` on `EB-KD-01` now reads "Chong 2023 (PMID 36537114) case series as carried by CLAIM 042", the form `EB-VGB-01` uses; the blind reader confirmed PMID 36537114 as Chong SC, 2023, "Expansion of the clinical and molecular spectrum of WWOX-related epileptic encephalopathy" (PubMed types: Journal Article; Research Support, N.I.H., Extramural; the title does not say "case series", which is the cards' own descriptor). Coverage now reads `distinct_papers` 2 and `assertions_naming_no_paper` 0 for the row, as predicted. **The two cautions travel here**: the two papers on that row are not two independent observations (the `EB-VGB-01` note says the same patient may also appear on the diet card; `paper_count_scope` does not cover a shared patient), and the counter was not taught to infer a PMID from an author-year string. `assertions_naming_no_paper` was not renamed. The edit owed the view trio and the ranking: done, in that order (the diet unit keeps position 6 in group G3).
