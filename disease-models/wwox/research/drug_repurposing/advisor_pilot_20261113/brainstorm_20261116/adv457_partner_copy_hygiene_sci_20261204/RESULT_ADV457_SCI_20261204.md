# RESULT ADV-457 (SCI, 2026-12-04): partner copies of the five stable documents, ids removed by script

Hypothesis level, research use only. Not medical advice. No dose, amount or concentration anywhere. No individual detail. No outside contact; no refusal or challenge. No mandate bound or touched; SCI_CODEX not contacted; the held ADV-407 worktree and the sealed ADV-174/ADV-175 material not read. One delegate (sonnet, medium), read-only receiver. Own worktree `sci-adv457-20261204`. Cost (session model census, `--dir` own project folder): 78 turns, model claude-sonnet-5-5 (76 of 78; 2 synthetic turns at the usage-limit stop), effort high; first-turn context 32,249; peak context 196,170; cache read 8,892,915; cache creation 185,462; output 72,135 tokens; plus one delegate (sonnet, medium, about 179k subagent tokens).

## Answer first
| Item | State |
|---|---|
| Duplicate check by content (2026-12-04) | grep of the brainstorm folder, the portfolio and the repository for "partner copy", "clean copy", "ticket": only the flags (ADV-449, ADV-452, ADV-452B, RP-040/RP-041 rows). No pass exists. Not stopped. |
| Copies | Six new `*_PARTNER_COPY.md` files beside their frozen sources (interference v1.3; pup brief with Section 19 box; slice brief with Section 13 box; RNA brief; RNA addendum v2; partner index v3.3). Sources unedited (sha-256 asserted; git shows no change). |
| Replacements | 68 occurrences, each asserted with its expected count; 51 `ADV-nnn` mentions, 5 bare `ADV`, the phrases "programme ruling", "ruling by the programme's coordinator", "Dated ruling (ADV host ...)", the letters D1 to D10 of the interference change record (now "Defect 1" to "Defect 10"; former N, R\*, P marked "formerly"), ticket-bearing folder paths, and the index's line-reference paragraph (kept: its two section pointers). One mapping TSV per document lists each removed id, its source line and what it pointed to. |
| Diff check by script (`receipts/check_all_adv457.py`, independent of the build) | PASS for all six: every number and every outcome label / capitalised code of each source is in its copy with the same multiplicity, except the ones inside the removed fragments (all ids, line references or folder dates). 0 stray changed lines; line counts unchanged. |
| Residual ticket-like tokens | Only three file names that travel with the interference brief (`design_table_adv431_standalone.py`, `design_table_adv431.txt`, `delta_counts_adv452.py`; 6 occurrences). Kept on purpose: renaming them would break the pointer. |
| Receiver read (`delegate_output/RECEIVER_READ_REPORT.md`) | 65 findings: 4 BLOCKING, 61 MINOR. No ADV id, no "ruling", no change-record letter survives. Only one finding is a defect of my replacements (the vague "a decision" in the interference header: fixed after the read by adding "(Section 15c)"; re-checked by script, not by a second reader). |

## What holds the copies back (not ids)
The receiver's 4 BLOCKING findings are dangling pointers to companion material that is not among the five documents, all present in the sources:
1. Index: decision and request codes (D, L, PQ, Table C, sheet A.2 to B.3) whose key is the joint plan and decision sheet ("on request"). Kept on purpose.
2. Slice brief: the AMPA-arm rules and the quantity "g" are defined in the AMPAR addendum, which is not among the five; the brief calls itself stand-alone.
3. Pup brief: "F1 to F4" and "F1 and F2 of Section 16" point at the sheet.
Repeating MINOR types: "receipts/", "result file", "held" records that do not travel; revision-log sections (RNA 12, slice 9 and 11-13, pup 14-19, interference 15) with "cold read", "delegate", a model name and an internal report path; the sender's process vocabulary (programme, GO/NO-GO, re-code the reach); internal labels without a key (G1/G1b/G2, "cell 3", E1, ledger `-05`/`-07`, "funder", "brief owners").
Reported by the receiver, not verified by me, source defects outside this task (sources not edited): index "order sheet" has two meanings; the "at most 159" figures in the addendum body are contradicted only by the appended note; pup "margins of Section 6" cites the wrong section; slice 13.2 pointer to 19, 33, 43, 58. Verified in the source: the index prints "(4) (4)".

## Predictions against outcomes (`PREDICTIONS_ADV457_FIXED_BEFORE_THE_BUILD.md`)
| Prediction | Outcome |
|---|---|
| 1. no ADV-n or RP-n left; at most 3 residual file-name hits | ADV-n and RP-n: 0 (confirmed). File-name hits: 3 distinct names but 6 occurrences: **half wrong as counted by hit**. |
| 2. index has no ADV id but sheet ids and line references | confirmed |
| 3. number check passes; index passes once the line-reference paragraph is declared removed | confirmed |
| 4. receiver finds 1 to 4 places, at most 1 mine | **wrong in size** (65, 4 BLOCKING); the "at most 1 mine" part held (1) |
| 5. "programme" flagged in at least 2 copies | confirmed (all) |
| 6. change-record letters only in interference Section 15 | confirmed |
| E1 vs E2 | ids sat in operative sentences in at least 8 lines (E2 on location), but removal left no dangling pointer except one vague gloss (E1 on consequence). Counterexample to E1 (id in a GO sentence): "Scope of a GO (programme ruling)", removed as a parenthetical only. |

## Validation rule (research decisions only)
- **Decision named:** whether the five clean partner copies are offered to the operator as the files a partner receives once the register is chosen.
- **Minimum useful result:** copies with no internal id, every number and label preserved, a mapping per document. Delivered.
- **GO:** offer the copies for the register step; settle first what travels with them (decision sheet or a key to its codes; the AMPAR addendum with the slice brief) and decide whether the revision-log sections are cut in a register pass.
- **NO-GO:** if the operator wants no companion documents sent, the slice and pup briefs and the index are not readable cold; a pass that restates the missing definitions in the copies is needed.
- **Inconclusive use:** the mapping and the script stay as the record of every removed id.

## Landing
The usage limit interrupted the window after the commit; resumed, main merged, census added, landed with `safe_push.py`. `repurposing_view.py check` run (no card or receipt added).


Dated ruling (ADV host, 2026-12-04, from ADV-457; the text above is kept): the six partner copies are clean of internal ids but are NOT yet a set a partner can read alone; they are not offered to the operator until ADV-459 supplies the manifest (key table, AMPAR addendum copy, sheet extract) and the cuts. The register stays the operator choice.
