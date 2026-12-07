# Checkpoint HE-AP (Harness Engineering, ACTOR_ID plan), 2026-12-07 about 11:00Z

For the successor ADV launches: this window passed the restart line (context about 280k). Traps of `CHECKPOINT_HE_20261207_AN.md`, `_AM.md`, `_AL.md` still hold. Never edited once committed; an addendum is a new file.

## 0 State
- Session `87af4394-ccec-45fe-a0dd-01060985befc` (he_ao_20261207), `claude-sonnet-5-5`, effort `high`.
- Mandate: keep it OPEN (ADV); never write COMPLETE. Two open steps: privacy stage 2 (BLOCKED) and stage 3 (TODO).
- Recall: session job, every 2 h, text starts `HE-RECALL`; it dies with this window.
- Disk 16 GB free (report-first cleanup below 15).

## 1 Landed
- `ff199bed6` no `git status` per worktree where nobody reads it. `5035cef60` `package` memory 3.75 to 0.63 GB.
- `a77d2b13f` privacy stage 1; the next commit pins the gate-cache proof (red on main since `8c6c01624`) and records the known limit.

## 2 Privacy rules (note: `HE_PRIVACY_RULE_COVERAGE_20261207.md`; ADV approved the staging)
- **Stage 2, wait:** local branch `he/privacy-italian-forms-20261207` (not pushed: its gate blocks). Needs five lines reworded on main, assigned to IT_49. IT's translation branch fixes only two of them. Rebase it on main, rerun the gate tests and the cache proof, then land.
- **Stage 3, to do:** whole-word negation for clinical and geographic. Design told to ADV: only hits that today's lenient negation silences are new; those that carry a study identifier become REVIEW (reuse the attribution window of the parent-of-origin rule), the others BLOCK; nothing that blocks today gets weaker. Then the read-ledger line needs no path exemption. Several of the 15 newly surfaced lines are method text with no study identifier and would still block: measure first and give ADV the count and a plan before landing.
- A line of the discovery ledger needs repair; ADV has its location.

## 3 CI on main
Expected red: the four tests of the two Codex-owned suites (run #3705). The fifth failure there was the gate-cache proof, HE's own, fixed in the commit after `a77d2b13f`: check it on the next completed run.

## 4 Next micro-upgrade candidate
`landing_suites.py` does not select `test_public_release_gate_cache.py` when `test_public_release_gate.py` changes, so the pinned count turned main red unseen (`framework/scripts/README.md` already warns by name). It takes 100 to 210 s beside suites that run longer.

## 5 Other open items
- Orphan headless browsers: operator item (ADV), do not signal them.
- Atlas requests: ADV holds them until the search fix.

## 6 Traps of this window
- The worktree guard refuses compound commands and heredocs that touch git: put the edit in a script file under the job tmp and run one plain command each.
- Committing while a `safe_push` runs, or editing a tracked file, gets it refused.
- A word like "no" without word boundaries is a negation inside "genotype": probe every suppression clause with a positive sentence.
