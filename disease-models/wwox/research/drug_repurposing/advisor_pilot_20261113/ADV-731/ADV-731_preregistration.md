# ADV-731 pre-registration: where corrections are written, and what reaches their followers (HE, 2026-12-19)

Written and committed **before** any commit of the window was listed or read.

**Already known to me:** ADV-712, ADV-713, ADV-717, ADV-728 and ADV-730. In particular, I noticed in ADV-730 that the lactate follower carried the same ledger identifier as the corrected entry. That observation suggested instrument I2 below; the lactate case is outside the window, so it cannot score it.

## Window
Commits dated **2026-11-13 through 2026-11-19** (UTC, committer date), non-merge, reachable from `9be51ac36`. Reason: at least 30 days have passed, more than the two 29-day lags of ADV-730, and the window holds none of the cases ADV-728 or ADV-730 scored (a fresh population; neither is reused).

## What counts as a correction
A recorded act saying that a statement of fact about a source, a dataset, a compound or a laboratory scientific result, **already persisted in some record of the repository**, is wrong, overstated, understated, unsupported or superseded. **Excluded:** code and test defects, harness or process rules, lab operating counts, translation and style edits, privacy or licence redaction, and a draft corrected before it was ever persisted. **Unit:** one correction of one statement, dated by the first commit that records it.

## Frame and sample
Commits whose message matches `correct(s|ed|ion)|withdr|retract|supersed|overstat|wrong|false|stale|narrow`. If more than 80 match, read every k-th in date order with k = ceil(n / 80), starting with the first. From each commit read, take the **first** qualifying correction its message names; a commit with none is counted as such.

## Place of first writing
* **AT:** the first recording commit (or an earlier one) marks or changes the superseded statement in the record that holds it.
* **OUTSIDE:** it does not. Sub-place: result file; analysis note; round or meeting record; assignment or message copy; commit body only; queued candidate. Also recorded: whether the statement itself was updated later, and after how long.

## Followers (scored for OUTSIDE and, for comparison, AT)
A **living** record other than the one holding the corrected statement, asserting the superseded content after the correction was written. **Found** means a later commit up to `9be51ac36` changed it for that reason or named it as stale. Route: **reading** (review, second reader, blind audit); **other search** (a scan run for another purpose); **gate or test**; **follower search** (someone deliberately looked for followers of this correction); **incidental** (noticed during unrelated work). Looked for through later commits naming the same identifiers, and a search at the correction's commit.

## Instruments, scored on every found follower at the correction's commit
* **I1:** every quoted phrase of the correction, as a case-insensitive substring over living records (the RP-074 shape, not limited to the publishing chain).
* **I2:** every living record citing an identifier the correction is about (PMID, CLAIM, DL, HYP, card, need or paper id). Language-independent. Cost = number of distinct records listed.
* **I3:** none of the above, but reachable by a number or symbol the correction carries. Reported by case, not scored as an instrument.

## Decision rule
If an instrument reaches **at least two thirds** of the found followers of OUTSIDE corrections with a **median reading cost of 30 records or fewer**, recommend it as a step run by whoever writes a correction (a recipe, never a gate). Otherwise recommend effort at the point of writing (a dated line at the superseded statement) and no search instrument. Fewer than three found followers: no instrument can be scored, and the verdict says so.

## Predictions
More than half of the sampled corrections were first written OUTSIDE. Fewer than a third of those have a found follower. Most followers were found by reading. I1 reaches at most one third of them; I2 reaches most, at a median cost above 30 records, so the decision rule will not license it.
