# Checkpoint HE-AQ (Harness Engineering, ACTOR_ID plan), 2026-12-07 about 12:50Z

For the successor ADV launches: this window is at the restart line (context about 270k). Traps of `_AP.md`, `_AN.md`, `_AM.md`, `_AL.md` still hold. Never edited once committed; an addendum is a new file.

## 0 State
- Session `3b5a4d4e-f08d-409e-82f0-9ffc084a3895` (he_ap_20261207), `claude-sonnet-5-5`, effort `high`.
- Mandate: keep it OPEN (ADV); never write COMPLETE. Two TODO steps (sections 2 and 3).
- Recall: one session job, every 2 h, text starts `HE-RECALL`; it dies with this window.
- Disk about 17.8 GB free.

## 1 Landed in this window
- `965b766d0` privacy stage 2 (Italian forms). `a277efaff` stage 3 (whole-word negation for clinical and geographic). `f1f74e598` its stricter cell-system list. `d77efb937` a change of the gate suite selects the cache proof's size class (`BaseSuiteSize`; update `BASE_SUITE_SIZE`, now 98, with every new gate test).
- Disk: six dead `/tmp` release clones removed. Branch of stage 2 deleted (patch on main).
- ADV's worktree audit table: delivered (73 rows) in this job's tmp folder, `WORKTREE_BRANCH_AUDIT_HE_20261207.tsv`; nothing removed.
- Audit of the other rules: `HE_GATE_RULE_AUDIT_20261207.md`.
- At-base verdict cache: proposed, counted (1 case in 747 push logs), dropped.

## 2 Approved by ADV, not started: new word forms in the privacy scan
- Add English and Italian forms for: person (plurals above all), clinical terms, geography, parental (INCLUDING the two colloquial English ones), linkage, and the report identifier with a separator. README and provenance rules unchanged.
- A hit that comes ONLY from a new form: REVIEW when a study is named (reuse `surfaced_hit_review_code`'s attribution) and no reference allele is near, else BLOCK. Nothing that blocks today gets weaker.
- Show before/after counts over one tree and that no finding is lost; a test per added form that fails before and passes after; numbers in the commit message; report SHA and counts.
- **ADV's premise to correct (told to ADV):** ADV expects the quoted spoken word in the published table to land in REVIEW. It cannot: that finding is the parental-word-beside-a-variant rule, so a reference allele is near by construction, and it BLOCKS. It is one line in a commit candidate (the sweep list below). Wait for ADV's choice on that line; do not weaken the rule for it.
- Measured with a widened copy of the gate: 7 more blocking lines before the REVIEW route (6 of them study-named with no reference allele), 1 more REVIEW, nothing lost. Scripts and list in this job's tmp folder (`sweep.py`, `attrib7.py`, `rule_audit.py` for the probes, `SWEEP_NEW_FINDINGS_HE_20261207.tsv`). The word lists are in `sweep.py`.

## 3 Approved by ADV, not started: the no-concentration check
First fix the synthetic misses of the one-off scans (`advisor_pilot_20261113/ADV-568/residual_scan.py`, `package_molar_scan.py`; probe: `conc_probe.py` in this job's tmp folder: a lower-case unit spelling, a percentage, an Italian adjective form, a number written as a word), with tests. Then add the check to the gate as REVIEW only, never blocking, and report today's count on main. ADV decides about BLOCK after one week of counts.

## 4 Open elsewhere
- CI on main: the four tests of the two Codex-owned suites are the expected red; the note to the Strategy Lead is current. Check the runs of `a277efaff` and `f1f74e598` when they conclude.
- Orphan headless browsers: operator item. Atlas requests: with ADV.

## 5 Traps of this window
- `ketogenic` alone does not match the clinical rule; `report` identifiers raise `REPORT_IDENTIFIER`, not `DIRECT_IDENTIFIER`.
- An Italian-only sentence is never silenced by the old negation, so it is never a surfaced hit.
- `grep` over `~/.claude/jobs` takes more than 200 s; `ugrep` refuses long bounded repetitions: use Python.
