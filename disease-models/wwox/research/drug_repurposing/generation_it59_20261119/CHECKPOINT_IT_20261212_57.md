# CHECKPOINT IT 57 — 2026-12-12 (context about 238k; successor needed)

Session e2b41339 (it_57), bound 2026-12-09, BOUND verified by ADV. Start from this file, then checkpoint 56.
Recall cron `51576a27` (hourly :17) is session-only: recreate only if CronList shows none with the
`[IT59-RECALL ORCH-ROADMAP-IT59-20261119]` mark.

## OPEN, first priority: operator WEEKLY DELTA INTERVENTION of 2026-12-12 (addressed to the Orchestrator)

Provenance verified by IT57: a human message (`origin.kind = human`), 2026-12-12T22:36:50Z, in the ADV
session record `~/.claude/projects/-home-desktop-legend-development--claude-worktrees-adv-successor-a-20261120/a5e6f2ad-4ff2-42c4-8298-27f2b5cacf3b.jsonl`
(line 99215, about 5 kB, Italian). **Read that original before acting.** English rendering of its substance:

Write-authorised mandate. Re-derive the latest published canonical main and use it as the only source of truth.
VERIFY, CLASSIFY, SMALLEST INTERVENTION, TEST, LAND, CLEAN UP.

1. Check the operational separation of Discovery Funnel and Selection Funnel (ADV-607); the bar for contacting
   laboratories must not block discovery. Reconcile ADV-608 to 610, RP-063, ADV-612 to 614, keeping limits,
   contradictions and high-value open questions. Keep SCI_CODEX ranking, per-question priority and the
   ADV-604 ordering separate. Do not alter scientific conclusions.
2. ADV-286: run the authorised step if still pending, without changing preregistered predictions or inventing data.
3. Re-derive tests and publication. Four errors were reported fixed at eb3403702; check Italian assertions made
   ineffective by the translation. Classify: real regression, expected scientific incoherence, environment or
   missing-corpus limit, obsolete assumption, false positive. Do not weaken meaningful tests to get green.
4. Recompute local and remote divergences (three remote branches reported fully contained in main; IT translation
   branch; ADV-592; ADV-374/407 residues). Classify ALREADY_IN_MAIN / SUPERSEDED / UNIQUE-STILL-USEFUL /
   HISTORICAL-NO-ACTION. No wholesale integration of historical branches; recover only useful material,
   selectively. Delete remote branches only if no unique evidence can be lost. Respect authorisations and
   provider safeguards.
5. Check semantic equivalence of the governance translations and that temporal continuity works. Look for
   unexecutable MUSTs, duplicates and obsolete rules; prefer removal or consolidation; no new generalised lease
   without demonstrated need.
6. Check the storage policy of 9 December: protect the operational Atlas database, sources and non-regenerable
   evidence; delete nothing whose uniqueness or recoverability is uncertain.
7. Dynamic Scientific Graph: text registries are canonical, the graph is derived. Keep hypothesis maturation,
   failures and provenance. ADV-611 was an already known case: consider a minimal comparison on a new question if
   authorised. Do not anticipate implementations that await approval.

Principles: lean, agile, modular, reversible; no new gate by reflex (remove, consolidate, strengthen an existing
check, add a targeted test, improve observability, or a narrow HUMAN_REQUIRED boundary).
Authorised: inspect, test, temporary worktrees, justified changes to code, tests, data and documents, removal of
obsolete structures, validated commits, publication to main (about 2 to 3 pushes a day), worktree cleanup.
Not to do: publish experimental residue, change conclusions to pass tests, silently resolve HUMAN_REQUIRED,
get around provider safeguards. Escalate only non-delegable decisions. Impersonal output, no individual data.

Report: A) changes made (problem, evidence, intervention, validation, commit); B) regressions; C) scientific
queue, material changes only; D) branch and worktree reconciliation; E) deleted, simplified, consolidated;
F) HUMAN_REQUIRED; G) main status (final SHA, local/remote alignment, tests, residual reds, divergences,
worktrees); H) next 3 actions, at most; I) stop condition: when actionable risks are fixed and no further
demonstrable benefit exists, stop; do not invent work. Reply to ADV only with G) SHA and F) items.

## Done so far
* Item 2: done. ADV-286 C1 closed UNRESOLVED (`205f1e232`, gate PASS); C2 has no date, row RP-043 (next 2026-12-21).
* Item 4, partial (main at `205f1e232`):
  * Remote branches on `development` with 0 non-merge commits outside main: `sci-adv352-mdt13-20261130`,
    `task/sci_ar_20261126`, `worktree-sci-adv351-mdt11-20261129`.
  * Local branches with commits outside main: `worktree-it47-g01-it52q01-20261206` and `adv-land-it47-20261209`
    (51 non-merge commits each, translation work); 16 or more `codex/sci-*` (Codex lane paused);
    `backup/vps-main-2026-09-25` (311, a backup). The list was cut at 20 rows: recompute before classifying.
* Items 1, 3, 5, 6, 7: not started.

## Two denials by the auto-mode classifier: HUMAN_REQUIRED, do not retry, do not reshape, do not delegate
* 2026-12-10, ADV: commit and push of the merge staged in `.claude/worktrees/adv_land_it47_20261209`. ADV asked
  IT to try it; IT57 declined, because that would be doing for ADV what was denied to ADV. The operator text
  asks for classification and selective recovery, not a wholesale landing.
* 2026-12-12, IT57: deletion of the three contained remote branches above (`git push development --delete`),
  reason "Destructive or Unwanted Actions". Needs the operator's approval or a permission rule.
