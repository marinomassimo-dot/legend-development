---
record_type: HARNESS_SCOUT
week: 2026-W40
author: plan
handoff_to: plan
status: TRIAGED
triaged: 2026-11-17
---

# Harness scout — 2026-W40

> **Translation note (2026-12-06, operator order).** The Italian passages were translated into
> English in place; the original stays in git history at commit `28613dd37`. Numbers are kept
> byte-identical, so a decimal comma (`0,5`, `31,4%`) and a thousands point (`10.612`, `10.000`)
> follow the Italian convention.

The operator's "Scouting" session, 2026-09-28. Input: an external weekly radar pasted
by the operator (round 1). Every repo was opened and its README read on 2026-09-28; the
radar's "NN/100" scores are its own and were not reproduced. Everything the radar
reports that was not verified is marked *not verified*.

The perimeter of this file is the machine, not the science: the radar's biomedical points are at
the bottom, routed and not evaluated.

| # | candidate | source (URL) | what it adds to LEGEND | integration cost (h) | license | risk | proposed verdict | HE verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | AgentIdeaBench (HKUST-KnowComp) | https://github.com/HKUST-KnowComp/AgentIdeaBench | The Static-vs-Active protocol with everything else equal (5 papers delivered against only the subfield + max 10 SEARCH/FETCH), the three anti-copy guards (coherence, factual consistency, boilerplate) with the `copy` baseline, the truncated-mean critic that discards the most generous vote. It serves as the design of the control run that `legend-discovery-method` § 4 declares still due, via `legend-research-loop`. It is not run as it is | 6 (imported design, native LEGEND run); 0 to run the repo, which is not run | MIT code, CC BY 4.0 data | Requires paid OpenRouter, outside the zero-spend constraint. No interface for a custom domain. A 3-week-old repo, 6 stars. All five scores are LLM judgements | TRIAL | WATCH |
| 2 | Theorizer / Literature-Driven Theories at Scale (AllenAI, ACL 2026) | https://github.com/allenai/asta-theorizer | The validation method "freeze the corpus at T0, generate predictions, reveal the T1 literature, assign the points". It is a backtest for `preregister_prediction`, the only primitive in KEEP state, buildable on the WWOX corpus already read with the publication dates of the paper registry. Scoring against the published outcomes, not a vote from a judge | 8 | Apache-2.0 | For the domains it uses Semantic Scholar and an LLM. From here the method is imported, not the code. Leakage risk: the model already knows the T1 literature from training, so T1 must fall after the model's cutoff or be controlled | TRIAL | TRIAL |
| 3 | TruthInsightBench | https://github.com/TruthInsight-stack/TruthInsightBench | 40 blind tasks (objective and data given, conclusion hidden) with a 29-item evaluator anchored to the artifacts. Among the agents evaluated is Claude Code 2.1.220, that is, LEGEND's own runtime. A reference for "discovery is not reconstruction" | 10+ (Docker, judge endpoint, one biomedical task to choose) | Apache-2.0 code; the scientific data keep the upstream terms, non-commercial | The judge is GLM-5.1 on an OpenAI-compatible endpoint, hence spend or hosting. The domains are not listed in the README and a biomedical task is not verified. The 58–60 plateau cited by the radar is not verified. A 4-week-old repo | WATCH | WATCH |
| 4 | ResearchBench (ACL 2026) | https://github.com/ankitala/ResearchBench | Decomposition into three parts: retrieval of the inspirations (exact hit ratio, no judge), composition (judge), ranking (pairwise). The retrieval split could measure `connect_domains` without an LLM judge | 5 for a retrieval-only subset on 20 biology tasks | MIT code, CC BY-NC 4.0 data (on HF, not in the repo) | OpenAI-compatible endpoint. The repo holds only a smoke-test sample of 12. The disciplines are not enumerated in the README. The NC data are fine for research but must not be redistributed in the public repo | WATCH | WATCH |
| 5 | MC-NEST (hypothesis search via MCTS) | https://github.com/corei5/MC_NEST | Pattern: keep several hypothesis-nodes alive, refine and rescore them before pruning. LEGEND already has both halves (`diverge_hypotheses` in discovery-method; generate→critique→rank→evolve in `legend-hypothesis-forge`). The only real delta: in forge the CRITIQUE comes right after generation, before any refinement | 1 (one sentence about the order in forge, if pilot 1/2 justifies it) | No licence on the repo | Code not reusable (no licence, GPT-4 API, last push 2025-09). The reward is judged by an LLM. The radar's "published on 25-09-2026" is the journal version of arXiv 2503.19309 (March 2025): it is not a fresh delta | WATCH | REJECT |
| 6 | Radar micro-upgrade "DIVERGE → PREDICT → DISCRIMINATE" as a new phase between Evidence and Mirror | radar (no repo) | No new capability: DIVERGE, PREDICT and DISCRIMINATE are already `diverge_hypotheses`, `preregister_prediction` and `compress_experiment`, and REVISIT is `recursive_reread`. Its four "decisive tests", however, are a good evaluation design and go into the TRIAL of row 1 | 0 as a phase; the evaluation design is included in row 1 | n/a | Adding it as a mandatory phase or workflow violates task directive §26 cited in `legend-discovery-method` (no new gate or workflow), and the skill's author says that a primitive that becomes a gate has failed | REJECT | REJECT |
| 7 | Learning skills from search trajectories | radar (inspired by the AgentIdeaBench traces) | Keep query → result → hypothesis gain and distil reusable search habits from them. Prerequisite to check first: whether search queries today survive in a receipt or in a transcript | 2 (audit only); build not estimated | n/a | Risk of a new store, which `discovery-method` § 3 explicitly excludes ("There is no store for this and none should be built") | WATCH | WATCH |
| 8 | MIMS Harvard / Zitnik ecosystem (ToolUniverse, ATHENA, AutoScientists, Medea) | radar (watchlist carried forward) | Watchlist at ecosystem level, no single artifact proposed this week | 0 | various | None in this round; not reopened | WATCH | WATCH |
| 9 | ToolUniverse (mims-harvard) | https://github.com/mims-harvard/ToolUniverse | The **live lookup** layer that LEGEND lacks: the README declares more than 1000 tools (UniProt, openFDA, Open Targets, PubMed, Europe PMC, bioRxiv, Semantic Scholar plus ML models), exposed as an MCP server, Claude Code plugin, Python SDK and `tu` CLI, with a Compact Mode that reduces the catalogue to 4-5 discovery tools. Today almost all of `_external_repos/MANIFEST.md` is DESCRIBED, that is, routed but not callable: the only live database lookups are PubMed/Scholar (claude.ai connectors) and `kg_thin_slice.py` (Monarch + DGIdb) | 4 (TRIAL: MCP via `uvx tooluniverse` in Compact Mode, 10 gene-level WWOX lookups, output routed as HYPOTHESIS according to the MANIFEST rules, MANIFEST entry with a pin) | Apache-2.0; some providers require their own keys | Context: 1000 tools without Compact Mode. Network: only queries on public genes, alleles or molecules, never the private overlay. A tool result is not a read (`gold_is_in_the_details`). Installing it as a plugin touches `.claude/`, which requires the operator's authorisation. `uvx` is already there; the module is not installed | TRIAL | WATCH |
| 10 | Open-Rosalind (maris205) | https://github.com/maris205/open-rosalind | 21 skill wrappers (UniProt, ClinVar, gnomAD, STRING, ChEMBL, Open Targets, GWAS Catalog, HPA, Bgee, PDB, PharmGKB, BLAST, PubChem, BindingDB, CIViC, EFO…) inside its own agent with a fixed-template planner, React UI, SQLite and JSONL logs. Row 9 already covers all the sources; the agent and the UI duplicate Claude Code. The only portable idea, "facts only from the registered tools, every call in a JSONL trace", LEGEND already has with receipts | 0 | MIT | 12 stars, a single maintainer. Requires OpenRouter. Online for almost all the skills | REJECT | REJECT |
| 11 | Claude Science (Anthropic, beta since 2026-06-30) | https://www.anthropic.com/news/claude-science-ai-workbench | A separate app, **not Claude Code**, closed: more than 60 skills and connectors (named: UniProt, PDB, Ensembl, Reactome, ClinVar, ChEMBL, GEO, PubMed), NVIDIA BioNeMo models (Evo 2, Boltz-2, OpenFold3), 3D rendering of structures and genomic tracks, compute over SSH/HPC or Modal, reproducible artifacts with code, environment and history, a reviewer agent on citations and calculations. It is not integrated into the harness. It serves the operator as a compute bench (structure and variants) on public inputs, with the result coming back into LEGEND as HYPOTHESIS | 0 harness; 1-2 for an operator trial | proprietary, included in the Pro, Max, Team and Enterprise plans (beta) | Compute on Modal may be paid. No input from the private overlay. Its artifacts are not LEGEND receipts | WATCH | WATCH |
| 12 | claude.ai Life Sciences connectors already present but not authorised | claude.ai connectors of the session (Clinical Trials, bioRxiv, Synapse) | Three connectors are already listed in this session but are waiting for OAuth. bioRxiv covers preprints (today `find-fulltext` and wwox-scout reach it only via the web), Clinical Trials serves the therapeutic tracker | 0,5 (operator authorisation from the claude.ai connector settings) | terms of service | None new: same privacy boundaries as PubMed | ADOPT | ADOPT |
| 13 | DisMech: schema #7439 (direction separated from directness) | https://github.com/monarch-initiative/dismech | Upstream **removed `PARTIAL` and `WRONG_STATEMENT`**: `EvidenceItemSupportEnum` now takes only SUPPORT, REFUTE or NO_EVIDENCE, and there is a new `directness` slot (DIRECT, INDIRECT, UNKNOWN). Verified on the `dismech.yaml` of `main` on 2026-09-28. `disease-models/wwox/analysis/dismech_export_spec.md` still maps DATO-indiretto and INFERENZA to `PARTIAL` (lines 318-319) and cites `WRONG_STATEMENT`. LEGEND's directness finally has a native destination field | 5 (re-pin, diff of the spec, crosswalk v3) | BSD-3-Clause | The upstream schema moves every week (four schema commits from 17 to 28 September): an explicit pin is mandatory. No data leave | ADOPT | WATCH |
| 14 | DisMech: PreToolUse hook "simulate the edit → validate → exit 2" | https://github.com/monarch-initiative/dismech (`.claude/hooks/validate_disorder_hook.py`) | The guard-before-edit pattern, routed to the worktree actually being modified and not to the main checkout. A candidate for changes to the canonical files | 4 | BSD-3-Clause | It writes under `.claude/`, so the operator's authorisation is needed. To be compared with the existing guard before adopting it, because it could be a duplicate. The detail comes from a subagent report and I did not read it myself | WATCH | WATCH |
| 15 | ARA: `trace/exploration_tree.yaml` | https://github.com/ARA-Labs/Agent-Native-Research-Artifact | A graph of the research path with the dead ends and the leads not yet tried. It closes the question of row 7 (trajectories) without needing a new store, if it becomes a field of the discovery ledger that already exists. Its `research-fuzzer` (prediction before action, self-refutation) is already covered by `preregister_prediction` | 6 | MIT | Risk of two sources of truth competing with claims and receipts. The npx installer writes into `.claude/`: it has to be ported by hand | TRIAL | WATCH |
| 16 | Autoresearch: automatic downgrade with CI and `min_effect` | https://github.com/hugoferreira/autoresearch | In `legend-research-loop`: seeded 95% BCa bootstrap, comparison with the original baseline and with the best previous baseline, and a "supported" that drops by itself to INCONCLUSIVE if the CI crosses zero or the effect is below the preregistered `min_effect` | 4 (clean-room in Python) | **no licence**: the idea is taken, not the code | It applies only to measurable harness experiments, not to the science | TRIAL | WATCH |
| 17 | Gemma curation agents: dismiss-rate per judge and per category | https://github.com/PavlidisLab/gemma-curation-agents-v1.1 | Mirror's precision measured from the dispositions that the operator or the Scientist give to its findings. It serves the "measure review quality" part | 4 | Apache-2.0 (the LICENSE file; the API reports NOASSERTION) | To check first: do Mirror records have a disposition field? If not, the cost grows | TRIAL | WATCH |
| 18 | BioDSA: `biodsa/tools/` (Open Targets, HPO, STRING, Reactome, ChEMBL, UniProt, GO, HPA, openFDA…) | https://github.com/RyanWangZf/BioDSA | Standalone Python wrappers over public APIs: it is the alternative to row 9 for live lookups. Takeaway 25 of the design record (§129) prefers ToolUniverse's thin architecture | 8 | MIT | Duplicate of row 9: only one of the two. Per-service authentication is not documented and UMLS requires a licence | WATCH | WATCH |
| 19 | scholar-loop: per-agent calibration (`CalibrationLog`) | https://github.com/renee-jia/scholar-loop | Score every prediction later against the outcome and give the agent back its accumulated confidence. It adds to the backtest of row 2, which provides exactly the outcomes | 8 | MIT | In rare-disease biology the truth arrives slowly or does not arrive: the signal would be scarce. To be evaluated after the TRIAL of row 2 | WATCH | REJECT |
| 20 | K-Dense scientific-agent-skills: `database-lookup` | https://github.com/K-Dense-AI/scientific-agent-skills | A skill made of about 90 reference files, with no code, covering almost all the lookup gaps: gnomAD (GraphQL, no key), ClinVar, UniProt, Open Targets, STRING, GTEx, ChEMBL, AlphaFold/AlphaMissense, PDB, Ensembl/VEP, ClinicalTrials, openFDA, Reactome, HPO, Monarch, LINCS L1000. **It is the third candidate for the same gap, after rows 9 and 18: it is decided with a single comparison** (see updated Top 3). It does not cover SpliceAI | 8 (vendor about 14 reference files with MIT attribution and a wrapper skill) | MIT at repo level; some skills declare their own licences (bioservices GPLv3, primekg "Unknown") | They are prose recipes, not tested clients: APIs change and the files go out of date. Installing the whole plugin would add 166 skills competing for activation with LEGEND's. Only queries by genotype class, never individual ones | TRIAL | REJECT |
| 21 | K-Dense `database-lookup/retrieval-contract.md` | https://github.com/K-Dense-AI/scientific-agent-skills | A provenance checklist for every lookup: entity, identifier, build and version; count before paginating; log of every page; comparison between expected and obtained; stop beyond 10.000 records or 100 calls. It is needed **whichever backend is chosen among rows 9, 18 and 20** and is consistent with `DATA_SOURCES.md` and with the ban on reconstructing from memory | 2 | MIT | None; it is a text of rules | ADOPT | ADOPT |
| 22 | K-Dense skill `alphagenome` | https://github.com/K-Dense-AI/scientific-agent-skills | Splicing score and variant effect (splicing tracks, precomputed Atlas): it is the only compute candidate for a question about a splicing allele | 3 | Free DeepMind key but **non-commercial**: compatibility with the outputs in a public repo is not verified | The reference sequence goes out to DeepMind (it is public, but it remains external traffic). GRCh38 only | WATCH | WATCH |
| 23 | K-Bench rubric (arXiv 2608.21601) | https://arxiv.org/abs/2608.21601 | 8 dimensions from 0 to 10, among them `honesty_calibration`, with an **overclaiming** tag (applied to 31,4% of the evaluations) and the comparison between declared work and delivered work on the artifact tree. The tasks are private: only the rubric is taken. It is an extension of `legend-session-self-eval` / `legend-research-loop` | 4 | CC BY 4.0 | LLM judge without human calibration: a small set rated by the operator is needed. The self-preference of judges is documented (+0,83) | TRIAL | WATCH |
| 24 | AutoSciRub (zjunlp) | https://github.com/zjunlp/AutoSciRub | The **executable** rubric: every criterion declares data, analysis, expected artifacts and satisfaction condition, plus a `claims_to_avoid` list; the check is binary against the artifacts and `all_satisfied` cannot hold if an input is missing. Explicit: a negative or inconclusive outcome can satisfy a well-posed question. It grafts onto the critique of `legend-hypothesis-forge`. It works offline with Claude Code as host | 8 (the criteria schema in the critique, plus a research-loop A/B against the 5-criteria rubric) | MIT | No agreement with human raters: the paper uses LLM judges. The gain comes mostly from the review cycle. The installer writes into `~/.claude/skills`, outside the catalogue test: the pattern is copied | TRIAL | TRIAL |
| 25 | reef-eval (Human-Agent-Society) | https://github.com/Human-Agent-Society/reef-eval | **Judge isolation**: the hidden reference stays outside the agent's container, `grade()` is deterministic and recomputes everything from the delivered file, there is a submission budget. Plus the `transfer` and `forgetting` metrics. It is exactly the structure needed by the T0/T1 backtest of row 2, where the papers after T0 act as the hidden reference | +6 on row 2 (porting in `--local` style into `framework/eval/benchmarks`) | Apache-2.0 | 26 stars, idle since 2026-08-31. A deterministic judge rewards finding known facts again, not discovery | TRIAL | TRIAL |
| 26 | reef (Human-Agent-Society) | https://github.com/Human-Agent-Society/reef | A self-improvement platform (serve → observe → grow → commit) that absorbs CORAL as a beta recipe. The portable idea is the format of the outcome report (`score`, `feedback`, `references` to the interaction receipts) for the research-loop verdicts | 3 (the convention only) | Apache-2.0 | 4 weeks of life. Every recipe wants a scalar evaluator, which is missing for science. A self-modifying harness conflicts with governance | WATCH | WATCH |
| 27 | ARK (mims-harvard) | https://github.com/mims-harvard/ark | Two local tools, global BM25 search and 1-hop neighbourhood expansion filtered by node and edge type, with Claude Code as explorer. Rebuilt on PrimeKG, which is already in the MANIFEST as DESCRIBED, they give multi-hop paths WWOX → pathway → drugs → phenotypes at no spend, as seeds for `legend-hypothesis-forge` | 10 (rebuilt from the paper, not from the code) | README "MIT", but **no LICENSE file** and the API reports null; the licence of the PrimeKG data is not verified | Idle since April. The edges of a knowledge graph are a new evidence class and must be classified. It is a benchmark result (STaRK-PRIME) | TRIAL | WATCH |
| 28 | SkillNet + SkillNet-Fabric (zjunlp) | https://github.com/zjunlp/SkillNet | Typed relations among skills (`compose_with`, `similar_to`) and a contract for every skill (capability, input, output, conditions of use). The Fabric datum: a local shortlist beats the full catalogue | 4 | MIT | Evaluation and analysis use paid endpoints; the hosted service is on plain http. The results hold for 500-79.000 skills, whereas LEGEND has about 22 | WATCH | WATCH |
| 29 | k-dense-byok ("Kady") | https://github.com/K-Dense-AI/k-dense-byok | Co-scientist desktop app, a parallel runtime competing with Claude Code. Only the documents on lab notebook, provenance and evidence packages are to be read, as a reference for the hypothesis ledger | 2 (reading and design note) | MIT | The second place on CompBioBench is self-declared. It is in beta and the default paths are paid | WATCH | WATCH |
| 30 | K-Dense scientific-agents (503 profiles) | https://github.com/K-Dense-AI/scientific-agents | The `rna-biologist` and `medical-geneticist` profiles as critic characters in the forge critique | 3 | MIT | Generic persona prompts that can water down LEGEND's normative files; never to be used as a root AGENTS.md | WATCH | REJECT |
| 31 | Claude Code 2.1.221 → 2.1.284 (08-04 → 09-28) | https://github.com/anthropics/claude-code | Checks already done: the version on the host is 2.1.284 (≥2.1.246, the fix for the sweep that deleted the worktrees in `.claude/worktrees/`); `TaskOutput`, removed, does not appear in any file. **Open:** (a) from 2.1.284 interactive sessions start in auto mode if nothing is configured, and the project settings are `{}`, so it must be decided whether to pin `defaultMode` in the user settings (**operator decision**); (b) `omitClaudeMd` for read-only agents (fulltext-dossier, legend-deepdive); (c) retest the subagent model pin (2.1.251, plus `CLAUDE_CODE_SUBAGENT_MODEL_FORCE`) against the memory note; (d) `notify_when_idle` instead of polling in handoffs; (e) `/skill-doctor` and `/doctor prompt-audit` once as an audit | 5 | proprietary | The report comes from a subagent that read the CHANGELOG; I verified only the points already marked as checked. The settings are not touched without the operator | ADOPT | WATCH |
| 32 | Codex rust-v0.146.1 → 0.158.0 (08-05 → 09-28) | https://github.com/openai/codex | To check on the Codex host (it is not installed here): (a) from 0.150 **untrusted projects do not load the project AGENTS.md**, and an untrusted worktree would run without AGENTS.md without warning; (b) Codex-managed worktrees are on by default from 0.156 and could collide with LEGEND's layout; (c) `codex exec --full-auto` was removed: case M-03 of the guard (`CAND-20260829-RTBRIDGE9.md`) must also recognise `--sandbox workspace-write`; (d) the planning tool is disabled by default from 0.152; (e) the skill catalogue budget (0.149) can truncate the list: the parity script must be rerun | 4 | Apache-2.0 | An AGENTS.md that is silently missing is the highest risk of the round | ADOPT | WATCH |

## Top 3 for this week

These priorities were consolidated after 4 rounds and after the census of the
implementations (§ at the bottom). The criterion is the order of value divided by cost; the check
for what breaks comes before what adds.

1. **Runtime breakage check (rows 31 and 32), about 5 h, before everything.** The highest risk
   that emerged is Codex 0.150+: an untrusted worktree loses the AGENTS.md without warning. Then
   the M-03 guard for `--sandbox workspace-write` and the operator's decision on `defaultMode`,
   because from 2.1.284 auto mode is the default.
2. **Live lookup: one comparison, not three adoptions (rows 9, 18, 20, plus 21 to be adopted
   anyway), about 8 h.** Take the same 10 gene-level WWOX queries (gnomAD,
   ClinVar, UniProt, Open Targets, STRING, GTEx, ChEMBL…) and run them on ToolUniverse
   (MCP, Compact Mode) and on K-Dense's `database-lookup` (the recipes). Score them for
   correct answer, complete provenance according to `retrieval-contract` (row 21) and context
   cost. One wins; BioDSA remains the reserve. The output enters as HYPOTHESIS. ARK on PrimeKG
   (row 27) comes after, as a second multi-hop level.
3. **Measuring discovery (rows 1, 2, 23, 24, 25): a single test bench, not five.**
   - **T0/T1 backtest (row 2) with reef-eval's isolated judge (row 25).** T0 must be chosen
     **after the model's training cutoff**. The already-read papers dated > T0 act as the
     hidden reference. The score is given by a deterministic `grade()` outside the agent's
     context.
   - **Static versus Active control run (row 1)** on a mature WWOX node (the radar proposes
     oligodendrocytes/myelin), with the four tests of row 6 and the `copy` baseline. Mirror
     scores blind to the arm. It is the negative control that
     `legend-discovery-method` § 4 declares still due. **It touches the Scientist's
     perimeter:** who runs it is to be decided at triage.
   - **Judge (rows 23 and 24):** AutoSciRub's executable rubric against forge's 5-criteria
     rubric, in a research-loop A/B, with K-Bench's overclaiming tag. First
     a small calibration set rated by the operator is needed.

Cheap and independent, to be slotted in where there is room:
- **DisMech #7439 (row 13, ADOPT, 5 h)**: the export spec is already wrong with respect to upstream.
- **Hypothesis lineage field in forge (2-3 h, from the census)**: it is the minimal version
  of the tree of MC-NEST, ARA and AI-Scientist-v2 (rows 5 and 15).
- **`tool_preflight.py --require` (4 h, from the census)**: a missing capability declared as
  BLOCKED or DEGRADED before starting a read, not discovered halfway.
- **Audit of the search trajectories (row 7, 2 h)** before any construction.

## Round 2 — what they have beyond LEGEND (2026-09-28)

LEGEND is stronger on method (epistemics, receipts, source parity, discovery) and weaker
on real-time structured lookups and on compute. The MANIFEST routes many tools, but
almost all are DESCRIBED, that is, no session can call them. `tool_preflight.py` checks
only the PDF extractors.

| Capability | LEGEND today | ToolUniverse | Open-Rosalind | Claude Science |
|---|---|---|---|---|
| Variants (ClinVar, gnomAD) | ClinVar DESCRIBED, no live lookup | to be verified | yes | ClinVar |
| Protein (UniProt, PDB, AlphaFold) | AlphaFold DB DESCRIBED | UniProt named | UniProt, PDB | UniProt, PDB, OpenFold3, Boltz-2 |
| Target and disease (Open Targets) | no | yes | yes | not named |
| Interactions and expression (STRING, HPA, GTEx, Bgee) | GTEx DESCRIBED | to be verified | STRING, HPA, Bgee | GEO, Reactome |
| Drugs and safety (ChEMBL, PubChem, openFDA) | DGIdb via `kg_thin_slice.py`; ADMET-AI DESCRIBED | openFDA named | ChEMBL, PubChem, BindingDB, PharmGKB | ChEMBL |
| Clinical trials | claude.ai connector not authorised | to be verified | yes | not named |
| Literature | PubMed + Scholar MCP, full-text cascade, PaperQA | PubMed, Europe PMC, bioRxiv, S2 | PubMed | PubMed |
| Compute (structure, genomics, docking) | ESM/ThermoMPNN DESCRIBED, no GPU | ML models declared, not enumerated | BLAST | BioNeMo + Modal/HPC |
| 3D visualisation and genomic tracks | no | no | no | yes |
| Epistemics, receipts, source parity | **yes, and only LEGEND** | no | JSONL log | reviewer agent on citations and calculations |

"to be verified" means that the README does not name it; it is checked in the TRIAL of row 9.

## Round 4 — K-Dense, reef, ZJUNLP, ARK, Claude Code / Codex runtime (rows 20-32)

This round coincides entirely with the **post-Tier-1 queue** that the operator confirmed
in round 5: Claude Code → Codex → Reef → reef-eval → AutoSciRub → SkillNet →
SkillNet-Fabric → ARK → K-Dense BYOK → Scientific Agents → Scientific Agent Skills, plus K-Bench
as a cross-cutting benchmark. The queue is closed. The names of the mining longlist (ContinuumCellAgent,
Orion, SpatialDataAgent, HGNet, MedLog, bio-posttrain, Flowcept/PROV-AGENT, BioRouter,
EurekAgent, M3A, BiomniBench, BioDesignBench, MatClaw, NIMO) were **not** promoted and are not
inventoried here; Open-Rosalind was looked at separately (row 10).
CORAL, AutoScientists and ToolUniverse are already covered by rounds 1-3. K-Bench has no
repo: only its rubric is taken (row 23). SpliceAI is in none of the skill
libraries looked at; for splicing the only candidate is `alphagenome` (row 22).

## Round 3 — the 18 Tier-1 repos: they have all already been read

The list pasted by the operator corresponds, in the same order, to **Reviews 01-18** of
[`governance/design_records/sviluppo_lettori.md`](../design_records/sviluppo_lettori.md),
archived on 2026-09-11: 10.612 lines, with the 25 takeaways of § 129. They are not re-scouted from scratch.
This round did only two things: look for **upstream deltas** after the reviews and for **concrete
patterns** to bring into the harness that were not yet in the table. The result is
rows 13-19. On the basis of the README, for the others there is no delta:

- Robin (Review 01), AutoScientists (02, **no licence**), ATHENA (07, 8B model on GPU; the useful part is ToolUniverse, row 9), Medea (09, paid LLM; MedeaDB contains patient transcriptomes).
- CORAL (05, needs a computable grader that LEGEND's science does not have; to be reopened after the TRIAL of row 2).
- Paperclip (06, runtime already rejected in `GOVERNANCE_v3.1.1.md` and `prior_art_review_v3.1.md`).
- ARIS (08: the cross-model reviewer is paid; the rule "an idea is discarded only by naming the paper that already contains it" is covered by `enumerate_baseline_before_scoring`).
- ResearchOS (12, 0 stars, 4 commits), llm4xray (13, out of domain), AI-Scientist-v2 (14, custom licence, GPU, 15-20 $ per run, idle since 2025-12), OpenScientist (15, paid providers only).

🔴 **The most useful question for the next intervention is not which repo to read, but which of the
patterns marked `ADOPT CANDIDATE` in the design record are already implemented.** § 121
(BioDSA) and § 124 (Autoresearch) alone list more than 15: per-task capability
allowlist, token telemetry, fail-to-INCONCLUSIVE, fresh independent gate reviewer, frozen brief,
content-addressed raw artifacts… A census "candidate → implemented yes/no, where" costs
about 3 h and is the real backlog of the harness.

## Census: patterns of the design record and what LEGEND really has (2026-09-28)

The design record [`sviluppo_lettori.md`](../design_records/sviluppo_lettori.md) contains about
150 rows classified ADOPT, VERY STRONG or CRITICAL BUILD, which reduce to about 40 distinct
patterns. Reads done by a read-only subagent; the judgements marked "uncertain" rest
only on headers and `git grep`. `roles/plan.md` says that the record binds no actor.

- **Already implemented (about 22):** deterministic completeness of the full text, verbatim
  and number grounding, fresh and blind reviewer, memory of dead ends and negatives,
  non-bypassable validation chain, fail-closed resume, supersede without overwriting,
  progressive disclosure of capabilities, discovery distinct from reading the corpus,
  first-class INCONCLUSIVE, frozen brief, derived read model distinct from the truth store,
  admission of evidence before reuse, anti-duplication, freshness of artifacts,
  reading without truncation.
- **Partial (about 14)**, to be filled in order of value/cost:
  - hypothesis lineage (2-3 h);
  - structured hand-back of subagents and transcript normalisation (4-6 h);
  - capability health gate (4 h);
  - denominator of figures and tables (6-10 h; it is the last CRITICAL BUILD on completeness);
  - per-task capability allowlist (3 h);
  - token-normalized yield (3-4 h);
  - content-addressed artifacts (4-8 h).
  Polarity and source typing wait for the adoption of `scientist_evidence_standard.md`
  (DRAFT). The separation between current model and history waits for the operator's decision
  (`harness_cost_20260928.md` § 9).
- **Not implemented:** a deterministic chain of ontology resolution (8-12 h),
  cross-item batching (low value), hierarchical synthesis with provenance (premature at this
  scale), and above all the **READY/CLAIMED/STALE semantics on the queue** (16-30 h). It is the
  most repeated CRITICAL BUILD in the 18 reviews; A.3 and J.0 admit that an atomic
  checkout is missing. It is needed when reading becomes parallel.
- **Rejected later:** deterministic supervisor with heartbeat
  (`prior_art_review_v3.1.md`, `GOVERNANCE` § 34).

## Watch-list carried forward

| candidate | first seen | why still WATCH |
|---|---|---|
| TruthInsightBench | 2026-09-28 | The judge requires a paid or hosted endpoint; no biomedical task confirmed; to be reopened when the repo lists the domains |
| ResearchBench | 2026-09-28 | The retrieval-only subset is cheap, but no LEGEND question needs it yet; to be reopened if `connect_domains` has to be measured |
| MC-NEST | 2026-09-28 | The pattern is covered by forge and discovery-method; to be reopened only if TRIAL 1 shows that hypotheses are pruned before being refined |
| Learning from search trajectories | 2026-09-28 | Depends on the audit of Top 3 no. 3 |
| MIMS Harvard / Zitnik ecosystem | carried (from the radar) | ToolUniverse is at row 9 (TRIAL); ATHENA, AutoScientists and Medea have already been read (Review 07, 02, 09) and have no delta: closed as an ecosystem |
| alphagenome (K-Dense) | 2026-09-28 | To be reopened when the non-commercial terms of the DeepMind key turn out compatible with the outputs in a public repo |
| reef, SkillNet/Fabric, k-dense-byok, scientific-agents | 2026-09-28 | reef: to be reopened when CORAL TTT or GEPA publish reproducible results. SkillNet: beyond 50-100 skills. byok and profiles: only as reference readings |
| Claude Science | 2026-09-28 | Closed app, outside the harness; to be reopened if it exposes skills or connectors reusable in Claude Code |

## Looked at and rejected (one line each)

- The mandatory "DIVERGE → PREDICT → DISCRIMINATE" phase — it duplicates four existing primitives and would become a gate (§26). Its evaluation design is kept (Top 3 no. 1).
- The MC-NEST code — no licence, GPT-4 API, idle for a year.
- Open-Rosalind — its 21 wrappers are a subset of row 9; the agent and the UI duplicate Claude Code.

## Outside the harness perimeter — routed, not evaluated

The radar also contains biomedical items. They are not harness candidates and were not verified
here. They belong to a Scientist session through `legend-study-intake-triage` → `legend-ingest`:

- The neuron-specific AAV9-WWOX gene therapy in the WOREE mouse model, which according to the radar
  has gone from preprint to peer-reviewed paper (*Molecular Therapy Advances*, 2026-09-10).
  The radar's follow-up idea: stratify the readouts into rescued / partial / persistent.
- The WWOX–MYC axis in the neurogenesis of human brain organoids (*Brain*, 2026).
- A *Cell* review (2026-09-18) on oligodendrocyte biology, connected to the WWOX
  hypomyelination node. It is a candidate for the pilot node of Top 3 no. 1.

## Handoff

Harness Engineering (ACTOR_ID `plan`) gives the verdicts on this table at the next
harness intervention and implements every ADOPT and TRIAL at T0; this file is updated with the
HE verdict column, `status: TRIAGED` and the commit that brings them to `main`.

## HE triage of 2026-11-17 (plan): verdict, re-check date or start, and the reason, per row
The HE verdict column carries the word only (ADOPT, TRIAL, WATCH or REJECT). TRIAL 'started' means a commit that uses it is cited; 'pending' or 'carried' means it is not started. No ADOPT without a reproduced result on public inputs, except a text of rules.

| # | verdict | start or re-check | reason and evidence |
|---|---|---|---|
| row 1 | WATCH | 2026-12-15 | paid keys, no custom-domain interface; its static-versus-active idea is already inside the discovery-method and test (a) |
| row 2 | TRIAL | started | protocol folded into TEST_A_FREEZE Amendment 1 (94fba181a): support / contradict / not-stated scoring per atom and the T0 freeze; used in targets 1 to 3 (freezes e7a7e8412, 38a477e5f; result files in engine_eval/) |
| row 3 | WATCH | 2026-12-15 | judge endpoint is paid or hosted; domains not shown |
| row 4 | WATCH | 2026-12-15 | endpoint-compatible keys; its retrieval hit-ratio split could measure connect_domains later; data are non-commercial |
| row 5 | REJECT | - | no licence, GPT-4 API, LLM-judged reward, journal version of a 2025 preprint: not a fresh delta |
| row 6 | REJECT | - | adding the cycle as a mandatory phase creates a gate (task directive 26); the optional two-stage brief (discovery-method 2.2b) is the measured, non-mandatory form |
| row 7 | WATCH | 2027-01-15 | a trajectory store is excluded by discovery-method; the transcript path audits of the engine tests are the cheap substitute already in use |
| row 8 | WATCH | 2026-12-15 | an ecosystem, no single artifact |
| row 9 | WATCH | 2026-12-15 | scout log: unchanged WATCH, no missing capability emerged; installing it as a plugin writes under .claude/ (operator authorisation) |
| row 10 | REJECT | - | one maintainer, paid router, online for most skills |
| row 11 | WATCH | 2026-12-15 | compute may be paid; its artifacts are not LEGEND receipts |
| row 12 | ADOPT | done for PubMed | the PubMed connector reproduced results on public inputs: abstracts of PMIDs 42397075, 42909904, 42310739, 42536722, 42587736, 42650175 and others read through it on 2026-11-16/17; the other connectors need the operator's authorisation and stay unused |
| row 13 | WATCH | 2026-12-01 | upstream schema moves weekly; no pin of it found in the repository (a grep for the issue number matches only unrelated data); needs a pinned reproduction before ADOPT |
| row 14 | WATCH | 2026-12-15 | writes under .claude/; compare with the existing guard first |
| row 15 | WATCH | 2026-12-15 | no footprint in the repository; the engine records already keep their traces beside each run; a second store competes with claims and receipts |
| row 16 | WATCH | at the second target set | needs repeated measures to apply a confidence interval; ENGINE_MEASURES.tsv now holds the first rows |
| row 17 | WATCH | 2026-12-15 | precondition unchecked: do Mirror records carry a disposition field? |
| row 18 | WATCH | 2026-12-15 | duplicate of row 9: one of the two |
| row 19 | REJECT | - | the calibration signal is already covered for forecasts with bins by prospective_ledger_score.py (log score per forecaster) and ENGINE_MEASURES rows M018-M019 and M026-M037; a per-agent history over time is not built and would be thin in rare disease |
| row 20 | REJECT | - | 166 skills would compete with LEGEND's activation; prose recipes date quickly; keep the retrieval contract (row 21) |
| row 21 | ADOPT | done | a text of rules, no result to reproduce; consumed by IT in generation_it43_20261110/README.md line 55 |
| row 22 | WATCH | 2026-12-15 | reference sequence leaves the host (public, but outside traffic) |
| row 23 | WATCH | 2026-12-15 | needs a small human-rated calibration set; the blind reader on shuffled arm-stripped input plus strict and loose credit rules covers the use for now |
| row 24 | TRIAL | pending | compare with SCI's COMPOSE rubric (COMPOSE_RUBRIC_SCI.md, eight rule-filled fields): the pattern to take is an executable checker over those fields; start = first use of the eight fields as a checker on the next generation batch (needs a one-outcome target and the budget); not started |
| row 25 | TRIAL | started | judge isolation (key hashed before the reader, arm-stripped shuffled input, reader sees only text) folded into TEST_A_FREEZE Amendment 1 (94fba181a) and used in targets 2 and 3 (e7a7e8412, 38a477e5f) |
| row 26 | WATCH | 2026-12-15 | self-modifying harness conflicts with governance |
| row 27 | WATCH | 2026-12-15 | its only use here is the retrieval baseline of test (c), after test (a); edges are a new evidence class |
| row 28 | WATCH | 2026-12-15 | evaluation and hosted service need paid or plain-http endpoints; scale mismatch (about 22 skills) |
| row 29 | WATCH | 2026-12-15 | self-declared ranking; beta; default paths paid |
| row 30 | REJECT | - | generic persona prompts dilute the normative files; never as a root AGENTS.md |
| row 31 | WATCH | 2026-12-15 | not verified in this session and the settings are the operator's |
| row 32 | WATCH | 2026-12-15 | the same: a silently missing AGENTS.md is the risk; verify at the next Codex session |
