# ADV-593: independent recount of the Atlas evaluation (SCI, 2026-12-07)

Blind numbers: `STEP0_BLIND_NUMBERS.md` (committed before the result, metrics.json and tools/ were opened).
Compared with `../../atlas_eval_20261207/ATLAS_EVAL_RESULT_20261207.md`, `metrics.json`, `tools/`.
Counts only. Answer keys and grade files were not opened. Not medical advice.

## Verdict
- **Token figures: reproduced.** Cache-read per window is identical in all 12 windows; totals 4.09 M (Atlas)
  against 4.51 M (control), 9.3 percent lower; the six per-task ratios match.
- **Do not quote it as a cost saving.** Weighted by relative token price (cache read 0.1, 1-hour cache write 2,
  output 5), arm A over arm B is 0.998. Arm A read less cache but wrote more (442 k against 415 k).
- **Organic use: 0, not "one session in about 151".**
- **Three smaller statements are wrong** (turns, crash count, per-window Atlas counts in metrics.json).
- **Quality statements: not tested here** (keys and grades excluded by the order).

## Matches and mismatches
Unit: one window = one run of one task, sonnet; n = 1 per task per arm.

| Headline in the result | Recount | Status | Which is right and why |
|---|---|---|---|
| cache read 4.09 M vs 4.51 M, minus 9 percent | 4,086,847 vs 4,506,301 | match | |
| per-task ratios 0.88, 1.08, 1.35, 0.82, 0.74, 0.91 | same | match | |
| output tokens minus 6 percent | 56,060 vs 59,404, minus 5.6 percent | match | |
| turns 69 vs 73 | 67 vs 73 | **mismatch** | 67: the result's own table rows (11, 9, 11, 14, 12, 10) and metrics.json sum to 67 |
| wall time plus 17 percent | plus 17.5 (all records) or 18.2 (messages only) | match | the per-window seconds differ by 8 to 18 s by definition only |
| "the Atlas arm lost time on a crash" | cause not shown | **not supported as written** | one CLI `overview` took 16.5 s and 214 MB on this host today (one run); arm A ran several per window, and the longest gap in T5_A (357 s) follows a search loop moved to the background. Slow CLI is the likelier main cost |
| MCP used in 4 of 6 arm-A windows | T1, T2, T3, T6 | match | |
| two of six Atlas windows reported the crash | the error occurred in 5 (T1, T2, T3, T5, T6) and 5 answer files mention it | **mismatch** | 5; T4_A is the only one without |
| metrics.json `atlas_cmds` (sum 9; T4_A and T6_A are 0) | 32 tool_use blocks: 4, 8, 5, 3, 4, 8 | **mismatch** | `tools/metrics.py` keeps only the first 100 characters of each command and ignores MCP; T4_A ran the CLI in 3 blocks, T6_A made 3 MCP and 5 CLI blocks |
| 151 sessions touched on 5 and 6 December | 151 (163 now, minus the 12 arm windows that started later on the 6th) | match | the 664 total cannot be re-measured (726 today) |
| calls in 4 sessions: two pilot arms, one Harness window, ADV | at that cut: 3 (two pilot arms, ADV) | **mismatch** | the pilot arms did fetch the published `atlante` files; the Harness window had only read the script source (`sed`), which is not a call (its first real CLI run is 2026-12-07T00:02Z) |
| organic use one session (about 0.7 percent) | 0 | **mismatch** | the pilot arms were ordered, ADV is the host, the Harness access was not a call |
| `usage.json` listed as in the folder | absent from the folder | **missing file** | it exists only in the host's temporary job folder |

Organic use, 2026-12-05 to 2026-12-07 about 07:00Z (Claude Code transcripts of this repository, subagents
included): of 156 sessions outside the evaluation, the ADV host and this window, 3 have a structured access
(two ordered pilot arms; one Harness CLI run made for the search defect). Research use that nobody ordered: 0.
Not covered: Codex transcripts and a person opening the HTML.

**Correction to my own step 0:** it said 1 session of 156. My pattern missed the pilot arms' `curl` fetches of
the published files. The organic figure (0) does not change.

**Defect in `tools/mine_usage.py`:** it counts any tool input containing the string `legend_map` (a Write, a
message, a shell grep) as an MCP call, against the stated "tool_use blocks, not word counts". Run today it
reports 22 sessions with calls, including control-arm windows that made none. Do not reuse it unchanged.

## Why the cache-read gap exists
Two readings: (a) the Atlas gives denser context, so each turn costs less; (b) the arm simply took fewer API
turns, a quantity that varies run to run. Observable: (a) predicts lower cache read per turn in arm A. Found:
61.0 k per turn (A) against 61.7 k (B), about equal; the gap is the 6 fewer turns. A counterexample to a
stable Atlas effect is in the set: T3 used 2 more turns and 35 percent more cache read. With n = 1 per cell,
(b) is enough to explain the total.

## Corrected headline, if quoted
"Over six paired single runs the Atlas arm read 9 percent less cache (A lower on 4 of 6 tasks, ratios 0.74 to
1.35), took 67 turns against 73, was about 17 percent slower, and cost about the same in price-weighted
tokens. No token saving is established. Unordered use of the Atlas since 2026-12-05: none found."

**Does the conclusion survive?** "No measurable harm on tokens" and "rarely used" survive (the second more
strongly). "A possible 10 percent saving" survives only as a cache-read count, not as a cost. "Quality equal on
T1, T2, T4, T5; Atlas ahead on T3, T6" is neither confirmed nor refuted here; note that the result's own T5 row
reads 15 against 13 of 26 on a key it calls crude. The Atlas arm ran with a defective `search` and used MCP,
which the plan said was not configured, so the arm tested is not exactly the planned one.

## Limits and method note
One recount by one reader. The assignment stated the headline, so step 0 was blind to tables, not to the
headline. Throwaway parsers stayed in the job folder; one duration parser failed on a record without a
timestamp and was patched with a fallback; no figure above rests on its output.
