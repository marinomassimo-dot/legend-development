# Drug repurposing

**Start here:** the public [research dashboard](https://marinomassimo-dot.github.io/legend-development/) (how to regenerate and publish it: [`view/README.md`](view/README.md)) · the [roadmap and standing method](roadmap_current.md#standing-method) · the technical instructions in [`framework/scripts/README.md`](../../../../framework/scripts/README.md).

Everything below this line is the **historical index** of the external deliverables received and reconciled in October 2026; it keeps its dates and is not the current state.

---

# Drug repurposing — external deliverables and their reconciliation

Non-canonical research material. Nothing in this directory changes the four scientific current
files, and nothing here carries a `FULLTEXT_READ_RECEIPT`. Placed and written by Harness
Engineering (`plan`) on 2026-10-20, task `PLAN-REPURPOSING-INTEGRATION-20261020`.

| File | What it is | How to read it |
|---|---|---|
| [`roadmap_current.md`](roadmap_current.md) | Current development plan, consolidated with the operator on 2026-10-29: WWOX-informed network prediction, context differences, pharmacology, research feedback, continuous scouting and an Internet-accessible physician view | **Planned increments, not shipped capabilities.** Read the newest measured iteration below before execution; reuse delivered work. The quoted v4/r14 remains historical provenance |
| [`roadmap_v4_r14_20261020.md`](roadmap_v4_r14_20261020.md) | Operator-supplied external deliverable: the drug-repurposing roadmap, v4 revision 14, authored outside this repository and received 2026-10-20. Italian body, quoted verbatim under an English provenance header | **A plan, not a state.** Its `ADOTTATO NEL_PIANO` means a planning decision — never a verified installation and never a scientific claim. Its SHAs and baselines are as of its own authorship |
| [`scout_log_r20_20261020.md`](scout_log_r20_20261020.md) | Operator-supplied external deliverable: the cumulative scout register, revision 20, daily checkpoints 2026-10-08 → 2026-10-20. Italian body, quoted verbatim under an English provenance header | **Documentary scouting, not reading.** Its inspections are READMEs, diffs and abstracts; its scores are editorial self-assessment. Nothing in it was installed or executed |
| [`reconciliation_20261020.md`](reconciliation_20261020.md) | **Start here.** What is measurably present on this host and in this repository, component by component and step by step, with the command and output for each | Separates *adopted in the plan* from *installed* from *verified to work*. Carries the real P0, the re-measured pathograph counts and the corrected baseline SHA |
| [`woree_rescue_reference_scaffold.md`](woree_rescue_reference_scaffold.md) | A scaffold for the Scientists: the five endpoint families with the eight columns each row must bind. Pre-filled only with what the roadmap itself attributes, every such cell marked `TRANSCRIBED_FROM_ROADMAP · UNVERIFIED_BY_THIS_RECORD` | To be filled from the repository's own receipted reading of PMID 42422765, not from the roadmap. It is not Q230P evidence and not a reusable RNA-seq rescue signature |
| [`clinical_census_20261020.md`](clinical_census_20261020.md) · [`clinical_census_20261020.json`](clinical_census_20261020.json) · `clinical_census_20261020_raw/` | The ClinicalTrials.gov API v2 census of 2026-10-20 — **written by the actor who held the clinical-census task**, not by the reconciliation. Seven unfiltered queries, their stored per-page responses (contact values redacted), and what each returned | A retrieval record, not a claim: no registered WOREE interventional study on that registry on that date, with `NO_MATCH` kept strictly apart from absence. The reconciliation's § 4.4 cites it instead of re-running it |
| [`p3b1/`](p3b1/txgnn_matrix_outcomes_20261026.md) | Package P3B-1 (2026-10-26, `scientist-d`): the evaluation of TxGNN (**reasoned wait**) and Every Cure MATRIX (**inconclusive trial**; scores licence undeclared), with four stdlib/duckdb scripts and aggregate outputs. Recorded as rows 13-14 of `tool_survey_20261022.md` § 5 | Discovery-depth evidence from databases and documentation; no paper was read, no prediction is kept, nothing is installed. Not a second plan: the roadmap's "additional predictor between TxGNN and K-Paths" line is answered here |

The headline of the reconciliation, in one line: **nothing the plan proposed to install is
installed, everything it proposed to reuse exists and runs, and on the rescue reference the
repository is already well ahead of the plan** — twelve receipts, one of them a complete
full-text read, against the plan's abstract. Its verdicts are dated 2026-10-20; two of them
(the ClinicalTrials.gov route and the Spectrum manifest row) moved the same day and are folded
in with their dates rather than rewritten.

Not medical advice. No dose, administration or individual recommendation appears in this
directory.

---

## Current capability — read this first

**The state of the capability now is the one "Roadmap iteration" section below whose heading carries the word CURRENT (exactly one does).**
Every older "measured state" section, the 2026-10-21 stage column and the 2026-10-23 "Stage of the
capability as a whole" are **historical snapshots**: they stay for provenance, carry the date at
which they were true, and are not current counts. Numbers that must be current (catalogue size,
families, ledger length, test counts) are regenerated by the tools named in the newest section,
never copied from an older one. Where a text written earlier says a receipt is "staged", the
recorded event is found by identifier with `python3 framework/scripts/receipt_linkage.py`
(read-only; it never edits the ledger).

**Held results are filed by dataset folder, not by gene or need — look here before proposing a held-data pre-test (2026-11-17, `ADV-023`).** The WWOX-knockout organoid transcriptome (GSE156243, week 15, 4 knockout against 2 wild-type libraries) is already read: the seven canonical Wnt genes (AXIN2, LEF1, NKD1, APCDD1, TCF7L2, WNT5A, CTNNB1) are all UP in the knockout, with the maturation limit stated, in [`gse156243/prediction_wnt_sign_20261025.md`](gse156243/prediction_wnt_sign_20261025.md) (RESULT section); the paper's own figure-level reading is in `deepdive_manifests/PMID34268881.json`. A prediction about a gene or pathway in these organoids is checked against those two files first; the per-need list of what is held in human neural systems is `disease-models/wwox/research/dream4_20261108/needs_human_neural_systems.tsv`.

## The rest of the capability, and where it lives

This directory holds the **documents**. The **code** cannot live here: `framework/` is the generic
engine and `disease-models/wwox/` is one disease model, so a tool that would work for another
disease belongs to the engine (`ARCHITECTURE.md`). What follows is the routing, so this README is
the single door even though the files are where the architecture puts them.

| Component | Path | Origin | Stage, measured 2026-10-21 |
|---|---|---|---|
| Candidate-card builder | [`framework/scripts/repurposing_bridge.py`](../../../../framework/scripts/repurposing_bridge.py) | `codex/drug-repurposing-bridge`, landed 2026-10-20; extended the same day | **Runs, tested, enrolled.** 8 regressions green, routed in the scripts README, in the release battery. Builds non-canonical cards from explicitly qualified local assertions: no network, no ranking, no score, and the direction is a comparison on the same target, endpoint and context. States `MATCH_FOUND` / `NO_MATCH_FOUND` / `QUERY_ERROR` / `NOT_ATTEMPTED` with coverage on an independent axis, and carries the later P4 fields as `UNKNOWN` rather than absent |
| Its design note | [`docs/repurposing_bridge_20261015.md`](../../../../docs/repurposing_bridge_20261015.md) | same branch | Documentation only |
| Clinical-trial census | [`framework/scripts/clinical_census.py`](../../../../framework/scripts/clinical_census.py) | written 2026-10-20 after establishing no access already existed | **Runs, tested, enrolled, and has been run for real.** 21 regressions green. ClinicalTrials.gov API v2, read-only, key-less, standard library only. Its output of 2026-10-20 is the census in this directory |
| Monarch / DGIdb slice | [`.claude/skills/legend-hypothesis-forge/scripts/kg_thin_slice.py`](../../../../.claude/skills/legend-hypothesis-forge/scripts/kg_thin_slice.py) | `codex/…` branch, then hardened 2026-10-20 | **Runs, tested, enrolled.** 22 regressions green. Separates genes from pathways before the DGIdb query, resolves identifiers with type and taxon, paginates for real or says it truncated, and reports `QUERY_ERROR` / `API_ERROR` / `INCOMPLETE` / `UNMATCHED` as states distinct from no result. The approved-only filter is now a choice, not a silent default |
| Evidence-bridge reference | [`.claude/skills/legend-hypothesis-forge/references/evidence_bridge.md`](../../../../.claude/skills/legend-hypothesis-forge/references/evidence_bridge.md) and its example JSON | same branch | Reference for the skill |
| Surface ranking for a figure read | [`framework/scripts/paper_packet.py`](../../../../framework/scripts/paper_packet.py) `rank` | 2026-10-21, provoked by this line of work | **Runs, tested, enrolled.** Run it before any figure read: it measures effective ppi per surface and flags a likely-vector figure rather than offering its raster |

### The module (added 2026-10-23, `PLAN-DRUGREPURPOSING-MODULE-20261022`)

**Follow-up of 2026-10-26** ([`lucas_clarke_followup_20261026/`](lucas_clarke_followup_20261026/README.md)): 341 queries, 28 cards, 28 handoff rows (adds the REPLICATE rows `Q-R-10`, `Q-R-11` from two new mechanism-map records), four E-series hand-made cards, the first measured source-coverage declaration of the join, and one ToolUniverse trial.

**Refresh, 2026-10-25:** 339 queries, 26 derived cards, 8 evidence-table abstentions; the
[current handoff](../repurposing_batch_selection_20261025_module.md) has 8 AUDIT, 16 READ and
2 REPLICATE rows, with no SELECT. READ includes evidence comparison and does not cancel
complete-read receipts. All 26 cards still abstain from drug assertions. The [weekly intervention](../weekly_write_intervention_20261025.md)
records the source-link repairs, audit limits and real adapter checks. The original module
mandate is COMPLETE; its permission-mode pause was resumed on 2026-10-23.

| Piece | Path | How to run it |
|---|---|---|
| Survey of external sources, with measured dry calls | [`tool_survey_20261022.md`](tool_survey_20261022.md) · [`tool_survey_20261022_drycalls.json`](tool_survey_20261022_drycalls.json) | read |
| One-file adapters (Open Targets, ChEMBL, PubTator 3, openFDA, Orphadata, iLINCS) | `framework/adapters/`; convention `framework/protocols/repurposing_adapter_convention.md` | `python3 framework/scripts/repurposing_adapter.py selftest --live` (offline without the flag) · `python3 framework/scripts/repurposing_adapter.py list` · `… query <name> '<json>'` · `… add <name>` · `… remove <name>` |
| Acknowledgements and licences, rendered from the adapters | [`ACKNOWLEDGEMENTS.md`](ACKNOWLEDGEMENTS.md) | `… repurposing_adapter.py acknowledgements --write` |
| The join: queries from the registries, receipted evidence table, derived cards, measure-next | [`join/`](join/) | `python3 framework/scripts/repurposing_join.py run [--axis …] [--live]` (prints what changed) |
| The feedback loop: one assignment row per card for the next batch | [`repurposing_batch_selection_20261025_module.md`](../repurposing_batch_selection_20261025_module.md) | `… repurposing_join.py handoff --date <YYYY-MM-DD> --write <file>` |
| Proof on the three live axes, both directions | [`module_proof_20261023.md`](module_proof_20261023.md) | read |

### Stage of the capability as a whole (re-measured 2026-10-23) — historical snapshot

| Roadmap step | State |
|---|---|
| P0 preflight | **done and measured** — `reconciliation_20261020.md` § 2; re-measured 2026-10-22 (`tool_survey_20261022.md`): network open, no R, Python 3.12 |
| P1 installations | **superseded by adapters** (2026-10-26: the MATRIX-sample and TxGNN items of the plan were evaluated in `p3b1/` — scores unusable until a licence is stated, TxGNN waits for retrievable predictions). Nothing is installed and nothing needs to be: six key-less services answer direct calls under a second and sit behind one file each. ToolUniverse and OptimusKG are WATCH / TRY; drugfindR and CDRPipe stay blocked (no R) |
| P2 Monarch/DGIdb hardening | **done** (`kg_thin_slice.py`) |
| P3 scientific qualification | **under way** — known roads censused, early-benefit endpoints mapped, the rescue reference bound; the pathograph's 46 edges are still untyped |
| P4 candidate cards | **done twice**: 21 hand-made cards (`cards/`, `cards_early/`, blind-audited once) and 26 derived cards (`join/cards.json`, regenerated by one command). The two sets are complementary — `module_proof_20261023.md` § 2–3 |
| P5 two-path comparison | **done as what to measure, not whom to choose** (`p5/`): all candidates non-dominated; the join adds a measured dependence per candidate |
| P6 signature reversal | **block lifted, query INCONCLUSIVE** (`gse156243/`); the iLINCS adapter gives the signature census. 2026-10-26: context stratification names the limit (one signature family fills both tails; its concentration depends on the S1 up/down pattern; the iteration-1 empty shuffled control was a hyphen-stripped-id request defect of ours, corrected in iteration 2 — `gse156243/lincs_iteration2_interpretation_20261027.md`) — `gse156243/prediction_lincs_context_stratification_20261026.md`; a second reversal route via ToolUniverse tested, narrow use — `tooluniverse_capability_test_20261026.md` |
| P7 gold-set evaluation | **not started**; no gold set exists and none was invented; 2026-10-27: a small work-quality probe of what local knowledge contributes (5 cases, 3 conditions, rubric from primary sources) is in [`knowledge_contribution_trial_20261027/`](knowledge_contribution_trial_20261027/README.md), not a gold set |
| P8 context / delegation | **not started** |
| Feedback into research | **done; refreshed 2026-10-27**: 28 rows (8 AUDIT, 16 READ, 4 REPLICATE) in `repurposing_batch_selection_20261027_module.md`; curated observations are consumed with scope, track and route as separate fields, and an unmatched row says why (`cause`); the 2026-10-23 measurement remains in the dated proof |

### Roadmap iteration 1 (2026-10-26 to 2026-10-27) — measured state (historical)

Each line links its evidence. Every decisive scientific conclusion below was checked by an actor
other than its producer (`../locator_audits/2026-10-27_*`). None is therapeutic efficacy.

| Item | Outcome | Evidence | Next step |
|---|---|---|---|
| Phase 1, module linkage | **done**: evidence scope and track/route are no longer assigned wholesale; curated observations arrive intact; target → compounds reads the DGIdb/ChEMBL/Open Targets retrievals already run (identity, action, query status, truncation); Q-R-10/Q-R-11 classified from observations, not abstract words | `join/` tests (42), `lucas_clarke_followup_20261026/regeneration_proof.md` § 6, `../locator_audits/2026-10-27_p1_curated_links_verification.md` | link a curated card to each of the 25 still `UNQUALIFIED` derived cards when one exists |
| Phase 2, LDH precedent | **Sada 2015 not lawfully acquirable** (wishlist 16, 17); stiripentol potency on LDH **unresolved**, not closed; read instead: Rico-Molina 2024 (partial) and five open papers at targeted passages | `sada_ldh_precedent_p2a_20261026.md`, audits `…PMID39769031_blind_audit/_reaudit/_reaudit2.md` | the operator's copy of Sada 2015, or a cell-free assay with the racemate and both enantiomers side by side |
| Phase 2, "PDH activity unchanged" | traced to PMID 35328751 Results 2.5 + Fig 5b only (non-significant, n unstated; "PDK" in that sentence is a PDH mislabel); neither confirmed nor refuted | `../p2b_pdh_trace_and_lactate_reconciliation_20261026.md`, `../locator_audits/2026-10-27_p2b_pdh_lactate_independent_read.md` | a PDH-specific measure (activity, phosphorylation or flux), not lactate or Seahorse alone |
| Phase 2, lactate wording | the three terms all pass the paper's 10% FDR; interaction, main effects and the simple contrast kept apart | same | none |
| Phase 3A, work-quality probe | A 22.0 / B 25.0 / C 25.5 of 29 (external only / local only / both); n = 5, one run each, same-model, rubric overlaps the cards: the C–B gap is not a finding | `knowledge_contribution_trial_20261027/`, `../locator_audits/2026-10-27_p3a_trial_verification.md` | repeat with cases the cards do not encode |
| ToolUniverse | **useful use, narrow** (L1000FWD signature search by name scan; 50 of 100 returned, no total, BRD codes only); PDK2 verdict unchanged: WATCH. Work saved (2026-10-27): none where an adapter exists; about one 70–140-line adapter avoided where none exists, so a probe, not a dependency | `tooluniverse_capability_test_20261026.md`, tool survey row 12 | re-test only on a capability the adapters lack |
| TxGNN | **reasoned wait**: no retrievable per-disease predictions (txgnn.org 503), checkpoints are evaluation splits, Python 3.8 + DGL 0.5.2, no GPU | `p3b1/txgnn_matrix_outcomes_20261026.md`, `../locator_audits/2026-10-27_p3b1_txgnn_matrix_verification.md` | reopen if per-disease predictions or a `full_graph` model become retrievable |
| Every Cure MATRIX | **inconclusive trial, scores table only**: no licence stated for the scores; the WOREE ordering matches sibling DEE nodes (neighbourhood-driven), no WWOX-specific signal shown; scores are predictions, not probabilities | same | reopen when a licence for the scores is stated |
| LINCS / SigCom / iLINCS | **inconclusive, limit named (iteration 2, independently verified 2026-10-27)**: one signature family fills both tails of the S1 ranking (61 and 59 of 100); with the up/down pattern destroyed (shuffled direction) or the gene content matched (random sets), the family falls to 0 to 3.5 percent, so its concentration depends on the S1 up/down pattern and the content-match reading is not supported by the matched controls; it is not a reversal list (both tails); 33 of 76 distinct top reversers (43 percent) are frequent hitters, and a within-knockout split of the same libraries reaches the same top score (-16.3 against -16.65), so a score is not specificity. The iteration-1 "unexplained empty shuffled control" was our own request defect (hyphen-stripped entity ids), not a service outcome; the 50-signature cap belongs to the L1000FWD endpoint (direct call: same 50), not to the wrapper. 129 of 134 BRD codes resolve to a structure (97 with a compound name, 32 structure-only). No WWOX hypothesis and no counter-evidence added; a KO signature is not a rescue signature | `gse156243/lincs_iteration2_interpretation_20261027.md`, `../locator_audits/2026-10-27_lincs_it2_independent_verification.md`, `gse156243/prediction_lincs_context_stratification_20261026.md` | offline: the GSE92742 level 5 signatures (several GB, not downloaded) for a local permutation-null of S1; a second independent genotype contrast |
| Daily scout | **operative**: `framework/scripts/scout_daily.py`, user crontab `20 5 * * *` (05:20 UTC, the only scheduler); silent when nothing changes; report `~/.local/state/legend/scout_daily.json`. 2026-10-27: probes now observe the resource that matters (data card for the MATRIX scores' licence, explorer URL status for TxGNN, latest commit for repositories without releases; availability changes are labelled as such) and a small rotating external search over WWOX gap themes was added (first real search: three opportunities examined, none adopted — decisions in the capability scout log) | `framework/scripts/test_scout_daily.py`, capability scout log | `harness_session_start.py --actor <id>` now prints the radar line (last run, errors, items to examine, pending entries) for plan, junior-harness, the Orchestrator, the integrator and the Scientists; a session lands pending entries with `--append-log` on a task branch |
| Radar state (2026-10-27, it3) | 20 probes, all baselined (ChEMBL API+FTP, DGIdb data, openFDA NDC date, Open Targets, Every Cure drug list / kg-nodes / kg-edges / scores / code judged separately, SigCom library count, GEO LINCS count, WWOX PubMed); first cron run of the new probes 2026-10-28 05:20 UTC. WATCH: Claude Science connectors, Dryad NMD repurposing list, IxIDN/ORDON, ToolUniverse, TxGNN (reasoned wait, condition unchanged). TRIAL (only if a card needs it): PubChem / BindingDB direct adapters. Read the line with `scout_daily.py --status` | capability scout log, entry 'Radar iteration 3' | a probe error is not 'no change' |

### Roadmap iteration 19 (2026-11-02) — measured state, CURRENT, task `ORCH-ROADMAP-IT19-20261102`

Non-canonical research material; not medical advice; no efficacy claim. IT19 added no compound activity in a WWOX system and no biological result. Diagnosis of IT18's open points: [`continuity_it19_20261102`](continuity_it19_20261102/README.md).

**Continuity (P1).** The ten `UNKNOWN` checks of IT18 had two verified causes (no `MANDATE_BOUND` line at the start; the later line sat in a narration message absent from the transcript). The sessions died at 23:11 on 2026-11-01 because the kernel OOM-killed the desktop service that hosts them, after a trial job overshot a post-hoc memory threshold; there was no host reboot. Fixes: binding verification in the Standing method, the watch logs why a revival failed, `UNKNOWN` explains itself, a kernel-enforced per-job cap (P4). **Not observed:** a resume after a stop: `claude --bg` refuses without CLI workspace trust of the directory (reproduced), a one-time operator step. Observed: correct classification of this mandate, and an in-session self-check that delivered a RESUME to this live idle session (the running-subagent guard applied).

**DrugCentral and `_http` (P2, P8).** Corrupt gzip and non-UTF-8 bodies used to raise or, for JSON, parse with U+FFFD; both now return a queryable error (adapter suite 71, then 76 tests), verified independently. No existing cache held U+FFFD.

**Radar (P7).** Reopen questions waited a median 24 days (max 61) and 11 roadmap questions were never asked in 90 days, because repeats of heavier questions crowd out first asks; one constant (a never-asked question counts 90 days) gives median 21, max 30, none starved. [`radar_it19_p7_20261102`](radar_it19_p7_20261102/README.md).

**Matching reference (P5).** [`matching_it19_p5_20261102`](matching_it19_p5_20261102/README.md): a rule-selected set of 32 unresolved pairs (25 compounds, 12 strata) went from 0 to 17 determinate references (8 independent of the module's sources), over the IT18 directed universe 8 to 25 of 76 and EVAL directed 2 to 13 of 33; no disagreement found on any path (12 to 15 scoreable assertions, Wilson lower bounds 0.76 to 0.80); no superiority claim, none excluded; retrospective, built by the actor who had read the IT18 labels. Active-path defect fixed: a group-level ChEMBL action was expanded to all components (a 26-component calcium-channel group gave CACNA1G/H/I a blocker direction); the module now abstains when fewer than half of a group record's components are module targets (3 regressions). Effect on 32 pairs: 3 unsupported directions removed (terodiline, suloctidil, phloroglucinol), 1 correct direction lost (bepridil/T-type, reference determinate compatible): the named gap is a sourced per-compound override that a group abstention could defer to. Also found: apimostinel and rapastinel were excluded as "partial agonists" while a 2025 review defines the stinels as NMDAR positive allosteric modulators. 13 abstract-only receipts.

**Resources (P4).** `systemd-run --user --scope -p MemoryMax=… -p MemorySwapMax=0` enforces a per-job cap in the kernel (tested on a harmless load; exit 137 plus `oom-kill` for that scope only). BioPathNet stays WATCH; its driver was recovered verbatim from the run transcript (outside git; digests recorded).

**Dashboard (P3).** The workflow now also runs on a push that changes the package and tries to enable Pages; the run's verify job passed and the deploy job failed because the workflow token cannot create a Pages site. The one residual operation is Settings, Pages, Source = GitHub Actions.

### Roadmap iteration 18 (2026-11-01) — measured state, (previous state), task `ORCH-ROADMAP-IT18-20261101`

Non-canonical research material; not medical advice; no efficacy claim. IT18 added no compound activity in a WWOX system and no biological result. Diagnosis and questions: [`diagnosis_it18_20261101`](diagnosis_it18_20261101/README.md).

**Radar (P1).** Open reopen conditions are kept as tables, not prose, and the radar read none: the plan had 0 reopen questions on the real repository; it now has 25 (`parse_reopen_table`, one `ls-tree`, blob-cached). Queries now name the technical objects of the question. Blind rating by another actor of 117 hits on 10 declared questions: partly pertinent 12 of 66 (new) versus 0 of 71 (old); "pertinent" and "usable" 0 in both arms; titles only, one rater; noise about 40 percent in both. See [`radar_it18_p1_20261101`](radar_it18_p1_20261101/README.md).

**Matching, need context versus target-only (P4).** Retrospective, pre-registered, answers locked before the reference was read ([`matching_it18_p4_20261101`](matching_it18_p4_20261101/README.md); independently verified). The reference (GtoPdb) covers 2 of 33 EVAL directed rows (93.9 percent have no counterpart; a subunit-aware join did not raise it: the source lacks the compounds). Result: **no advantage of the contextual path over target-only search measured, and none excluded** (2/2, interval 0.34 to 1.00, below the 40-row floor). The WWOX direction equals the target prior on all 76 directed rows, so the measured WWOX contribution to accuracy there is zero. Separately, on the uncertain needs the contextual path declines to assign a direction to 128 rows an external prior would direct, each with the need's counter-evidence: an information effect the reference cannot score. One IPOTESI (terodiline, two mechanisms in two needs) is documented with its counter-evidence and not promoted.

**Capability (P3).** DrugCentral as a third direction source with its origin kept ([`capability_it18_p3_20261101`](capability_it18_p3_20261101/README.md); verified): 511 of 656 pairs have a label-, literature- or KEGG-origin direction, agreement 502 of 504, 292 of 293 on pairs GtoPdb lacks; but only 1 (2 with an exact-key join) of 76 directed units gain an independent direction. Adopted for direction checking only (`framework/adapters/drugcentral.py`); ToolUniverse discarded for this capability (480 MB, older copy, loses the origin field).

**Catalogue funnel and discordances (P2).** [`catalogue_funnel_it18_p2_20261101`](catalogue_funnel_it18_p2_20261101/README.md) (verified): 44,211 records, 16,475 identity-reconciled families, 3,756 usable by the matching method, 21 in a card or unit, 4 ranking hypotheses (40 family-need pairs); units differ per step and are never summed. Of the six IT17 discordances none reaches a card or match; alfuzosin's ChEMBL AGONIST (contradicted by the label ChEMBL cites) is excluded by a sourced rule, the others stay as they are (repinotan: the module was right; bromocriptine and pralidoxime: context-dependent).

**Consumers (P5).** The ranking no longer prints "one source paper" when no source PMID resolves (U20 now shows two papers, U15 "not computable"); resolved PMIDs for the vigabatrin and A51 cards; the unlocated Chong 2023 assertion is flagged. No score, group or order moved. Ranking, coverage, full view and shareable package regenerated.

**Second wave (integrations of 2026-11-01/02).** *PROTON* ([`proton_it18_20261101`](proton_it18_20261101/README.md); verified): released embeddings and decoder run on CPU in 9 s and reproduce the paper's published bipolar ranks; WWOX is a node with no drug edge, WOREE (DEE28) a node with one edge to WWOX; PROTON's top-5 additions for the directed-need genes have 0 of 61 ChEMBL activity records (neighbourhood baseline 0 of 56), scores are saturated (33 distinct drugs in 225 slots), WOREE's ranking is not specific (Spearman 0.97 with its siblings), the graph is undirected and built from adult-brain atlases: **discard for the current question**, reopen conditions recorded. *BioPathNet* ([`biopathnet_it18_20261101`](biopathnet_it18_20261101/README.md); not independently verified): only a gene-to-pathway model is released, no drug model; prediction ran on CPU (29 s per query) but the explanation step needed 11.3 GB and was stopped at the pre-registered 8 GB limit, so no explanation was obtained: **WATCH**. *Controls on the P4 comparison* ([`controls_it18_20261101`](matching_it18_p4_20261101/controls_it18_20261101/README.md); verified): the contextual path picks no more popular compounds than target-only (median percentile 79.5 for both), 4 of the 76 directed rows are compounds the needs were written from (leakage), 14 of 55 compatible rows are antiepileptics; the WWOX contribution on directed needs stays zero. OREVID TRIAL: adopt-limited (the controls, as code; no data import); the npj benchmark does not fit the task (no known-treatment row for WWOX-DEE) and confirms the P4 baselines; MATRIX unchanged; TxGemma WAIT. Scouting of seven further candidates: [`scout_it18_20261101`](scout_it18_20261101/README.md).

**Dashboard.** The operator authorised publication of the shareable view and its updates while free (recorded in `continuity_proof_it17_20261101/operator_request_single_act_it17.md` and `view/DEPLOY.md` section 9); the workflow from the verified patch is on `main` and the content audit passes. Pages could not be enabled from this environment (no GitHub CLI and no credential available to the session), so the site is not yet served: the residual operation is Settings, Pages, Source = GitHub Actions, then "Run workflow".

Observed over time: the first scheduled radar run after landing (2026-11-02 05:20 UTC, code at `b193f1a4`) derived 68 questions of which 37 from reopen tables, asked 3 (two diagnosis rows and the open slot; reopen questions weigh 2 and wait behind weight-3 rows) and logged one ChEMBL HTTP 500 probe error. The sealed IT17 freeze has no post-freeze outcome; the radar's tables-based questions and the object-named queries have run in tests and once in a bounded comparison, not over days. Not done: the site is not online (reserved operator act).

### Roadmap iteration 17 (2026-11-01) — measured state, (previous state), task `ORCH-ROADMAP-IT17-20261101`

Non-canonical research material; not medical advice; no efficacy claim. IT17 added no compound activity in a WWOX system and no biological result.

**IT16 reconciled (P0).** CI of IT16 head `3e167e25`: success (run 41325499562, 16:16:43Z to 16:44:45Z). The IT16 record carries addenda for P5.2 and P9; the first-battery failures were derived surfaces left stale after a new receipt, and `candidate_tree_freshness.py --base` reproduces exactly those three, so the Standing method now says to run it before freezing a candidate.

**Cache and extracts (P1).** One validator serves read and write in `_http.make_fetch`; an invalid entry is a miss, kept as `.discarded[.n]`, counted and listed. `public_extract` no longer rewrites notices: an address-bearing text is refused and stays local, represented by `reference_record`; obfuscated address forms are refused too. Fresh-context verifier: integrate, follow-ups applied.

**Radar from priorities (P2).** `scout_daily.py` derives its questions at the remote-main SHA from the diagnosis, roadmap, work order, open task steps, README next-steps and WATCH conditions (blob-cached, no model calls), shows priority to source to decision, stops asking about finished work, flags provisional plans, explores one level of a discovered team (bounded) and caps a prolific owner. One real run (59 requests) reached one traced decision (DISCARD). Known gaps: lexical queries stay noisy; WATCH-with-reopen yields no live question yet; weekly cycle only tested with injected clocks, not observed over weeks; the cron uses the code only after landing.

**Evaluation (P3).** [`evaluation_it17_p3_20261101/`](evaluation_it17_p3_20261101/README.md): the IT16 analysis is descriptive; the 2026-10-29 freeze was exact only for the 8 selected unit ids. A sealed freeze (2026-11-01T16:54:06Z, `3e167e25`, `FREEZE.sha256`) and outcome semantics (tested is not effect) now exist; nothing is scored prospectively yet. Measured now: the stored ChEMBL direction field agrees with GtoPdb in 923/926 determinate pairs (B0 0.762, B1 0.866): technical correctness of imported curation only, not matching, hypothesis generation, prediction or benefit.

**Continuity (P4).** [`continuity_proof_it17_20261101/`](continuity_proof_it17_20261101/RECONCILIATION.md): fresh actor, checkpoint in the record, a different actor resumed from the record, fresh verifier, reconciliation, next package chosen and executed, no operator prompt between steps (one session; the Stop hook is not installed). The router now links the Standing method. Publication readiness: URL 404, Pages off, workflow absent; checker for the post-publication conditions with 17 offline tests and the single-act request are ready; the site is not online.

### Roadmap iteration 16 (2026-11-01) — measured state, (previous state), task `ORCH-ROADMAP-IT16-20261101`

Non-canonical research material; not medical advice; no efficacy claim. IT16 added no compound activity in a WWOX system and no new candidate. Diagnosis: [`diagnosis_it16_20261101/`](diagnosis_it16_20261101/README.md).

**Graded comparisons (P1.1).** `selectivity_p6.py` now limits a comparison whose decisive conditions are unreported in every description (holding voltage; agonist concentration on ligand-gated targets; stimulus for flux assays; ATP concentration for kinase assays), keeps the observation and the ratio, and names the missing field; "no difference found in the fields available" is no longer read as "equivalent". A document marked review/compilation is not one origin. Effect: Q-A INTERPRETABLE 492 to 0, Q-B 3 to 0, the same-document table 3 to 2. Verified by a fresh-context verifier (15 of 15 sampled "not reported" claims true; its follow-up fixes applied). Known limits stay in the grading notes of the three READMEs.

**Receipt (P1.2).** PMID 42941930 now has `FTR-20261101-42941930-01` (complete read, work manifest with 19 locators); classification unchanged (external methodological precedent, not WWOX), no promotion. The re-read qualified section 4 of the IT15 radar package (PC capacity bars above control in all five exposures).

**Predictive path (P2).** [`predictive_it16_p2_20261101/`](predictive_it16_p2_20261101/README.md): the intervention selection cannot be scored on prediction (0 independent outcomes after the 2026-10-29 freeze; at least 5 needed); on the one measurable part it equals the trivial baseline "list what was already tested in a WWOX system" on 7 of 8 places. A frozen scorer waits for outcomes. Verified by a fresh-context verifier.

**Catalogue and sources (P3).** [`catalogue_resilience_it16_p3_20261101/`](catalogue_resilience_it16_p3_20261101/README.md): response cache and bounded retry, coverage states distinct from "no result", salt/parent kept apart, 186 missing assay contexts recovered; the ChEMBL offline dump stays WATCH (5.76 GB; the failures were a window). Queue reconciliation over the research reports would move 6 of 34 values to MENTIONED_ONLY (measured, not wired in).

**Artefacts and tools (P4).** The release runner separates executed / skips / zero tests / startup error / failed; `_http.keep_original` and `public_extract` keep originals local with digests and publish clean extracts; `vfetch_activities.py` became a reusable tool; two historical scripts that emptied tracked tables on `--help` were guarded.

**Guidance and autonomy (P5).** Reusable method now lives in `framework/protocols/repurposing_adapter_convention.md` and the "Standing method" section of `roadmap_current.md`; the Orchestrator and Scientist contracts and the Scientist brief link to it (test `StandingMethodIsReachable`).

**Radar (P6).** `scout_daily.py`: remote-main context with freshness limit, three channels (GitHub, Hugging Face, Nature) with error / no_news / delta, rotating priority questions, followed list 6/18/3, version and claim labels, traceability, briefing with one next step. 35 tests and one bounded real run. Only planned: the weekly follow cycle over several weeks and real traced decisions.

**Dashboard (P7).** The shareable edition now shows the ten deepened cases with own-text fields only (precedent and pharmacology withheld); small screens measured in Chromium; publication remains one reserved act ([`view/DEPLOY.md`](view/DEPLOY.md) section 12). The site is not online.

### Roadmap iteration 15 (2026-11-01) — measured state, (previous state), task `ORCH-ROADMAP-IT15-20261101`

Non-canonical research material; not medical advice; no efficacy claim. IT15 added no compound activity in a WWOX system. Packages: [`pharmacology_compare_it15_p2_20261101/`](pharmacology_compare_it15_p2_20261101/README.md), [`target_first_it15_qa_nmdar_20261101/`](target_first_it15_qa_nmdar_20261101/README.md) with [`verify_it15_qa_20261101/`](verify_it15_qa_20261101/README.md), [`target_first_it15_qb_gsk3_20261101/`](target_first_it15_qb_gsk3_20261101/README.md) with [`verify_it15_qb_20261101/`](verify_it15_qb_20261101/README.md), [`radar_p4_it15_20261101/`](radar_p4_it15_20261101/README.md), [`scout_it15_p5_20261101/`](scout_it15_p5_20261101/README.md), [`wwox_contribution_it15_p6_20261101/`](wwox_contribution_it15_p6_20261101/README.md), [`review_it15_20261101/`](review_it15_20261101/README.md).

**Corrections to active consumers (P1).** The module intro now points to the one iteration section marked CURRENT instead of naming an iteration. The stale potentiation value was replaced at source in the IT14 pharmacology tables. Six experimental conditions were re-weighed (section 12 of the IT14 pharmacology README): the locus of the inhibitory loss and the subtype dispute decide how a result is attributed, not whether a class-level arm can be run; input resistance and the firing-current curve are reported, not excluded, when the expected action changes them; an effect in wild type qualifies WWOX specificity and not partial benefit; miniature IPSCs in TTX are the locus readout, the same-cell triad is not.

**Comparable pharmacology (P2).** `selectivity_p6.py` grades every same-document comparison (INTERPRETABLE, LIMITED, NOT_DETERMINABLE, PANEL_NOT_SELECTIVITY), keeps every value (median, range), lists censored and valueless rows apart, and offers no ratio when a group cannot be compared (not attributable, a panel, or differing techniques, cell systems or stimulus); other LIMITED ratios carry their reason. Two defects found in the grader during the iteration were fixed with regressions (an isoform pair read as a complex; the technique vocabulary). Capability shown: computational, on four real contrasting cases; no biological claim.

**Systematic search (P3).** Queue reconciliation is derived at run time (`reconciliation`, `assessed_in`, `mentioned_in` in `deepening_queue.tsv`). Q-A (partial benefit, NMDAR contribution) and Q-B (broader compensation, GSK3 de-repression) were pre-registered before extraction, searched target-first (ChEMBL; perimeter, truncations and failures logged), and independently verified; the verifications changed both packages. Result: no compound is supported. Q-A keeps a probe-level hypothesis (GluN2B-sensitive share of the slice NMDAR current, to be measured, with stated controls). Q-B is a partial abstention with one tool experiment. Ten cases are laid side by side in the view (section "Casi approfonditi a confronto", full edition only) with a level that says what kind of support exists.

**Signals and scouting (P4, P5).** PMID 42941930 is an SH-SY5Y respiratory-inhibitor study, open access, not a WWOX model; closed as context. No data-conditioned trigger changed. ToolUniverse v1.5.8 touches protein design and labels, not the gaps found; KEEP as optional isolated tool. A ChEMBL offline dump is WATCH (the REST service answered HTTP 500 repeatedly).

**WWOX contribution (P6).** Measured as counts and as errors avoided or caught; predictive accuracy and benefit are not measured (no independent outcomes exist).

**Ranking and view.** See `ranking_it8_p9_20261029/README.md` section 18: 0 group moves (order digest unchanged), two new uncarded items, denominators separated and derived. Web view: prepared, not published.

### Roadmap iteration 14 (2026-11-01) — measured state, (previous state), task `ORCH-ROADMAP-IT14`

Non-canonical research material; not medical advice; no efficacy claim. IT14 added no compound activity in a WWOX system. Packages: [`gse158684_identity_it14_p1a_20261101/`](gse158684_identity_it14_p1a_20261101/README.md), [`gse158684_verify_it14_p1b_20261101/`](gse158684_verify_it14_p1b_20261101/README.md), [`function_pharm_it14_p3_20261101/`](function_pharm_it14_p3_20261101/README.md) with its verification [`function_pharm_verify_it14_p3v_20261101/`](function_pharm_verify_it14_p3v_20261101/README.md), [`glia_maturation_it14_p4_20261101/`](glia_maturation_it14_p4_20261101/README.md), [`matching_it14_p5_20261101/`](matching_it14_p5_20261101/README.md), [`scout_it14_p6_20261101/`](scout_it14_p6_20261101/README.md), [`bench_followup_it13b_20261031/`](bench_followup_it13b_20261031/README.md).

**GSE158684 (P1).** The deposit permits one description: one Cell Ranger-called pool per genotype (3182 and 2920 hippocampal nuclei, P17) for the contrast Synapsin-Cre neuronal Wwox deletion against a Cre-only control; it forbids any statistic across animals or libraries and the words 'same animals' for bulk and snRNA (only the same genetic contrast is stated). The raw reads are not public (SRA status `hup`), so per-library identity is not recoverable. An independent recompute confirmed the totals and the undecidability of PV composition, **not** the PV-A counts or the PV-B ratio 0.80; the oligodendrocyte-class deficit holds in direction under every rule but its fractions are rule-dependent; the ambiguity-flag asymmetry is created by a panel that includes Mbp and Plp1; the fall of Wwox in glial nuclei is not explained by a neuron-restricted deletion and its cause is unresolved (trigger NP3A5).

**Protocols (P2).** Bench sheets A and B corrected: five kinds of benefit kept apart, none a condition for another; exposure state declared per arm (an AAV transgene keeps being expressed, so persistence while it is expressed is not memory); controls against toxicity, cell loss and generalised suppression for any reduction of firing; a mutant WWOX arm is not necessarily inactive; a wild-type + WWOX effect limits attribution without cancelling the knockout result; units kept apart; no numerosity fixed.

**Function-first pharmacology (P3).** The method is function -> target -> action -> compound with direct pharmacology, not the network. Question chosen before any compound search: fast GABA-A inhibition in the neuron-deleted neocortical slice, because the heterozygote shares the input-resistance change of the knockout and is intermediate in resting potential (the 1.9 mV heterozygote-versus-knockout gap was not tested) yet bursts in 4 of 23 slices against 36 of 42, so a graded intrinsic change alone does not account for the difference in bursting unless a threshold effect is invoked, and the largest stated knockout-specific effect is the sIPSC loss (about -52 percent). **No compound is supported as a candidate.** One probe-level hypothesis (a benzodiazepine-site potentiator compensating a measured inhibitory loss during exposure) is conditional on a measurement that has not been made (receptor-limited versus release-limited locus) and on a subtype-selectivity dispute among three primary papers; the Kv7 proposal of IT13 is demoted to the counter-hypothesis arm. An independent verification corrected the first report on four points (a 'selectivity gap' that did not exist, the 'only knockout-specific deficit', the 'heterozygote near wild type' convention, power assumptions).

**Glia (P4).** Restricted: the developmental myelin deficit is real beyond transcripts but follows neuron-restricted deletion and is restored by neuronal add-back while oligodendrocytes stay WWOX-null, so it is secondary to the neuron for development; a primary oligodendroglial role appears only under challenge in an unreviewed same-laboratory preprint; no myelin-directed compound entered.

**Capability (P5, P6).** A join, not a source, limited the work: the ChEMBL adapter now returns the gene symbols of the targets of activity rows and flags targets without a gene (306 of 437 rows for five declared compounds now carry symbols directly, against none before; 11 of 15 declared genes reached). Eight external resources tried by P6 added no relation, action or potency; DrugCentral stays WATCH.

**Ranking and view.** See `ranking_it8_p9_20261029/README.md` section 17: 0 group moves, one new uncarded item, denominators separated. Web view: prepared, not published.

### Roadmap iteration 13 (2026-10-31) — measured state, (previous state), task `ORCH-ROADMAP-IT13`

Non-canonical research material; not medical advice; no efficacy claim. IT13 added no compound activity in a WWOX system. Packages: [`ack1_it13_mahajan_20261031/`](ack1_it13_mahajan_20261031/README.md), [`ack1_probes_it13_p15_20261031/`](ack1_probes_it13_p15_20261031/README.md), [`functional_it13_p3a_20261031/`](functional_it13_p3a_20261031/README.md) (with its independent verification in `verify_it13_p3a_20261031/`), [`recoverable_it13_p3b_20261031/`](recoverable_it13_p3b_20261031/README.md) (verification note inside), [`cards_early_it13_p22_20261031/`](cards_early_it13_p22_20261031/README.md).

**Mahajan 2005 at the original.** Receipt `FTR-20261031-16288044-01` (complete read; Figs 1-8 inspected; supplement unavailable; locators are rendered-page attestations because the PDF text layer carries control characters). Supported: phosphorylation and polyubiquitination in overexpressed non-neural cells with an engineered activated kinase; Tyr287 the predominant, not the only, site by pTyr signal. Not shown: Y287F resistance to ubiquitination or degradation, an activated-ACK1-free arm in the chase, a level rescue by a proteasome inhibitor, any ACK1 inhibitor measured against WWOX, anything neural or in Q230P/G372R. N12 and trigger R3 reconciled; priority unchanged.

**Probes (P1.5).** (R)-9b has one published kinase panel (34 kinases at one dose; JAK2/TYK2 and six others above 80 percent; Aurora kinases not on it); the 2022 ACK1-CSK paper does not mention WWOX; the 2024 Aurora B report was read at abstract level only; no paper measures WWOX after pharmacological ACK1 inhibition. A probe is not proof of ACK1 dependence.

**Small corrections (P2).** The two human deposits keep separate origin keys, the shared derivation is counted once and said so (counts and the sensitivity table unchanged); seven (not eight) early cards were regenerated through the bridge and their checker passes (it had caught a stale digest on EB-VGB-01); zygosity wording of the SCAR12 variant (two siblings, each homozygous for one variant); an absolute 'protein absent' premise reworded in A02.

**Functional questions (P3).** Main (P3a, Q4 excitation/inhibition): the question as posed has no public numeric endpoint; the narrower answerable one is the P17 mouse deletion transcriptomes (transcript level only; independently recomputed with corrections): Pvalb lower 4 of 4 (beyond the hippocampal control-line background of at most 0.18 log2; the cortex deposit has no second control and its contrast is not animal-separated; fewer PV cells, less Pvalb per cell and delayed maturation are not separated, and myelin transcripts are down in the same animals; the nucleus-level deposit read later the same evening is undecidable at one pooled library per genotype, with the larger shift in oligodendrocyte-lineage composition: `snrna_it13b_pv_20261031/`), Npy higher in sign 4 of 4 but beyond background only in one contrast, NKCC1:KCC2 not raised in the three hippocampal contrasts (cortex +0.20 log2), T-type and GIRK transcripts inside the background. Decision: ethosuximide's T-type attribution is not supported; the bumetanide premise has no transcript support; a Kv7 opener is an ex vivo probe proposal; the signed-network generator does not fit synaptic and channel biology. Alternative (P3b): the only post-onset human recovery (week-10 neuron-promoter add-back; firing and layer markers; PMID 42397075) has no wild-type + WWOX arm and no mutant-WWOX arm, n and unit partly unclear, no compound arm: no candidate advanced; a discriminating organoid protocol is specified.

**Ranking and view.** See `ranking_it8_p9_20261029/README.md` section 16: 0 group moves; 3 new uncarded items; denominators separated. Web view: prepared, not published (see `ops_it11_p5_20261031/operator_request_publish_view_it11.md`).

### Roadmap iteration 12 (2026-10-31) — measured state, (previous state), task `ORCH-ROADMAP-IT12`

Non-canonical research material; not medical advice; no efficacy claim. IT12 added no compound activity in a WWOX system. Packages: [`product_it12_p1a_20261031/`](product_it12_p1a_20261031/README.md), [`modifiers_it12_p1b_20261031/`](modifiers_it12_p1b_20261031/README.md), [`figure_audit_it12_p22_20261031/`](figure_audit_it12_p22_20261031/README.md), [`p47t_it12_20261031/`](p47t_it12_20261031/README.md), integrated by IT12 P6. Numbers below are taken from the package READMEs and tables.

**Residual WWOX product (P1-main).** 17 models were censused. No neural WWOX model has a confirmed variant protein: wild-type cells and AAV add-back show a band; the SCAR12 G372R line shows a faint band (0.1 to 0.3 of an unrelated wild type, one membrane, loading control HSP90) that on a second blot (loading control GAPDH) is similar to the knockout lanes; the WOREE lines show none. The carried datum S004 is corrected: the two SCAR12 individuals are siblings with ONE allele (c.1114G>C p.Gly372Arg), not a missense class. For the lde/lde rat the antibody dependence of the "null" call is the authors' hypothesis, and the Q230P fibroblast blot has a knockout negative control but no healthy fibroblast control and no heterozygote lane. Conclusion: no model has a protein level shown above the assay floor; the substrate is UNCONFIRMED, not excluded. N12 (ACK1) priority is not raised and its scope is narrower; G372R is the one model to retest first after gate G0; new trigger R9.

**Figure audit (P2.2).** Of 28 unverifiable figure triples, 8 were re-read at the image: 6 SUPPORTED, 1 WRONG on one clause, 1 OVERSTATED; 20 stay open. The wrong clause (PMID 37275776 Fig 7B) concerns ethosuximide: GIRK2 homomers activated by Gbeta-gamma are half-maximally inhibited at about 0.03 to 0.06 millimolar, 4 to 8 times below the shaded therapeutic band (about 0.25 to 0.9 millimolar), and the brain-predominant GIRK1/2 plus Gbeta-gamma channel at about 0.4 to 1 millimolar, inside it. **Corrected 2026-11-25 (ADV-279):** the 0.4 to 1 millimolar figure merged the K78R patient-variant condition (about 0.55) with the wild type; the paper's supplementary fit table gives about 1.2 millimolar for GIRK1/2 with wild-type Gbeta-gamma, above the band (partial block about 25 to 45 percent across it), and about 0.055 for the GIRK2 homomer. An oocyte datum, not a WWOX mechanism; the T-type attribution of the mouse result cannot be assumed and the result is not to be carried to apinocaltamide as T-type evidence. Caveats added to U17 and U25 and to the early card EB-ETX-01; no group moved. The ledger statement DL-MECH-170 stays a proposal (BATCH_COMMIT).

**Genetic modifiers (P1-alt).** GSE298081 (one WWOX-null HAP1 clone, no replicate or rescue arm, no fitness phenotype of WWOX loss, WWOX never mentioned in the paper; 88 calls) is closed as an association table only. Listed, not developed: PDHA1, CS, LIPT1, NDUFAF1 positive; SLC2A1, HK2 negative. Applied as a low-weight counter-evidence note on E03, a caution on E04 and a sign-compatible-only note on K01; four reopenable searches (NP1B1 to NP1B4). The IT11 WATCH is closed. Three candidacies were qualified, none advanced.

**P47T knock-in brain (P2-P47T).** All hallmark bars are positive (NES HYPOXIA 2.01, 1.53, 1.50 and GLYCOLYSIS 1.48, 1.27, 1.36 in hippocampus, cortex, PFC), but the organoid's selective hypoxia pattern is not reproduced: the six-gene selective set changes by +0.22, +0.11, -0.07 and +0.19 log2 (exact p 0.32, 0.70, 0.67, 0.057 in hippocampus, cortex, PFC, cerebellum), independently recomputed from the counts; the shift is broad and led by glycolytic enzyme transcripts; the Adm rise and the activity-regulated programme are carried by two animals (M6, F8), and "seizure or activity" is an inference. The authors' hippocampal differential-expression sheet does not follow the deposit (cause unverifiable); the GSEA re-run is the producer's only. K01 is narrowed into three separate hypotheses (organoid state, activity, composition) without strengthening and without changing step 0 or arms A to C; L01 unchanged (a composition-confounded datum added).

**Ranking.** Denominators recomputed: 69 entries, 37 ranked, EVALUATED AND ORDERABLE 16, WEAK PERTINENCE OR COUNTER-EVIDENCE 5, STILL INSUFFICIENTLY EVALUATED 16, EXCLUDED 32 (unchanged: no new entry, no group moved; the order digest is unchanged). Reason classes per unit are in `ranking_it8_p9_20261029/changes.tsv` (section 15 of its README).

### Roadmap iteration 11 (2026-10-31) — measured state, (previous state), task `ORCH-ROADMAP-IT11`

Non-canonical research material; not medical advice; no efficacy claim. The five phenotype leads and PLK1 are development inputs, not independent validation; IT10 showed no new compound activity in a WWOX system. Packages: [`coverage_it11_p21_20261031/`](coverage_it11_p21_20261031/README.md), [`question_it11_p22_20261031/`](question_it11_p22_20261031/README.md), [`nrf2_it11_p23_20261031/`](nrf2_it11_p23_20261031/README.md), [`ack1_it11_p24_20261031/`](ack1_it11_p24_20261031/README.md), integrated by IT11 P4. The complementary-logic status is added by the orchestrator.

**Engine explanations (P2.1) and a correction about lithium.** The graph did not return the five phenotype molecules for reasons of representation, not of biology: ethosuximide and vigabatrin cannot be scored (their targets are sink nodes or absent from the network), A51 has no catalogue identity, d-APV is returned only as a direct hit on one transcript, and lithium **is** a seed-specific Q6 `mimics` hit (rank 67 to 70 of 232), which IT10 missed by reading a truncated list (corrected, with the IT10 label and test). That hit concerns MYC expression in a human seed, not the seizure readout, and is not support for lithium. 7.9 percent of usable families (1,050 of 13,308) are seed-specific somewhere, so 0 or 1 of 5 is within chance; 5,063 of 13,308 usable families (38 percent) can never receive an indirect score. Leads are coverage controls, not ranking controls.

**Q6 reframed (P2.2, card M01).** The question became "driver, marker or consequence of the MYC rise in radial glia, and which compartment a lever could reach". No candidate is strengthened: that rests on the non-selectivity of A51 and on design gaps (no wild-type-plus-compound arm, supplement unavailable), not on a contradicting result; the authors read the A51 result as MYC-driven impairment of differentiation. SCAR12 shows MYC elevation without the composition phenotype, neuron-stage add-back restores layer markers without changing radial glia, and MYC-family dose is two-sided. New names carried 4 (palbociclib, abemaciclib, simvastatin, Omomyc), new hypotheses on known compounds 2 (lithium window risk flag, sulfopin), the 192 engine rows of Q6 are one evidence origin. Verifier corrections are in the package README section 11.

**NRF2 narrowed (P2.3).** The organoid numbers were verified from the deposit (0 mismatches against the IT10 counts), but the 4 v 2 contrast rests on a post hoc exclusion and stays descriptive; the P47T cerebellar n 6 v 6 is qPCR only and the best-supported cytokine signal there is TNF, the one NRF2 activation is predicted not to change. Twelve corrections were applied to card L01 and two needs: dimethyl and monomethyl fumarate are separate compounds and "two chemotypes" is withdrawn (omaveloxolone and dimethyl fumarate are both electrophiles), NFE2L2 loss is the dependence control, omaveloxolone has a concentration window, TNF is a discriminator.

**ACK1 narrowed (P2.4).** The N12 datum is one HCC line, one construct, steady state; dasatinib is not ACK1-selective and bosutinib is not an independent chemotype; AIM-100 and (R)-9b are resolved to structure; R1 stays the gate; trigger R8 added.

**Integration (P4).** Card M01 (U63, group G4b by the existing rule, F3), U64 to U66, 4 new entries, 0 group moves; 69 entries, 37 ranked, EXCLUDED 32, ORDERABLE 16; 42 inputs-changed rows with reason classes (`ranking_it8_p9_20261029/changes.tsv`, README section 14). 30 cards (was 29), pertinence rows +11, identity declarations +3.

**Engine coherence (P1).** The shown chain is one walk; the score is a signed sum over seeds and walks. The signed walk sum equals the influence used by the score (tested at both levels, filter on and off); 51 of the 375 opposes/mimics rows of the Q2/Q4/Q5/Q6 candidate tables are `PARTIAL_EXAMPLE` (PX-478: the shown chain carries 11 percent of the gross contribution of 15 equal seed rows of one origin). A reach-matched null agrees with the IT10 nulls (Spearman of z 0.912 to 0.985) and removes 6 to 14 rows per expression set but 44 of 180 for the single-seed Q6 protein set (covariate-sensitive). Origin choices change 2 of 24 top-8 lists. The generator `selftest` failure was a fixture incompatibility (untyped toy edges) and is repaired with typed controls at both levels. A hostile review found and had repaired: walks missing those that pass through the seed, a vacuous origin variant, a missing protein control, a latent mislabel of direct hits (see `generation_it10_p1_20261031/README.md` section 9).

**Complementary logic (P3): closed with cause.** JUMP morphology was calibrated once on 144 designed gene-compound pairs in one source (best designed compound in the top decile for 25.0 percent of genes against 24.2 percent expected; PLK1 the only clear hit). The IT10 failure made that configuration inconclusive; it did not show morphology is useless, and a favourable post-hoc diagnostic did not replace the declared evaluation. The cells are U2OS (non-neural), the WWOX perturbation is gene-level with probable residual protein, and the replicability gate flips if any one of five wells is dropped. Reopening needs a WWOX or WWOX-DEE perturbation in a neural line with at least 3 independent wells and designed gene-compound controls in the same cells. Licences read: JUMP data CC0; RxRx3-core excluded (licence forbids neuroscience use); RummaGEO treated as non-commercial. Package: [`complementary_it11_p3_20261031/`](complementary_it11_p3_20261031/README.md).

**Operations (P5).** The web view is prepared and not published: no operator approval of a web surface is recorded, LEGEND_CORE 21d reserves any public surface beyond a development push, and this host has no GitHub token (the Pages API answers 401/404), so Pages cannot be enabled nor the workflow dispatched from here. The operator request is [`ops_it11_p5_20261031/operator_request_publish_view_it11.md`](ops_it11_p5_20261031/operator_request_publish_view_it11.md); indexing default `noindex,nofollow` (meta tag, no robots.txt). `ORCH-REPURPOSING-10H-20261021` is concluded (COMPLETE, 5 of 5, reported by the hourly monitor since 2026-10-30 15:37Z); its residual debts stay in their queues (28 unverifiable figure-attestation triples in the locator-audit queue). Hourly check: 60 of 60 slots, no gap above 1.5 h; radar ran at 05:20Z on 29, 30 and 31 October. The IT10 ChEMBL-derived tables are not yet in `THIRD_PARTY_NOTICES.md` (ready text in `ops_it11_p5_20261031/licences_it11.md`). Package: [`ops_it11_p5_20261031/`](ops_it11_p5_20261031/README.md).

### Roadmap iteration 10 (2026-10-31) — measured state, (previous state), task `ORCH-ROADMAP-IT10-20261031`

Non-canonical research material; not medical advice; no efficacy claim. Every figure below is taken from the README or table of the package named beside it; the packages are
[`generation_it10_p1_20261031/`](generation_it10_p1_20261031/README.md), [`hif_it10_p21_20261031/`](hif_it10_p21_20261031/README.md), [`axis_it10_p22_20261031/`](axis_it10_p22_20261031/README.md),
[`recovery_it10_p23_20261031/`](recovery_it10_p23_20261031/README.md) and [`complementary_it10_p24_20261031/`](complementary_it10_p24_20261031/README.md), integrated by IT10 P5.

**What the generation path now does (P1).** Four changes, driven by `matching_guidance_v3.md`: (1) *roles*: the role of the observed change (harmful, protective, mixed, composition, unknown) is a sourced input (`question_roles.tsv`); all seven questions are unknown today, so every `opposes` row becomes an `H_HARM` hypothesis and every `mimics` row an `H_PROTECT` hypothesis, both kept, each with the measurement that resolves the role, and an arm is withdrawn only when a source states the role;
(2) *origins*: contributing seed rows are folded to evidence origins (the two human deposits fold to one; one article at two readout levels stays two), and the deepening order is by origins first; (3) *phenotype first*: every intervention with a signed functional result in a WWOX system enters whatever the graph returns (7 interventions; the graph recovered 0 of the 5 molecules in a seed-specific arm, a limit of the representation); (4) *member junction F5 (engine v4)*: a chain joins only at a singleton entity (39 of 161 opposes/mimics rows of the IT9 best chains had an invalid junction; `--junction off` reproduces v3 byte for byte).
Comparison results (P1, section 3): seed-specific unflagged families lost 72 and gained 49 of 1,225 on the rerun, the gained rows being threshold crossings of the changed null and not signal; the v4 origin-aware top 8 for Q5 `H_HARM` is JTE-151, ALRT-1550, voclosporin, omaveloxolone, PF-03758309, CD24Fc, bifonazole, L6H21; the role-dependent IT9 drops are roxadustat (sole stated reason) and harmine (one of several).

**What did not work (P2.4).** Neither second logic gave a real increment over the propagation at zero cost. Logic 12 (JUMP Cell Painting) ran end to end and is **INCONCLUSIVE**: the WWOX replicability gate passed only marginally (0.631 against the null 95th percentile 0.627, 5 wells of one source), the declared PLK1 control failed as declared, and 0 of the 100 strongest specific opposers map to the catalogue. Logic 3 with a GEO-derived library (Enrichr) is **NO-ADVANTAGE**: 9 reverser terms against 13 mimic terms for the same input (not direction-specific), one concordance with the L1000 route (estradiol) and no actionable new compound. The seed tables of Q2, Q5 and Q6 are too small for any signature or morphology route.

**The cases.** *HIF (P2.1)*: the neural premise cannot be resolved with public data; the direction of the HIF change is open and two-sided, so "a prolyl-hydroxylase inhibitor pushes in the disease direction by construction" is withdrawn as a reason (roxadustat stays DROPPED on label and pharmacology grounds); K01 gained a mouse P17 counter-observation, a fly reporter, rival explanations and step-0 additions.
*NRF2 (P2.2, Q5)*: card L01 and the need `NEED-REDOX-NRF2`; omaveloxolone is a conditional ex vivo probe (CONDITIONAL-GO) while its systemic development is NOT SUPPORTED at present, two verdicts kept apart; 4 new compound names examined (1 kept, 1 dropped, 2 reference-only) and 1 new hypothesis on a known compound; a premise error was found and corrected (in the null hippocampus only Il6 is significant, Tnf-a is not; the authors' abstract and Discussion state that both are increased; correction notes in `generation_it9_p1_20261030/`, `qualification_it9_p4c_d_20261030/`, `qualification_it9_p4c_e_20261030/`).
*Q1 complement (P2.3)*: see below.

**Q1 complement (first note).** Q1 (residual function and protein fate for a missense or low-product allele) has no graph route (IT10 P2.3: "when the graph has no way in"). IT10 P2.3 searched the regulators of WWOX protein stability instead and found one usable slice, a mechanism experiment and not a treatment: ACK1 (TNK2) phosphorylates WWOX at Tyr287 with polyubiquitination and degradation in prostate cells (abstract only), and ACK1 knockdown raises WWOX in liver-cancer lines (abstract only), with dasatinib and bosutinib as paired ACK1 probes, **conditional on WWOX protein being present**, so it does not apply to the Q230P system as the single datum stands (no band). New names 1 (bosutinib), new hypotheses on known compounds 1 (dasatinib); the lysosomal-pH arms are a re-find. The unit is **not carded**: it waits for the full text of Mahajan 2005 (R3). It is carried in the ranking as the uncarded item N12 (STILL INSUFFICIENTLY EVALUATED), its counter-evidence is stated, and its seven reopenable searches R1 to R7 are rows `R1_q1_complement` to `R7_q1_complement` of `ranking_it8_p9_20261029/triggers.tsv`. The package's wording was corrected after an independent verification (section 11 of its README).

**Integration (P5).** Card L01 (U59, a mechanism probe generated in IT10, group G4b by the existing rule, NX2), voclosporin (U60, DROP), PF-03758309 and CDDO-EA (U61 and U62, reference only) entered the ranking through the existing mechanism (`proposals_map_it10.tsv`); no group of any existing entry moved (K01/U28 stays G4b); the changes with their reason classes are in `ranking_it8_p9_20261029/changes.tsv` and section 13 of its README. The matching pilot gained two cases (NRF2-omaveloxolone, ACK1-dasatinib) and every case now answers why it emerged, its supporting evidence, what could refute it and why it deserves research despite unresolved development requirements.

### Roadmap iteration 9 (2026-10-30) — measured state, (previous state), task `ORCH-ROADMAP-IT9-20261030`

This section describes the capability now; iteration 8 below is the previous state and differs only where this section says so. Reports of independent verifiers are in `../locator_audits/2026-10-3*_it9_*`; their defects were repaired before integration. A computational result is never a therapeutic result; every proposal here is conditional and no experiment was performed.

| Package | Where | What it is, measured | Independent check |
|---|---|---|---|
| P1 questions and seeds | `generation_it9_p1_20261030/` | 7 questions (5 main, 2 secondary), 131 seed rows (65 usable for generation, 26 reserved for evaluation, 35 unusable, 5 gaps); expression, protein and function kept apart; uncertain direction gives conditional arms; guards written as tags | 48 rows re-derived; 4 HIGH and 11 MEDIUM repaired |
| P2 generation engine | `generation_it9_p2_20261030/` (v2, v3) | WWOX-loss seeds enter a signed K=3 propagation over the 70,461-edge network; output is a compatible action (opposes or mimics), never a benefit; v3 types edges by record mode, resolves targets by HGNC id and flags prodrugs; sensitivity tests T1-T6 pass where seeds are defined; candidates exist only where seeds have transcriptional regulators (Q2, Q4, Q5, Q6) | pre-registered with dated amendments; mutation tests |
| P3 exploration | `exploration_it9_p3_20261030/` | 12,560 of 40,268 catalogued families examined; 606 parent compounds from 778 seed-specific families; 20 taken to deepening (5 references, 2 artefact controls); antiseizure and NMDAR share 10 percent | selection rules written first |
| P4 qualification | `qualification_it9_p4a_/p4b_a,b,c_/p4c_d,e_20261030/` | 31 distinct compounds, 32 records: DROP 16, KEEP-AS-PROPOSAL 4, INCONCLUSIVE 5, REFERENCE-ONLY 7; LDHA/LDHB/PDK acquisitions completed; the three IT8 decisions restated; main finding: proposals fail at the provenance of the chain (record-mode mismatch, symbol is not identity, active moiety, cancer-line or review-only edges, sign or level mismatch) | primary papers for the decisive edges |
| P5 ranking R4 | `ranking_it8_p9_20261029/` | unit type, member-level evidence, promise / depth / next-experiment priority as separate fields, origin filter (known, generated in IT9, reference); 61 entries; no existing group moved | 39 ranking tests, mutation tests |
| P6 new case | `case_it9_p6_hif_axis_20261030/`, card K01 | HIF axis in the glycolytic shift: a mechanism experiment with step 0 (HIF protein by compartment and oxygen in WWOX-deficient neural cells), conditional arms and a decision table; card, need, work order and view regenerated | 10 premises re-derived, no HIGH, 6 repaired |
| P7 sharing | `sharing_it9_20261030/` | the privacy scan now also reads html/js/css/patch/diff/cff/example on the tip (windowed); licence table; operator request for the web view prepared; radar and hourly control verified | tests 62 |

Regenerate with the iteration-5 commands below; the cache lives in the root checkout (`LEGEND_CATALOG_CACHE`).

### Roadmap iteration 8 (2026-10-30) — measured state, (previous state), task `ORCH-ROADMAP-IT8-20261029`

This section describes the capability now; iteration 7 below is the previous state and differs only where this section says so. Reports of independent verifiers are in `../locator_audits/2026-10-30_it8_*` and `scout_it8_verifier_20261030.md`; their defects were repaired before integration. A computational result here is never a therapeutic result, and an automatic match is never a confirmed incident.

| Package | Where | What it is, measured | Independent check |
|---|---|---|---|
| P0 / P0c perimeter | `README.md` (P3 row), cards E02/I01, `needs/needs.json`, `view/predictive_test.json` | the IT7 "WWOX-enriched" arm was four HIF1A edges already present in the external network, so the comparison tests nothing about WWOX knowledge in general and no added value was measurable; results, criteria and pilot history unchanged; regression class `PerimeterOfThePredictiveResultIT8` | P4 verifier |
| P1 privacy triage | `privacy_triage_it8_20261029.md`, `privacy_triage_it8.py` | 204 history BLOCK blobs deduplicated (402 incidents) into public, fixture, detector text, false positive, personal-data (operator name tokens in paths) and one linkage case; 0 unresolved; one narrow gate rule (a token inside a canonical UUID is skipped); history and visibility remedies reserved to the operator | sample re-derived by the report; gate tests |
| P2 licences | `licence_corrections_it8_20261029.md`, `THIRD_PARTY_NOTICES.md` | per-source terms verified at the primary page (CKB CC BY-NC-SA 4.0, MOAlmanac ODbL and GPL contents); attribution fixes; reserved alternatives R1-R7 priced with impact and restore path | verifier, defects repaired |
| P3 pharmacological qualification | `pharmacological_qualification_it8_p3_20261029/` | 9 cases, 862 measure rows, measures never aggregated across types or units; service errors, absent data and negatives kept apart; no F/C/P position moved | live re-query of 40 rows; byte-identical rebuild; 4 MEDIUM repaired |
| P4 marginal WWOX value | `wwox_marginal_value_it8_p4_20261029/` | WWOX inputs classified; the marginal delta is the four duplicated edges; no new experiment run, closed with an input diagnosis and a reopening condition | verifier |
| P5 two loops | `advance_it8_p5_20261029/` | partial benefit (ISR sign is lesion-dependent; ATF4 protein rises with activity without an mRNA change) and broad recovery (post-onset restoration in other-disease models); every transfer to WWOX UNVERIFIED; experiments proposed, not run | sources re-derived; H1 and M1-M6 repaired |
| P6 Internet view | `view/DEPLOY.md` section 11, `DEPLOY_pages_workflow.proposal.yml` | prepared and tested locally; not published (needs the operator) | browser and audit checks |
| P7 scouting | `scout_it8_20261029.md` | two complementary searches, no installation quota, no new monitor | licences and claims re-read; 3 corrections |
| P9 provisional ranking | `ranking_it8_p9_20261029/` | 27 interventions in ordinal groups (no score, no probability), two views, ties allowed, insufficiently evaluated items listed apart, version trace with reason classes, view section with filters, export and one-page print | premises re-read at the sources; 2 HIGH repaired |

### Roadmap iteration 7 (2026-10-29) — measured state, (previous state), task `ORCH-ROADMAP-IT7-20261029`

This section describes the capability now; iteration 6 below is the previous state and differs only where this section says so. Every decisive conclusion was checked against the sources or recomputed by an actor other than its producer (reports in `../locator_audits/2026-10-29_it7_*`), and the verifiers' defects were repaired before integration. A computational result here is never a therapeutic result.

| Package | Where | What it is, measured | Independent check |
|---|---|---|---|
| P0a census vs add-back | `census_reconciliation_it7_20261029.md` | four-level table (published / accessible in figures / deposited / adequate); 27 absence statements audited (13 keep, 6 narrow, 8 correct); false global claims corrected (a proteome of WWOX-silenced endothelial cells exists; eIF2a phospho blots exist in a non-neural null line with add-back); canonical wording narrowed through `BATCH_20261019_029` | 14 table rows re-checked at the sources; 5 medium + 5 low repaired |
| P0b window regression | `test_repurposing_join.py` (`window_overreach`) | an active sentence that presents the tested ages as a demonstrated limit is detected beside the correct text; a historical quote is allowed; mutation-tested | the diagnostic case is now caught |
| P1 subnetwork | `subnetwork_it7_p1_20261029/` | glycolysis / PDH / lactate question; 30 nodes, 85 typed edges (74 measured), 225 observations over 14 systems; signature SLC2A1 HK2 LDHA LDHB BNIP3 up, PDK1 down; the 0.25 rule passes 1,338 of 8,123 genes, so about 4 of 24 by chance | about 150 observations recomputed; a firewall breach found and removed |
| P2 usable compounds | `usable_compounds_it7_p2_20261029/` | funnel 44,211 records / 40,268 families -> documented action 16,362 -> M-net 14,125 (corroborated 11,848) -> M-sig neural 1,008; 28,969 records have no structure key (UNKNOWN, not negative); pilot subset 595; bidirectional query with family roll-up | every count recomputed |
| P3 predictive comparison | `network_comparison_it7_p3_20261029/` | pre-registered before any evaluation value; on 256 families: no advantage demonstrated under the pre-registered criteria: network rho 0.047, signature 0.143 (a positive difference from the simple reference -0.085 that does not meet the signal and specificity criteria: not detected, not excluded; minimum detectable effect about 0.157); four duplicated HIF1A edges, already in the external network; the comparison therefore tests nothing about WWOX knowledge in general, and no added value was measurable (IT8 P4; the condition was labelled WWOX-enriched in IT7); module transfer to the P47T deposit inconclusive (p about 0.06); exploratory | rerun byte-identical, independent code agrees |
| P4 context differences | `context_differences_it7_p4_20261029/` | 14 quantities x 13 contexts, 89 of 182 cells UNKNOWN, about 6 independent models; no patient subgroup supported; the WOREE-vs-SCAR12 organoid difference is a source-reported, confounded hypothesis | 67 of 67 keyed cells recomputed, 17 paper checks; 2 high repaired |
| P5 pharmacological comparison | `pharmacological_comparison_it7_p5_20261029/` | 9 hypotheses for both research objectives; priority, model position and observed evidence are separate columns; NMDAR and ISR measurements remain PROPOSED | cells re-derived at the sources |
| P6 full loop | `loop_demonstration_it7_p6_20261029/` | the P3 null recorded as a COMPUTATIONAL_RESULT in 2 needs and 3 cards; positions unchanged by rule; 59 of 710 coverage rows moved (counter-evidence counts only); regenerated join, handoff, work order and views | independent byte-identical regeneration and own mutations |
| P7 physician view | `view/` (`#section=` routes), `view/DEPLOY.md` | selection funnel with units and denominators, hypotheses with no model position per compound and the reason, the predictive test, context concordance derived by a printed rule; deployment package prepared, publication reserved to the operator | independent browser measurements (360, 390, 768, 1280 px), numbers recomputed; defects repaired |
| P8 scouting, licences, continuity | `scout_it7_20261029.md`, `licence_inventory_it7_20261029.md` | Reactome adapter and leakage checks TRIAL (not built), ToolUniverse removed after a Reactome trial; licence inventory including history: 198 history blobs with privacy-gate BLOCK hits vs 1 at the tip, an open reserved decision; the hourly control now logs RUNNING checks | verified at the sources; counts recomputed |

Regenerate with the iteration-5 commands below; the cache lives in the root checkout (`LEGEND_CATALOG_CACHE`).

### Roadmap iteration 6 (2026-10-29) — measured state, (previous state), task `ORCH-ROADMAP-IT6-20261029`

This is the section that describes the capability now. Iterations 1-5 below are historical; where a count or a statement differs, this section wins. Every decisive conclusion was checked against the sources by an actor other than its producer (reports in `../locator_audits/2026-10-29_it6_*`); the verifiers' defects were repaired before integration. None is an efficacy claim, and nothing here is medical advice.

| Package | Where | What it is, measured | Independent check |
|---|---|---|---|
| P1 baseline and entry | this README; `framework/scripts/receipt_linkage.py` | current-capability box; prose lines that still say "receipt staged" are mapped to the recorded ledger event by identifier (read-only, tested) | 35 receipt ids cited by the module, all recorded |
| P2 F/C/P review | `priority_review_it6_20261029.md`, rules in `priority_rules_it5_20261029.md` | labels re-derived from sources for every card and need; 5 labels changed, code and source labels agree on every link; no new category (two tag kinds retired); work order for the priority needs, no score | blind re-derivation of 22 links, 19 agree; 2 high and 3 medium defects repaired |
| P3 data census | `wwox_data_census_it6_20261029.md`, reconciled in `census_reconciliation_it7_20261029.md` (IT7, 2026-10-29) | no deposited, downloadable proteome, phosphoproteome, ISR-protein, translation or flux record was found for a genetically WWOX-deficient neural system (Europe PMC, GEO, PRIDE keyword, MassIVE metadata, MetaboLights and ArrayExpress searches; not found by that search is not shown absent, and the metabolic query is vocabulary-limited). Non-neural records exist, for example a WWOX-silenced endothelial TMT proteome table (supplement only, PMID 38563965) and WWOX-null/add-back ovarian blots of phospho-eIF2A and a PERK band shift (total-PERK antibody, PMID 28749468), plus mitochondrial and glucose-metabolism readouts in muscle-specific and fly models. Add-back records exist at functional and transcript level (organoid AAV9-WWOX at week 10, single-cell data stated as deposited in E-MTAB-14792, which is not accessible (unsent release question for the operator: [`ebi_access_request_E-MTAB-14792_draft.md`](ebi_access_request_E-MTAB-14792_draft.md)); contrast against non-treated, not vector-treated, organoids); none was found with a protein, phospho or flux readout of the ISR or metabolic pathways in a neural system; no dataset found is adequate for those questions; the best usable material is the mouse P17 deposit (transcript only) | the P4 verification reproduced the Wwox TPM figures and the deposit design only; the absence statements were first checked in IT7 (13 kept, 6 narrowed, 8 corrected; wording and consumers in the reconciliation note) |
| P4 mouse P17 | `mouse_wwox_p17_it6_p4_20261029/` | GSE158681/2, pre-analysis committed first; the ISR sign conflict stays **unresolved** (the third system gives no resolvable sign at about 0.3); Atf4 mRNA lower in all four contrasts (mRNA only); positive control passes | independent rerun byte-identical and independent code agrees; 9 wording defects repaired |
| P5 function reference | `wwox_function_reference_it6_20261029.md` | wild-type add-back titration in an isogenic null system as the ruler, binding-competence ratio as the orthogonal measure, discrimination table; no WWOX enzymatic activity is assumed | 16 claims vs sources; 8 defects repaired; A01 next measure applied |
| P6 broad recovery | `broad_recovery_it6_p6_20261029/` | route-blockade thread: for WWOX the premise is missing (new searches), CBS and ASPA precedents show boost without repair and insoluble protein; card A02 revised, stays hypothesis | 17 statements; defects repaired |
| P7 rescue window | `rescue_window_it6_20261029.md` | every mouse gene-addition endpoint is prevention or early-window; the only post-onset add-back found is the organoid (its single-cell contrast is against non-treated, not vector-treated, organoids; one library per arm); cards C01/C04, needs and registries carry the window state | timing statements verified; 3 medium + 4 low defects repaired |
| P8 capability | `pharmacology_it6_20261029/P8_capability_trial.md`, `framework/adapters/chembl.py` | ChEMBL adapter extended (accession resolution, activity rows with assay context, declared truncation); an empty single-subunit answer was shown not to be absence (pore blockers are curated against complexes) | 4 live tests + unit tests |
| P9 NMDAR | `nmdar_pharmacology_it6_p9_20261029/`, card F04 | d-APV shows that bursting needs NMDAR activity; three readings (NMDAR gain, permissive necessity, AMPAR-led drive) are not separated by the data; an isolated NMDAR current is the discriminator; memantine is a translation probe; class table with human exposure | 34 statements; 9 defects repaired |
| P10 glia | `partial_benefit_it6_p10_20261029/`, card J01 | sign conflict across species (rat deficit from PND 5, mouse excess, organoid no reactive programme); abstention, no compound promoted; time-course design | 27 statements; 8 defects repaired |
| P11 magnesium | `supplement_diet_it6_p11_20261029/`, card P11 | extracellular Mg2+ as the NMDAR voltage gate; hypothesis only, bath Mg unstated in the source; other nutrient candidates abstained after searches run | 26 statements; 9 defects repaired |
| P12 resources | `resource_comparison_it6_20261029/` | GluN2B across ChEMBL, GtoPdb, DGIdb and ToolUniverse with the independence of each; ToolUniverse adds nothing here (WATCH); the openFDA-NDC radar probe removed as noise | numbers from the scripts |
| P13 interface | `view/` (`#brief=`, `#chains`, work order) | one-page synthesis per card (36 of 36 print on one A4 page), five evidence chains typed by edge kind, work order by need with the kind of next study; no overflow at 360, 390, 768, 1280 px | independent browser measurements and content check; 3 high, 9 medium defects repaired |
| P14 integration | batches `BATCH_20261019_027`, `_028` (working model WM_v7.29, wording only) | 27 receipts recorded (ledger 912), registries, ledgers, map; adversarial review of the batch repaired | review with no high defect |

The catalogue is unchanged (44,211 source-level records). Positions over 51 card-need links: F1 1, F2 5, F3 10, C2 4, C3 3, P1 17, P3 11 (see `priority_review_it6_20261029.md` for the reading rules). Regenerate with the commands of iteration 5 below; the cache lives in the root checkout (`LEGEND_CATALOG_CACHE`).

### Roadmap iteration 5 (2026-10-29) — measured state (historical), task `ORCH-ROADMAP-IT5-20261029`

Iterations 3 and 4 are complete and not reopened. Every conclusion below was checked by an actor other than its producer (audits in `../locator_audits/2026-10-29_it5_*`); verifier corrections were applied before integration. None is an efficacy claim.

| Package | Where | What it is, measured | Independent check |
|---|---|---|---|
| P1 reuse terms | `catalog/README.md` "Licence reconciliation", `DATA_SOURCES.md`, `THIRD_PARTY_NOTICES.md` | per-source terms read at the sources (classes A attribution / B share-alike / C identifiers and counts / D local); DGIdb has no data licence of its own; the repository is public and its history holds class-C rows (operator decision) | supported; NCI Thesaurus unverifiable; MATRIX scoped to the fields its authors own |
| P2 registries | `BATCH_20261019_025`, `BATCH_20261019_026` | VABAM wording, nonsense-allele enumeration and NMD predictions, read-through applicability by lesion class, ISR/PDK/chaperone results into the ledgers and map; working model v7.28, no claim reversed | R1-R8 reviewed; six low defects repaired |
| P3 reproducible rebuild | `catalog/catalog_build.py inputs` / `build --check` | inputs pinned by hash; an incomplete cache is refused, `--partial` is separate; byte-identical rebuild under different hash seeds | tested, verified on the root cache |
| P4 ligand identity | `catalog/ligand_reconciliation.tsv` | 485 merged, 14 related-not-merged, 4 rejected, 55 unresolved, 2,472 out of selection; families 40,753 to 40,268; headline families 1,189 to 1,180; nothing deleted | 485 of 485 agree with an independent InChIKey comparison; no false merge |
| P5 quantitative pharmacology | `pharmacology_it5_20261029/` | species, assay type, units and relations kept; CPP-115 vs vigabatrin direction strengthened and size/species weakened; H01 potency gap nominal; A01 chaperone mechanism has no numeric datum | 0 numeric errors in 95 rows; label defects fixed |
| P6/P7 hNPC and systems comparison | `hnpc_gse126075_it5_20261029/`, `wwox_systems_comparison_it5_20261029.md` | GSE126075 has one library per arm; both pre-declared gates not met; descriptive only; ISR unresolved between a knockout organoid and a shRNA progenitor line; HIF1A-PDK-PDH chain has no transcript support at PDK1 | recomputed; set-dependent statements softened |
| P8 missense rescue | `missense_recovery_it5_p8_20261029/`, card A01 | neither HDAC nor chaperone action established; a wild-type function ruler is needed before any abundance gain counts; design of the Q230P fate experiment | blind audit; seven defects repaired |
| P9 partial benefit | card I01, `closed_loop_it5_p9_20261029/` | PDK inhibition by dichloroacetate: premise (WWOX-linked PDH restraint), seizure endpoint, glycaemia sign; closing condition PDH-phosphorylation genotype-by-inhibitor interaction | blind audit; one high and two medium defects repaired |
| P10 supplements | `catalog/dsld_probe_results.tsv`, `eu_context_probe.tsv` | supplement category 126 to 238 entries (name-only, catalogue-wide); no DSLD match for dichloroacetate; EU register of health claims and Novel Food catalogue probed; Italian register behind a bot challenge (not bypassed) | counts reproduced against live DSLD and the EU files |
| P11 priorities | `priority_rules_it5_20261029.md` | positions per card and per need: F favourable hypothesis, C counter-evidence to clarify, P premise missing; no best-of-needs, no score | 16 of 16 positions re-derived; five defects fixed |
| P12 interface | `view/index.html`, `view/preview/` | Italian first screen, funnel with units, access bars, need x intervention matrix, six-answer profiles; viewports measured with the DevTools protocol (360/360 and 390/390 with mobile emulation) | measurements reproduced by an independent client; eight defects and 13 wording items fixed |
| P13 shareable package | `view/shareable_package/`, `repurposing_view.py audit-shareable` | counts and identifiers only for classes B/C; ChEMBL as a separate CC BY-SA 3.0 file; pair-level redactions; checker mutation-tested | independent leak scan; three findings repaired and the checker's blind spots closed |
| P14 continuity | `framework/scripts/mandate_watch.py` | long silent jobs judged by process identity (`job run/list/collect`), restart idempotent per label, a COMPLETE record without its push is not complete; live proofs of ten states; radar iteration 5 consumed | live proofs in `governance/design_records/mandate_watch_live_proofs_20261029.md` |

Regenerate, in this order:

- `python3 framework/scripts/repurposing_coverage.py run`
- `python3 framework/scripts/repurposing_join.py handoff --date <YYYY-MM-DD> --write <file>`
- `python3 framework/scripts/repurposing_view.py run`

### Roadmap iteration 4 (2026-10-28) — measured state (historical), task `ORCH-ROADMAP-IT4-20261028`

Iteration 3 is complete and not reopened. This iteration repairs the association layer at its source, makes the view readable by a physician, adds an hourly continuity control, and runs two research cycles. Every conclusion below was checked by an actor other than its producer (audits in `../locator_audits/2026-10-28_it4_*` and in the verifier reports named in the mandate record); none is an efficacy claim.

| Capability | Where | What it is, measured | Real status |
|---|---|---|---|
| Compound-target identity | [`coverage/README.md`](coverage/README.md) "Target identity" · `catalog/catalog_build.py` | Root cause found: in the DGIdb 2024 Guide-to-Pharmacology rows the claim number is the GtoPdb **target id**, which DGIdb resolved as an Entrez id (1,976 of 16,070 rows name the right gene, 14,064 another, 30 not in the release; reproduced by an independent verifier). Identity is now verified through (ligand id, target id) against the public GtoPdb downloads; the symbol rules were removed. A heuristic flags symbol/accession claims resolved to non-coding or retroelement loci. | landed and verified; the 30 unverified pairs and non-GtoPdb claim sources have no stable-id check |
| Headline unit | `coverage/coverage_summary.json` | **630 records / 603 families with a stated action** on a need target, within **1,218 / 1,189 target-listed** (588 listings state no action); consistent cells 103, never from an unstated action | landed |
| Module behaviours | `framework/scripts/repurposing_coverage.py` | a family with both consistent and opposed actions is shown as `mixed_consistent_and_opposed_actions` (signs never summed); a failed source changes only the absence conclusions that depend on it, not a mechanism verified elsewhere | landed; no real cell has both today (tested on a synthetic family) |
| Wild-type evidence | `coverage/assertion_pertinence.tsv` | wild-type-only comparisons and wild-type-arm effects have their own evidence kinds and L3 states; never L4 | landed |
| ISR kinase question | [`isr_kinase_interactome_atf4_reconciliation_it4_20261028.md`](isr_kinase_interactome_atf4_reconciliation_it4_20261028.md) | still open: no phospho-GCN2/PERK measurement in a WWOX-deficient neural system found; the GCN1 and PERK interactome rows are weak (Hussain 2018 score 0.133 unvalidated; Sassano 2021 BioID, mock control); the fly Atf4 rise is two separate tests with no interaction test; revised discriminating design (design only) | landed; independent verification passed |
| Interface | [`view/index.html`](view/README.md) · `view/index_shareable.html` · `view/preview/` | curated single-file view: first screen, 6 threads, need to evidence navigation, 31 candidate profiles in five answers, 9 filters, comparison, rule-based priority groups (no score), print/export cards, browser-tested at desktop and narrow width | landed; group rules are the builder's own |
| Distribution perimeter | `view/shareable_sources.json` | the repository is **public** and its history already holds DGIdb-derived rows with non-commercial or unclear source terms; a `shareable` build embeds only allowlisted sources and lists attributions | mechanism landed; the exposure already in git history is an operator decision |
| Hourly continuity | `framework/scripts/mandate_watch.py` | classifies a mandate (running / stopped-resumable / paused / complete / blocked / unknown); host cron hourly; in-session cron for the live session; a dead session is revived under its own id with `claude --bg --resume` | see the final report: the revival of a dead session needs the CLI workspace trust accepted once by the operator |
| Research cycles | [`ptc_readthrough_it4_e1a_20261028/`](ptc_readthrough_it4_e1a_20261028/README.md) · [`closed_loop_it4_e1b_20261028/`](closed_loop_it4_e1b_20261028/README.md) | deep recovery: reasoned abstention on premature-stop read-through (32 nonsense alleles, 23 NMD-sensitive, 1 borderline, 8 escaping; no applicable target in the reference genotype class); partial benefit: card H02 (vigabatrin/CPP-115 myelin exposure) blocks "retina-sparing means myelin-sparing" and reframes the case-selected MRI signal | landed; both audited independently |
| Radar | `capability_scout_log.md` "Radar iteration 4" | 15 candidates with quoted licences; GtoPdb API needs a key (registration, rejected); ChEMBL target components give UniProt ids | landed |

Regenerate, in this order:

- `python3 framework/scripts/repurposing_coverage.py run`
- `python3 framework/scripts/repurposing_join.py handoff --date <YYYY-MM-DD> --write <file>`
- `python3 framework/scripts/repurposing_view.py run`

### Roadmap iteration 3 (2026-10-28) — measured state (historical), task `ORCH-ROADMAP-IT3-20261027`

Iteration 2 is closed and not reopened. This iteration adds the first working chain
**catalogue → WWOX needs → two-way search → four-level coverage matrix → priorities → regenerable view → queue**.
Every number below is regenerated by one command and states its unit; none is an efficacy figure.

| Capability | Where | What it is, measured | Independent check |
|---|---|---|---|
| Compound catalogue | [`catalog/`](catalog/README.md) · `framework/scripts/compound_catalog.py` | 44,211 **source-level substance records** (ChEMBL_37 selection 19,933, DGIdb-only 22,557, MATRIX-only 502, openFDA-UNII-only 1,219); NOT distinct drugs; 16,475 ChEMBL families + 23,793 source-only records with unresolved identity (nothing merged on name; 485 DGIdb-only records joined a ChEMBL family through a GtoPdb ligand reconciliation with equal InChIKey, relation `gtopdb_ligand_chembl_ref`, records unchanged). Access signature: 64% unknown/unverified, US evidence only, dated. DGIdb is a 2024-06-10 export (STALE_EXPORT) and its licence is not cleared for public release; DSLD is PARTIAL (981 of 4,697 names) | rebuilt offline from cache; 47 catalogue tests |
| WWOX needs | [`needs/`](needs/needs.md) | 22 needs, 63 observations, each with system/genotype/comparison/readout, desired direction **with rationale** (12 are `uncertain` = exploration only), Track and goal as separate fields, locators | two independent audits (15 of 22 needs opened; 21 observation-level overshoots corrected) |
| Two-way search, coverage, priorities | [`coverage/`](coverage/README.md) · `repurposing_search.py` · `repurposing_coverage.py` | headline = intervention targets only: **630 records / 603 families with a stated action** (618 curated + 12 other-source), within **1,218 records / 1,189 families with a target listed** (2.8% of 44,211; 588 of them state no action: listings, compilations, associations); four levels L1–L4 never summed; 7 priority dispositions incl. `no_catalogue_link_found`, `source_queried_without_result`, `incomplete_or_failed_query`; **no catalogued candidate has a controlled WWOX-system recovery** (L4: AAV9 gene therapy; vigabatrin as an uncontrolled case-level report; the ketogenic-diet record is not counted as L4) | recount from raw files twice; 4 rounds of corrections (ABAT source artefact, tau-only links, over-claimed L3/L4; then nine more short-name collisions from the independent audit of the curated tables, 1,026 to 1,008 records) |
| View | [`view/index.html`](view/README.md) · `framework/scripts/repurposing_view.py` | one self-contained HTML, regenerated from the same JSON, filters, source-state badges, leads section | headless Chromium run; 23 tests compare displayed counts to source JSON |
| Closed loop | [`closed_loop_it3_20261028/`](closed_loop_it3_20261028/README.md) · `repurposing_join.py handoff` | section "Catalogue-derived leads" in the batch-selection file: apinocaltamide (reverse path, mechanism-level discriminator only), 4 reasoned endings (opposite mechanism, source artefact, insufficient ×2) | independent verification; corrections C1–C7 |
| ISR / PARS2 | [`isr_pars2_reading_it3_20261027.md`](isr_pars2_reading_it3_20261027.md) · [`complex_i_ldh_pdh_it3_20261027.md`](complex_i_ldh_pdh_it3_20261027.md) | PMID 41380592 read and receipted (genetic suppression of GCN2/ATF4 partially rescues a fly mitochondrial-translation model; no pharmacology; not WWOX); complex I readouts added to the HYP-20261026-11 design; Sada 2015 still unobtainable by lawful public routes | blind locator audit 29/30 + 19 figure readings |
| ISR kinase gap | [`gcn2_perk_measurement_gap_it3_20261028.md`](gcn2_perk_measurement_gap_it3_20261028.md) | no phospho-GCN2 / phospho-PERK measurement found in a WWOX-deficient neural system (thin search); the fly paper's GCN1-binding citation is not supported by the cited paper's text; design of the smallest discriminating western | independent literature scan, two cited references opened by keyword only |
| LINCS local level 5 | [`gse156243/lincs_it3_local_level5_20261027.md`](gse156243/lincs_it3_local_level5_20261027.md) | whole GSE92742 level 5 (20 GB) analysed against pre-declared controls: **negative** for the S1 contrast and this method; no priority, counter-evidence or experiment changes | numbers reproduced from raw files; post-hoc controls labelled |
| Radar | `framework/scripts/scout_daily.py` | catalogue-source probes (ChEMBL release, DGIdb source versions, openFDA NDC date, MATRIX lists/graph/scores separately, GEO LINCS); first real run 2026-10-28 07:21 UTC, 0 errors | tests; see capability scout log |

Regenerate, in this order:

- `python3 framework/scripts/repurposing_coverage.py run`
- `python3 framework/scripts/repurposing_join.py handoff --date <YYYY-MM-DD> --write <file>`
- `python3 framework/scripts/repurposing_view.py run`

### Roadmap iteration 2 (2026-10-27) — measured state (historical), task `ORCH-ROADMAP-IT2-20261027`

Iteration 1 was not reopened. Every conclusion below was checked by an actor other than its producer
(audits in `../locator_audits/2026-10-27_*`); verifier corrections were applied before integration
(`BATCH_20261019_023`).

| Wave | Outcome | Where |
|---|---|---|
| W1.1 curated cards | 16 of 28 derived cards linked (was 3); 12 stay UNQUALIFIED, each classified; defects fixed with regressions | package W1.1 section below; `2026-10-27_cardlink_independent_verification.md` |
| W1.2 hypotheses | HYP-20260709-01 12/15 marked CURRENT, 13/15 marked HISTORICAL; "Seahorse is the only falsifier" withdrawn; "four normal human screens" corrected to two primary sources (3 patients) | `hypcurrent_20261027/`; `2026-10-27_hypcurrent_independent_verification.md` |
| W1.3 LDH reading debt | Five targeted reads now receipted with their real depth (partial / queried only); stiripentol and LDH potency still unresolved; complex I effective concentrations lie below LDH ones in separate assays (ordering only, no LDH IC50) | `ldh_readings_w13_locators_20261027.md`; `2026-10-27_ldh_readings_blind_audit.md` |
| W2 therapeutic threads | Partial benefit: glutamate-receptor node (memantine, perampanel) = node supported, sign not; broad recovery: pro-myelinating agents = abstention; bumetanide = abstention with the discriminating experiment; HYP-20261027-01 | `w2_therapeutic_it2_20261027/README.md` |
| W3 LINCS | The iteration-1 empty shuffled control was our own request defect (hyphen-stripped ids); the 50-hit cap belongs to the service; matched controls do not support a "content match" reading; no WWOX hypothesis, counter-evidence or candidate added | `gse156243/lincs_iteration2_interpretation_20261027.md` |
| W4 radar | One non-blocking radar line at session start for all triage actors; probes watch the licence card, the explorer and the commit date, not release tags; first discovery search ran; nothing adopted | `framework/scripts/scout_daily.py --status` |
| W4 value/cost | Three new cases, key fixed and independently checked before answers: X (combined) 29, Y (external) 29, Z (local) 30.5 of 34, no distinguishable difference (n=3, one run each); observed cost 88k/76k/86k tokens, 16/11/17 tool calls, 164/54/134 s | `value_trial_it2_20261027/scores.md` |

Next: offline analysis of GSE92742 level-5 signatures (no service limit applies), the 12 UNQUALIFIED
cards that lack a curated card, READ of PMID 41380592 (fly PARS2, GCN2/ATF4), and the Sada 2015 copy.

### Roadmap iteration 2, package W1.1 — curated-card linkage (2026-10-27)

Actor `scientist-a`, task `SA-IT2-CARDLINK-20261027`. No paper was opened and no live adapter was called: the three new
cards are written from manifests, receipts and the rescue-reference scaffold already in the repository. **Linking is
done by the map record naming the card by path** (as for E01-E04); the join then reads the card's qualified
assertions, route and Track as written. Nothing is linked by name similarity; a link is made only where the card's
candidate, target, endpoint, context, direction and limits are the record's. `UNQUALIFIED` stays where that is not so.

**Measured.** Of the 28 derived cards, 25 were `UNQUALIFIED` (route and Track) before this package; 19 are after it. Three
were linked in iteration 1 (E01, E02, E03) and six queries (five candidates) are linked now. Lowering the count was not
the goal: the other 19 are classified below, and two of the four classes (c, d) are a correct reason to stay unlinked.

**Batch chosen, and why.** (1) Lithium and (2) memantine are the two partial-benefit candidates whose records had
three and five complete readings and *no* curated card, and whose read-outs are easy to over-read (lithium's one WWOX
experiment did not show a knockout-specific effect and cannot decide whether it is larger there; memantine was never given, only a competitive antagonist as a tool). (3) AAV9 is
the broad-functional-recovery case: card C01 holds one endpoint (spike-wave discharges) as an assertion and the other
families only as prose, so the join could see one row of a study with several. (4) Wnt/tankyrase (D02) and (5) the
ketogenic diet (EB-KD-01 for the clinical seizure rows, E04 for the lactate and PDH rationale) already had pertinent
cards that were simply not linked; E04's own text names R-05 as its record. Rows chosen by value of the information
a link adds, not by ease.

| Query | Candidate (map record) | Class | Curated card, or why not |
|---|---|---|---|
| Q-N-08 | Dichloroacetate | linked (iteration 1) | E03 |
| Q-R-10 | ISRIB-class ISR attenuators | linked (iteration 1) | E01 |
| Q-R-11 | Stiripentol | linked (iteration 1) | E02 |
| Q-N-02 | Lithium as a WWOX-specific modifier | (b), **linked now** | G01 (new): the same candidate as R-04 |
| Q-R-04 | Lithium (GSK3beta) | (b), **linked now** | G01 (new) |
| Q-R-02 | Memantine | (b), **linked now** | ~~G02~~ retired 2026-10-27 (follow-up): folded into W2's `F01_glutamate_receptor_node`, which carries the same Breton rows plus the human GRIN precedent and the adverse wild-type rat datum; tool compound d-APV only, memantine itself untested |
| Q-R-01 | AAV9-hSynI-WWOX | (a)+(b), **linked now** | C01 (existing, spike-wave discharges) + C04 (new, six other endpoint families) |
| Q-R-03 | Wnt / tankyrase inhibition | (a), **linked now** | D02 (existing, abstention; carries a route and no Track) |
| Q-R-05 | Ketogenic diet | (a), **linked now** | EB-KD-01 (existing, seizure rows; early-benefit directory) + E04 (existing, lactate/PDH) |
| Q-N-01 | mTOR inhibitors | (a), **linked 2026-10-27 follow-up** | EB-MTOR-AX-01 (abstention: mTOR activity in a WWOX-deficient neural system is unmeasured, as the record says; protein-level readouts exist in non-neural carcinoma cells) |
| Q-N-04 | Broad GABAergic push | (a), partial | EB-VGB-01 covers the vigabatrin limb only; benzodiazepines are uncovered, so a link would qualify half the record |
| Q-N-05 | Boosting WWOX expression alone | (a), **linked 2026-10-27 follow-up** | C03 (abstention) |
| Q-N-10 | Splice-switching ASO, canonical acceptor allele | (a), **linked 2026-10-27 follow-up** | C02 (abstention: no aberrant-to-normal transcript ratio exists) |
| Q-R-08 | Base / prime editing, splice-acceptor allele | (a), caution | C02 names editing and shares the missing transcript baseline; the modality differs, so the verifier decides |
| Q-N-11 | 4-PBA / TUDCA | (a), **linked 2026-10-27 follow-up** | A01 (a RECUPERO_PROFONDO class card; its assertions carry no scope labels, which the handoff now states) |
| Q-N-12 | HSP70 co-inducers (arimoclomol) | (a), **linked 2026-10-27 follow-up** | A05 (abstention) |
| Q-R-09 | Proteostasis modulation, SDR missense | (a), umbrella | A01-A05 are sub-levers of this record; linking all five would put three families' not-WWOX drug rows on one record, so the set is for the verifier to choose |
| Q-N-15 | Counting seizure control as developmental protection | (a), caution | EB-DEV-AX-01 (axis, no candidate); the record is an inference error, not an intervention |
| Q-N-07 | Digoxin (HIF1alpha) | (b) | none; four papers, three complete reads; a card is writable from the repository |
| Q-N-09 | pTyr33-WWOX peptide | (b) | none; three complete reads, three without a receipt |
| Q-N-13 | Pro-myelinating agents | (b) at measurement, **linked 2026-10-27 follow-up** | F02 (W2, scientist-c); its separate activity-manipulation question is not this record's |
| Q-N-14 | Antioxidants | (b) | none; eight papers, four complete |
| Q-N-16 | Pannexin-1 blockade | (b) | none; one complete reading, and its one datum (a point estimate in the adverse direction, never tested) is manifest entry 2 of the Breton 2021 reading |
| Q-N-17 | Tau-lowering | (b) | none; 56 papers; the WWOX/GSK3beta/Tau rows sit in the Wang 2012 manifest |
| Q-N-03 | Sodium-channel blockers | (c) | none; one paper, no receipt. EB-ETX-01 (a T-type blocker) must NOT be linked: different candidate |
| Q-R-06 | Anti-neuroinflammatory, class level | (c) | none; no compound and no endpoint named, so a card could only abstain |
| Q-R-07 | Bumetanide | (c) at measurement, **linked 2026-10-27 follow-up** | F03 (W2 abstention) |
| Q-N-06 | Lactate and blood biomarkers as readouts | (d) | E02/E04 hold the lactate observations but their route and candidate are interventions; this record is a biomarker, so a route would be wrong. Left `UNQUALIFIED` |

Classes: (a) a pertinent curated card exists and is not linked (eleven rows at measurement, counting Q-N-13 and Q-R-07 whose W2 cards landed meanwhile); (b) content is present in the repository and needs a card;
(c) the observations are insufficient to qualify anything beyond an abstention; (d) candidate, endpoint or context differ,
so a link would be wrong. For (a) rows the pertinence is judged from the record heading against the card's candidate and
disease assertion; the link has not been run or verified for them, and only the six queries above are linked.

**What the links changed (cards).** Route and Track: `UNQUALIFIED` to `BENEFICIO_PRECOCE` Track A for lithium, memantine
and the ketogenic record; `RECUPERO_PROFONDO` Track A for AAV9; `RECUPERO_PROFONDO` with Track left `UNQUALIFIED` for
Wnt (D02 states a route and no Track). Curated assertions arrive with their comparators and limits: 2 disease and 3 drug
rows for lithium (one `OPPOSES_DISEASE_CHANGE`, two `UNRESOLVED`, which *is* the specificity failure: wild type and
heterozygote responded as the null did), 2 and 2 for memantine, 8 and 16 for AAV9 (headline moves from the single-endpoint
`OPPOSES_DISEASE_CHANGE` of C01 to `CONFLICTING` once the study's other endpoints are rows: eight sign oppositions, two
measured nulls at day 10 glucose, six cells that cannot be compared), 5 and 3 for the ketogenic record. Evidence
scope is stated per reading only where a card cites it. The regenerated outputs are `join/` and the handoff
`repurposing_batch_selection_20261027_module.md`. Because the map gained one line per linked record, every later record's
`origin_line` moved: that is why all 28 derived cards report CHANGED in the run; the substantive differences are the six above.

**What the links changed (queue).** Honest measurement: the handoff's row kinds (SELECT / READ / REPLICATE / AUDIT) are decided
by the *dependence* (papers reached, depth, unaudited contradictions), and curated observations were consumed only in
REPLICATE rows; for these six records the row kinds and asks did not move (all six are AUDIT or READ for reasons the link does
not touch). What changed is a new section, "Records already qualified by a curated card", listing each linked record with its
cards, route, Track, row counts, comparison statuses and the card's own next measurement, so a batch starts from the card and
not from the records' papers. The committed `join/` outputs were also stale by two records (Q-R-11 and Q-DL-REPO-004 changed
by the 2026-10-27 batch commit without a regeneration); the regeneration absorbs that.

**Defects found and repaired (regression tests added).** (1) `qualification()` raised `KeyError` on any packet without a
`mission_dimensions` block, i.e. on every A-D and early-benefit card: they could not be linked. It now reads such a card's
route as written, leaves Track `UNQUALIFIED` unless a linked card states it, and names the silent card in `route_note`.
(2) `CARD_REF` could not name a `cards_early/` card (hyphenated ids) and `curated_packets` looked only in `cards/`: the
early-benefit cards were unreachable. (3) A record naming a card that cannot be found was skipped silently; the test now
fails on it. Two existing test fixtures encoded the old state of linked records (Q-R-01 as the example of an unqualified
reading; every `wnt`-axis card an abstention) and were updated, not loosened: the first now asserts both an unlinked
record (Q-N-07) and the per-reading scope of a linked one.

**Decisive links, for an independent verifier** (the producer cannot verify itself):
1. **Q-N-02 / Q-R-04 to G01.** The three genotype panels of Figure 7d (manifest PMID32000863 entries 0, 22, 27, 28): lithium
   suppressed the provoked seizure in wild type and heterozygote as in the null; the card must not read as a WWOX-specific
   signal. Also entries 2, 4, 23 (Ser9 dephosphorylation; heterozygote not intermediate). One trap: manifest PMID22193544
   entry 5 ("Ser9 unchanged") is a retinoic-acid differentiation context, not WWOX loss; the card says so and does not use it as a disease row.
2. **Q-R-02 to G02.** d-APV is a tool; the card says memantine was never given. Check that no field reads as a memantine result
   (`OPPOSES_DISEASE_CHANGE` is a sign comparison for the tool). The d-APV Results sentence is quoted from the article text, not a manifest entry; manifest PMID34634460 entry 2 reads the panel (bar absent, i.e. zero; washout about 1.85 times baseline).
3. **Q-R-01 to C01 + C04.** Each C04 row against `woree_rescue_reference_scaffold.md` section 2 and the manifest entries it names
   (40, 41, 10 carry repaired adverse audits not re-judged). Check that low-dose rows are written as a postponement or a non-graded
   equality, and that no row states a dose.
4. **Q-R-05 to EB-KD-01 + E04** (and E04's `target_census` of SLC16A1 now appears on the ketogenic card: confirm it does not mislead).
5. **Q-R-03 to D02.** Only a route and one disease-side row arrive; confirm D02's "GSK3 modulation" wording does not drag lithium
   (opposite direction on beta-catenin) into this record: lithium is deliberately NOT linked to D02.
6. **Scope vocabulary.** *Resolved 2026-10-27* (`../locator_audits/2026-10-27_radar_and_relabel_verification.md`, corrections 1 to 3; definition in `framework/scripts/repurposing_bridge.py`): mouse results (null, neuron-specific deletion) are marked `WWOX_EXPERIMENT_IN_DEE_SYSTEM`, which names the kind of system and never implies human or clinical transfer; fly neuronal Wwox RNAi stays `WWOX_BIOLOGY_OTHER_CONTEXT`; and scope is assigned by the kind of evidence first, so a re-analysed deposit (the knockout organoid rows) stays `COMPUTATIONAL_RESULT`.

**Concurrent work, noticed at landing.** Package W2 (scientist-c) landed `F01_glutamate_receptor_node`, `F02_myelination_activity_sign` and
`F03_bumetanide_chloride_gradient` in `cards/` while this package ran. Their file prefix `F` and the candidate ids `P4-F-01`/`P4-F-02`
collided with the first names chosen here; the lithium and memantine cards were therefore renamed `G01_lithium_gsk3` and
`G02_memantine_nmda` (candidate ids `P4-G-01`, `P4-G-02`) in a follow-up commit. `F01_glutamate_receptor_node` covers memantine
together with perampanel on the same bursting node as `G02`: the two overlap and no record links the W2 cards yet. If both are linked to
Q-R-02 the merged derived card will carry both sets of rows; whoever links the second one decides whether to merge them.

**Follow-up after the independent verification** (`locator_audits/2026-10-27_cardlink_independent_verification.md`). (1) C04: body
weight is equal at the two levels at P30 only (the low dose lags P15-P25; entry 41 withdrew "not graded at any age"); the P5 GFAP row no
longer cites entry 10 (a different panel); the MBP row now records that the printed Figure 6E labels may be the size of the reduction, not
the remaining fraction. (2) G02 was folded into F01: the label question is settled by a one-line definition in `repurposing_bridge.py`
(`WWOX_EXPERIMENT_IN_DEE_SYSTEM` = measured in a WWOX-deficient system that models the disease: patient case, patient-derived or engineered
knockout cells, organoids, animals; `WWOX_BIOLOGY_OTHER_CONTEXT` = outside such a model), under which the Breton neuron-specific
knockout rows and the Wwox-null mouse rows are `WWOX_EXPERIMENT_IN_DEE_SYSTEM`; F01 and F02 rows were relabelled accordingly in their
generator. Q-R-02 now links F01. (3) Seven further records linked: Q-R-07 to F03, Q-N-13 to F02, Q-N-10 to C02, Q-N-05 to C03,
Q-N-01 to EB-MTOR-AX-01, Q-N-12 to A05, Q-N-11 to A01 (its 5 rows carry no scope label; the handoff prints "without a scope label").
Not linked, by the verifier's reasons: Q-N-15, Q-R-09, Q-N-04, Q-R-08. Measured after regeneration: 12 derived cards remain UNQUALIFIED (16 are linked).

**Not verified.** The (a)-class pertinence of the remaining unlinked rows; the Q-R-08 and Q-R-09 judgements; whether the early-benefit
cards' silent Track should be written into those cards instead of read as silent; the new cards' figure readings (they carry
the manifests' own text, no new reading).

Nothing in this capability has produced a therapeutic recommendation, and no output of it is a
`DATO`. The clinical census is a retrieval record; the bridge's cards would be `IPOTESI`.

### Skip classification (iteration 3)

Source: the iteration-2 release battery (verdict `PASS WITH SKIPS (157 targets, 12 skipped)`, log in the session scratch, run from a `--no-hardlinks` clone with `files/` hard-linked). The count is test cases, not suites. Nothing was weakened; where a skip rested on an obsolete assumption it was repaired on the iteration-3 branch (last column).

| Skipped test (suite) | Actual cause | Class | What would unskip it / action in iteration 3 |
|---|---|---|---|
| `test_repository_surface_determinism` (the `.GIT` case) | the filesystem is case-sensitive, so `.GIT` cannot impersonate `.git` | environment | only a case-insensitive filesystem (macOS default); not a defect, stays a declared skip |
| `test_deepdive_manifest` (embedded-font CMap test), 1 | the fixture hard-coded a macOS font path (`/System/Library/Fonts/Supplemental/Arial.ttf`); the Linux host has DejaVu | obsolete assumption | **repaired**: the test now picks the first installed TrueType font (macOS or Linux) and still skips only when none exists; it now runs and passes |
| `test_paper_packet`, 3 (nothing-acquired procedures, 2 tests; no-surface report, 1) | the fixture PMID 33914858 was read on 2026-10-03, so "nothing acquired" became false | obsolete assumption | **repaired**: the fixture is now a reserved synthetic identifier (99999903) that can never be acquired; the premise check is kept and the assertions are unchanged; the three tests run and pass |
| `test_paper_packet`, 2 (PMID 16223882 crops) and 1 (PMID 28373548 crops) | the page-adjudication PNG crops are gitignored (`disease-models/*/research/page_adjudications/**/*.png`) and a clone does not carry them | environment (battery clone) / missing corpus | copy the gitignored crops into the battery clone next to `files/` (they exist in the root checkout); not done, the battery recipe is unchanged |
| `test_surface_census` (pinned `PMID17803050_Suzuki2007.html`) | the file is absent from `files/fulltext/` in the root checkout as well, not only in the clone | missing corpus | acquire that full text (a deposit the laboratory does not hold); not searched by hash in this iteration |
| `test_derive_dismech_sidecar` (`--audit-local-sources`) | the audit reports PAPER 055 and PAPER 056 `artefact_absent`, also in the root checkout | missing corpus | the two artefacts present in `files/`; not searched by hash in this iteration (`evidence_presence.py --search` is the route) |
| `test_mandate_continuity`, Stop hook | `.claude/settings.json` carries no Stop hook; the file is operator-owned (the deployment snippet is tested separately) | environment (operator-owned configuration) | the operator merging `deployment/claude_settings_mandate_hook.json`; not done here, actors may not write it |
| `test_mandate_continuity`, live record | the test pinned `ALDAZ-EXEC-20260913.json`, withdrawn into the recovery inventory (commit d626cde2) and not in the public edition | obsolete assumption | **repaired**: the test now parses every `ORCH-*.json` record that holds a queue (8 in this checkout, as sub-tests); it skips only when none exists |

After the repairs 5 of the 12 skipped cases run (font 1, nothing-acquired fixture 3, live record 1) and 7 remain declared skips (case-sensitive filesystem 1, page crops 3, Suzuki 1, dismech audit 1, Stop hook 1), none of them a code defect. Measured on this branch for the touched suites only; the full battery has not been re-run.

### Matching v3 pilot (30 October 2026)

[Operator guidance, verbatim](matching_guidance_v3.md), with a
[small implementation in the existing ranking](ranking_it8_p9_20261029/README.md#matching-v3-pilot--30-october-2026):
four contrasting cases, five compound–action–context–benefit relationships,
three concrete regression fixtures. Research questions and scoped development
requirements are separate; no efficacy score or top-list change.
