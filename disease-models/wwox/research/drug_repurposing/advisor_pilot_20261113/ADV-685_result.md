# ADV-685 — records that say "not held / not retrieved / not accessible" while the programme holds the thing

**Window:** IT Orchestrator, 2026-12-19. **Assignment:** `assignments/ADV-685.md`. **Perimeter respected:** report and route only; no record edited; no re-ranking, status change or withdrawn claim; no external search, acquisition or contact; nothing downloaded. Not medical advice; no dose figure appears.

## 0. Duplicate check (both perimeters, by name in `files/` as well as by content in the repository)

No earlier audit of records' non-holding claims against `files/` was found. Nearest work, none of which is that audit: `held_studies.py --rows not-held` and `held_for_pmid.py` (what is held per PMID), `rank_not_held_adv272.py` (ranks not-held partials), `unread_gold.py` (the converse: held but never deep-dived), ADV-312/ADV-325 (a rule: look up the ledger by PMID before writing "not held"). Stopped looking there, as the brief asks.

## 1. What I did

`ADV-685_census.py` (pass 1) reads every `.md/.json/.tsv/.txt` under `disease-models/wwox/` (**18,072 files**) and keeps lines that hold a non-holding phrase. `ADV-685_attribute.py` (pass 2) attributes each phrase to the **nearest identifier within 200 characters**, drops statements that report a **dated access attempt** (an HTTP 401/403, a challenge page: those are results, not holdings claims), and tests the identifier against the **file names of `files/`** (56,478 files, symlinked directories not followed). It also guesses *which kind of thing is denied* (full text, supplement, data, figure) and asks whether a held file of **that kind** is named by the identifier.

## 2. Population (every count with its denominator)

| step | count | of |
|---|---:|---|
| record files scanned | 18,072 | `.md/.json/.tsv/.txt` under `disease-models/wwox/` |
| lines with a non-holding phrase | 5,986 | those files |
| … without any identifier on the line (**not checkable by this route**) | 4,417 | 5,986 |
| … with an identifier (PMID, PMC, GEO, ArrayExpress, MetaboLights, SRA/ENA, DOI) | 1,569 | 5,986 |
| (line, identifier) pairs, pass 1 | 2,656 | 1,247 distinct identifiers; 411 of them named by at least one file in `files/` |
| pass 2: phrases attributed to a nearest identifier | 1,302 | |
| … dated access-attempt statements excluded | 470 | 1,302 |
| … phrases with no identifier within 200 characters | 561 | |
| distinct (record, line, identifier, denied kind) | 797 | |
| … **with a held file of the denied kind named by the identifier** | **228** | 797 (the other 569 are claims this route cannot contradict: *not shown true*, not shown false) |

Of the 228: **19 sit in living records** (cards, manifests, registries, the portfolio, the discovery ledger) and **209 in dated snapshots** (results, briefs, checkpoints, commit candidates). I read all 19 and a random sample of 26 of the 209 (seed 7).

Pass 1 alone gave 846 candidates; reading a sample showed the number was dominated by the digits "403" inside PMIDs and by phrases attributed to the wrong identifier, so pass 1 is kept only as pass 2's input and **should not be quoted as a count of mismatches**.

## 3. Result: what is a mismatch, by kind

**19 living-record candidates, read by hand:**

| class | n | items |
|---|---:|---|
| **Stale: true when written, false since** | 9 statements | paper-registry lines on PMIDs 41966056, 41257285 (supplements "not fetched", held since 2026-10-04) and 33958783 (held since 2026-10-20); discovery-ledger entries on PMIDs 18674750 and 20530675 ("supplementary not retrieved", held since 2026-09-09) and 36779245 (supplementary tables "not on disk" on 2026-09-27, held since 2026-09-29); manifests PMID27551470 (Tabarki 2015, PMID 25416187, held since 2026-10-19), PMID33916893 (Johannsen 2018, PMID 29808465, abstract only on 2026-09-09, held since 2026-09-28), PMID37519886 (Hussain 2018, PMID 30619736, held since 2026-09-13) |
| **False when written** | 1 | manifest PMID24932569 line 721 (2026-09-26): ref 49 (PMID 17823927) "not acquired", held since 2026-09-14 |
| **Already routed** | 3 | MTBLS12344 on the E03 card (×2) and in the literature log, in `CC-20261219-IT-MTBLS12344-HELD-01` (ADV-684) |
| **False positive of my method** | 4 | PMID 17360458 (a *supplementary* figure is the gap, the held figures are main-text); PMID 18974271 (the claim describes the held front-matter-only file itself); PMID 29808465 registry line ("Previously: abstract only" is the change history); PMC6678113 (wrong identifier attributed) |
| **Not determined** | 2 | PMC6990504 (one supplementary video named; held supplements are other files); PMID 18460020 ("figure not held": held figures are named by the PMID, which figure I did not open) |

**Sample of 26 from the 209 snapshots** (read, not extrapolated): 3 **false at writing** (PMID 33914858 twice, PMID 34747138 once), 1 stale-after-writing (PMID 30356099 supplementary tables, census 2026-09-22, held 2026-10-02), 1 same-day (PMID 27211851: "bytes not held" on 2026-11-25, file named 2026-11-25; order unknown), 2 duplicates of living-record items above, **19 false positives**. So the 209 is mostly noise and the sample does not support a count; 26 is too few to extrapolate and I do not.

### The one with consequence

**PMID 33914858 (Repudi 2021, Brain).** Two 2026-12-03 documents (the cited-lines file of the pup brief and the collaborator brief) say the full text "was not retrievable by the programme on 2026-12-03" and list as *needs* the Methods, figure legends and supplement. The programme holds an operator-supplied PDF and its text since **2026-10-03** (and a second copy since 2026-11-18) and the operator-supplied supplementary bundle (a 28 MB zip, extracted on disk) since 2026-10-03. The sentence was false at writing, by 61 days; it is 77 days now. **What I did not conclude:** the paper-registry line 120 (artefact debt: the publisher HTML named by receipt FTR-20260923-33914858-01 and its five supplements are "not present", searched by SHA-256) is *not* contradicted by the operator copy, which is a different object; I leave it. Whether the briefs meant "a fresh fetch failed on 12-03" I cannot tell from the sentence; read as "the programme lacks the text" it is wrong.

### Other false-at-writing

PMID 34747138 (Repudi 2021, EMBO Mol Med): the as-delivered extraction report of 2026-11-19 says "no figure images held"; `files/figures/PMID34747138_r2/` has held them since 2026-10-19 (31 days before). It is a delivered report; I would not edit it.

## 4. Ages (to 2026-12-19)

Held-since to today: Hussain 97 d, Lee/Kurek 101 d, Johannsen 82 d, Oliver 81 d, 41966056 and 41257285 76 d, Tabarki 61 d, 33958783 60 d, ref-49 96 d, 33914858 77 d. The oldest stale statements are about 3 months old. I did not search for corrections made elsewhere for each of them; the Johannsen paper-registry entry itself carries its correction as a dated change note, which is the right form.

## 5. Limits (what defeated the rest; a partial census with a stated boundary)

1. **Name-based holdings test.** An identifier must appear in a path. A held file whose path carries no identifier (`mmc1.docx` in an unrelated folder) is not reached, so the matches are a **floor** for "held but denied". The reverse also holds: a named file is not proof it is the *denied object* (the Oliver supplementary tables, the Repudi publisher HTML).
2. **Phrase list.** I enumerated "not retrieved / not held / not accessible / paywalled / no full text / no local copy / inaccessible" forms. Not enumerated: "unread", "abstract only", "not examined", "not opened", claims spread over two lines, claims in tables where the phrase is in a header and the identifier in a row, and any language other than English.
3. **4,417 of 5,986 phrase lines carry no identifier**, so they could not be tested at all (many are receipt coverage values and section-level notes, which are not access claims; I did not classify them).
4. **Perimeter:** `disease-models/wwox/` text only. Not scanned: `framework/`, `governance/`, `roles/`, `files/coordination/`, the receipts ledger itself, non-text files.
5. **Denied-kind guess is a heuristic** (words within 160 characters). It misses claims whose kind is stated elsewhere; the MTBLS12344 paper-registry line was caught by hand in ADV-684 rather than here.
6. **19 living candidates read in full; 26 of 209 snapshot candidates sampled.** The remaining 183 snapshot candidates are unread.
7. Dates are file modification times in `files/` (not tracked by git) against `git blame`/`git log -S` for the record line; the English-translation commits of 2026-12-06/07 re-dated some lines, so where a line came from an older receipt I used the receipt date.

## 6. Route

`research/commit_candidates/CC-20261219-IT-NOTHELD-MISMATCH-01.md` (ORDINARY; append-only dated corrections proposed for the curator; no edit by me). It does not change any status, rank or claim: it states where a record's holdings sentence is no longer true.

## 7. Practice

The two methods that mattered: **(a)** excluding dated access-attempt statements (470 of 1,302 phrases: these are results and stay true), **(b)** testing the *kind* of thing denied against the *kind* held (the pass-1 count of 846 shrank to 228 by pass 2; of those, 19 living ones read by hand gave 10 real statements — 9 stale, 1 false at writing — plus 3 already routed). A harness micro-upgrade is available and I did not build it: **a re-runnable detector** (the two scripts here: 47 s for pass 1 and 68 s for pass 2 on this machine, measured today) run after an acquisition wave. Benefit measured so far: one run found the 10 real living-record statements above, the oldest 101 days old; whether a scheduled run would have caught them earlier I have not tested. It needs the curator to decide where its list lands.
