---
record_type: HARNESS_SCOUT
week: 2026-W51
author: plan
handoff_to: plan
status: TRIAGED
triaged: 2026-12-17
---

# Harness scout — 2026-W51

Run by Harness Engineering (`plan`) on 2026-12-17 at the request of the Strategic Advisor (`SCOUT_DUE`, new ISO week), zero spend, no contact. Sources: Hugging Face model API (9 queries, sorted by last modification), three web searches (GitHub skills and pipelines, multi-agent research labs, Nature-portfolio software), one arXiv abstract read in full (row 1), the PubMed delta census.

**PubMed delta census: `NO_NEW_RECORDS`.** 0 true misses for the standing WWOX query; 1 registered under another key (43134343, RecurSieve), the WOX1 probe adds none. A census is a lead list, not evidence.

**The GitHub search API answered `403 rate limit exceeded` to all 12 queries (unauthenticated).** That is a result and was not worked around: no token was used and nothing was retried. The GitHub part of this week therefore rests on web-search listings only, which show repository names and descriptions, not stars or last-commit dates; no row below claims either.

| # | candidate | source (URL) | what it adds to LEGEND | integration cost (h) | license | risk | proposed verdict | HE verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | Omics Data Discovery Agents: agent-supported retrieval, reanalysis and synthesis of published omics data (Hutton and Meyer, arXiv 2603.10161 v3, 22 Jul 2026) | https://arxiv.org/abs/2603.10161 | A pattern for what SCI does by hand when it reproduces a GEO deposit: fetch the study, find the deposited data, run a containerised pipeline, compare with the authors' values. Its stated check (per-sample correlation 0.85 to 0.997, fold-change Spearman 0.88 to 0.91 on five reanalyses, all with documented human guidance) is the same comparison our reproductions already make | 2 to read the full text when a repository exists | paper CC BY-NC-ND 4.0; no code repository or software licence named on the abstract page | Nothing to import yet; descriptive cataloguing is not validated extraction accuracy (the abstract says so) | WATCH | WATCH |
| 2 | Paper2Agent: turns a paper's code and methods into a runnable agent (Stanford, Nature, September 2025) | https://spectrum.ieee.org/paper2agent-ai-agents-research-papers | The proposal of an agent-availability statement beside code and data availability; could shape how a reproduction script is handed to the next session. Only press coverage and a search summary were read | 2 to read | unknown | Press figures (74 of 100 papers, about 14 dollars per paper) were not checked against the paper | WATCH | WATCH |
| 3 | Literature-review and evidence-pipeline skill collections (affaan-m/ecc literature-review, rhowardstone/Claude-Code-Scientist, yuan1z0825/nature-skills, dangeles/claude research-pipeline, Aperivue/medsci-skills) | https://claudeskills.info/skills/affaan-m/ecc/literature-review/ | Search planning, screening, PRISMA flow and evidence JSON: each is a general literature-review recipe; LEGEND already has intake triage, receipts and locators that these do not provide | 0 | unknown | Listing pages only; no evaluation shown | REJECT | REJECT |

## Top 3 for this week
1. **Nothing to ADOPT or TRIAL.** The only candidate with a method LEGEND uses (row 1) has no repository to read; its reopening condition is a named code repository with an OSI licence.
2. **The upgrade of the week came from needs, not from the scout:** the receipt-depth LINT check (`CARD_RECEIPT_DEPTH`, now a `BATCH_COMMIT` failure, tests positive and negative), the dose and drug-level REVIEW class on the generated pages (`DRUG_DOSE_OR_LEVEL_FIGURE`), the locator-obligation fix, and the live-findings landing suite.
3. **Open need for next week:** the scout's GitHub leg cannot run unauthenticated (rate limit). Options for the Strategic Advisor: accept a web-search-only GitHub leg, or ask the operator whether an authenticated read-only route is wanted. HE does not take it on its own.

## Watch-list carried forward
| candidate | first seen | why still WATCH |
|---|---|---|
| agnix, SkillEvaluator, openscience, Co-Scientist, Deepdive, quorumbio NER | 2026-11-23 to 2026-12-06 | unchanged from the W49 triage; quorumbio models last modified 2026-12-01, still no evaluation on the cards |
| ToolUniverse, TxGNN, Ratel, SpliceAI2, Scholar RAG Agent, Open Coscientist (PyPI 0.2.0) | 2026-10-22 to 2026-11-23 | unchanged reopening conditions |
| Sage-Med-Harness | 2026-12-07 | still unread |
| Omics Data Discovery Agents, Paper2Agent | 2026-12-17 | rows 1 and 2 above |

## Looked at and rejected (one line each)
- Hugging Face hits for biomedical NER, relation extraction, PubMed QA, rare disease, ADMET and clinical trial (new models of the week) — personal fine-tunes with 0 to 30 downloads and no evaluation on the card (for example the PubMedQA GRPO fine-tunes of 2026-12-16); the literature-question-answering, variant-effect and splice-prediction queries returned nothing.
- freephdlabor, AgentRxiv, Deep Research (arXiv 2601.12542) — multi-agent science frameworks seen only as search summaries, October 2025 to January 2026 papers; no sign of anything newer than our own loop and no named gap they close.
- Nature Methods and Nature Machine Intelligence — no software, resource or analysis article about literature agents found for the week by web search; this leg is a keyword search, not a listing read.

Limits: GitHub leg blocked by the unauthenticated rate limit (not retried); web-search summaries for rows 2 and 3 and the rejected frameworks; Hugging Face part is the API listing only; no repository was cloned or run.

## Handoff
No ADOPT or TRIAL, nothing to implement from the scout. Strategic Advisor: no lead is consumed by an open item; one decision in one line: the GitHub leg's access (web-search only, or an authenticated read-only route).
