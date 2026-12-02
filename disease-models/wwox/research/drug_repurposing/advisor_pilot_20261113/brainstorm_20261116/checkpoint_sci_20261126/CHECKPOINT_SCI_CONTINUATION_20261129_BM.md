# Checkpoint BM: SCI continuation of 2026-11-29 after ADV-341, before ADV-343 (resume from this file; BL for the earlier state, BH for safeguard stops and standing rules; hypothesis level; not medical advice; not edited once hashed)

Why: window `ef86fba9-7dfb-49f1-aaaf-30d872a831c2` (claude-sonnet-5-5, effort high; worktree `sci_bl_20261129`) measured about 240,000 context tokens when ADV-343 arrived. ADV asked for the shortest checkpoint first; ADV-343 is NOT started.

## 0. How to resume
CLAUDE.md, state manifest, LEGEND_CORE 21c, 21d, 21e, this file against its digest, `mandate_continuity.py guidance`, `ListAgents`. The old window cannot release itself (state done): ask ADV to run `mandate_watch.py rebind` for `ORCH-SCI-ADV065-DEEPEN-20261118` to your session id, then write `MANDATE_BOUND: ORCH-SCI-ADV065-DEEPEN-20261118` alone in its block with the first working tool call and verify with `mandate_watch.py released --session <own id> --task ...` (expect BOUND, exit 1). Merge `development/main` only when you land; land once per deliverable (`task/<id>` branch, tests, `safe_push.py development main --expect-sha <sha> --serialize` in a nohup, then `task_close.py`). `files/` is not in a worktree; never search `files/adv17[45]*`.

## 1. Landed in this window (all on main, gate PASS)
* `8ef880602` missing-observation shortlist: `brainstorm_20261116/missing_observation_shortlist_sci_20261129/SHORTLIST_SCI_20261129.md` (five ranked experiments; all five need lab data or the operator-reserved callosal series; no blind reader; n and ages are design judgement).
* `87bc47efb` sizing from the printed Breton sIPSC effect (`sizing_from_printed_effect_sci_20261129/`): 6 animals per genotype fails; 8 to 12 per genotype at 2 cells each; dated correction on the shortlist.
* `abbbc7e50` ADV-341: `adv341_mdt_dismech_crosscheck_sci_20261129/` (RESULT plus the delegate table as delivered). Two factual errors in the external reports (ethosuximide HAS an in vivo Wwox arm, Cheng Fig 7b; perampanel not kainate-silent for GluK5/Neto, abstract level), narrowed Cav3 inference, self-made scores unvalidated. HE folded it into PROPOSAL.md; the operator approved the MDT test.
* ADV-303 was already delivered by IT (`3206518d1`); I stopped at its step 0.

## 2. Open items in order
1. **ADV-343** (`assignments/ADV-343.md`): critical cross-check, same style as ADV-341, of `files/coordination/adv-codex-loop/mdt_20261129/MDT_05_DisMech_Myelin_vs_Synaptic_Reference_Case.md` (outside git). 8 to 10 claims carrying its verdict (ADV's examples: epilepsy 8/114 in Pelizaeus-Merzbacher against 37/37 in WOREE, matched or not; cortical myelination from about P21 against recordings at P13 to 17; no hippocampal bursting; the 6-of-7 and 8-of-10 self-made tests; 5/5 seizure features p = 0.048 and whether that test is valid; 2 of 8 electrophysiology features a myelin lesion reproduces; PV axonal myelin P14 to 28; lithium at constant myelin; "no study moves myelin at constant excitability"). Per claim: held source in its own words, match, contradict or absent, strength, effect on the chain; two explanations, one predicted observable, one counterexample for any contested claim; state what RP-017, RP-049, ADV-314 and the Cheng and Repudi analyses already say and what the report adds that LEGEND lacked (discovery) against restates. One delegate at most (sonnet, effort stated), Codex dossiers read only, no spend, PMID 42422765 unopened. Deliver to ADV and to `he_aj_20261129` by that exact name.
2. Everything else unchanged from BL section 2 (operator list, ADV-325 densitometry, the uncorrected ADV-322 note, mandate ALL_BLOCKED: ADV-332, ADV-334, L).

## 3. Method that worked (ADV-341; reuse)
* Read the external report myself with dose, regimen and concentration lines filtered out by a regex before printing (it removed 7 of 212 lines in one report and 99 of the other; no classifier stop followed). Never copy exposure numbers or any person-level detail into a file, brief or message.
* The delegate brief paraphrases each claim in my own words and points at held folders; the delegate never reads the external report. Template: `mdt_delegate_brief_template_adv341.md` beside this file (write the output to the job tmp dir; the delegate returned a 15-row table with a dated search log). Then recompute three of its findings yourself before accepting (I re-ran the Boltzmann availability, Breton Table 1 rows Y02 and Y05 to Y07, and the RP-026 text).
* Land with the two markdown suites (`test_documented_commands`, `test_fresh_clone_reader_journey`) and `safe_push` in one nohup, wait with one Monitor until a LANDDONE line.

## 4. Habits from this window
* A shortlist item needs its own power basis: held sources give no between-animal variance; the one printed cell-level effect needed 8 to 12 animals, not 6.
* Check the integrator before taking a queue item: ADV-303 had already landed from IT.
* A peer-cited fact in an external report ("never given to a Wwox mutant") is checked against the portfolio row and the receipt chain before it is repeated; here the row contradicted it.
* One of my turns was stopped by the safety classifier while I read a brief that contained a dosing scheme: not reproduced, not retried; reading with the filter above avoided a repeat.

## 5. Standing rules unchanged
As BH section 5, plus the operator's 2026-11-29 pace: parallel work resumes, value per unit of quota, no checkpoint unless about 250k, SCI_CODEX never contacted, no new governance rules.
