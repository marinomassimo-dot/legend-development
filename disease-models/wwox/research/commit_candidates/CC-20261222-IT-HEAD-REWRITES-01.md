# CC-20261222-IT-HEAD-REWRITES-01 — two claim heads that say less than their bodies, and one allele sentence that the held text does not carry

**Class:** MINOR, text-only. No value, count, locator, relation or evidence depth changes. Status and Type of every claim are unchanged.

**Origin.** ADV-823 proposed four head rewrites; the Science seat (SCI-C, `sci_succ_c_20261222`) read them against the registry and handed the verdicts to this seat (`advisor_pilot_20261113/SCI_C_20261222_head_rewrites_result.md`). The Orchestrator re-checked each quoted fact in the registry and in the held text before editing.

## Edits (all `replace-within`, through `batch_commit.py propagate --apply`)

1. `claim_registry_current.md`, **CLAIM 033**, Clinical meaning: «Four reservations» becomes «Six reservations». The body holds six: (5) from `BATCH_20260909_001`, (6) from `CC-20260921-CLAIM033-REPLICATION-01`. The head says what the body says about (6): not reproduced in Table 2 of PMID 40875931, one death among 44 genotyped, a non-measurement and not a refutation. ADV-823's «does not replicate» was NOT used: the body is narrower.
2. `claim_registry_current.md`, **CLAIM 014**, Summary: a dated bracket appended. One collaboration, not three independent groups (the registry's own 2026-11-28 note); the transcriptomic legs are one deposit with n = 1 library per arm; the prenatal part rests on PMID 32581702 (one fetus at 21 weeks; lde/lde rat BrdU E16.5 to P1); PMID 31340538 starts at PND 5; PMID 31543760 measures no migration, layering, tissue or prenatal phenotype. Every one of these is already in the body of the claim; the head had been edited after the independence note and had not taken it in.
3. `claim_registry_current.md`, **CLAIM 014**, Clinical meaning: «Strongly supports» becomes «Supports, with the limits in Summary and Evidence boundary». Optional in the hand-over; done because «strongly» does not match one fetus and one collaboration. The 2026-10-29 note says Status and Type unchanged, and they are.
4. `paper_registry_current.md`, **PAPER 057**: «pgk-neo cassette retained and flanked by FRT sites» keeps its first half. The FRT half is marked: 0 FRT or Flp tokens in the held epmc XML of Ludes-Meyers 2009 (searched again by the Orchestrator, dash-folded; figures and supplement NOT searched), while the held Abdeen 2013 XML has 9 (2 `FRT`, 7 `Frt`, re-counted). It is the same one-name-two-alleles confusion as CLAIM 036.

## Not done, on purpose

- **CLAIM 003 Status is not lowered, and its Title is not edited.** The registry decided this twice in its own Evidence boundary (`CC-20261003R-OKO-STRENGTH-01`: «Status … do not change»; it recurs after the 2026-10-04 notes). Lowering would reverse a recorded decision with no new evidence. Science's optional Title qualifier is left out on the same ground; if ADV wants it, it is one line.
- `disease-models/wwox/analysis/q230p_survival_paradox_20260921.md:339` says «four reservations»; dated 2026-09-21, before (5) and (6). Left as a record of that day.
- Whether the PAPER 057 sentence was carried from the Abdeen construct is not established; the edit says what the held text shows and no more.

---

## BATCH DISPOSITION — `BATCH_20261222_005` (2026-12-22, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only

**Status:** PROPAGATED. Four record-scoped `replace-within` ops (three on `claim_registry_current.md`, one on `paper_registry_current.md`) through `batch_commit.py propagate --apply`; manifest `last_batch_commit_id`, `trigger:` and `last_lint_id`, and the `batch_20261222_005_*` lines of `state_history.md`, updated.
