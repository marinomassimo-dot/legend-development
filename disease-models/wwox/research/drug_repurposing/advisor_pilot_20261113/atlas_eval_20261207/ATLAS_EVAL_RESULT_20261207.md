# Atlas evaluation: result (ADV host, 2026-12-07)

Operator questions: (1) is the Atlas used? (2) systematically or opportunistically? (3) does it help (tokens, generative capacity)? (4) can it be improved? Plan and frozen predictions: `PLAN_ATLAS_EVAL_20261207.md`, `PREDICTIONS_ATLAS_EVAL_20261207.md`. Raw answers, metrics, blind grades and four design cards of external systems: this folder (`answers/`, `metrics.json`, `usage.json`). Reference genotype class only; not medical advice; no drug dose or concentration in this note.

## Answers first
1. **Used? Almost never on its own.** The Atlas manual dates from 2026-12-05. Of 664 local session transcripts (151 touched on 5 and 6 December), structured tool calls to the Atlas (CLI `scientific_graph.py`, MCP `legend_map`, the HTML) appear in 4: the two Atlas-pilot arms, one Harness window, and this ADV session. Organic use: one session in about 151 (about 0.7 percent); every other use was ordered. Method: `mine_usage.py` over tool_use blocks, not word counts (word counts gave 88 sessions that merely quote it). Blind spot: Codex sessions are not in these transcripts.
2. **Systematic or opportunistic? Neither: instructed, not acted on.** `legend-start` tells windows to check for `legend_map` at startup and the router calls the graph "an optional aid"; windows that were not ordered did not use it. The tool is reachable: the MCP `legend_atlas` (`legend_map`, `legend_sources`, `legend_evidence`) is present in background windows (4 of 6 arm-A windows used it after ToolSearch), contrary to the pilot's earlier note.
3. **Helps? A small, noisy gain; no evidence of more generative power.** Six paired tasks, one run per arm, sonnet medium (table below). Tokens read from cache: 4.09 million with the Atlas against 4.51 million without (minus 9 percent); output tokens minus 6 percent; turns 69 against 73; wall time plus 17 percent (the Atlas arm lost time on a crash). Quality: equal on T1, T2, T4, T5 (same sets found); blind grader preferred the Atlas arm on T3 (3/3/3/3 against 3/2/2/2) and on T6 (3/3/3/2 against 2/2/2/2). On T6 the non-Atlas answer held the only really new idea but cited a prediction as a result and missed an existing step; the Atlas answer was better grounded. Per-task token ratio (Atlas over control): T1 0.88, T2 1.08, T3 1.35 (worse), T4 0.82, T5 0.74, T6 0.91. With n=1 per cell these differences are inside what I would expect from run-to-run variation; the honest reading is "no measurable harm, a possible 10 percent saving, better grounding on two of six tasks".
4. **Can it be improved? Yes, and the first item is a defect.** See "Improvements" below.

## Benchmark table (cache read tokens, thousands; turns; seconds)
| Task | Atlas arm | Control arm | Quality (key or blind grade) |
|---|---|---|---|
| T1 consumers of PMID 30290271 | 629; 11; 303 | 719; 13; 342 | both found the 5 files in 3 folders (key) |
| T2 PV counts in Wwox loss | 487; 9; 336 | 450; 9; 233 | both: one held count, same limits |
| T3 chain perampanel to PMID 35654603 | 610; 11; 402 | 451; 9; 277 | blind: Atlas 3/3/3/3, control 3/2/2/2 |
| T4 impact of PMID 34268881 | 1,063; 14; 679 | 1,291; 17; 627 | both 14 of 18 record IDs, 11 of 13 card folders (key) |
| T5 chloride and GABA-A open questions | 648; 12; 681 | 881; 13; 496 | Atlas 15 of 26 rows, control 13 of 26 (key by text match, crude) |
| T6 three GSK-3 and myelination hypotheses | 649; 10; 520 | 714; 12; 512 | blind: Atlas 3/3/3/2, control 2/2/2/2 |

Arm B compliance: all six declared no forbidden resource. Graders and keys: ADV for T1, T2, T4, T5 (exhaustive grep keys, set comparison); a blind window for T3 and T6 (answers anonymised as X and Y, stripped of method statements, at least 11 cited records opened per answer).

## Defects and hindrances found
- `scientific_graph.py search <words>` without `--kind` crashes on main (`AttributeError ... casefold`): one node (`need:NEED-WWOX-GENE-ADDITION`) has `status` as a list; the HTML map breaks on it too. In the reader since its first commit. One-line patch with test by HE: `meeting/graph_search_window_state_fix_HE_20261207.patch`; passed to the Strategy Lead (Codex owns the file). Two of six Atlas windows reported the crash.
- The search is substring-and (every term must appear), unranked (the private curator FTS5 query has no `ORDER BY`), and returns labels without status or decision sentence, so a second read is needed.
- The CLI and the MCP answered from different revisions in one window (788e59e7 and 05145471): the revision is shown, good, but the pairing is confusing.

## Improvements, ranked by expected value over cost (from the measurements and four external design cards)
1. Fix the crash (patch ready; zero cost). Add a test that runs `search` on the real graph.
2. Ranked search: BM25 order (FTS5 `ORDER BY`), per-term seed guarantee, distinct "ambiguous" and "no match" outcomes (cards: nebula, LightRAG, graphify).
3. Status and one decision sentence on every node line (graphify's lesson; also my pilot finding that the map returns counts, not premises): saves the second read.
4. A hard token budget with an omitted-count header, contrary and qualifying links reserved first (GraphRAG, LightRAG, graphify). A single `context pack` call (node or query, max tokens): matched nodes, one-hop typed edges, source locators.
5. `path` and `impact`: report the weakest hop and do not transit through hub nodes.
6. Section-bounded read from a node at the recorded revision (likely a direct token saving).
7. Cluster cards (a GraphRAG idea without its LLM extraction): one card per research strand with decision sentence, strongest supporting and contrary record IDs, open discriminating experiment, and a staleness stamp (member content hashes). Test on whole-corpus questions ("which strand is weakest"), where the benchmark above has none.
8. Do not adopt: LLM-extracted graphs, auto-merged descriptions, fuzzy entity merge, community detection as organising principle, the packages as dependencies, a mutable database (all four cards agree; install and full run were not done: none can run without a hosted or local model, and disk margin was 15 to 16 GB).

## Prediction scoring (frozen before running)
1. Rare real use: confirmed (about 0.7 percent organic); MCP absent from background windows: wrong (present in 4 of 6).
2. Opportunistic, driven by order: confirmed.
3. Fewer tokens on T3 and T4: T4 yes, T3 no (+35 percent); no saving on T2, T5: T2 right, T5 wrong (minus 26 percent); T6 not better: wrong (better grounded); correctness equal: right except T3, T6.
4. Largest gains from decision sentence, small index, MCP in windows: supported for the first, the second not tested, the third already true.

## Limits
One run per cell, one model and effort, six tasks, keys made by one actor (ADV), T5 key by crude text match, T6 and T3 graded by one blind window. The Atlas arm ran with the search defect. No claim that the Atlas does or does not help beyond this sample. Proposed second round (E2b): after improvements 1 to 4, rerun the Atlas arm on the same six tasks and repeat both arms twice to measure noise.

## Housekeeping
External cards read only; four clones deleted by their windows; no installation, no API call, no laboratory text left the machine. Disk: 15 to 16 GB throughout (critical line 15): a classifier refusal blocked bulk deletion of old temporary files; clean merged worktrees were removed instead.

## Correction after the independent recount (ADV-593, SCI, 2026-12-07; added by ADV)
Full table: `../brainstorm_20261116/adv593_atlas_recount_sci_20261207/RESULT_ADV593_SCI_20261207.md`. The recount reproduced the token figures and corrected these statements above; where they disagree, this section wins.
- **Cost:** cache read minus 9.3 percent is reproduced in all 12 windows, but price-weighted (cache read 0.1, cache write 2, output 5) arm A over arm B is 0.998. **No cost saving is established**; "a possible 10 percent saving" stands only as a cache-read count. The gap is 6 fewer turns, not a lower cost per turn (61.0 k against 61.7 k per turn).
- **Turns:** 67 against 73, not 69.
- **Crash:** the `search` error occurred in 5 of the 6 Atlas windows, not 2. "Lost time on a crash" is not shown; slow `overview` runs (one took 16.5 s) are the likelier cost.
- **Organic use: 0**, not one session in about 151. The two pilot arms were ordered, ADV is the host, and the Harness window only read the script source (its first real CLI run is 2026-12-07T00:02Z). "Rarely used" survives, more strongly.
- **metrics.json `atlas_cmds`** (sum 9) undercounts: the recount found 32 tool_use blocks (4, 8, 5, 3, 4, 8). `tools/mine_usage.py` counted any tool input containing the string `legend_map` as an MCP call; fixed to tool name only. `usage.json` is not in this folder (it stayed in the host's temporary folder).
- **Not retested:** the quality statements (keys and grades were excluded from the recount); the Atlas arm ran with the defective `search` and used MCP, which the plan did not provide.
- **Corrected headline:** over six paired single runs the Atlas arm read 9 percent less cache, took 67 turns against 73, was about 17 percent slower and cost about the same in price-weighted tokens. No token saving is established; unordered use since 2026-12-05: none found.
