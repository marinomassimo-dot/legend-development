# Why the ADV-803 landing missed `test_locator_count_crosscheck.py` (HE, 2026-12-22)

Asked by ADV. Read and measured; no selector change made.

**Cause.** `framework/scripts/landing_suites.py` runs that suite only when
`claim_registry_current.md` or `paper_registry_current.md` changes. The suite compares the paper
registry **against the deep-dive manifests**, so one of its two inputs selects nothing. ADV-803
(`2b3336097`) changed a manifest and two result notes: the selector, run on that diff, picks seven
suites and not this one. The registry said 14 locators, the manifest then held 17. Repaired since:
on `818378763` the tool reports 36 declarations, 36 match.

**How general.** One locator without `panel_text_relation` was appended to
`PMID15070730.json` in throwaway worktrees.

| Check | Turns red | Reaches `main` red through a normal landing |
|---|---|---|
| `test_locator_count_crosscheck.py` | yes | **yes**: registry-keyed rule, nothing regenerates a registry count |
| `test_pathograph.py` (surface drift) | yes | no: `candidate_tree_freshness.py` lists the manifests as a pathograph input and the landing regenerates |
| `growth_anchors.py check` (`RATCHET_VIOLATION`) | yes, `BLOCK` | yes, and it stays unseen: `test_growth_anchors.py` stays green; no suite, gate or CI step found that runs the command on the live state |

Population: the 42 test files that mention `deepdive_manifest` or are selected by a registry change,
less three slow suites. Only the first two rows are suites.

**Recommendation.** Do not add the manifest path to the crosscheck rule. The landing **refuses** on a
red selected suite, and the count lives in a current file that only `BATCH_COMMIT` may change, so the
rule would refuse a correct locator addition until a batch ran. The suite's own comment rejects that
shape (principle 3). If anything is wanted, print at landing, when a manifest changed, the tool's
`declared N, manifest holds M` line and the omission ratchet's line, and refuse nothing. The seat then
sees the owed repair before it pushes. CI stays red until the batch. Not built.

**Limits.** One mutation (an appended locator) on one manifest; a removal or an edited field was not
tried. `test_repurposing_view.py`, `test_safe_push.py` and
`test_repository_surface_determinism.py` were not run. A suite that reads manifests without naming
them is outside the population. Other rules may omit other inputs: only the manifest input was tested.
