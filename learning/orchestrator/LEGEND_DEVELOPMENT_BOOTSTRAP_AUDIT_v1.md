---
artifact: LEGEND DEVELOPMENT BOOTSTRAP AUDIT
version: v1
status: PROPOSED — independent analysis, no change applied
mandate: LEGEND Development Bootstrap Audit v1
subject: legend-development · workflow "Public release gate" · run 32666385829 · main @ 788c357
authored_on: 2026-08-23
normative: no — this document proposes, it does not legislate
coordination: none. Session independent of Orchestrator, Mirror and Plan.
---

# LEGEND DEVELOPMENT BOOTSTRAP AUDIT v1

> **Translation note (2026-12-06, operator order).** Translated into English in place; the Italian
> original stays in git history at commit `28613dd37`.

**Scope.** Analysis, classification and proposal. No change was applied to
`legend-development`, to the workflows, to the tests or to the repository. No commit, no push,
no PR. This file is created uncommitted.

**Method.** Every statement below was verified directly: the full log of the run
(2 133 lines, downloaded with `gh run view --log`), the workflow file, the code of the failed
tests, the code under test, the file modes in the git tree, the declared dependencies, the
configuration of both repositories via the GitHub API, and the git history of the root causes.
Where a number appears, it appears with the denominator from which it was derived.

---

## 1 · Executive summary

### What failed

A single step: **`Regression tests`** (`python3 scripts/run_release_regressions.py`), exit 1.

The `Structural framework lint` step never started because the previous one failed.
The **`Public release gate`** step — the actual publication gate — **passed**
(it runs with `if: always()`, so it executed and issued its verdict).
`Upload gate report` also passed.

> The failure **does not come from the publication gate**. It comes from the regression battery, which is
> repository hygiene and internal consistency. This distinction is the key to the whole audit and
> dismantles the most comfortable reading («it is a release gate, it does not concern development»).

`REGRESSION VERDICT: FAIL` on **8 suites**, traceable to **4 root causes**:

| # | Root cause | Suites hit |
|---|---|---|
| A | 5 normative tokens removed from `CLAUDE.md` by the migration to a router | 4 |
| B | A suite exists in the repository and the battery never runs it | 1 |
| C | 4 entrypoints with a shebang committed with mode `100644` | 1 |
| D | CI environment: PyMuPDF absent + shallow clone | 2 |

### Does the failure indicate a real problem?

**Yes, in part — and the real part is more serious than the cosmetic one.**

- **B and C reproduce locally**, without CI, without network, on any complete checkout. They are
  verified content defects: 1 suite out of 66 is never run, 4 files out of 4 have the
  wrong mode *in the git index* (not on the runner's filesystem).
- **D says nothing about the content**: it is environment and workflow. But it reveals a real
  design defect (F-09) in a degradation contract that the repository *had already
  written and tested* for the adjacent case.
- **A is the most delicate**: no rule was lost — all 5 survive in their
  normative seat. But the migration moved the «inviolable facts» off the only surface that
  is **not** loaded automatically in Claude sessions. The test measures at the old
  address, but the property it defends is still true. See §4A: it is not an obsolete test.

### Is it expected in a development repository?

**No.** None of the 8 failed suites checks a property specific to publication.
They check: that every test written is run, that the entrypoints can be launched, that the
operating rules reach the session start-up surface, that the DisMech freeze holds.
These are exactly the properties that are needed **most** where agents work autonomously.

The only suite with «release» in its name, `test_release_surface.py`, produced a finding
(the execute bit) that is true in development too: a `.py` with a shebang and mode 644
does not launch as `./<script>.py` in any environment.

### Is the workflow correctly designed for this environment?

**No, for three independent reasons.**

1. `on: push` with no branch filter → the full battery (65 suites, ~3 min) runs on every
   push of every branch of a repository under continuous development.
2. `--mode release` is hard-wired into the step. `public_release_gate.py` exposes
   `staging | release | clone`: **there is no development mode**.
3. `fetch-depth: 1` is incompatible with a verifier that resolves a freeze commit
   415 commits away. The workflow was written for a repository where that verifier
   did not yet exist.

### The fact that rewrites the frame

`legend-development` was created **today at 20:47Z**; the run analysed is **the only run ever
executed** in that repository (`total_count: 1`). But the very same workflow is **green
4 times out of 4** on the stable repository `wwox-rare-disease-legend`, the last on **2026-08-01**.

Between that green run and `788c357` there are **455 commits in 22 days**, and the introduction dates
of the four root causes all fall inside that window:

| Cause | Introduced | Commit |
|---|---|---|
| D (DisMech freeze) | 2026-08-04 | `3dbedf3` / freeze `8ca2712` |
| D (unguarded `fitz` test) | 2026-08-10 | `385dd28` |
| A (CLAUDE.md → router) | 2026-08-16 | `04cbd3b` |
| C (3 of the 4 non-executable files) | 2026-08-16 / 08-17 | `9720a0c`, `36305c6`, `b2c326b` |
| B (unregistered suite) | 2026-08-17 | `b2c326b` |
| C (fourth file) | 2026-08-18 | `325da04` |

> **The problem is not that the gate was applied to development. It is that for 22 days and 455
> commits nothing was applied.** Today's run did not introduce the defects: it showed
> them all together, for the first time.

---

## 2 · Complete list of findings

Admitted categories: `BUG_REALE` · `DEBITO_ARCHITETTURALE` · `TEST_OBSOLETO` ·
`WORKFLOW_PROBLEM` · `ENVIRONMENT_PROBLEM` · `DEVELOPMENT_SCOPE_MISMATCH`.

**Distribution:** BUG_REALE 3 · DEBITO_ARCHITETTURALE 6 · WORKFLOW_PROBLEM 2 ·
ENVIRONMENT_PROBLEM 2 · DEVELOPMENT_SCOPE_MISMATCH 2 · **TEST_OBSOLETO 0**.
The zero is deliberate and argued in §4A: the category was considered and rejected.

---

### F-01 — `CLAUDE.md` no longer contains 5 tokens that 4 suites demand

| Field | Content |
|---|---|
| **ID** | F-01 |
| **Description** | The migration of `CLAUDE.md` to a pure router (`04cbd3b`, 2026-08-16) removed 5 strings that 4 regression suites assert must be found *in that file*. No rule was lost: all 5 survive in their normative seat (verified one by one). What dropped is the copy on the session start-up surface. |
| **Evidence** | 5 failures in 4 suites: `test_locator_obligation_reaches_every_route.py:121` (`verbatim_locators`) · `test_abstract_corpus_is_not_evidence.py:234` (`pubmed_corpus_harvest`) · `test_fulltext_trace_contract.py:29,38` (`FULLTEXT_READ_RECEIPT`, `state-control`) · `framework/scripts/test_session_self_eval.py:62` (`session_self_evaluation.md`). Local verification: all 5 ABSENT both in `788c357:CLAUDE.md` and in the working tree. Verification of the normative seats: `verbatim_locators` PRESENT in `framework/protocols/fulltext_read_receipt.md`; `FULLTEXT_READ_RECEIPT`, `state-control` and `POST-BATCH SELF-DIAGNOSIS` PRESENT in `framework/instruction/LEGEND_CORE.md`; `state-control` PRESENT also in `state_manifest_current.md`; the constraint on the corpus PRESENT in `AGENTS.md`. |
| **Category** | `DEBITO_ARCHITETTURALE` |
| **Impact** | **High** |
| **Future risk** | Two deliberate and opposite normative decisions coexist on `main`: governance v3.1.1 §0.3 imposes the router; 4 suites impose the duplication. Until one chooses, the battery stays red and every future run has to be read «except for those 5», which is the way a battery stops being read. |
| **Possible solution** | *Proposed, not applied.* Three mutually exclusive options in §4A. The audit's recommendation is option 3 (start-up surface declared in a registry, tests parameterised on that registry) because it is the only one that survives the next migration. |
| **Human decision required** | **Yes** — governance |

---

### F-02 — The «inviolable facts» left the only surface auto-loaded for Claude

| Field | Content |
|---|---|
| **ID** | F-02 |
| **Description** | The 4 tests of F-01 iterate over the pair `("CLAUDE.md", "AGENTS.md")` as «bootstrap surfaces». After the migration, the inviolable facts live **only** in `AGENTS.md`, which is declared «entry point for Codex and compatible agentic tooling». `CLAUDE.md` is the file that Claude Code loads automatically in every session; `AGENTS.md` is not. The migration therefore moved the inviolable rules **out of** the surface auto-loaded for Claude sessions, and **into** the one auto-loaded for Codex. |
| **Evidence** | `AGENTS.md` (37 lines) contains the «Inviolable facts» section with `FULLTEXT_READ_RECEIPT`, `verbatim_locators` and the `pubmed_corpus_harvest` constraint; `CLAUDE.md` contains none of the three. Direct and observed evidence: the context of *this* Claude session receives `CLAUDE.md` as project instructions and **not** `AGENTS.md`. `AGENTS.md` §Sync rule itself declares the asymmetry: «CLAUDE.md routes, it does not adjudicate». |
| **Category** | `BUG_REALE` |
| **Impact** | **High** |
| **Future risk** | A Claude session that does not spontaneously open `LEGEND_CORE.md` operates without having read the rules that the tests call «inviolable» — among them the ban on `grep` as an analysis method and the full-text receipt obligation. With autonomous agents this is the defect that leaves no trace: it does not fail, it produces work. It is also the reason why F-01 is **not** solved by pointing the tests at `AGENTS.md`. |
| **Possible solution** | *Proposed.* The router can remain a router and still carry a «before reading anything else» block of 5–8 lines with the pointers *and* the strings of the inviolable rules — not the duplicated law, but its verifiable address. Alternatively, a mechanism that also loads `AGENTS.md` in Claude sessions. The first can be done without touching the harness. |
| **Human decision required** | **Yes** — architectural |

---

### F-03 — A suite exists in the repository and the battery never runs it

| Field | Content |
|---|---|
| **ID** | F-03 |
| **Description** | `governance/scripts/test_candidate_content_hash.py` has been tracked by git since 2026-08-17 and appears neither in `TESTS` of `run_release_regressions.py` nor in `NOT_RUN_BY_DESIGN`. It has never been run by the battery. |
| **Evidence** | `scripts/test_release_runner_verdict.py:55`. Local census recomputed with the runner module imported (not with regex): **65 suites registered, 66 test files tracked, exactly 1 never run**, 0 registered ones non-existent. The test's docstring at `:25` names two identical precedents (`test_dossier_quote_audit.py`, `test_reading_state.py`) and a third (`test_recapture_snippets.py`): it is the fourth recurrence of the same defect. |
| **Category** | `BUG_REALE` |
| **Impact** | **Medium** |
| **Future risk** | Exact and measurable false security: the battery would declare PASS on 65 targets while a guard that is written, green and never invoked protects nothing. `TESTS` is a manually maintained literal tuple — the defect will reappear with every new suite as long as registration remains an act of memory. |
| **Possible solution** | *Proposed.* Two options: (a) register the missing suite — closes this case, not the class; (b) derive `TESTS` from the same `git ls-files` that the test already uses, reducing the literal tuple to a list of **reasoned exclusions** (`NOT_RUN_BY_DESIGN`), which already exists and is empty. (b) is the only one that closes the class. Note: today the execution order is deterministic and readable; an automatic derivation must preserve it (explicit sorting). |
| **Human decision required** | **No** for (a) · **Yes** for (b) — delegable technical decision with a declared constraint |

---

### F-04 — Four entrypoints with a shebang are committed non-executable

| Field | Content |
|---|---|
| **ID** | F-04 |
| **Description** | Four `.py` files beginning with `#!` have mode `100644` in the git tree instead of `100755`. They cannot be launched as `./<script>.py`. |
| **Evidence** | `scripts/test_release_surface.py:334`. Verified locally on `788c357` with `git ls-tree` and on disk with `stat`: `framework/scripts/lease_state.py`, `governance/scripts/candidate_content_hash.py`, `governance/scripts/governance_fingerprint.py`, `governance/scripts/test_candidate_content_hash.py` — all `disk=644 git=100644`, with `core.fileMode=true`. Exhaustive sweep over all tracked `.py` files at mode `100644` with a shebang: **exactly these 4, no other**. |
| **Category** | `BUG_REALE` |
| **Impact** | **Low** in execution (`python3 file.py` works), **medium** in convention |
| **Future risk** | `CLAUDE.md` §3 documents `python3 governance/scripts/governance_fingerprint.py compose --all` as an executable check, so the documented use holds. The risk is another: the same oversight repeats with every new file, and the guard that detects it runs only in CI — which in this repository was not running. |
| **Possible solution** | *Proposed.* `git update-index --chmod=+x` on the 4 files. It is the only finding with an unambiguous mechanical fix. It must be coupled with F-05, otherwise one closes a case and not the class. |
| **Human decision required** | **No** — delegable technical decision |

---

### F-05 — No check of the execute bit at the moment of creation

| Field | Content |
|---|---|
| **ID** | F-05 |
| **Description** | The repository has a guard on the execute bit (`test_release_surface.py`) and even a mutation-testing battery that verifies that the guard bites (`scripts/guard_mutation_battery.py:200`, mutation «executable bit stripped»). It has nothing that **sets** the bit when the file is born. The guard is entirely downstream, and downstream in this repository meant «never». |
| **Evidence** | No hook in `.claude/hooks/` (directory non-existent in the repository). No occurrence of `chmod +x` or `0o755` in the conventions of `framework/protocols/` or in `framework/scripts/test_record_conventions.py`. The 4 files of F-04 were born on 2026-08-16, 08-17 and 08-18, all after the last green run. |
| **Category** | `DEBITO_ARCHITETTURALE` |
| **Impact** | **Medium** |
| **Future risk** | The guard measures the right thing at the wrong time. Every window without CI silently accumulates the defect, and the fix always arrives in a block as today — four files together, three weeks later. |
| **Possible solution** | *Proposed.* A local `PostToolUse` hook that sets `+x` when a written file begins with `#!`, or a pre-commit that refuses mode `100644` on a file with a shebang. It requires no change to GitHub Actions. |
| **Human decision required** | **No** — delegable technical decision |

---

### F-06 — `test_figure_ppi_preflight.py` fails instead of degrading

| Field | Content |
|---|---|
| **ID** | F-06 |
| **Description** | The suite imports `fitz` (PyMuPDF) at module level, without a guard. In an environment without PyMuPDF it does not skip: it ends in `ModuleNotFoundError`, exits 1 and the battery counts it as a failure. Five consumers of `fitz` out of six use deferred import, explicitly commented as «optional dependency». This is the only site that departs from it — together with the module it tests. |
| **Evidence** | CI log: `framework/scripts/test_figure_ppi_preflight.py`, `line 10, in <module>: import fitz` → `ModuleNotFoundError`. Local census of the 6 consumers: `benchmark_input_surface.py:1007`, `regenerate_adjudications.py:175`, `surface_census.py:253`, `deepdive_manifest.py:613` import inside a function with the comment «optional dependency»; `test_deepdive_manifest.py:1027-1029` uses `try/except ImportError → skipTest("PyMuPDF unavailable")`; `figure_ppi_preflight.py:16` and its test import at module level. |
| **Category** | `ENVIRONMENT_PROBLEM` |
| **Impact** | **Medium** |
| **Future risk** | As long as it stays this way, every environment without PyMuPDF sees a red that does not concern the content. It is the form of noise that leads to disabling a suite, and the disabled suite is the one that watches figure resolution — that is, reading depth. |
| **Possible solution** | *Proposed.* Apply to the missing site the pattern already written three lines further on in `test_deepdive_manifest.py`: `try: import fitz / except ImportError: raise unittest.SkipTest("PyMuPDF unavailable")` at module level. No new invention: uniform application of an existing convention. |
| **Human decision required** | **No** — delegable technical decision |

---

### F-07 — PyMuPDF is not declared among the dependencies

| Field | Content |
|---|---|
| **ID** | F-07 |
| **Description** | `requirements-analysis.txt` contains a single line: `numpy==2.0.2`. PyMuPDF is declared nowhere, although it is documented as a load-bearing tool for PDF reading («PDF text via PyMuPDF 1.26.5» in `surface_census.md`, and recurring in the full-text dossiers). The environment that the CI builds therefore cannot exercise the whole PDF surface. |
| **Evidence** | `cat requirements-analysis.txt` → 2 lines of which 1 is a comment. No match for `pymupdf` in any `requirements*.txt` file. In the run: **13 tests skipped** in `test_deepdive_manifest.py` with reason `'PyMuPDF unavailable'` — out of 19 total skips declared by the suites. |
| **Category** | `ENVIRONMENT_PROBLEM` |
| **Impact** | **Medium-high** |
| **Future risk** | Even with F-06 solved, these 13 checks would keep skipping. A green run would certify an evidentiary surface that was never touched — precisely the one that decides whether a PDF is readable and whether a citation is verifiable. |
| **Possible solution** | *Proposed.* Declare PyMuPDF (explicit pin, e.g. the version already cited in the census) in a `requirements-dev.txt` separate from `requirements-analysis.txt`, and install it in the CI step. Linked decision: whether PyMuPDF is optional (then the skips must be made visible, F-11) or mandatory (then its absence must be an error, not a skip). |
| **Human decision required** | **Yes** — architectural (optional vs mandatory) |

---

### F-08 — `fetch-depth: 1` is incompatible with the verifier of the DisMech freeze

| Field | Content |
|---|---|
| **ID** | F-08 |
| **Description** | The workflow does a shallow checkout. `verify_phase2_baseline()` resolves `git_head_at_freeze` = `8ca2712` (2026-08-04) and then compares every sealed artifact against `git cat-file` at that commit. In a clone of depth 1 that commit does not exist: 14 errors at once. |
| **Evidence** | `.github/workflows/public-release-gate.yml`: `fetch-depth: 1`. `dismech_independent_protocol.py:226` produces `git_head_at_freeze is not an available commit`; the loop at `:268` (`if verify_git and freeze:`) produces one error for each artifact. Arithmetic confirmed: `dismech_phase2_baseline.json` declares **12 inputs + 1 output = 13 artifacts**, plus the error on the commit = **14**, exactly as many as the test reports. Distance verified: `8ca2712` is **415 commits** behind `788c357`. |
| **Category** | `WORKFLOW_PROBLEM` |
| **Impact** | **High** |
| **Future risk** | It is the only verifier of the DisMech freeze, that is, of the chain that supports the export. As long as it fails for environmental reasons it cannot report a true violation: a really broken seal would arrive as the fifteenth error in a list that nobody reads any more. |
| **Possible solution** | *Proposed.* Three options, in increasing order of cost: (a) `fetch-depth: 0` — correct and immediate, costs bandwidth at every run and grows with history; (b) `fetch-depth: 0` only for a job dedicated to the freeze, leaving the battery shallow; (c) detect shallowness and degrade (F-09). (c) is the one that solves the problem outside CI too; (a) is the one that makes the verifier really active. The two are complementary, not alternatives. |
| **Human decision required** | **Yes** — architectural (which of the three, or which two) |

---

### F-09 — The degradation contract exists but does not know the «shallow git» state

| Field | Content |
|---|---|
| **ID** | F-09 |
| **Description** | The repository has already designed, written and tested the right contract: «a git-anchored verification that cannot run must be **reported as not run**, not folded into a clean PASS». It works for the *git absent* case (source archive). It does not know the third state: **git present but history truncated**. In the same run and in the same test class, one test skips correctly and the other fails hard, for the very same cause. |
| **Evidence** | `test_dismech_independent_protocol.py`: `test_two_file_reseal_disagrees_with_pinned_git_tree` → `skipped "sealed blob ... unavailable: git blob unavailable: 8ca2712..."` (intercepts the exception); `test_current_phase2_baseline_verifies` → FAIL (calls `verify_phase2_baseline()`, which **returns** errors instead of raising them). The contract is stated in `scripts/test_release_runner_verdict.py:112-117` and implemented by the runner with the verdict `PASS WITH SKIPS` (`run_release_regressions.py:100-107`). The switch already exists in the API: `verify_phase2_baseline(..., verify_git: bool = True)` — no caller uses it. The mechanical detector exists in git: `git rev-parse --is-shallow-repository`. |
| **Category** | `DEBITO_ARCHITETTURALE` |
| **Impact** | **Medium-high** |
| **Future risk** | Every future environment with a shallow clone (CI, containers, exported worktrees) will reproduce the same uninformative red. And every future git-anchored guard will inherit the same blind spot, because the distinction to be made is not encoded anywhere. |
| **Possible solution** | *Proposed.* Make the anchoring condition three-state instead of two — *complete* / *shallow* / *absent* — with `--is-shallow-repository` as the discriminant, and degrade to `skipTest` with an explicit reason («shallow clone: freeze verification unavailable») in the intermediate state. It is the extension of an already accepted contract, not a new contract. The comment at `test_release_runner_verdict.py:112` explicitly authorises growth in the number of skips of this kind. |
| **Human decision required** | **No** on the extension of the contract · **Yes** on its boundary (see F-11) |

---

### F-10 — The workflow runs in `release` mode on every push of a development repository

| Field | Content |
|---|---|
| **ID** | F-10 |
| **Description** | `on: push` without a branch or path filter; `Regression tests` step without selection; gate invoked with `--mode release`. `public_release_gate.py` exposes `--mode` with `choices=("staging", "release", "clone")`: there is no mode designed for continuous development. |
| **Evidence** | `.github/workflows/public-release-gate.yml` (43 lines, the only file in `.github/`): `on: push / pull_request / workflow_dispatch`; `--mode release`. `scripts/public_release_gate.py:939`: `"--mode", choices=("staging","release","clone"), default="staging"`. `:873`: «Final release review must run from a clean committed tree». The workflow dates back to `a2e0dd0`, the opening commit of the public edition, and has never been revised. |
| **Category** | `DEVELOPMENT_SCOPE_MISMATCH` |
| **Impact** | **Medium** |
| **Future risk** | A fixed cost of ~3 minutes per push on a frequently updated repository, and a verdict that mixes two distinct questions: «is this commit healthy?» and «is this state publishable?». Mixed, the second makes the first noisy and the first makes the second optimistic. |
| **Possible solution** | *Proposed.* Options in §3. The recommended direction is **two distinct gates on the same body of tests**, not two different batteries: a `development gate` that always runs and a `release gate` that runs on release tags/branches or on `workflow_dispatch`. |
| **Human decision required** | **Yes** — architectural |

---

### F-11 — No threshold on skips: a PASS can hide any amount of not-executed

| Field | Content |
|---|---|
| **ID** | F-11 |
| **Description** | The runner correctly distinguishes `PASS` from `PASS WITH SKIPS` and names every skip with its reason — good design. There is however no maximum, nor any distinction between expected skips and skips that signal an incomplete environment. |
| **Evidence** | Complete census of the skips of the run (denominator: 19 skips declared by the suites, summed from `skipped=N`): **13** `'PyMuPDF unavailable'` · **4** `'local full-text corpus is gitignored and absent from this checkout'` · **1** `'local full-text corpus not present in this checkout'` · **1** `"sealed blob ... unavailable"`. The 5 on the corpus are by design; the remaining 14 are environment deficiencies (F-07, F-08). `run_release_regressions.py:100-107` formats the verdict without comparing it with any threshold. |
| **Category** | `DEBITO_ARCHITETTURALE` |
| **Impact** | **Medium** |
| **Future risk** | It is the risk that materialises **after** everything else has been solved: the first green battery will say `PASS WITH SKIPS (65 targets, 19 skipped)` and will be read as «green». 14 of those 19 mean «this environment could not verify either the PDF surface or the DisMech seal». |
| **Possible solution** | *Proposed.* Declare for each skip reason whether it is **expected** (gitignored corpus) or **environment degradation**, and make the gate fail — or at least emit a distinct warning — when the second category is non-empty in a context that claims to verify everything. The mechanism for reporting it already exists; only the judgement is missing. |
| **Human decision required** | **Yes** — architectural (where the boundary lies) |

---

### F-12 — 455 commits in 22 days without any gate

| Field | Content |
|---|---|
| **ID** | F-12 |
| **Description** | The last green run of the same workflow is of 2026-08-01 on the stable repository. From then to `788c357` there are 455 commits and no execution. All four root causes were born in that window. There was no development gate because there was no development repository with CI. |
| **Evidence** | `wwox-rare-disease-legend`: 4 runs, **4 successes**, last `30691910733` of 2026-08-01T08:30Z. `legend-development`: created 2026-08-23T20:47Z, `total_count: 1`, that run. `git rev-list --count 8ab8e4b..788c357` = **455**. Introduction dates of the root causes: table in §1. |
| **Category** | `DEVELOPMENT_SCOPE_MISMATCH` |
| **Impact** | **High** |
| **Future risk** | If the response to this run were to narrow the gate, the blind window would reopen with a formal coverage to justify it. The observed rate is **4 real content defects in 22 days** (F-02, F-03, F-04 and their classes): it is not a rate that tolerates three more weeks without checks. |
| **Possible solution** | *Proposed.* Treat this run as the **bootstrap baseline**, not as a regression: record its content, then enforce the ratchet from there on. It is the method the repository already uses elsewhere (`growth_anchors.py`, the baselines with a threshold that can only improve). |
| **Human decision required** | **Yes** — governance |

---

### F-13 — The migration of `CLAUDE.md` is on `main`, its evidence record is still `PROPOSED`

| Field | Content |
|---|---|
| **ID** | F-13 |
| **Description** | `governance/design_records/claude_md_migration_map.md` declares `status: PROPOSED — part of INTEGRATION_CANDIDATE v3.1.1, subject to Mirror hostile review`. The migration it documents is however already applied on `main` by `04cbd3b`. The record states «the transformation lost nothing»: the audit confirms the verifiable half (no rule lost from the normative seats) and finds the other half not covered (the 4 suites and the loading asymmetry of F-02). |
| **Evidence** | Frontmatter of the record, `authored_by: plan`, `authored_on: 2026-08-16`. 21 entries in the inventory, **all** `REPLACED_BY_EQUIVALENT`, none `PRESERVED` or `UNRESOLVED`. `04cbd3b` is an ancestor of `788c357`. None of the 21 entries mentions the suites that assert the presence of the tokens in `CLAUDE.md`. |
| **Category** | `DEBITO_ARCHITETTURALE` |
| **Impact** | **Medium** |
| **Future risk** | An inventory that looks for the rules only in prose does not see those encoded in the tests. The next migration will repeat the same cut with the same methodology and will produce the same red. |
| **Possible solution** | *Proposed.* Extend the inventory method: before removing a string from a normative surface, search for it also in the test battery (`grep` over the `TESTS` list only). It costs seconds and would have caught all 5 tokens. |
| **Human decision required** | **Yes** — governance (who closes the Mirror hostile review, and whether the record is to be updated or reopened) |

---

### F-14 — The workflow's actions point to Node.js 20 (deprecated)

| Field | Content |
|---|---|
| **ID** | F-14 |
| **Description** | Three actions of the workflow declare Node.js 20 and are forced onto Node 24 by the runner. An annotation, not an error. |
| **Evidence** | Annotation of the run: `actions/checkout@11bd719`, `actions/setup-python@a26af69`, `actions/upload-artifact@ea165f8`. Positive note: they are **all pinned to commit SHAs**, and `test_release_surface.py::test_github_actions_are_pinned_to_commit_shas` passed. |
| **Category** | `WORKFLOW_PROBLEM` |
| **Impact** | **Low** |
| **Future risk** | When Node 20 is removed from the runners the workflow stops starting, and it will do so at the least chosen moment. |
| **Possible solution** | *Proposed.* Update the three pins to versions on Node 24, keeping SHA pinning. To be done in an isolated and verifiable change, never together with a content fix. |
| **Human decision required** | **No** — delegable technical decision |

---

### F-15 — `legend-development` is public, without branch protection, with unconstrained actions

| Field | Content |
|---|---|
| **ID** | F-15 |
| **Description** | Observed configuration of the repository where «agents work autonomously»: `visibility: public`, `fork: false`, `main` without branch protection, `allowed_actions: all`, `sha_pinning_required: false`. |
| **Evidence** | `gh api repos/<operator-account>/legend-development` → `{"visibility":"public","fork":false,"archived":false}`. `.../branches/main/protection` → HTTP 404 «Branch not protected». `.../actions/permissions` → `{"enabled":true,"allowed_actions":"all","sha_pinning_required":false}`. |
| **Category** | `DEBITO_ARCHITETTURALE` |
| **Impact** | **Medium** |
| **Future risk** | The continuous development of a disease model is publicly visible before passing the publication gate — which is precisely what the gate exists to avoid. `allowed_actions: all` with `sha_pinning_required: false` means that the pinning present in the workflow today is a convention, not a constraint: nothing prevents a future change from introducing an unpinned action. |
| **Possible solution** | *Proposed.* Consider `private` for the continuous development environment; enable `sha_pinning_required` to make a constraint of what the test already verifies; consider protecting `main` according to the number of agents that write to it. None of these is technical: they are choices about accepted risk. |
| **Human decision required** | **Yes** — governance |

---

## 3 · Development repository vs stable repository

### The datum that precedes every option

The same workflow is **green 4/4 on the stable repository** and red on its first run on
`legend-development`. The difference between the two outcomes is not the environment: it is **455 commits** of
development that no gate saw. This means that the question «must the Public Release Gate
always run?» is posed at the wrong level. The question the datum imposes is:

> Which subset of properties must hold **at every commit** of development, and which may hold
> **only at publication**?

The audit examined the 8 failed suites against this question. The result is clear-cut:

| Failed suite | Property verified | Must it hold in development? |
|---|---|---|
| `test_release_runner_verdict.py` | every test written is run | **Yes** — it is the precondition of every other verification |
| `test_release_surface.py` | the entrypoints can be launched | **Yes** — an agent invokes them |
| `test_locator_obligation...` | the locator obligation reaches the start-up surface | **Yes** — it is reading discipline |
| `test_abstract_corpus_is_not_evidence.py` | an abstract is not a read | **Yes** — it is evidentiary discipline |
| `test_fulltext_trace_contract.py` | no read is without memory | **Yes** — it is evidentiary discipline |
| `test_session_self_eval.py` | the self-diagnosis is wired before the takeaways | **Yes** — it is session discipline |
| `test_figure_ppi_preflight.py` | figure resolution is measured | **Yes**, if the environment allows it |
| `test_dismech_independent_protocol.py` | the DisMech seal holds | **Yes** — it protects an export |

**None of the 8 is specific to publication.** The criterion is not «release vs
development»: it is **hygiene and discipline** (always) against **publication surface** (only
at release). The genuinely publication properties — privacy scan, absence of
individual linkage, execution from a clean tree, README consistency — are all in
`public_release_gate.py`, which today **passes**.

### The four options

Presented without a choice. The audit's recommendation is indicated but does not decide.

**Option 1 — Leave everything as it is.**
The gate always runs, in `release` mode, on every push.
*For:* zero work; no blind window; a single truth.
*Against:* ~3 min per push; the verdict mixes two questions; the environment noise (F-06, F-08)
trains one to ignore red — which is the way a battery dies.

**Option 2 — Adapt the existing gate with a fourth mode.**
Add `--mode development` to `public_release_gate.py`, which skips only the checks
properly belonging to publication.
*For:* a single tool, a single maintenance; the mode says explicitly what was not
checked.
*Against:* it touches the gate, which is the component one would want most stable; and a mode that «skips
something» tends to widen.

**Option 3 — Two distinct workflows on the same body of tests** *(recommended)*.
`development-gate.yml`: `on: push`, full battery, `fetch-depth: 0`, complete dependencies,
**without** `--mode release`.
`release-gate.yml`: `on: workflow_dispatch` + release tags, all of the above **plus**
`public_release_gate.py --mode release`.
*For:* it separates the two questions without weakening either; the battery remains a
single one, so it cannot diverge; it solves F-08 and F-10 in the right place.
*Against:* two files to keep aligned; it requires an explicit convention on what a
«release point» is.

**Option 4 — Reduced development gate + full release gate.**
Only a «fast» subset at every push, full battery at release.
*For:* the cheapest per push.
*Against:* **it is the reconstruction of the defect we are analysing.** F-12 shows that a
window without full coverage produces ~4 real defects in 22 days. A reduced
subset is a narrower window, not a closed one. The audit explicitly advises against it.

### Development/stable separation: keep it

Yes, and the datum supports it: the stable repository has been idle since 2026-08-01 and is green; the
development one is at 455 commits and has 4 real defects. The separation **worked** — it prevented
455 unverified commits from reaching the point of publication.

What is missing is not the separation: it is the **ratchet** in between. Today moving from development to
stable is a `git push`; it should be the moment in which the release gate runs for the first
time with a binding outcome. The configuration observed in F-15 (`main` unprotected,
public repository) does not yet implement this separation at platform level.

---

## 4 · Analysis of the four main failures

### A · `CLAUDE.md` / `AGENTS.md`

**Are the tests looking in the right place?**

*They look for the right thing, at the right address, for the right reason — and the migration
emptied the address without moving the addressee.*

The defended property is stated in the test's own docstring:
«CLAUDE.md is read at the start of every session; a rule absent there is optional.»
This premise **is still true for Claude sessions** and can be verified directly: the
context of this session receives `CLAUDE.md` as project instructions; it does not receive
`AGENTS.md`. `AGENTS.md` describes itself as «entry point for Codex and compatible agentic
tooling».

So the migration did not merely move prose between two equivalent files: it moved the
inviolable rules **from the surface auto-loaded for Claude to the one auto-loaded for
Codex** (F-02). The red test is signalling this, indirectly and with a misleading
message.

**Does the migration make the tests obsolete?**

**No — and this is the central conclusion of the audit.** The category `TEST_OBSOLETO` was
considered for all 5 failures and rejected for all 5:

- an obsolete test measures a property that has stopped mattering. Here the property still
  matters — indeed it matters more, because the number of autonomous agents has grown;
- the address `CLAUDE.md` is not dead: it is still the only file auto-loaded in Claude
  sessions;
- the test has not been invalidated by a decision that takes it into account. The migration map (21 entries,
  all `REPLACED_BY_EQUIVALENT`) inventories **the prose** and never the test battery. None
  of the 21 entries names these 5 tokens as removed with known consequences (F-13).

Marking them obsolete and rewriting them against `AGENTS.md` would produce a green and leave Claude
sessions without the inviolable rules on the surface they read. It would be exactly
«optimising for a green workflow».

**What is the right solution?**

Three options. They are mutually exclusive and the choice belongs to governance.

| | Option | What it entails | Cost of the residual defect |
|---|---|---|---|
| **1** | **Modify the tests** — point them at `AGENTS.md` and at the normative seats | Immediate green; consistent with governance v3.1.1 §0.3 | Does not close F-02: Claude sessions remain without the rules on the surface they read |
| **2** | **Modify the documentation** — bring the 5 tokens back into `CLAUDE.md` | Closes F-01 and F-02 together | Flatly contradicts the router principle, just adopted and documented |
| **3** | **Intentional, declared and minimal duplication** *(recommended)* | An explicit registry of the «session start-up surfaces» (`CLAUDE.md`, `AGENTS.md`, and any future ones), with the list of the strings that must reach all of them. The tests are parameterised on that registry instead of hard-wiring the file names. `CLAUDE.md` carries a short block — pointers plus the strings of the inviolable rules, not the duplicated law | It requires admitting that the router cannot be *pure*: it must carry the minimum that makes the law reachable by whoever reads the router first |

Option 3 is recommended for a structural reason: it is the only one that survives the
**next** migration. Options 1 and 2 repair the instance; 3 encodes where the answer is to be
looked for, so that the next surface move fails in a readable way instead of
leaving 4 red suites with messages that speak of tokens and not of surfaces.

A point of substance, not negligible: in option 3 the router text must say *what* is
inviolable and *where* it is, not repeat its content. The risk that the repository fears —
«two parallel normative files drift», written in `AGENTS.md` — remains real and must be limited to a
list of mechanically verifiable pointers.

---

### B · Unregistered suites

**Are there tests that are present but not run?**

Yes. One, and known precisely: **65 suites registered, 66 test files tracked, 1 never
run** — `governance/scripts/test_candidate_content_hash.py`, since 2026-08-17.
(Census redone locally by importing the runner module, not with a regular expression: the
regex reading gave 67 because two entries of `TESTS` are written as string literals
implicitly concatenated over two lines. The correct number is 65.)

**Risk of false security**

It is the most insidious risk of the four, because **it produces no red**. A battery that declares
PASS on 65 targets while a guard that is written, green and never invoked protects nothing is worse
than an absent battery: it creates reliance.

The repository already knows it. The test's docstring lists the precedents: `test_dossier_quote_audit.py`
and `test_reading_state.py` («reported PASS over 57 targets while ignoring them»), then
`test_recapture_snippets.py`, which escaped because the first version of the guard used a bare
`git ls-files` that does not see uncommitted files. **This is the fourth recurrence**, and the
guard worked: it found the fourth. What it did not change is the cause.

**How the battery should be maintained**

The cause is that `TESTS` is a manually maintained literal tuple: a new suite is
verified only if its author remembers to register it. The guard moves the defect from
«silent» to «noisy», which is real progress but not a closure.

*Proposed.* Invert the default: derive the list from the same `git ls-files --cached --others
--exclude-standard "*test_*.py"` that the guard already executes, and reduce manual maintenance to a
list of **reasoned exclusions** — `NOT_RUN_BY_DESIGN`, which already exists and is empty today. A
new suite would be run by construction; excluding it would require writing down the reason.

Two constraints that the proposal must respect, both already present in the current code:
today the execution order is deterministic and readable (it must be preserved with explicit
sorting), and the guard must keep seeing the files **not yet committed**, which is
precisely the moment when it is needed.

---

### C · Permissions and execute bit

**Is the problem real?**

Yes, and it is verified independently of CI. The four files have mode `100644` **in the git
tree at `788c357`** and `644` on the local filesystem, with `core.fileMode=true`. It is not an artifact
of the runner: checkout restores the mode from the index, so the defect travels with the
commit. Exhaustive sweep over all tracked `.py` files: exactly 4, no other.

The operational impact is contained — `CLAUDE.md` §3 documents the invocation as
`python3 <path>`, which works. But a file with a shebang declares that it can be launched
directly; if it cannot, the declaration is false and an agent that believes it loses a cycle.

**Does it derive from the commit process?**

Yes. The four files were born on 2026-08-16, 08-17 and 08-18 — all inside the window without CI.
The repository has a guard (`test_release_surface.py:334`) and even a mutation-testing
battery that verifies that the guard bites when the bit is removed
(`guard_mutation_battery.py:200`, «executable bit stripped»). The guard is correct and its
test is correct: both run **downstream**, and downstream here meant «never».

**Is there a missing automatic check?**

Yes, and it is upstream: nothing sets `+x` when the file is born. No hook in `.claude/hooks/`
(the directory does not exist in the repository), no convention on `chmod` in
`framework/protocols/` or in `record_conventions.py`.

*Proposed.* A local `PostToolUse` hook that sets the bit when a written file begins with
`#!`, or a pre-commit that refuses mode `100644` on a file with a shebang. Both
act at the moment when the information is available and the fix costs zero. No
change to GitHub Actions.

---

### D · Environment dependencies

**PyMuPDF / `fitz`**

Two distinct defects that must be separated, because fixing one leaves the other intact.

1. *The test does not degrade* (F-06). `test_figure_ppi_preflight.py:10` imports `fitz` at module
   level. Five consumers out of six in the repository import `fitz` **inside the functions**,
   with the explicit comment «optional dependency»; `test_deepdive_manifest.py:1027-1029` uses
   `try/except ImportError → skipTest("PyMuPDF unavailable")`. The convention is written, it is
   documented in the code, and it is applied everywhere except at this site. It is the defect that
   this repository names continually: *pattern solved at one site and not carried to the
   next*.

2. *The dependency is not declared* (F-07). `requirements-analysis.txt` contains only
   `numpy==2.0.2`. Even with the guard in place, the CI would skip **13 checks**
   (`'PyMuPDF unavailable'`, counted on the log) and the PDF surface would never be exercised —
   precisely the one that decides whether a document is readable and whether a citation is verifiable.

*Upstream decision, to be taken before fixing:* is PyMuPDF **optional** or
**mandatory** for the development environment? If optional, the skips must be made visible and
counted (F-11). If mandatory, its absence must be an error, not a skip, and it must be
declared and pinned.

**Shallow clone and `fetch-depth`**

`fetch-depth: 1` produces a clone without history. `verify_phase2_baseline()` resolves a freeze
commit **415 commits** back and then compares 13 sealed artifacts against that commit:
1 + 13 = **14 errors**, exactly as many as the test reports.

The important thing is not the number: it is that **the right degradation contract already exists in
this repository, written and tested**. `test_release_runner_verdict.py:112-117` states it:

> «The property under test is that a git-anchored verification which cannot run is REPORTED as
> unrun, not folded into a clean PASS.»

And it works — for the *git absent* case (extracted source archive). The blind spot is the third
state: **git present, history truncated**. In the same run, in the same test class:
`test_two_file_reseal_disagrees_with_pinned_git_tree` **skips** correctly (it intercepts
the exception), `test_current_phase2_baseline_verifies` **fails hard** — because
`verify_phase2_baseline` *returns* a list of errors instead of raising them.

**Tests that fail instead of degrading: the assessment**

A test that fails when the environment does not allow it to measure is not measuring the
system: it is measuring the runner. But degradation has a mirror-image cost, and it is the cost that
the repository has already chosen to pay halfway: an uncounted skip is a PASS that lies.

The audit proposes to treat the two things as a single decision, not two:

- **extend the contract to three states** — `complete` / `shallow` / `absent` — with
  `git rev-parse --is-shallow-repository` as the mechanical discriminant, and degrade to
  `skipTest("shallow clone: freeze verification unavailable")` in the intermediate state (F-09).
  The switch already exists in the API: `verify_phase2_baseline(..., verify_git=False)`, which today
  no caller activates;
- **and at the same time** give the skips a boundary (F-11): distinguish the *expected* skips
  (the 5 on the full-text corpus, gitignored by design) from the *environment degradation* skips
  (the remaining 14), and do not let the latter add up silently into a PASS.

If only the first is done, the run becomes green with 15 skips instead of 8 failures, and the DisMech
seal appears «verified» without ever having been so. It is exactly the failure against which the
contract had been written.

---

## 5 · Recommended order of intervention

None of these interventions is authorised by this mandate. It is a proposed sequence.

The ordering criterion is not severity: it is **which intervention makes the
next one readable**. A red that one does not know how to read blocks everything that would come after.

### Priority 1 — Reliability of the system

Problems because of which the system today **cannot say whether it is working**.

| # | Intervention | Why first | Dependencies | Risk |
|---|---|---|---|---|
| 1.1 | **F-12 — Declare this run the bootstrap baseline** | Nothing is interpretable until it is decided whether these 8 failures are *regressions* (someone broke something) or *debt accumulated in 22 blind days* (the evidence says this). The tone of every subsequent intervention depends on this label | none | Low. The risk is **not** doing it: without a baseline, every future run is compared with an ideal never reached |
| 1.2 | **F-03 — Register the never-run suite** | It is the only defect that makes **the others unverifiable**: as long as a suite can exist without running, every later PASS is conditional. A fix with almost zero risk | 1.1 for the label | Low. The suite might turn out red once run: that would be a gain, not a problem |
| 1.3 | **F-08 + F-09 — Unblock the verifier of the DisMech freeze** | It is the only guard on the chain that supports the export. Today it cannot report a true violation: a broken seal would arrive as the fifteenth error in an already ignored list | 1.2 | **Medium.** With `fetch-depth: 0` the verifier really runs for the first time since 2026-08-04 and **might find a real violation**. It is the risk to run, not to avoid: it is the information that 415 commits made unavailable |
| 1.4 | **F-02 — Bring the inviolable rules back to the surface auto-loaded for Claude** | It concerns what the agents read **before** working. Every session that starts without them is work to redo, and leaves no trace of having been done badly | Human decision on §4A | Medium. It touches a file just migrated by governance decision: it must be done **with** that decision, not against it |

### Priority 2 — False positives

Problems that produce red without saying anything about the content. They come after P1 because **P1 must be
read through the noise too**; they come before P3 because the noise consumes the attention
that P3 requires.

| # | Intervention | Why here | Dependencies | Risk |
|---|---|---|---|---|
| 2.1 | **F-06 — Guard on the `fitz` import** | Uniform application of a convention already written three lines further on. No invention | none | **Low, but not zero:** if PyMuPDF were declared mandatory (F-07), the guard would turn a legitimate error into a skip. Do it **after** deciding F-07 |
| 2.2 | **F-07 — Declare PyMuPDF, or declare it optional** | Unblocks 13 checks on the PDF surface that are never run today | Human decision: optional vs mandatory | Medium. If declared mandatory, 13 tests come back to life and **might be red**. Here too: it is the missing information |
| 2.3 | **F-01 — Close the conflict on the 5 tokens** | Removes 5 failures from the reading of every future run. It goes **after** 1.4 because the architectural decision (where the inviolable rules live) precedes its mechanisation in the tests | 1.4 | Medium. Option 1 of §4A gives an immediate green and leaves F-02 open: it is the shortcut to be recognised as such |
| 2.4 | **F-04 — Fix the 4 execute bits** | Mechanical, unambiguous, without dependencies | none | Zero |
| 2.5 | **F-14 — Update the action pins to Node 24** | Removes a recurring annotation and prevents an interruption at a time chosen by others | none | Low. To be done **isolated**: never together with a content fix, or one loses which of the two changed the outcome |

### Priority 3 — Architectural improvements

Problems whose fix closes a **class**, not a case. They come last not because
they matter less — F-11 and F-05 are the causes for which P1 and P2 exist — but because a
structural rule is written after having seen the cases, not before.

| # | Intervention | Why here | Dependencies | Risk |
|---|---|---|---|---|
| 3.1 | **F-11 — Give the skips a boundary** | It goes **immediately after** P1 and P2: it is the moment when the first green battery will say `PASS WITH SKIPS (65 targets, ~19 skipped)` and will be read as «green». If the threshold does not exist before that run, it will never be written | 1.3, 2.2 | Low technically, **high if omitted**: it is the defect that shows up exactly when all the others seem solved |
| 3.2 | **F-10 — Separate development gate and release gate** | Encodes the distinction that this audit had to reconstruct by hand. It goes after it is known which suites hold in which environment | 1.3, 2.2, 3.1 | Medium. Two workflows can diverge: option 3 of §3 keeps them on **a single** body of tests precisely for this |
| 3.3 | **F-03(b) — Derive `TESTS` instead of listing it** | Closes the class of which 1.2 closes the case. Fourth documented recurrence | 1.2 | Medium. An automatic derivation can change the execution order and include suites never run: it must be introduced with explicit sorting and on an observed run |
| 3.4 | **F-05 — Execute bit upstream** | Closes the class of which 2.4 closes the case | 2.4 | Low |
| 3.5 | **F-13 — Extend the migration inventory method to the tests** | Prevents the next normative migration from repeating the cut. Costs seconds per migration | Decision on F-01 | Low |
| 3.6 | **F-15 — Review the repository configuration** | Visibility, protection of `main`, `sha_pinning_required`. It is not technical: it is accepted risk | Human decision | Not assessable without the decision |

---

## 6 · HUMAN DECISIONS REQUIRED

### 6.1 · Delegable technical decisions

Mechanical, with a verifiable outcome, without a choice of principle. They remain not applied: this
mandate does not authorise them.

| Ref. | Decision | Note |
|---|---|---|
| F-04 | Set `+x` on the 4 entrypoints with a shebang | `git update-index --chmod=+x`. No ambiguity |
| F-03(a) | Register `governance/scripts/test_candidate_content_hash.py` in `TESTS` | Closes the case, not the class (→ 3.3) |
| F-06 | Guard `try/except ImportError → skipTest` on the `fitz` import | **Only after** decision 6.2/D-3 |
| F-14 | Update the three action pins to versions on Node 24, keeping the SHA | In an isolated change |
| F-05 | Local hook that sets `+x` on files with a shebang | Does not touch GitHub Actions |

### 6.2 · Architectural decisions

They change the shape of the system. None has an answer derivable from the code.

| Ref. | Decision | Options | Audit recommendation |
|---|---|---|---|
| **D-1** | *Where do the inviolable rules live, given that `CLAUDE.md` auto-loads for Claude and `AGENTS.md` for Codex?* (F-01, F-02) | 1. modify the tests · 2. modify the documentation · 3. registry of start-up surfaces + minimal declared duplication | **Option 3.** It is the only one that survives the next migration. It requires admitting that the router cannot be pure |
| **D-2** | *Must the gate always run, and in what form?* (F-10) | 4 options in §3 | **Option 3** (two workflows, a single body of tests). The audit **explicitly advises against** option 4: it rebuilds the blind window of F-12 |
| **D-3** | *Is PyMuPDF optional or mandatory for the development environment?* (F-07) | optional → visible and counted skips · mandatory → absence = error | No recommendation: it depends on how much of the evidentiary discipline must be verifiable at every commit. It is the precondition of 2.1 and 2.2 |
| **D-4** | *Where is the boundary between expected skip and environment degradation?* (F-11) | threshold · declared categories per reason · no boundary | Declared categories. The reporting mechanism already exists; the judgement is missing. It must be decided **before** the first green run, not after |
| **D-5** | *How is the degradation contract extended to the «shallow git» state?* (F-08, F-09) | `fetch-depth: 0` · dedicated job · detect and degrade · combinations | Detect **and** deepen: `--is-shallow-repository` so as not to fail outside CI, `fetch-depth: 0` so that the verifier really runs. They are complementary |

### 6.3 · Governance decisions

They are not technical choices. They concern what the system declares about itself and who answers for what.

| Ref. | Decision | Why it is governance |
|---|---|---|
| **G-1** | *Are these 8 failures a bootstrap baseline or a block?* (F-12) | Determines whether `main` of `legend-development` is usable today. The evidence supports «baseline»: 455 commits without a gate, all root causes inside the window. But it is a declaration about the state of the system, and must be made by whoever answers for it |
| **G-2** | *Who closes the Mirror hostile review of `claude_md_migration_map.md`?* (F-13) | The record is `PROPOSED` while the migration has been on `main` for 7 days. Its thesis — «the transformation lost nothing» — is confirmed for the normative seats and **not covered** for the test battery and the loading asymmetry. The record must be updated or reopened |
| **G-3** | *Must `legend-development` stay public, with `main` unprotected?* (F-15) | The continuous development of a disease model is visible before passing the gate that exists to decide what is publishable. With agents writing autonomously, branch protection and `sha_pinning_required` are constraints, not preferences |
| **G-4** | *What constitutes a «release point» between development and stable?* (§3, D-2) | Today the passage is a `git push`. The separation worked — it held back 455 unverified commits — but the ratchet in between is not defined anywhere |
| **G-5** | *What defect rate is acceptable between two executions of the gate?* (F-12) | Observed rate: 4 real content defects in 22 days and 455 commits. Every option of §3 implies an answer to this question; it is better to give it explicitly than to inherit it from a workflow choice |

---

## Appendix · Evidence base

Everything that was inspected directly, with the method of verification.

| Object | Method | Outcome |
|---|---|---|
| Run 32666385829 | `gh run view --log`, 2 133 lines | 1 job, 8 failed suites, 19 skips |
| `.github/workflows/public-release-gate.yml` | read in full (43 lines) | the only workflow of the repository |
| File modes at `788c357` | `git ls-tree` + `stat` + exhaustive sweep over the tracked `.py` files | 4 out of 4, no other |
| Census of the suites | runner module imported (not regex) | 65 registered · 66 tracked · 1 never run |
| Tokens in `CLAUDE.md` | `grep -F` on `788c357:CLAUDE.md` and on the working tree | 5 out of 5 absent in both |
| Survival of the rules | `grep -F` on the normative seats, one per token | 5 out of 5 present elsewhere |
| Consumers of `fitz` | census of the 6, line by line | 5 deferred imports · 1 at module level |
| Census of the skips | `skipped=N` summed + distinct reasons, single **and** double quotes | 19 total: 13 + 4 + 1 + 1 |
| Arithmetic of the DisMech freeze | count of input/output of the baseline JSON | 12 + 1 + 1 = 14, coincides with the test |
| Distance of the freeze commit | `git rev-list --count` | 415 commits |
| Window without CI | `gh run list` on both repos + `git rev-list --count` | 4/4 green up to 2026-08-01 · 455 commits · 0 runs |
| Repository configuration | `gh api` on repo, branch protection, actions permissions | public · `main` unprotected · `allowed_actions: all` |
| `requirements-analysis.txt` | read in full | 1 dependency: `numpy==2.0.2` |
| Degradation contract | `test_release_runner_verdict.py` + `run_release_regressions.py` | exists for «git absent», blind to «shallow git» |

**Correction made during the audit and not propagated to the document.** A first census
of the suites, derived with a regular expression on the `TESTS` tuple, gave 67 registered: two entries
are written as string literals implicitly concatenated over two lines and were counted
twice. The correct number — 65 registered, 66 tracked, 1 never run — was obtained
by importing the runner module and is the one reported everywhere in this document.

**Declared limits of this audit.** The failed suites were not re-run locally:
the classification of F-01, F-03 and F-04 as defects reproducible outside CI rests on
direct verification of the contents and modes (tokens absent from the blob, modes `100644` in the index,
census of the suites from the runner module), not on a local execution of the battery. The
proposed fixes were not tried. No environment with `fetch-depth: 0` was
built to verify whether the DisMech freeze, once made verifiable, really holds —
it is the first thing that intervention 1.3 will make known, and it is the reason why its risk is
marked **medium** and not low.
