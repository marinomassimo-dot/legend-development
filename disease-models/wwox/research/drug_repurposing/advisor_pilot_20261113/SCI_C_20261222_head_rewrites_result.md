# SCI-C result — ADV-823 candidate head rewrites read against the registry

Seat: science (sci_succ_c_20261222), 2026-12-22. Read only: no current file, registry, card, manifest or portfolio edited; no retrieval, no receipt.
No ADV id was assigned to this item; ADV may give it one. Hand-over rows go to `it_succ_60_20261222` (BATCH_COMMIT).
Registry read: `disease-models/wwox/registries/claim_registry_current.md` at `main` (registry byte-identical at `f1725ebc5` and `a1925c441`). Line numbers are of that file.

## Verdict in one line

Of the four head rewrites ADV-823 proposed, **two stand (CL:697, CL:316-323, the second wider than proposed), one does not (CL:74/75: the registry already decided it, twice), and one is already applied (CL:761/773).** One new finding: PAPER 057 says the Aldaz allele's neo cassette is "flanked by FRT sites"; the held text has no FRT.

| # | Line / claim | ADV-823 proposal | Verdict | Action for BATCH_COMMIT |
|---|---|---|---|---|
| 1 | CL:697, CLAIM 033, Clinical meaning | "Four reservations" -> six, add that (6) records non-replication | **STANDS, with a wording change** | Apply text A below |
| 2 | CL:74/75, CLAIM 003, Title / Status | say "non-cell-autonomous" is an inference, or lower Status | **DOES NOT STAND as a defect** | No Status change. Title: optional, text B below |
| 3 | CL:316-323, CLAIM 014, Summary / Clinical meaning | add "one collaboration, not independent groups" | **STANDS, wider** | Apply text C below |
| 4 | CL:761 / CL:773, CLAIM 036 | name the allele (Aldaz, PAPER 057) | **ALREADY APPLIED** | None |
| 5 | PAPER 057 (paper registry line 6887) | not in ADV-823 | **NEW: unsupported FRT statement** | Orchestrator's call, see section 5 |

## 1. CL:697 — CLAIM 033 (kind A, confirmed)

Head: `**Clinical meaning:** ⚠️ **Four reservations, all mandatory, without which this claim asserts more than the data support.**`
Body: reservations (1)-(4) are the original four; **(5)** added `BATCH_20260909_001` (CL:703); **(6)** added `CC-20260921-CLAIM033-REPLICATION-01`, 2026-09-27 (CL:704). Six in total. The head count is stale.

**One correction to ADV-823's wording.** ADV-823 says "(6) records non-replication". The body is narrower. (6)(a) reads PMID 40875931 Table 2: mortality comparison between genotype classes not significant (`0 (0.0) 1 (7.7) 0 (0.0) 2 2.44 0.432`), zero deaths among null/null, a single death among the 44 genotyped (25 null/null + 13 null/missense + 6 missense/missense). The body itself calls this **"a non-measurement, not a refutation"**. A head that says "does not replicate" would be stronger than its own body. Use the body's words.

**Text A (replace CL:697):**
`**Clinical meaning:** ⚠️ **Six reservations, all mandatory, without which this claim asserts more than the data support.** (1)-(4) are the original set; (5) and (6) were added later. (6) records that the association is not reproduced in Table 2 of PMID 40875931 (comparison not significant, zero deaths among null/null, one death among 44 genotyped): a test with one event, so a non-measurement and not a refutation.`

Not touched: Summary, Status (`in observation`), Title. The Title already says "noisy proxy". Follower: `disease-models/wwox/analysis/q230p_survival_paradox_20260921.md:339` says "the claim carries four reservations"; it is dated 2026-09-21, before (5) and (6) existed, so it is a record of that day. Leave it; add a dated pointer only if the Orchestrator wants one.

## 2. CL:74/75 — CLAIM 003 (kind B, **not confirmed**)

ADV-823 grouped CLAIM 003 with 014 as "head stronger than body". For 003 the registry has already ruled on exactly this point, in the same note that wrote the inference sentence.

- CL:84 (the single Evidence boundary paragraph, 13,652 characters) contains, in the integrator amendment of `BATCH_20261003_005` (`CC-20261003R-OKO-STRENGTH-01`): "the step from there to «non-cell-autonomous» is this repository's inference, not an assertion of the source." The same paragraph goes on: "The claim is **not** overturned: the S-KO hypomyelinates while WWOX is declared intact in its CC1-positive oligodendrocytes, and this remains the strongest form of the argument. `Status` (`consolidated baseline`), `Type`, `Summary`, `Transferability` and `Source` do not change."
- The same sentence recurs once more later in CL:84 (after the 2026-10-04 notes), the second time with "and **no measurement is withdrawn**". Counted: two declarations that Status stays.
- The preprint note (2026-10-03, `CC-20261003W4-B-MYELIN-CELLAUT-01`) and the 2026-08-10 boundary ("describes one component, not the whole phenomenon") are also in the body, so nothing ADV-823 quoted is new information the registry lacked.

So lowering Status would **reverse a recorded decision with no new evidence**. I treat 003 as the same case as the six claims ADV-823 already put under "declared design", not as kind B.

**One residual gap, small and optional.** The do-not-change list names Status, Type, Summary, Transferability and Source. It does **not** name Title, and the Title is the only head field that carries the word "non-cell-autonomous" as a plain assertion (Summary says only "despite presence of OPCs"). Two options, Orchestrator's call: (a) leave it (my recommendation: the body's own sentence "this remains the strongest form of the argument" is the registry's decision), or (b) append to the Title line a dated qualifier.

**Text B (option b only, append after the Title):**
` [2026-12-22: "non-cell-autonomous" is this repository's inference from WWOX remaining intact in CC1-positive oligodendrocytes of the S-KO at P17 (PMID 33914858, Supplementary Fig. 1D); see Evidence boundary.]`

## 3. CL:316-323 — CLAIM 014 (kind B, confirmed, and wider than ADV-823 said)

Head: Summary (CL:323) opens "Across fetal human tissue, rat lde/lde and human neural progenitor models, WWOX loss is associated with impaired neuronal migration, altered cortical layering, dysregulated cytoskeleton-related developmental programs, and defective cortical maturation with downstream hypomyelination/glial-development abnormalities." Clinical meaning (CL:324): "Strongly supports the reading that part of WWOX-DEE may arise on a prenatal/early structural substrate". Status `consolidated baseline`.

Body (CL:327), four points the head does not carry:
1. **One collaboration, not three groups** (2026-11-28, `BATCH_20261128_014`): Iacomino's author list includes the first and last authors of Tochigi and of Kośla at middle positions.
2. **Tochigi (PMID 31340538)** measures "no prenatal time point"; it starts at PND 5. It supports early postnatal maturation and hypomyelination, "not prenatal migration, not cortical layering".
3. **Kośla (PMID 31543760)** "measures no cell migration, no cortical layering, no glial development, no tissue and no prenatal phenotype"; its "migration" is GO-term enrichment and protein-network membership (wave 13, 2026-10-04, `CC-20261004W13-C-CLAIM014-SCOPE-01`).
4. **The transcriptomic leg is one deposit**: the same CAGE series in both papers, one library per arm (n = 1 per arm); the first paper's statistics cannot be re-derived from the deposit (wave note 2026-10-29, `BATCH_20261019_026`).

What is left standing for the prenatal part is PMID 32581702 (Iacomino): **one** WWOX-deficient human fetus at 21 gestational weeks, plus lde/lde rat brain at P1 with BrdU at E16.5. The Summary's own parenthetical (added 2026-11-29, `BATCH_20261129_001`) already lists the sampled ages per paper, so the head was edited **after** the 11-28 independence note and still did not take it in.

Declared design check: the 2026-10-29 wave note says "research-layer reading, **Status and Type unchanged**". Summary and Clinical meaning are not named. So Status stays; Summary and Clinical meaning are open to edit.

**Text C1 (append to Summary, CL:323):**
` [2026-12-22: the three papers are one collaboration, not three independent groups, and their transcriptomic legs are one deposit (n = 1 library per arm). The prenatal component rests on PMID 32581702 alone (one human fetus at 21 weeks; lde/lde rat BrdU E16.5 to P1). PMID 31340538 starts at PND 5; PMID 31543760 measures no migration, layering, tissue or prenatal phenotype. See Evidence boundary.]`

**Text C2 (replace CL:324 Clinical meaning, optional, Orchestrator's call):**
`**Clinical meaning:** Supports, with the limits in Summary and Evidence boundary, the reading that part of WWOX-DEE may arise on a prenatal/early structural substrate, not only on postnatal network instability.`
Reason: "Strongly supports" does not match one fetus and one non-independent collaboration. If the Orchestrator keeps the strength word, C1 alone still closes the defect.

## 4. CL:761 / CL:773 — CLAIM 036 (kind C): already applied

CL:761 (Clinical meaning) and CL:773 both carry the `[IT 2026-12-22, ADV-823: ...]` notes naming the Aldaz allele (Ludes-Meyers 2009, PAPER 057) and the Aqeilan-built allele (Abdeen 2013, PMID 23254685). CL:762's "shared floxed allele, different knockout" (EIIA-Cre here, BK5-Cre in PMID 30290271) is correct: Hussain 2019 used the Aldaz allele. Nothing to apply.

Other `flox` lines in the claim registry: CL:671 (CLAIM 032 Summary), CL:787. Not read against the allele question; CL:671 is the kind-A row already in ADV-821. Paper registry `flox` lines 6614, 6620, 6802, 6875-6892, 7734 (read only 6887-6888, see next).

## 5. New: PAPER 057 says "flanked by FRT sites"; the held text does not

`paper_registry_current.md:6887`: "`Wwox^flox` allele (exon 1 floxed, pgk-neo cassette retained and flanked by FRT sites)". The same record, line 6888, says "allele floxed condiviso".

Searched: `/home/desktop/legend-development/files/fulltext/PMID19936220_LudesMeyers2009_PMC2777388_epmc.xml` (44,127 characters after tag stripping; U+2010, U+2011, U+2013 folded to `-`), tokens `FRT`, `Frt`, `Flp`, `FLP`: **0 hits**. What the Methods say instead: pK-11 "contains the neomycin transferase gene under control of the phosphoglycerol kinase promoter (pgk-neo) used as the positive-selection element and a single LoxP Cre-recombinase recognition site", and the Results call it "the ~2 Kb neomycin resistance gene in the 5' transcriptional control region". The Abdeen 2013 XML, by contrast, has 9 FRT/Flp hits ("Loxp-Frt-PGK-Neo-pA-Frt").

Limit: this is the epmc text layer. Figures and supplement were not searched (a figure panel could show FRT sites, and reference 28, the pK-11 plasmid, could describe them). So the finding is "no FRT in the held text", not "the allele has no FRT sites". If the PAPER 057 sentence was carried from the Abdeen construct, it is the same one-name-two-alleles error as CLAIM 036 kind C, in a different file. Suggested: Orchestrator edits PAPER 057 line 6887 to state only what the text says (neo retained, about 2 kb, in the 5' control region; no FRT mentioned in the text) or names the figure that shows FRT. I did not open a figure.

## Coverage and cap

Read in full: CLAIM 003 evidence boundary paragraph (CL:84); CLAIM 014 CL:316-327; CLAIM 033 head, reservations (1)-(6) (CL:688-706); CL:761-773 notes. Searched: claim registry for "Four reservations" (1 hit), "flox" (5 lines); repository for "Four reservations" (1 follower, dated). **Not done:** item 5 papers themselves (ledger and bytes only), 30 of the 34 structure-only claims (4 read, see Item 3), the figure/supplement check for FRT, any rate across claims.

## Item 3 (34 structure-only claims), capped: 4 read, 29 not

Selection rule (mine, stated so it can be challenged): rank the structure-only claims by the number of later-paragraph correction markers (regex: corrected, superseded, withdrawn, does not hold, no longer, overturn, false, stale, not replicat, narrow, REVIVAL_TRIGGER) outside the head fields. Top of the list: CLAIM 030 (13), 005 (12), 038 (7), 037 (6), 019 (4). CLAIM 005 was skipped: ADV-823 already lists it as declared-design. **Read head against body: 019, 030, 037, 038.** Not read: the other 29 (001, 004-010, 012, 013, 015, 017, 018, 020, 022-028, 031, 034, 039-041, 044, 046, 047). No rate is given; four claims chosen by a marker count are not a sample.

| Claim | CL line | Result |
|---|---|---|
| 019 | 405 | No head/body defect. Title and Summary say "severe, not benign by default"; the body adds the functional datum (transcript comparable to controls, protein not detected, cause not resolved) and the Type line already carries it. |
| 030 | 623 | No head/body defect on the axes read. The head already hedges "not detected is not absent" and cross-references CLAIM 019. The body corrects its own Q230P-pair reading three times (2026-09-28); none reaches the Title. Not read: the full CL:636 paragraph past the first four corrections. |
| 038 | 794 | No defect. Title was narrowed in the same batch that withdrew the creatinine recurrence (CL:804 says so); Summary carries the unit warning. A worked example of the head being updated after a trigger. |
| 037 | 777 | **One tension, not confirmed as a defect.** Clinical meaning (CL:786): "The model is a candidate for paediatric epilepsy by timing of onset ... and has the structural substrate that the murine literature lacks." Body (CL:787): "The vacuolisation **has no counterpart** in human epilepsy or in other animal models, which limits the transfer." The head presents the same feature as an asset, the body as a limit. Also an absence universal ("the murine literature lacks") that I did not search, and the body was revised on 2026-09-27 (`BATCH_20260927_002`) when the mouse audiogenic phenotype turned up. |

**Candidate text for CL:786 (only if the Orchestrator accepts the tension):**
`**Clinical meaning:** No pharmacological implication. The model is a candidate for **paediatric epilepsy** by timing of onset (16-63 postnatal days). Its anatomical substrate (extracellular vacuoles in CA1 and amygdala) has no counterpart in human epilepsy or in other animal models, which limits the transfer (see Evidence boundary). **This is not medical advice.**`
Before applying: someone should read Mallaret 2014 (PMID 24369382, held under `files/fulltext/PMID24369382_Mallaret2014_PMCreader.html`) for any structural finding in the mouse, because the phrase "murine literature lacks" is only as good as that read. I did not do it.

**What this adds to ADV-823's count.** Claims compared in detail: 13 + 4 = 17 of 47. Real head/body defects found in the 4 new ones: 0 confirmed, 1 tension. Still no rate. The kind-A risk ADV-823 named (head not moved after a later trigger) is real but was **avoided** in 038 and **absent** in 019 and 030; do not read "3 of 4 clean" as a base rate.

## Item 5 (FT-022, FT-068, FT-122, FT-175, FT-176) — opened, ledger and bytes checked

Ledger: `disease-models/wwox/registries/fulltext_read_receipts.jsonl`. Queue: `disease-models/wwox/research/full_text_queue_current.md`. Bytes searched from the root checkout `/home/desktop/legend-development/files`.

| Entry | Result |
|---|---|
| **FT-022** (PMID 20067585, Castano 2010) | **No contradiction.** One receipt exists for this PMID: `FTR-20260726-20067585-01`, `abstract_only`, coverage `unavailable`. The "two complete receipts that day" (ADV-822) belong to the parent paper in the entry's Surface line, PMID 22193544 (Wang 2012): `-01` complete, `-02` and `-03` metadata and output-path corrections of `-01`. "PAYWALLED — remains OPEN" means the question is open, not open access. No file by PMID or author name under `files/`; `evidence_presence.py --pmid 20067585` from the root: no manifest declares it. The entry stands as written. |
| **FT-068** (PMIDs 18487609, 17360458) | **Status line is stale against the ledger, and the receipted bytes are not on this machine.** Heading says "this corpus has not read"; status `open`. The ledger has `complete_fulltext_read` for both on 2026-08-11 (`FTR-20260811-18487609-01`, `FTR-20260811-17360458-01`). Their fingerprints (`4e8d70ea...`, `89b96fef...`) and locators (`files/fulltext/PMID18487609_Aqeilan2008_PMC.html`, `files/fulltext/PMID17360458_Aqeilan2007_PMC.html`) match **no file I could find**: no file of those names; SHA-256 search over `files/fulltext` (all files under 80 MB, 1,291 entries) and the rest of `files/` (files under 30 MB) found neither hash. What is on disk differs: `PMID18487609_Aqeilan2008_PMC2490770_page_20261128.html` (212 KB, 87,886 text characters, no Results/Methods/Discussion heading in a case-sensitive count; matches the entry's own warning that a PMC page can lack the body) and `PMID17360458_Aqeilan2007.pdf` (the 08-11 receipt classifies that PDF UNTRUSTWORTHY). `files/ARCHIVE_INDEX.tsv` does not exist, so the storage-policy stub that would show a Mac archive is absent. **Not established:** that the 08-11 reads did not happen (the Mac may hold the bytes; files over the size caps were not hashed). **Established:** the complete reads cannot be re-verified from this machine, and FT-068's status line contradicts them. Same family as item 4 (a manifest naming bytes that are not where it says). Route: HE or Orchestrator, provenance check; I did not touch the ledger. |
| **FT-122** (PMIDs 36779245, 29808465) | Headline ("one open-access supplementary file closes the central arithmetic") is **superseded by its own later note**: Table S1 was obtained 2026-09-23 (`FTR-20260923-36779245-04`) and holds no age, outcome or date of death; CLAIM 033's body says the same and names a data request as the open way. The entry corrects itself in its body; the heading still reads as if the file would close it. Cosmetic, not a wrong premise in a claim. |
| **FT-175** (PMID 39868255), **FT-176** (PMID 35409089) | Not stale. Both are about the references the parent read leaves open; the parents have complete receipts (`FTR-20260913-35409089-01`; `FTR-20260913-39868255-01`) and the entries say so. Status `open` is about the references. Not read further. |

Cap: ledger and status lines only; I opened none of the papers and did not check the eight open references in FT-175/176.

## CLAIM 037 follow-up: Mallaret 2014 read (ADV redirect, 2026-12-22)

Read: `files/fulltext/PMID24369382_Mallaret2014_PMCreader.html`, tags stripped, U+2010/U+2013 folded (47,018 characters; whole text searched, the mouse section ("Conditional knock-out mouse model") read in full). Not a receipted complete read; no receipt written, no ledger edit.

**What the paper reports for the mouse:** spontaneous seizures from about 2 weeks; at day 16, 3 of 8 knock-out mice had audiogenic tonic-clonic seizures (11-14 kHz tone, 5-10 min); at day 20 all 4 survivors seized at 14 kHz; "Other stimuli such as animal handling also induced seizures on some occasions"; balance disturbance, no pathological clasping; death before 4 weeks; no wild-type seizures at either frequency (n = 8). The mouse is described as the Ludes-Meyers 2009 model (the Aldaz allele).
**Checked against CLAIM 037's Title:** "behavioural, unscored, no EEG, one laboratory, wild-type comparator 0/8; handling also provoked seizures" matches the text of the paper on each point. The Title is right.
**What it does not report:** any brain histology or imaging of the mouse. Case-sensitive counts over the whole text: hippocamp 0, amygdal 0, histolog 0, neuropatholog 0, Nissl 0, gliosis 0, neuronal loss 0. "vacuol" occurs once, in the introduction, about a **patient's muscle biopsy** (sarco-tubular system), not brain.

**Consequence for the 037 tension.**
1. The universal "the murine literature lacks [a structural substrate]" **holds for this paper**: the one mouse paper that documents the seizures gives none. It is **not established for the murine literature as a whole**: I did not search the other mouse papers, and CLAIM 003 (Repudi 2021, PMID 33914858) records a structural brain phenotype (hypomyelination) in conditional Wwox mice, which is not seizure-linked but is a structural brain finding. So the head sentence is true only if "substrate" means a lesion tied to seizures, which the head does not say.
2. ADV's reading was that asset and limit cannot both be right. I read it more narrowly: both can be true of the same observation (the rat has a structural correlate the mouse paper lacks; the correlate has no counterpart in human epilepsy). What is wrong in CL:786 is that it uses the first fact as a reason to call the model a candidate, without the second. The candidate text in the Item 3 section above puts the transfer limit in the same sentence; I keep it. One small edit to it for accuracy: replace "the structural substrate that the murine literature lacks" in the old text by the dated fact, e.g. "(the mouse report, PMID 24369382, gives no brain histology)".

**Revised candidate for CL:786, replacing the one above:**
`**Clinical meaning:** No pharmacological implication. The model is a candidate for **paediatric epilepsy** by timing of onset (16-63 postnatal days). Its anatomical correlate (extracellular vacuoles in CA1 and amygdala) has no counterpart in human epilepsy or in other animal models, which limits the transfer (see Evidence boundary); the mouse report of the same seizures (PMID 24369382) gives no brain histology. **This is not medical advice.**`

## Second capped set: CLAIM 023, 026, 046 — and a correction to the denominators

**Denominator correction (mine and ADV-823's).** ADV-823 says "13 of 47 compared in detail, 34 structure-only". Its own list of compared claims is 002, 003, 011, 014, 016, 021, 029, 032, 033, 035, 036, 042, 043, 045: **14 ids** (016 and 035 were compared as a pair and counted once), and its structure-only list holds **33 ids**. My Item 3 section then wrote "13 + 4 = 17 of 47" and "29 not read" in one place and "30 of the 34" in another. The consistent figures are: before this set, **18 compared in detail, 29 not read** (14 + 4 = 18; 47 - 18 = 29). After this set: **21 compared in detail, 26 not read** (CLAIM 005 was skipped as declared design; I read 023, 026, 046). Still no rate.

Selection: next highest correction-marker counts among the unread (CLAIM 005 skipped: declared design; 025, 019 done or lower). Read head against body, markers only; capped.

| Claim | CL line | Result |
|---|---|---|
| **046** | 1008 | **One defect in an absence sentence.** Clinical meaning (CL:1021): "`claim_registry_current` was searched for `biomarker` and `biomarcatore` across all 45 pre-existing records and matched **zero**". At the commit that added CLAIM 046 (`54ba5f587`, 2026-10-04) CLAIM 035's Impact line read "...aggiunge un caveat di misura sui **biomarcatori**" (plural). `biomarcatore` is not a substring of `biomarcatori`, so the stated search could not match it. Today that line is English ("adds a measurement caveat on biomarkers", CL:746, translation wave 2026-12-07). The finding: the search string list was incomplete, one record mentions biomarkers. **What stays true:** that line is a caveat on measurement, not a validated WWOX biomarker, so "there is no validated WWOX biomarker in this corpus" is not touched. Same family as the dash episode: the search string, not the corpus, was wrong. Searched now: registry, `biomarker|biomarcator` case-insensitive; hits only in CLAIM 035 (1 line) and CLAIM 046 (4 lines). |
| 023 | 479 | No defect found, but a declared-design case like 003. The batch that narrowed the Title (`BATCH_20260909_001`) wrote "The summary was faithful and the title was not" and kept Status. The Summary states "WWOX relocalizes p73 from nucleus to cytoplasm" without the first of the three qualifications the body lists for exactly that leg: **overexpression-dependent by the authors' own words**; Fig 5 has no dose labels, n or statistic. The body carries it; the head does not. Optional clause for the Summary, Orchestrator's call: "(in overexpression, by the authors' own words)". |
| 026 | 536 | No defect. Title, Summary and Clinical meaning already hedge ("co-associates", "not measured", "hypothesis, still unmeasured"); the ER-processing note (CL:546) says it must not be read as strengthening the trafficking leg and the head does not claim it does. |

**Candidate text for CL:1021 (CLAIM 046 Clinical meaning), replacing the search sentence:**
`... There is **no validated WWOX biomarker** in this corpus; `claim_registry_current` was searched for `biomarker` and `biomarcatore` across all 45 pre-existing records and matched no claim about a biomarker (2026-12-22: the stated strings missed the Italian plural `biomarcatori`; the one record that mentions biomarkers, CLAIM 035, adds only a measurement caveat), so this claim narrows and reverses nothing — ...`
(Keep the rest of the sentence as it is.)

## Paste line for RP-015

`SCI-C (2026-12-22): ADV-823 head rewrites read against the registry. CL:697 (CLAIM 033) stands, but write "non-measurement, not a refutation" for (6), not "does not replicate". CL:316-323 (CLAIM 014) stands and is wider: one collaboration, one deposit, prenatal part rests on one fetus (PMID 32581702). CL:74/75 (CLAIM 003) does NOT stand as a defect: the registry kept Status twice in CL:84 after writing the inference sentence. CL:761/773 already applied. New: PAPER 057 line 6887 says FRT-flanked neo; held Ludes-Meyers text has no FRT.`
