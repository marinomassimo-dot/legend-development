# Checkpoint BN: SCI continuation of 2026-11-29 during ADV-345 (resume from this file; BM for the earlier state; hypothesis level; not medical advice; not edited once hashed)

Why: window `eba07919-1b3b-44bb-ab16-0991fce051ef` (claude-sonnet-5-5, effort high) passed 250k context. Mandate `ORCH-SCI-ADV065-DEEPEN-20261118` is bound to it (rebound by ADV, verified BOUND). Work continues in this window until ADV launches a successor; this file is the resume point.

## 1. Done (all on main, gate PASS)
* ADV-343 delivered and landed: `brainstorm_20261116/adv343_mdt05_crosscheck_sci_20261129/` (RESULT, delegate table, brief). Told ADV and `he_aj_20261129`.
* ADV-345 (MDT five-case production; assignment `assignments/ADV-345.md`; questions and cases in `mdt_phase1_he_20261129/`; judging is IT's, never mine): folder `brainstorm_20261116/mdt_five_case_arms_sci_20261129/` (README with the inputs table, `shared/` with the brief generator and templates, one folder per case, `TOKENS.tsv` per case, `TOKENS_TOTAL.tsv`). Delivered: oxcarbazepine (B, A', A'q, each with a verifier) and nicotinamide riboside (B, A', each with a verifier). Totals after ten delegate runs: 436,515 output and 20.95 M cache read (budget 0.75 to 1.0 M and 55 to 85 M).

## 2. Open, in order
1. Lithium: B producer, B verifier, A' producer (no question table), A' verifier. Then ethosuximide and perampanel: B producer and B verifier only (A' is on three cases only). One delegate at a time (`legend-delegate`, sonnet, effort stated in the brief, read back with `session_model_census.py`). Land per case (tests `test_documented_commands.py` and `test_fresh_clone_reader_journey.py`, then `safe_push.py development main --expect-sha <sha> --serialize` in one nohup, `task_close.py`), tell ADV after each landing; IT dispatches the judges when ADV says the set is complete.
2. Stop and tell ADV before exceeding the budget; projected end about 0.78 M output and about 38 M cache read.

## 3. How to run a delegate (the generator is in the repo)
* Frozen snapshot worktree: `git worktree add --detach .claude/worktrees/sci_bm_frozen_c10e7dc9e c10e7dc9e` (exists now; recreate if absent). All delegates read it, never the live tree.
* Briefs: `shared/make_brief.py` (roles `B`, `Aprime` (no question table, template without block, roadmap standing method), `Aq`, `V` verifier). The copy in the repo has machine paths replaced by `<JOB_TMP>`, `<FROZEN_SNAPSHOT_c10e7dc9e>` and `<REPO_ROOT>`: set them to your own job tmp, the frozen worktree and the repository root, copy `shared/template_*.md` and `shared/question_table.md` into the job tmp folder, run `make_brief.py <role> <case> <out_path>` and dispatch with "read the brief and carry it out exactly. Effort: high". Cases keys: lithium, ethosuximide, perampanel (oxcarbazepine and nicotinamide_riboside are done). Record each agent in a TSV and read tokens back with `shared/tokens.py` (edit its job path).
* The B and A' producers must not read the proposal, the addendum, ADV-340 to 345, the ADV-341 and ADV-343 results or the external documents: the frozen snapshot makes that structural; do not paste them into a brief.
* A' never receives the question table (ADV, 2026-11-29). The verifier on each A' text was not requested, ADV approved it; say so in the README.

## 4. Habits from this window
* MDT_05 check: the report's own scores are unvalidated; recompute before accepting; two pointers from peers were both verified at primary level before being reported. A peer's pointer to a registry line is read at the registry and at the source.
* One turn was stopped by the safety classifier while I read a results passage on a seizure model: not reproduced or retried; continued with supplement legends and registry text.
* Standing rules unchanged: no spend, no outside contact, SCI_CODEX read only and never contacted, no individual-level detail in any file or brief, PMID 42422765 unopened, frozen RP-045 prediction and sealed ADV-174/175 untouched, never send the operator's e-mail to any service.
