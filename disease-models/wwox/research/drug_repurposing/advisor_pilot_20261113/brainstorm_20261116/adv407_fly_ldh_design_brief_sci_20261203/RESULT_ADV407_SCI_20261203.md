# ADV-407 RESULT (SCI, 2026-12-03): collaborator brief for the fly Ldh genotype-by-perturbation test (RP-023, I21)

Hypotheses; not medical advice; no dose, regimen or exposure figure of any compound anywhere (the design is genetic only); WWOX-DEE reference genotype class, no individual-level detail. Mandate: none bound (a fresh window for one assignment).

## Header
| Field | Value |
|---|---|
| Deliverable | `COLLABORATOR_BRIEF_FLY_WWOX_LDH_GENOTYPE_BY_PERTURBATION.md` version 1.1 (this folder); sha-256 of the landed text is in the commit |
| Cost, measured (`session_model_census.py --json --dir` own project folder, at writing) | 92 turns, sonnet-5-5, effort high; cache write 224,122; cache read 11,917,334; output 96,553; peak context 234,828. One delegate (sonnet, effort medium): 61,005 subagent tokens, 5 tool uses, 168 s (as reported by its completion notice; its transcript is not in this folder's census). |
| Decision or state of knowledge changed | RP-023 now has a handover-ready, cheap, public-stock test with a cold read; the Ldh hit stays NON-SPECIFIC OR UNTESTED (no experiment has been run). Two design flaws that would have confounded the test were found and removed before any laboratory saw it (below). |
| Delegates | one (cold read), as allowed |
| Classifier or safeguard events | none in this window |
| Human messages | none beyond the launch order |

## Predictions against what happened (file `PREDICTIONS_ADV407_FIXED_BEFORE_THE_BRIEF_AND_THE_DELEGATE.md`, committed a53977a1b first)
| Id | Predicted | Observed |
|---|---|---|
| P-1 | 40 to 70 items, CLINICAL 0 | **Held**: 62 items (24 Q, 13 T, 11 C, 14 N); CLINICAL 0 |
| P-2 | text repair 35 to 55 percent, lab-only 25 to 40, 3 to 8 design-gap items in 3 to 5 clusters | **Partly missed**: text repair 42 of 62 = 68 percent (E1 "at most 50" not met); lab-only 12 = 19 percent; not a defect 3; design gaps 5 items in 4 clusters (held) |
| P-3 | clusters: interaction scale, neutral UAS and dilution, knockdown check, vial variance | **Partly**: dilution came back in a sharper form (the hairpin count, not the UAS count, differed between arms; I had not seen it); the knockdown floor came back; the interaction scale and the vial variance were **not raised** (I had pre-declared the scale and given the variance as labelled assumptions); two clusters I did not predict (equivalence margin for "no effect"; the second Wwox hairpin shares chromosome 2 with the amyloid transgene) |
| P-4 | BDSC 403 or challenge again (60 percent); VDRC and FlyBase partly readable | **Missed on both**: no BDSC 403 (generic shells for guessed addresses, then the page's own read calls returned records); VDRC returned one generic page for all three addresses (no record); FlyBase not re-read |
| P-5 | hazard ratio about 2; about 50 flies per arm for full removal, about 200 for half | **Held**: HR 2.21; 51 and 201 flies per arm before the vial effect |
| P-6 | arithmetic reproduces | **Partly missed**: the reader found two wrong sentences of mine (the 12-vial planning value, and the Block B yield of 1 in 6 that is 1 in 12); the table values reproduce |
| P-7 | safety search 0 hits | **Held** (below) |
| P-8, P-9 | lab-only items instrument, qPCR, food; references to files the laboratory lacks | **Held** |

## What the brief says (short)
Question: is the Ldh benefit in neurons larger when Wwox is lowered than when it is normal? A 2 x 2 (Wwox hairpin x Ldh hairpin), first without amyloid (lifespan, females, vial of at most 10 as the unit), then with amyloid (the published climbing panel repeated with the missing Ldh-alone arm), kept as separate blocks. Three readings (A Wwox-conditional, B additive or non-specific, C amyloid-conditional) with a table of what each predicts; outcomes O1 to O8 with what each would and would not show; knockdown check of Wwox, Ldh and Abeta42 in every arm; sample size from the paper's printed numbers (hazard ratio 2.21 from chi-square 30.76; 12 vials per arm detect a full removal at every assumed within-vial correlation, three quarters only if there is none; climbing needs 14 vials per arm against the paper's 4 to 6, whose size could not separate A from B); a pilot rule with a baseline gate; a transfer table with a rejecting observation per link, stating that the held neuronal readouts and the human-lactate link do not exist.

## Stocks as the catalogues list them (read 2026-12-03; record in `receipts/CATALOGUE_READS_20261203.md`)
BDSC 51747 (Wwox hairpin) and 33640 (Ldh hairpin) both sit at attP2 on 3L 68A4, so they combine only in trans; 35785 (mCherry hairpin, attP2) is the neutral hairpin; 458 (elav-GAL4, X); 33773 (Abeta42, chromosome 2); Wwox alleles 607785 (knock-in deletion, added 2026-08-10, GAL4 expression "not assessed"), 84884 (gene trap); BL18783 (f04545) returns no record; the neutral lacZ stock 8530 carries a "Restricted use - Exelixis" notice. Only one Ldh-targeting hairpin was found (33640). VDRC: no record readable (generic page for three addresses; stopped). Nothing ordered, no contact.

## What the cold read changed
The reader (only the brief) listed 62 items; 42 text repairs applied; **one design change**: in version 1 the neutral partner of two arms was UAS-LacZ, so the Ldh factor was confounded with the number of hairpins (two against one plus LacZ): every arm now carries two hairpins (neutral hairpin 35785), which also removes the use-notice stock from the primary design. Two sentences of mine were wrong and are corrected: the glial lifespan effect is also shortening, only smaller (I had written "opposite"); the planning size and the Block B yield. Open design questions (4): the floor of "the knockdown worked"; an equivalence margin for "no effect"; the second Wwox hairpin versus Abeta42 on one chromosome; a single Ldh hairpin. Classification: `CLASSIFICATION.tsv`; report: `delegate_output/COLD_READ_FLY_BRIEF.md`.

## Checks by topic (corpus and date)
Corpus: the brief version 1 and version 1.1 text, 2026-12-03. Individual-level detail: 0 hits; drug amounts: 0 hits (no compound exists in the design; numerals with units are temperatures, ages, times and lengths); clinical-advice phrasing: 0 hits; "treat" occurs only in the disclaimer. The reader's CLINICAL list: none found. No word list or amount is stored in any file.

## Limits
One page of one paper was the primary basis; Fig. 5E and 5C values are read by eye; the within-vial correlation, the 0.64 cm SD and the Mendelian yield are labelled assumptions; the brief has not been read by a fly laboratory, only by a delegate acting as one; the crossing scheme of Section 6 was not tested; feasibility stays UNCONFIRMED. A negative statement here ("no second Ldh hairpin", "no VDRC record") is not found after: BDSC substring search for Ldh on 2026-12-03 and three VDRC addresses on the same day.

## Proposed dated lines (ADV writes rows; none edited here)
RP-023: "SCI 2026-12-03 ADV-407: fly genotype-by-perturbation brief v1.1 delivered with cold read (this folder); outcome categories O1 to O8; open: knockdown floor, equivalence margin, second hairpins; needs a fly laboratory; feasibility UNCONFIRMED." Card E02 caveat text as in pilot case A is unchanged.

## Landing status (2026-12-03, appended after the push attempt; restated 2026-12-06, ADV-569)
- 2026-12-03: `safe_push.py` on commit `c6f131eed`: landing suites 6 run, 0 failing; publication gate VERDICT BLOCK_PUBLICATION, 19 findings, all rule `PARENT_OF_ORIGIN_PAIRING`, on the words for the two parents of a fly cross. Nothing was pushed. A command to rewrite the words across the folder was refused by the auto-mode classifier; it was not retried or worked around.
- 2026-12-06 (ADV-569): the block was reproduced with the pre-check `scripts/public_release_gate.py --paths` on every file of this folder: 20 findings, all `PARENT_OF_ORIGIN_PAIRING`, in seven files (the brief, the delegate's input copy of the brief, the cold-read report, the pre-patch copy of the brief, the foot-section draft, one patch script; the seventh was the 2026-12-03 landing line of this file, which quoted the trigger words and is restated here without them). The rule is lexical: a maternal word and a paternal word in one paragraph with no published study named in the same section. Here the words name the male and the female parent stock of a *Drosophila* cross (the third-chromosome element on each side); no person, no variant of the reference genotype and no parent-of-origin claim is involved. Judged a false positive of the rule, not a violation, and **not reworded around**.
- **Held out of the repository, not landed: the six files named above**, which include the brief itself (v1.1). Held copies are outside the repository (sha256 in the ADV-569 result). Everything else of this folder lands: predictions, classification, catalogue reads, sample-size receipts, delegate prompt, helper scripts, and this result. The decision on the rule (a scoped, reported exemption for crossing schemes of non-human organisms, or an approved terminology change in the brief) is ADV's with the gate owner.
