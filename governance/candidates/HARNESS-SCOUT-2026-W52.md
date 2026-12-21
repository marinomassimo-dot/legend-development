---
record_type: HARNESS_SCOUT
week: 2026-W52
author: plan
handoff_to: plan
status: TRIAGED
triaged: 2026-12-21
---

# Harness scout — 2026-W52

Run by Harness Engineering (`plan`) on 2026-12-21 (new ISO week, mandate follow-up), zero spend, no contact. Sources: the GitHub search API (3 queries, unauthenticated, 5 results each, limit 60 per hour, 2 requests used by the probe), the Hugging Face model API (5 queries, sorted by last modification), two web searches (harness and skills collections; Nature-portfolio software), and the standing PubMed delta census.

**PubMed delta census: `NO_NEW_RECORDS`.** 0 true misses, 0 registered under another key, 0 harvested-seed-only; the WOX1 probe adds none. A census is a lead list, not evidence.

**The GitHub leg ran this week.** Last week every query answered `403 rate limit exceeded`; this week the unauthenticated API answered (rate-limit header read: 60 per hour, 58 left before the three queries). Stars and last-push dates below come from that API on 2026-12-21. The W51 "open need" (GitHub access) therefore needs no decision this week; it can return if the 403 does.

| # | candidate | source (URL) | what it adds to LEGEND | integration cost (h) | license | risk | proposed verdict | HE verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | OpenScientist: autonomous hypothesis generation and testing from data and literature (198 stars; pushed 2026-12-19; paper in Nature Medicine, 2026) | https://github.com/openscientist-io/openscientist | A pattern to compare with our hypothesis-forge and discovery loop: how it separates a hypothesis, the analysis that tests it and the report. Not a runtime: it needs Docker and a model-provider credential | 3 (read only) | Apache-2.0 | credentials and provider data path; autonomy without our epistemic gates (principles 1 and 6 apply to anything imported) | WATCH | WATCH |
| 2 | Iris: 17 scientific-visualisation skills for Claude Code and Codex, each worked example with a repeatable check (194 stars; pushed 2026-12-20) | https://github.com/JLSteenwyk/iris | The "prompt, source files and a check you can repeat" shape is close to our figure practice (vector before pixels); could inform the view pages' own figure checks. No named gap today | 2 (read two skills) | MIT | none for reading; installing adds a dependency for no stated need | WATCH | WATCH |
| 3 | K-Dense scientific-agent-skills: 177 scientific skills on the open Agent Skills standard (61,118 stars; pushed 2026-12-14) | https://github.com/K-Dense-AI/scientific-agent-skills | Breadth, not a named gap: LEGEND's skills are built around its own gates, and a generic collection adds none | 4 (skim the index) | MIT | skills that call out to services; stars measure reach not fit | REJECT | REJECT |

## Top 3 for this week
1. **Nothing to ADOPT or TRIAL.** No candidate answers a concrete open need of the Scientists or of Harness Engineering; the two worth a read (rows 1 and 2) stay on the watch-list with a reopening condition.
2. **The upgrade of the week came from needs, as in W51:** the follower-search class of ADV-728 (eight paraphrase classes), the item 7 rule in `prompt_batch_commit.md` 4.2.1, and the unread-premise wording in `session_self_eval.py` and `growth_anchors.py`. None came from the scout.
3. **No decision owed this week.** The GitHub leg is back; reopening condition for W51's question: another `403`.

## Watch-list carried forward
| candidate | first seen | why still WATCH |
|---|---|---|
| agnix, SkillEvaluator, Co-Scientist, Deepdive, quorumbio NER | 2026-11-23 to 2026-12-06 | unchanged; quorumbio models last modified 2026-12-01, no evaluation on the cards |
| ToolUniverse (1,940 stars; pushed 2026-12-18; Apache-2.0), TxGNN, Ratel, SpliceAI2, Scholar RAG Agent, Open Coscientist | 2026-10-22 to 2026-11-23 | unchanged reopening conditions |
| openscience (synthetic-sciences, 4,498 stars; pushed 2026-12-20; Apache-2.0) | 2026-11-23 | still no named gap; read only the README in W49 |
| Sage-Med-Harness | 2026-12-07 | still unread |
| Omics Data Discovery Agents, Paper2Agent | 2026-12-17 | no repository with an OSI licence yet |
| OpenScientist, Iris | 2026-12-21 | rows 1 and 2 above |

## Looked at and rejected (one line each)
- Hugging Face hits for biomedical NER, PubMed QA, rare disease and splice (new models of the week) — personal fine-tunes with 0 to 40 downloads and no evaluation on the card (for example the PubMedQA fine-tunes of 2026-12-17 to 12-19); the variant-effect query returned nothing.
- Academic Research Skills (imbad0202) — CC BY-NC 4.0: non-commercial, incompatible with a public repository's reuse terms.
- data-science-harness, Co-Researcher, Reaper, AutoResearchClaw, freephdlabor — seen only as search summaries; no named gap they close beyond our own loop; AutoResearchClaw's "anti-fabrication verification" noted as a pattern name only, repository not read.
- Nature Methods and Nature Machine Intelligence — the web search found no December software or resource article about literature agents; the leg is a keyword search, not a listing read.

Limits: README read for two candidates only (rows 1 and 2); stars and dates for rows 1 to 3 and the watch-list repositories come from one API reading; web-search summaries for the rejected frameworks; no repository was cloned or run.

## Handoff
No ADOPT or TRIAL, nothing to implement. Strategic Advisor: no lead is consumed by an open item; no decision owed.
