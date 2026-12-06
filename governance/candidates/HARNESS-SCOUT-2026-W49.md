---
record_type: HARNESS_SCOUT
week: 2026-W49
author: plan
handoff_to: plan
status: TRIAGED
triaged: 2026-12-06
---

# Harness scout — 2026-W49

Run by Harness Engineering (`plan`) on 2026-12-06 (`SCOUT_DUE` at session start), zero spend, one pass of about one hour. Sources: GitHub search API (repositories pushed after 2026-11-29 with more than 40 stars, 12 query phrases of the skill plus one extra, `scientific agent provenance`, which returned nothing), Hugging Face model API (10 queries, sorted by last update), Europe PMC for the Nature portfolio (five journals, past week, filtered on agent, language model, pipeline, benchmark, knowledge graph, drug repurposing), and `pubmed_delta_census.py` for the literature. For three rows the README head was read; the others rest on the repository description, stars, last push and licence field. No install, no run, no key, no account, no contact. GitHub answered 403 (rate limit) to three queries on the first pass; they were re-run 40 seconds later and answered.

**PubMed delta census (the Junior's first input): `NO_NEW_RECORDS`.** 712 records for the standing WWOX query, 0 true misses, 1 registered under another key (43134343, matched by DOI and title), 0 harvested-seed-only; the WOX1 probe returned 0 records the standing term did not. A census is a lead list, not evidence.

| # | candidate | source (URL) | what it adds to LEGEND | integration cost (h) | license | risk | proposed verdict | HE verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | agnix: a linter for agent configuration files (CLAUDE.md, AGENTS.md, SKILL.md, hooks, MCP), README claims 787 rules | https://github.com/agent-sh/agnix | A second reader for what `scripts/test_skill_packages.py` and the skill frontmatter checks already assert. Candidate only if a repeated config failure appears that our tests miss; none is open | 2 to read; 2 to run once read-only on `.claude/` in a scratch copy | MIT or Apache-2.0 (README badge) | Third-party binary from npm or crates.io; 787 rules would add style findings that are not defects (principle on gates: a finding list is not a gate) | WATCH | WATCH |
| 2 | NVIDIA SkillEvaluator: quality, security and overlap checks for skills and plugins, plus runs with and without a skill to measure its effect | https://github.com/NVIDIA/SkillEvaluator | The with-and-without comparison is the shape of the blind comparison already used for delegates (`delegation_budget.md`); the static quality and overlap checks could be read against our 25 skills | 3 to read; the with-and-without arm needs paid agent runs | Apache-2.0 | The measuring arm spends tokens and needs agent keys; the static arm is untested on our layout | WATCH (static arm only) | WATCH |
| 3 | Deepdive (carried from W48 row 4): README now describes a 12-phase pipeline with a plan-review gate and a claims ledger triangulated with provenance | https://github.com/Socialpranker/deepdive | Same overlap as in W48 with `legend-deepdive` and pre-registration; the claims-ledger idea matches `verbatim_locators` | 1 to read | MIT | A fixed-phase pipeline and a plan-review gate are ceremony (principles 1 and 3) | WATCH | WATCH |
| 4 | ToolUniverse (carried since W41), default branch pushed 2026-12-06 | https://github.com/mims-harvard/ToolUniverse | Nothing new read this week; the adapters already cover what it exposes | 0 | Apache-2.0 | None new | WATCH | WATCH |
| 5 | synthetic-sciences/openscience: an open AI workbench for scientific research (4,476 stars) | https://github.com/synthetic-sciences/openscience | A reference for how others structure literature, analysis and reporting; a runtime, not a pattern we lack | 2 to read | Apache-2.0 | A general workbench; no provenance or negative-result discipline claimed in the description | WATCH | WATCH |
| 6 | Kaimen-Inc/Co-Scientist: open reimplementation of the Google co-scientist | https://github.com/Kaimen-Inc/Co-Scientist | Hypothesis generation with a tournament of critics; we already compare candidates against the strongest rival | 2 to read | Apache-2.0 | Generation without our source-reading rules; unevaluated claims | WATCH | WATCH |
| 7 | wisp-science: local desktop research workbench with MCP bioinformatics tools | https://github.com/xuzhougeng/wisp-science | Nothing the adapters lack | 0 | AGPL-3.0 | The licence is not compatible with a public repository that imports patterns into code | REJECT | REJECT |
| 8 | Ar9av/PaperOrchestra: automated research-paper writer with autoraters | https://github.com/Ar9av/PaperOrchestra | None: LEGEND does not write papers on its own | 0 | NOASSERTION | Licence not machine-confirmed; a writer of papers is outside the mission | REJECT | REJECT |
| 9 | quorumbio biomedical NER models (gene, chemical, disease, species), updated 2026-12-01 (carried from W48 row 8) | https://huggingface.co/quorumbio/biomedical-ner-gene-chemical-disease-species | Entity tagging for the PubMed census; the cards were not read | 3 to read | not read | A card with no evaluation is WATCH at best (skill rule) | WATCH | WATCH |

## Top 3 for this week
1. **Nothing to ADOPT or TRIAL from the scout.** No candidate answers a concrete need of the Scientists or of Harness Engineering that an existing tool does not already answer. Rows 1 and 2 are the closest: both check skills, and the only trigger to reopen either is a skill defect that `test_skill_packages.py` misses (name it first, then run the candidate once, read-only, on a scratch copy of `.claude/`).
2. **The upgrade of the week came from a need, not from the scout:** `framework/scripts/branch_hygiene.py` named the stale, diverged local `main` as the base (it holds 2 unpushed commits and lacks 2,545 landed ones) and so called every worktree "HEAD not on main" and 108 branches LAND_OVERDUE; against the remote base the figures are 45 LAND_OVERDUE and 93 DELETE_READY (it was 31). The base rule now takes the remote when it is far ahead and names the local-only commits. Landed with this file; test added (`test_branch_hygiene.py`, 26 tests OK).
3. **The Nature portfolio pass is still thin:** Europe PMC found no software or resource article relevant to the harness this week (one Nature Methods paper on RNA labelling and a Nature Communications paper on synapses of the axon initial segment surfaced through the keyword filter and are not harness candidates). Nature Machine Intelligence and Nature Biotechnology returned nothing.

## Watch-list carried forward
| candidate | first seen | why still WATCH |
|---|---|---|
| ToolUniverse | 2026-10-22 | no capability the adapters lack; reopening condition unchanged (a new capability, or a licence change) |
| TxGNN, Every Cure MATRIX scores | W41 to W47 | unchanged from the W47 triage; MATRIX licence still undeclared (REJECT use) |
| Ratel (W48 row 1), SpliceAI2 (W48 row 7, gated), Scholar RAG Agent (W48 row 2), Deepdive, quorumbio NER | 2026-11-23 | pattern only, gated, or card unread; unchanged |
| agnix, SkillEvaluator, openscience, Co-Scientist | 2026-12-06 | see rows 1, 2, 5, 6 |

## Looked at and rejected (one line each)
- General agent runtimes and platforms at the top of the "agent harness", "multi-agent research" and "claude code skill" searches (deer-flow, ruflo, qm, pydantic-ai, LibreChat, agentmemory, Kun, cc-haha, ai-maestro and similar) — runtimes to adopt, not patterns; none carries a scientific-evidence or provenance claim.
- Awesome lists and catalogues (awesome-ai-plugins, lit-review-agent-tools, Awesome-CUA, awesome-agent-memory, awesome-rsi) — reading lists, no code to adopt.
- ai-berkshire (value-investing research on Claude Code) and academic-commercialization-agent — a different domain; no transferable method named in the description.
- Hugging Face "rare disease", "variant effect", "splice", "ADMET", "protein language model", "gene ontology" — only unevaluated personal uploads or off-topic results (the gated SpliceAI2 of W48 did not reappear); "variant effect", "relation extraction biomedical" and "gene ontology" returned no model.

Limits: one pass, no row reproduced; rows 1 to 3 rest on a README head and the rest on the repository description and metadata; licences were taken from the repository field and README without opening a licence file; the Nature part is a keyword filter on Europe PMC and says nothing about articles it did not match; the weekly scout has no schedule of its own and ran because the session-start check reported `SCOUT_DUE`.

## Handoff
No ADOPT or TRIAL from the scout, so nothing to implement from it. Strategic Advisor: the only leads are rows 1 and 2 (skill checking) and the carried rows; none is consumed by an open item. The branch-hygiene base fix landed with this report.
