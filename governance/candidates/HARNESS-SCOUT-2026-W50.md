---
record_type: HARNESS_SCOUT
week: 2026-W50
author: plan
handoff_to: plan
status: TRIAGED
triaged: 2026-12-07
---

# Harness scout — 2026-W50

Run by Harness Engineering (`plan`) on 2026-12-07 (`SCOUT_DUE`, a new ISO week), zero spend, a short pass: W49 ran the day before, so this one reads only the delta. Sources: GitHub search API (the 12 query phrases of the skill, repositories created after 2026-11-29 with more than 25 stars), Hugging Face model API (8 queries, nothing modified on or after 2026-12-06), Europe PMC for the five Nature journals (2026-12-05 to 07, title filter: 0 hits in each). One README head was read (row 1). No install, no run, no key, no account, no contact.

**PubMed delta census: `NO_NEW_RECORDS`.** 712 records for the standing WWOX query, 0 true misses, 1 registered under another key (43134343), the WOX1 probe adds none. A census is a lead list, not evidence.

| # | candidate | source (URL) | what it adds to LEGEND | integration cost (h) | license | risk | proposed verdict | HE verdict |
|---|---|---|---|---|---|---|---|---|
| 1 | walle: cleans artifacts, scratch clones and old worktrees that coding agents leave behind | https://github.com/sidharthrajaram/walle | The same need as our disk rule. Its stated checks (not in use, not recently changed, not unpushed) match what `tmp_clone_report.py` and the worktree rule already ask | 0 | MIT | macOS only; installs by piping a script to a shell; a second deleter beside our report-first rule | REJECT | REJECT |
| 2 | Sage-Med-Harness: a component ecosystem for medical AI agents | https://github.com/uni-medical/Sage-Med-Harness | Unknown: only the description was read | 2 to read | CC0-1.0 | Clinical-agent framing is outside the mission (research support, not advice) | WATCH | WATCH |

## Top 3 for this week
1. **Nothing to ADOPT or TRIAL from the scout.** One day of delta holds no candidate that answers an open need.
2. **The upgrade came from a need:** `mandate_watch.py released` and `handoff` now count a stopped and rebound predecessor as released. Before it, the launcher had to resume the old window to write one line (349k tokens of context on 2026-12-07).
3. **Open need for next week:** the release gate takes 43 to 66 minutes in CI (2,775 s of suites on run 3666; `test_repurposing_view.py` 812 s and `test_repository_surface_determinism.py` 423 s are 44 per cent of it).

## Watch-list carried forward
| candidate | first seen | why still WATCH |
|---|---|---|
| agnix, SkillEvaluator, openscience, Co-Scientist, Deepdive, quorumbio NER | 2026-11-23 to 2026-12-06 | unchanged from the W49 triage |
| ToolUniverse, TxGNN, Ratel, SpliceAI2, Scholar RAG Agent | 2026-10-22 to 2026-11-23 | unchanged reopening conditions |
| Sage-Med-Harness | 2026-12-07 | unread |

## Looked at and rejected (one line each)
- OpenSwarm, gemlatch, gemini-agent-mcp, gemini-local-master-hub — runtimes or bridges to another vendor's model, not patterns we lack.
- Harness2 (GUI-agent evaluation), FrontierAI4S (benchmark, no licence), Harmonia (X-ray absorption fitting), cos-topconf-skill — a different task; no method named that we lack.
- The remaining hits of the "claude code skill" and "claude code plugin" searches (trading, video, anatomy, 3D-printing, bug hunting) — other domains.

Limits: one-day delta, repository descriptions only except row 1; an older repository that changed since W49 is not covered by a `created` filter; the Nature part is a title keyword filter.

## Handoff
No ADOPT or TRIAL, nothing to implement from the scout. Strategic Advisor: no lead is consumed by an open item.
