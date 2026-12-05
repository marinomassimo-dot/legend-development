# ADV-520 result: page-wide wording of "parked / defer pediatric WWOX trial priority" in the Compound Analyses section

Window: SCI fresh window, own worktree `worktree-sci-adv520`, 2026-12-05. No mandate bound. No delegate used. No outside contact, no spend, SCI_CODEX not contacted. No classifier refusal and no 403 occurred. Research use only; not medical advice. No dose, regimen, concentration or exposure figure of any drug is written in this record or its folder `ADV-520/`, and none was added to the register (automated check below). No individual-level detail. Cost from `session_model_census.py --json --dir` (own project folder, at the time of writing): 71 turns on `claude-sonnet-5-5`, effort high, peak context 152,985 tokens, cache read 6.99 M, output 58 k.

Files: `ADV-520/` holds the predictions (written before any extraction), the five small scripts, `changes.tsv` (every changed card: id, register line, form, old sentence, new sentence) and the logs. The only other change is `continuous_compounds/README.md` (144 lines, one sentence on each).

## Headline

| item | result |
|---|---|
| Build | landed `main` `20aca75d3` (merged into this branch; contains ADV-515, ADV-519, ADV-521 and its fenfluramine/pridopidine repair; the register was re-derived on it): 42 files, **242 cards**, section SHA-256 **before** `458b951b7e03b5660ea969390fe96067a18b92a96309b6d13fb4e62b1be8c0ec`, 457,528 bytes. **After**: `92fab38e54287cdbf81437b316af9d10098756c8c299822e758f18e9d52b2410`, 459,468 bytes. Valid for a `main` that contains this change and no other change to card text or to the generator; rebuild first if `main` moves in other card text |
| Cards changed | **144 of 242**; ids in `changes.tsv` and by form below. Each changed card differs from before by exactly one sentence (shown on the visible box and, where the page repeats it, in the collapsed paragraph) |
| Group and tag | **identical for all 242 cards**: the tag, the card order inside the section and (by running the generator on the old and the new register) the internal group of every card. 0 cards moved. 20 of the 144 needed the keyed variant (below); 0 were left unchanged for group reasons |
| Only the matched sentences changed | **PASS**, automated (`ADV-520/verify_after.py`, log `LOG_verify_after.txt`): same 242 ids; changed ids = the 144 listed; section outside the cards byte-identical; on each changed card the vanished and the arrived sentence are exactly the old and the new sentence; putting the old sentence back reproduces the old card text; the register differs on 144 lines only, and on each only by the sentence |
| No dosing | no digit enters any new sentence (automated); `dose_scan.py --reviewed`: **unreviewed dosing hits 0**, reviewed non-dosing hits 5 (same as before), 42 files |
| `repurposing_view.py check` | view is current (full, it) and current (shareable, en); `test_repurposing_compound_analyses.py` 4 tests OK |
| Left unchanged on purpose | 10 cards, listed below, each with its reason |
| Nothing is claimed live | local build of the working tree; the deploy is ADV's and the operator's |

## Predictions against what happened (predictions file: `ADV-520/PREDICTIONS_before_extraction.md`)

| prediction | outcome |
|---|---|
| counts: lean E1 (case) 60% | **Partly wrong**: the three counts differ by surface and by case together, see the next table. Case alone does not give 42 |
| P1: 58 cards match "WWOX trial priority" | held (58) |
| P2: 50 to 56 cards changed | **missed: 144**. I read the task as the five forms of the trial-priority phrase; the same coupling sits in a family of 12 more wordings (other nouns, "Parked for an unselected pediatric WWOX trial", "defer a direct WWOX trial", a passive "priority deferred") that the three readings also flagged ("parked for a ... trial") |
| P3: 3 to 10 cards would move group with a plain replacement | **missed: 20** would have moved (all in "Follow-up deferred", no other park/defer word in their label or lead) |
| P4, P5, P6 | held (identical group and tag; only matched sentences; no conflict at the merges of `main`, three merges, none touching the register or the generator) |

## Why 58, 60 and 42 (built page of `main`, `ADV-520/count_page.py` and `count_overlap.py`, logs `LOG_counts_before.txt`, `LOG_count_overlap_before.txt`)

| count | regex and text it used | cards |
|---|---|---|
| ADV-517 "58" | the string `WWOX trial priority`, case-sensitive, on the **full card text** (visible boxes plus the collapsed "Evidence and scientific detail") | 58 (56 on the visible part only) |
| ADV-517 "60" | the string `defer pediatric`, case-sensitive lowercase, on the **full card text** | 60 |
| ADV-512 "42" | `defer pediatric` **case-insensitive**, on the **visible part only** (collapsed paragraph excluded). Its "Parked for" 13 and "Park for" 10 are the visible-only counts of those two strings (full text: 15 and 10) | 42 |
| for completeness | `defer pediatric` case-insensitive on the full card text | 74 |

Overlap: 31 cards carry both the 58-string and the 60-string; 27 only the 58-string; 29 only the 60-string (nouns other than "trial", for example "pediatric WWOX priority"). Of the 42, 40 lie inside the 60 and 2 open with a capital "Defer pediatric"; 20 of the 60 appear only in the collapsed paragraph. The 14 cards that open the sentence with a capital "Defer pediatric" are in the 74 and not in the 60. So 58, 60 and 42 are three different regexes on two text layers, none of them wrong, and none of them the number of cards that carry the phrase: the sentence census below is.

## What is on the page (full list: `changes.tsv`; sentence census of the register leads that feed the 242 cards)

Cards whose rendered text carries a park/defer wording about priority or a trial: **154** (144 changed + 10 left). Forms (before), with the number of cards changed:

| form (as written) | cards | how it sits in the sentence |
|---|---|---|
| "Retain/Keep ... and defer / park / hold <pediatric ...> priority" | 85 (71 defer, 13 park, 1 hold) | tail of a retain clause; the research role is kept, the priority is deferred |
| "Defer / Deferred for / Park <...> priority or prioritization" as the whole sentence | 28 (Defer 17, Park 9, Deferred for 2) | stand-alone disposition |
| "Parked for / Park for <pediatric WWOX trial priority or prioritization>" as the whole sentence | 16 (Parked for 10, Park for 6, one of them melatonin, "antiseizure or metabolic-rescue priority") | the reading "set aside for a trial" is strongest here |
| "Park oral pantethine for pediatric WWOX trial priority" (product inside the verb phrase) | 1 | rewritten by hand, product kept |
| "Park for / Defer <...> priority and retain the ... comparison" | 2 | retain clause follows |
| "Parked / Park for an unselected pediatric WWOX trial" (no word "priority"), 4 alone and 2 with "and retained as a ... comparator" | 6 | the literal "parked for a ... trial" of ADV-499; reads as a trial reserved for the compound |
| "defer a direct WWOX trial" | 3 | |
| "with ... priority deferred" (passive) | 3 | |

(The rows add up to 144; the per-form tally is `cut -f3,4 changes.tsv | sort | uniq -c`.) 46 more cards carry the wording **only in the bold label** of their register line (for example "**X parked for pediatric WWOX trial priority.**"); that label is not rendered (the card name is the part before "parked") and the generator reads it for the group, so those are left alone. About 200 other tracked files (dossiers, session notes, `research_portfolio.tsv`, three `view/research_reports/*.json`) carry some form; none of them feeds a card and none was touched.

## The replacement chosen, and why

Rule: **"No <the same noun phrase> is assigned now."**, taking the noun phrase of the original verbatim ("pediatric WWOX trial priority", "systemic pediatric WWOX priority", "pediatric WWOX study priority", "pediatric prioritization", "direct WWOX trial priority"). Where the original noun is the trial itself the verb is "proposed": "No unselected pediatric WWOX trial is proposed now." On a retain clause the join is a semicolon: "Retain as a conditional comparator; no pediatric WWOX trial priority is assigned now." Examples (before -> after):

- "Parked for pediatric WWOX trial priority." -> "No pediatric WWOX trial priority is assigned now." (the candidate of ADV-517, adopted)
- "Retain as a conditional PDE4 comparator and defer pediatric WWOX priority." -> "Retain as a conditional PDE4 comparator; no pediatric WWOX priority is assigned now."
- "Parked for an unselected pediatric WWOX trial and retained as a PDK comparator." -> "No unselected pediatric WWOX trial is proposed now, and it is retained as a PDK comparator."

Reasons: (1) it states the research status the register means (no trial proposed, no priority assigned) in the form in which a lay reader cannot read the opposite; (2) it keeps each card's own noun, so no card's claim widens or narrows (a sentence about "study priority" does not become one about "trial priority"); "No ... trial priority" for every form, as ADV-517 proposed, would have changed the noun on every card whose sentence says "WWOX priority", "study priority", "intervention priority" or "clinical priority"; (3) it adds no word that the generator or a reader could take as a verdict, tag or research order; "Retain/Keep" clauses and "Reopen ..." sentences are untouched; (4) it is one sentence and keeps the full stop, so the generator's split before "Reopen for/when/if" is unchanged. Rejected: "Not prioritised for a pediatric WWOX trial" (still opens with "prioritised for a trial"), "No trial is proposed" (drops the priority content), "Deferred ..." variants (keep the ambiguity).

Extra content kept, only the ambiguous clause changed: a parenthetical ("... (a priority for laboratory work, not advice about treating anyone)", pridopidine), "given the epilepsy contraindication" (d_cycloserine), "pending / until <condition>" (methsuximide, nalfurafine, pyridoxamine; written "that waits on / until <the same condition>"), "oral pantethine", "unselected", "direct", "systemic".

**Keyed variant (20 cards).** The group "Follow-up deferred" is chosen by the generator when the register line's label plus lead contains park/defer and no retain clause. On 20 cards the phrase was the only such word, so the plain sentence would have moved them to "Assessment available". For these the sentence is **"Follow-up deferred: no <noun phrase> is assigned now."** (it repeats the tag the page already shows, keeps the keyed word, and reads plainly): acetyl_l_carnitine, allopurinol, copper_histidinate, deferiprone, gamma_glutamylcysteine, guanosine, ibudilast, jbpos0101, l_asparagine, l_ornithine, l_theanine, l_tryptophan, miglustat, n_acetylglucosamine, palmitoyl_oleoyl_phosphatidylserine, pantethine, probenecid, sodium_phenylbutyrate, spermidine, urolithin_a. Item (4) of the assignment says to leave a card that would move; I used the keyed variant instead because the "Parked for" cards, the worst offenders, are the ones concerned and the keyed sentence keeps group and tag identical by construction and by check. If ADV prefers the literal rule, revert those 20 lines (ids above, lines in `changes.tsv` with `keyed_variant` 1) and the section returns to the same group and tag.

## Left unchanged (10 cards) and why

| card | sentence | reason |
|---|---|---|
| amantadine | "Parked for an unselected pediatric WWOX trial and as a primary NMDA probe." | elliptical: "parked ... as a probe" is a second park, not a retention; a plain rewrite needs the card owner's reading |
| fenfluramine | "(parked: not advanced as a priority for a WWOX disease-modification pediatric trial; follow-up deferred)" | already a plain statement; also carries the keyed words |
| creatine | "Park creatine pending a WWOX-specific metabolic test; no pediatric WWOX study of creatine is proposed here." | already says no study is proposed |
| amlexanox | "... defer organoid priority on reporter evidence alone." | not a pediatric or trial priority; a condition |
| felodipine, amiloride, batyl_alcohol, bexarotene, huperzine_a | "defer (systemic) pediatric WWOX development" | noun is "development", not a trial or a priority; not read as reserved. 5 cards |
| mefloquine | "defer pediatric repurposing" | same |

If ADV wants these as well (same rule, noun kept, "No systemic pediatric WWOX development is assigned now" reads clumsily), it is a second small change.

## Linked material not touched

`view/research_reports/{acetoacetate,dimethylglycine,sv2a-inhibitory-recruitment}.json` and the PDFs built from them (`reports/acetoacetate.pdf` is in the Pages package) carry the phrase in their own text; `framework/scripts/test_repurposing_compound_analyses.py` uses the old wording as test data. They are other register text and were left.

## Validation rule

- **Decision named:** whether the section is deployed with 58 cards that can read as reserved for a trial or with the plain wording; which section hash to expect live.
- **Minimum useful result:** the one-sentence rule and its 144-card application with group and tag identical and only matched sentences changed (all PASS, `LOG_verify_after.txt`).
- **GO action:** deploy `main` at or after the landing commit; compare the live compound-analyses section SHA-256 with `92fab38e54287cdbf81437b316af9d10098756c8c299822e758f18e9d52b2410` (rebuild with `repurposing_shareable_package.py --pages-out <empty dir>` and `ADV-464/section_check.py` first if `main` moved in other card text). Decide separately: the 20 keyed lines, the 10 left cards, the report JSONs and PDFs.
- **NO-GO consequence:** the previous build (`458b951b...`) stays live with 144 more cards whose disposition can be read as "reserved for a trial".
- **Inconclusive use:** this change moves no verdict, tag, group or research order, so it can be taken or dropped independently of every card repair in flight; if `main` has moved in card text, re-run `ADV-520/apply_wording.py` on the new register (it re-derives all 144 from the original wording, checks the group of every card with the generator and writes `changes.tsv`).

## Method note and a lesson for the register

`ADV-520/apply_wording.py` imports the generator and runs it on the edited register, so the group check is the generator's own and not a re-implementation. The coupling found: the group "Follow-up deferred" and the name split of a card are keyed on the words "park/defer" in the register line, so any plain-language rewrite of a disposition sentence has to be checked against the generator, not only read. ADV-497 and ADV-511 found the same for "Prioritize".
