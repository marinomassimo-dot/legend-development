# ADV-464 · Part A · coverage of SCI_CODEX analyses against the public Compound Analyses cards

Measured 2026-12-04 (Europe/Rome evening). Public side: the 239 cards of the section built from `development/main` at 6eea84644 (section SHA-256 `25e41d5c…fc57`, which equals the hash Strategy Lead recorded for the online page). Private side: the SCI_CODEX loop folders and its landed branches, read only. SCI_CODEX was not contacted, woken or edited. This public table gives names, counts and review state only. Private report text and the full per-folder list stay in the private tree.

**Definition used for "reviewed".** A written verification by a role other than the producer, against the primary source, with a date. A producer's own pre-registration, replay and read receipts are *producer-checked*, not reviewed. The definition was fixed before the table was filled.

**Generator and inputs (found, not guessed).** `framework/scripts/repurposing_compound_analyses.py` (called from `repurposing_view.py package --pages-out`) reads only: `continuous_compounds/README.md` (the programme table, the "Current checkpoint" entries, "Research priorities by question", "Comparisons by research question"), `continuous_compounds/<slug>/README.md` dossiers and `cycle_20261123/README.md`; plus the public-compound names carried by the ranking. A card therefore exists only for what is in those git files on `main`.

## 1 · Summary

| Population | Count | Independently reviewed | On `main` as card or dossier | Owner of what is left |
|---|---:|---:|---|---|
| MDT_26–35 external reports verified by Strategy Lead (2026-12-03/04) | 10 | 10 (Strategy Lead, per report) | 2 integrated now (amlexanox, BTX-A51); 8 subjects already have cards or no compound | see §2 |
| Round folders of the WOREE 3+3 campaign (2026-12-03/04) | 174 | 3 (two amlexanox folders, one BTX-A51 folder); a separate first check of tegavivint exists in a private review note, with no promotion | 38 name a compound that already has a card (the card pre-dates the round and does not carry it); 0 of the rounds themselves are on `main` | §3 |
| Closed continuous-programme dossiers on SCI_CODEX branches (2026-11-29 to 12-02) | 30 | 0 recorded | 0 (tip `codex/sci-trigonelline-20261202`, 104 commits ahead of `main`, last commit "Record operator pause for SCI_CODEX continuous compounds") | §4 |

## 2 · Reviewed analyses (MDT_26–35)

| Analysis | Compound or subject | Reviewed | Card before → after | What is missing | Effect on a decision | Next owner |
|---|---|---|---|---|---|---|
| MDT_35 amlexanox in endogenous WWOX recovery, with the producer's allele replay | amlexanox | yes, Strategy Lead 2026-12-04 (recomputed S2 row 26, S3 row 4530, Source Data Fig. 2a) | none → **card** | none for the reviewed content | keeps amlexanox conditional and low priority for organoids on reporter evidence; the WWOX reporter row has no amlexanox value | integrated here; deploy: Part B |
| MDT_33 BTX-A51 and neurogenesis, with three producer rounds | BTX-A51 | yes, Strategy Lead 2026-12-04 (panel Fig. S7F–G, reagent) | none → **card** | raw per-organoid counts, field map (the source's, not ours) | keeps BTX-A51 a conditional benchmark; adds the joint SOX2/NEUN test | integrated here |
| MDT_31 perampanel vs radiprodil | perampanel, radiprodil | yes, Strategy Lead | card (both) | delta on Bretón Fig. 3 / S3 intercepts not in the card text; ADV-396 addendum already public | does not change the order of the two comparisons | ADV-396 line owner; not edited here |
| MDT_32 ganaxolone and native chloride | ganaxolone | yes, Strategy Lead | card | delta on recording solution and resting potential vs model leak not in the card text | keeps the first challenge a verified Kv3 improvement in inhibitory recruitment | SCI window that next touches the ganaxolone row; not edited here |
| MDT_28 GSK-3β, lithium, tideglusib | lithium, tideglusib | yes, Strategy Lead | card (both) | Fig. 7c ratios and corrections not in card text | GSK3 direction question for the tideglusib row | **ADV-364 window owns GSK-3; not touched** |
| MDT_34 lithium and durable connectivity | lithium | yes, Strategy Lead | card | Tau-site correction (pSer396 overlap only) | lithium stays a postmitotic probe | **ADV-364 window (GSK-3); not touched** |
| MDT_29 inflammation and first sheaths | baricitinib (peficitinib is named in the source) | yes, Strategy Lead | card (baricitinib); no card for peficitinib | peficitinib comparison arm | JAK comparator specificity in the baricitinib row | next SCI window by ADV choice; no mandate duplicated |
| MDT_30 energy reserve after repeated activity | creatine and others | yes, Strategy Lead | cards exist (creatine deferred) | one measurement gap, a WWOX ATP/PCr time series | records a missing measurement, not a negative | next SCI window by ADV choice |
| MDT_26 kainate subunits | perampanel (indirect) | yes, Strategy Lead (verification 2026-12-03) | card | mRNA vs protein vs assembly vs function wording | none on drug choice | ADV-396 line owner |
| MDT_27 NETO, kainate receptors, chloride | no compound (target level) | yes, Strategy Lead | not applicable | n/a | n/a | none |

Only the first two rows lacked a card. Rows 3–10 are deltas to existing cards. They were left out on purpose: three need another window's file (GSK-3), and the others change existing card prose that another role wrote. They are residuals with owners, not omissions.

## 3 · The 2026-12-03/04 campaign rounds (private folders, names withheld here)

- 174 round folders. 171 carry no independent review record, so they are listed and left out. A pre-registration file is present in 9 and a read-receipt file in 89 (counted from file names, not read for content).
- Independently reviewed: the amlexanox rounds (2) and the BTX-A51 identity round (1), now represented by the two new cards.
- Coverage check requested by the mandate: **diranersen** has one producer round (decision, replay, receipts), no independent review, no card. It is listed and not promoted; the page therefore shows no diranersen card, and that is the intended state. **Amlexanox** had no card in production and now has one in the local build.
- Full per-folder table (compound, time, producer files, review state, card state) is private: `files/coordination/adv464_coverage_20261204/coverage_wooree_rounds.tsv`.

## 4 · Older material still not on `main` (more than 24 hours)

Thirty closed dossiers from the continuous compound programme sit on a chain of SCI_CODEX branches whose tip is `codex/sci-trigonelline-20261202` (104 commits ahead of `main`): acetone, β-hydroxy-β-methylbutyrate, bovine lactoferrin, clorazepate, D-serine, dapagliflozin, ethotoin, ethyl pyruvate, flunarizine, γ-tocopherol, glucosamine sulfate, hymecromone, L-5-hydroxytryptophan, L-tyrosine, lonafarnib, magnesium L-threonate, mefenamic acid, nitrazepam, prazosin, progabide, succinic acid, tetra-O-acetyl-ManNAc, tizanidine, tiratricol, tramiprosate, trigonelline, trihexyphenidyl, trimethadione, trofinetide, vinpocetine. The oldest closed on 2026-11-29. The chain also changes the read-receipt ledger, three registry files and the ranking inputs, and its last commit records an operator pause of the SCI_CODEX continuous compounds. No independent review is recorded for any of the 30. They were **not merged, cherry-picked or edited** here: merging touches the hash-chained ledger and ranking files, and the pause is the operator's. Next owner: the operator decides on the pause; if lifted, SCI_CODEX lands the chain by its own landing path. A reviewer who lands it will find a text conflict at the end of the "Current checkpoint" block and at the end of the comparisons table of `continuous_compounds/README.md`, where this task appended two entries.

## 5 · What this table does not show

- Whether 38 round folders with an existing card change that card's decision: not read for content (index level only).
- No numeric count of "reviewed" beyond the written records named above; an unrecorded review would be missed.
- The match between a round folder and a card id is by name tokens and can miss synonyms (for example the PQQ and tocopherol families).
