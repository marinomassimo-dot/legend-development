# ADV-593 step 0: blind recount, written before opening the result, metrics.json or tools/

Inputs read before this file: the assignment, PLAN_ATLAS_EVAL_20261207.md, tasks.json and the local session
transcripts. The assignment itself states the conclusion (about 9 percent cache-read saving; quality pattern),
so step 0 is blind to the tables, not to the headline. Counts only; no transcript text.

## Definitions
- turns = distinct assistant API messages (by message id; usage taken once per id).
- tool calls = distinct tool_use blocks (all tools, ToolSearch and SendMessage included).
- wall = first to last user/assistant timestamp of the transcript.
- Atlas calls = tool_use blocks that call a legend_atlas MCP tool, or a Bash block that runs the
  scientific_graph CLI (or imports the module). Reading the manual or source is not a call.

## Per window (species/unit: one window = one run of one task; n = 1 per task per arm)
| window | turns | tool calls | output tok | cache-read tok | cache-write tok | wall s | Atlas blocks (MCP + Bash) |
|---|---|---|---|---|---|---|---|
| T1_A | 11 | 15 | 7350 | 629175 | 67897 | 290 | 4 (2+2) |
| T1_B | 13 | 14 | 7578 | 719302 | 70118 | 329 | 0 |
| T2_A | 9 | 16 | 7983 | 487079 | 68951 | 327 | 8 (4+4, one of them a module import) |
| T2_B | 9 | 11 | 6607 | 449704 | 54144 | 222 | 0 |
| T3_A | 11 | 14 | 7786 | 609682 | 69606 | 390 | 5 (2+3) |
| T3_B | 9 | 10 | 7590 | 450899 | 46088 | 266 | 0 |
| T4_A | 14 | 18 | 14596 | 1063270 | 98034 | 664 | 3 (0+3) |
| T4_B | 17 | 18 | 13868 | 1291409 | 96008 | 612 | 0 |
| T5_A | 12 | 14 | 8020 | 648260 | 65155 | 672 (one gap of 357 s) | 4 (0+4) |
| T5_B | 13 | 17 | 12961 | 880593 | 66330 | 482 | 0 |
| T6_A | 10 | 14 | 10325 | 649381 | 72748 | 502 | 8 (3+5) |
| T6_B | 12 | 14 | 10800 | 714394 | 82065 | 496 | 0 |

## Arm totals
| | turns | tool calls | output | cache-read | cache-write | wall s | Atlas blocks |
|---|---|---|---|---|---|---|---|
| A | 67 | 91 | 56060 | 4086847 | 442391 | 2845 | 32 |
| B | 73 | 84 | 59404 | 4506301 | 414753 | 2407 | 0 |

Cache-read A/B: T1 0.875, T2 1.083, T3 1.352, T4 0.823, T5 0.736, T6 0.909; total 0.907 (A lower by 9.3%);
median of the six ratios 0.892; A lower on 4 of 6 tasks.
Price-weighted input-equivalent (cache read 0.1, 1-hour cache write 2, output 5; all writes in these windows
are 1-hour): A about 1.574 M, B about 1.577 M, A/B about 0.998.

## Observations about arm A
- `scientific_graph.py search` raised AttributeError in T1_A, T2_A, T3_A, T5_A and T6_A.
- MCP legend_atlas was available and used in T1_A, T2_A, T3_A, T6_A (the plan says it is not configured);
  one MCP call failed in each of T1_A, T2_A (tool error) and T3_A (classifier gave no verdict).
- Arm B: no Atlas call. File names under research/scientific_atlas/ appeared in a T3_B grep listing; not opened.

## Organic use since 2026-12-05 (Claude Code transcripts of this repository, subagents included)
175 sessions with assistant activity. Excluded: 12 arm windows, the grader, 4 external-mining windows, the ADV
host, this window = 19. Remaining 156. Sessions among them with a structured Atlas call: 1 (the HE window,
one CLI search at 2026-12-07T00:02Z, minutes after the evaluation windows hit the search error: harness
debugging, not research use). Organic research use: 0. The ADV host's own calls are all from 12-06T23:07Z on.
Not covered: Codex transcripts; a person opening the HTML in a browser.
