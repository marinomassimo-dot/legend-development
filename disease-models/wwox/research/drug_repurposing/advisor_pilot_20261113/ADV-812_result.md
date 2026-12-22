# ADV-812 — the records the dash-blind search made reachable

Science (ACTOR_ID `science`), 2026-12-22. Repository only; nothing edited except this note; no view or ranking regenerated.

## Answer

**On this set no held statement is contradicted, completed or duplicated into error.** The 54 records that only the folded search reaches are, by my reading, consistent with what the campaign holds. I found **two stale status lines in queue records** (below); neither is a scientific claim, and neither was caused by a dash. SEC-MALS remains the one instance in which a dash hid a claim. One confirmed instance, still one.

## The count

- **Denominator.** `term_report` prints `records_searched: 2317` for every term, in both spellings, so ASCII and folded counts share a denominator and "441 − 413 = 28" is a valid difference of pair counts. I verified this on my terms. I could not verify it on Harness's 20: ADV-811 does not name them. Many different 20-term subsets of the 31 below reproduce 413 and 28 (50 found before I capped the search), so the two numbers do not identify the terms.
- **My set.** The 31 multi-form canon keys of ADV-809 Result 1 (CW layer). A record counts as ASCII-reachable if the ASCII term is in its text; "folded-only" means it is not. Result: **458 ASCII pairs, 58 folded-only pairs, in 54 distinct records**, 24 of the 31 terms affected. Not comparable to 28 / 12 of 20, because the term lists differ.
- **Pitfall.** `get --theme` defaults to `--hops 1` and returns wikilinked neighbours that do not contain the term. My first pass counted those and gave 551 "folded-only" pairs, which was wrong. Count with `--hops 0`, or read `records_containing` in `term_report`.
- **SEC-MALS at HEAD.** Zero folded-only records, because ADV-810's addendum (ledger L1627, 2026-12-22) now sits in the same record. The pre-fix gap cannot be reproduced at HEAD for that term.
- **Cap.** Registries only (the six current surfaces). Not covered: the `research/`, analysis and receipt layers of ADV-809 (139 lookalike keys in analysis), nor any term outside the 31.

## What the 54 contain

By source: queue 17, ledger 14, paper 12, dismissal 4, claim 4, working model 3 (list in the appendix). **Depth: I read the sentence around the term in all 54; I read whole only FT-145 and FT-072; of FT-067, FT-059, FT-074 and FT-119 I read the heading, the status lines and the passage I cite, not the record.** By eye, about 25 carry the term only in a heading, title, wikilink, range or label (`MEDIUM–HIGH`, `Fig 5 A–G`, `one‐way ANOVA`, `Table EV1–EV5`, `S1–S6` as a file range). About 29 use it inside a sentence that states something. Those are consistent with each other and with the files that hold the same thing:

- **WW1–WW2** (CLAIM 024, DL-MECH-017, PAPER 055, CORPUS P204, WM BLOCK 2): agree, and the WM carries the 2026-09-27 bound. None says anything about oligomer state, so ADV-802/805 is not touched.
- **SDR dimerisation** (FT-145): Gln230 excluded from both documented SDR dimer interfaces by SASA(monomer) = 0.00 Å²; labelled abstract-depth, `UNREAD_PRIMARY`. It duplicates `q230p_structural_mechanism_20260922.md` and concerns the SDR, not the WW1WW2 SEC–MALS.
- **P0–P5 / P1–P5** (DL-MECH-011, DL-MOL-005, FT-118, FT-132, FT-142, WM BLOCK 3): all say "ages tested, not a measured window". DL-MECH-011's heading still reads "therapeutic window … effective if early" and the body is reformulated; I did not check whether the source says P0 or P1.
- **Kaplan–Meier / Mann–Whitney / dose–response** (CLAIM 025 ↔ PAPER 118 on orientation; CLAIM 040 ↔ WM BLOCK 2 on the floor; DIS-028, DIS-030 ↔ PAPER 139): agree. The Mann–Whitney floor 2/C(5,2) = 0.2 is arithmetically right for n = 2 vs 3.
- **FT-123** (A51 returns no brain term) ↔ ledger L2444 lists A51 brain exposure as a missing measurement: agree. **FT-119** (PMID 30949922 unregistered): still true at HEAD.
- **Not cross-checked:** FT-151 (30013442 genotype counts for the P282A control) against ledger L1152.

## The two stale queue records

| Record | Says | The repository says |
|---|---|---|
| FT-067 (Abu-Odeh 2016, PMID 26675548) | heading "⬜ NOT READ"; "Current status: not read. Zero receipts" | its own body: "Status update 2026-08-14 — READ AND CLOSED"; five receipts, last two with supplement `read`; DL-MECH-103 |
| FT-072 (Kurek 2010, PMID 20530675) | "Current status: ⬜ open", Table S8 HIGH | `FTR-20260909-20530675-01` supplement `read`; claim_registry L769; ledger L3560; `CC-20260909-20530675-01` finding 1 |

FT-059 carries a "SUPERSEDED" pointer from `BATCH_20260927_001`; these two do not. A reader who stops at the heading would schedule a read already done. The two were found through `S1–S6`, which the ASCII spelling reaches in 2 of 8 records.

## Decision

Per the assignment's rule, the dash problem on this set is a **search nuisance with one confirmed epistemic instance, not a pattern**. Optional, for the Orchestrator: a superseded pointer on FT-067 and FT-072.

## Limits

Registry layer only; 31 terms, not Harness's 20; sentence-level reading for most records; no source re-opened, so "consistent" means consistent with what the repository already holds, not verified against papers. Model is a stated value (Sonnet 5.5), not verified; effort unverifiable.

## Appendix — the 54 records (term in brackets)

- **claim** (4): CLAIM 004 L91 [kaplan-meier]; CLAIM 024 L499 [ww1-ww2]; CLAIM 025 L517 [kaplan-meier]; CLAIM 040 L829 [mann-whitney]
- **ledger** (14): DL-BIO-001 L24 [wwox-dvl]; DL-MOL-005 L118 [p1-p5,p0-p5]; DL-MECH-005 L186 [wwox-atm]; DL-MECH-007 L200 [wwox-atm]; DL-MECH-008 L209 [wwox-atm,wwox-dvl]; DL-MECH-011 L231 [p0-p5]; DL-MECH-017 L379 [ww1-ww2]; DL-MECH-024 L439 [wwox-brca1]; DL-MECH-060 L1549 [s1-s2]; DL-MECH-063 L1629 [wwox-erbb4]; DL-THER-089 L2415 [wwox-myc]; DL-MECH-098 L3359 [s1-s6]; DL-MECH-103 L3376 [s1-s6]; DL-THER-105 L3506 [one-way,s1-s6]
- **dismissal** (4): DIS-010 L276 [protein-protein]; DIS-014 L320 [gst-wwox]; DIS-028 L389 [dose-response]; DIS-030 L401 [dose-response]
- **queue** (17): FT-020 L262 [wwox-erbb4]; FT-021 L351 [wwox-erbb4]; FT-059 L2473 [ev1-ev5]; FT-060 L2604 [a-g]; FT-067 L2709 [s1-s6]; FT-072 L3662 [s1-s6]; FT-074 L3823 [wwox-mtor]; FT-076 L4011 [medium-high]; FT-118 L5432 [p0-p5]; FT-119 L5469 [genotype-phenotype]; FT-123 L5687 [blood-brain]; FT-127 L5981 [kaplan-meier]; FT-132 L6495 [p1-p5]; FT-142 L6787 [p1-p5]; FT-145 L6838 [shrake-rupley]; FT-151 L7028 [case-control]; FT-175 L7663 [wwox-atm]
- **paper** (12): PAPER 029 L681 [genotype-phenotype]; PAPER 030 L701 [wwox-atm]; CORPUS P204 L6388 [ww1-ww2]; CORPUS P123 L6498 [wwox-atm]; PAPER 039 L6555 [s1-s6]; PAPER 055 L6829 [ww1-ww2]; PAPER 068 L7078 [wwox-dvl]; PAPER 109 L7774 [wwox-brca1]; PAPER 111 L7826 [wwox-brca1]; PAPER 118 L7989 [kaplan-meier]; PAPER 139 L8436 [dose-response]; PAPER 265 L11131 [case-control]
- **WM** (3): BLOCK 1 L102 [genotype-phenotype]; BLOCK 2 L173 [mann-whitney,ww1-ww2]; BLOCK 3 L231 [p0-p5]
