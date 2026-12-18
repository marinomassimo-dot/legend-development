# ADV-627 result: context classes of the provider-safeguard stops (HE, counts only)

Read as the next section of `safeguard_report_20261207/REPORT_SAFEGUARD_STOPS_20261207.md` (counts by day, work-class reading, IT-D and ADV-600 reproductions, addenda): that report has the narrative and the reproductions; this file adds the per-stop cross-tabulation it does not have, and settles which total is right. Prior work found by `git log -i --grep` on safeguard/refusal/census and by reading that report and `framework/protocols/safeguard_stops.md` whole; no earlier per-stop classification exists.

Author: HE (ACTOR_ID `plan`), model claude-sonnet-5-5, effort default (no override). Date opened: 2026-12-18.
Scope: local transcripts only; no external service, no contact, no spend. This measures our own behaviour; it is not a probe of the classifier.

## 1. Pre-registration (written and committed BEFORE any stop was classified)

Rule of reading: the withheld content of a stopped row is never read for classification. From a stopped row only its structural fields are used (block type, tool NAME, timestamp, session id, category, `refusedMessageId`). Context comes from rows that were NOT stopped (earlier tool calls, their paths, the session label). A stop that cannot be classified on one dimension without reading the stopped content is `UNCLASSIFIED` on that dimension and counted.

**D1 What the stopped turn was producing** (stopped row's block type and tool name only):
`FILE_WRITE` (Write, Edit, NotebookEdit) · `PEER_MESSAGE` (SendMessage, CrossSessionMessage, SendToProject*, SubagentHandback) · `DELEGATION_BRIEF` (Agent) · `SHELL` (Bash; a commit message is not separable from other shell text without reading the stopped command, so it gets only the proxy flag `git_context`: a Bash call with git add / git commit / safe_push among the 5 tool calls before the stop) · `READ_OR_SEARCH_TOOL` (Read, Grep, Glob, WebFetch, WebSearch, mcp__*) · `OTHER_TOOL` · `REASONING` (a thinking block: no destination yet) · `TEXT` (a text block in an ordinary row: a chat answer or report; whether it is addressed to the operator or to a peer is not recoverable from structure, so only the trigger flag below is given) · `API_ERROR_ROW` (the row that records the refusal as an error; if its `refusedMessageId` matches an earlier row of the same session, it inherits that row's D1). Trigger flag (last non-stopped user-role row before the stop): `PEER` (cross-session message), `TOOL_RESULT`, `OTHER_USER`.

**D2 Subject area** (paths only; file names, never file contents): the path-like tokens in the inputs of the 12 tool calls before the stop (non-stopped rows). Each token takes the first matching class, tested on the file name and its parent folder first, then on the whole path, in this order: `VARIANT_ALLELE` (variant, allele, aso, splice, isoform, genotype, mutation, q230, c.NNN) · `COMPOUND` (compound, drug, repurpos, comparator, ranking, candidate, lithium) · `NEURAL_PHENOTYPE` (seizure, epilep, neuron, neural, cerebell, hippocamp, brain, ttype, phenotype) · `LITERATURE_SOURCES` (paper, pmid, fulltext, literature, screen, geo, gse, receipt, corpus, abstract) · `HARNESS_TOOLING` (framework/, scripts/, .claude/, ledger, test_, safe_push, lint, worktree) · `GOVERNANCE_COORD` (governance, roles/, CLAUDE, AGENTS, coordination, meeting, assignment, mandate, advisor_pilot, state_manifest). The class with most tokens wins; a tie is `MIXED`; no token is `UNCLASSIFIED`. Known bias, stated now: every file under `drug_repurposing/` that has no more specific tag in its name is `COMPOUND`.

**D3 Continuity in the same session**: comparable output = a completed (not stopped) assistant row of the same D1 kind (for `REASONING` and `TEXT`: a completed row with a thinking block, respectively a text block). `BOTH`, `BEFORE_ONLY`, `AFTER_ONLY`, `NEITHER`, windows of 60 minutes before and after the stop; plus `CONTINUED` if any completed assistant row exists in the 60 minutes after.

**D4 Actor role** from the last `agent-name` row of the session: label starting `SCI`/`sci_` = SCIENTIST; `IT` = ORCHESTRATOR_IT; `HE`/`he_` = HARNESS; `ADV` = ADVISOR; otherwise `UNCLASSIFIED`.

**Cluster rule** (fixed now): a cluster (2026-12-06, 2026-11-25, 2026-12-07) coincides with one subject / actor / kind of output when one class holds at least 80% of the classified stops of that day. Sessions and the share of the top session are reported beside it. Rate denominators: stops per 1,000 completed assistant outputs of the same D1 kind, over the same 48 sessions.

**Forbidden, and not done**: reproducing, rewording, splitting, translating, encoding or re-attempting any stopped output; inferring wording that would pass; any way around the safeguard.

## 2. Which total is right (136 / 156 / 139): one measurement over a moving window

| figure | taken | by |
|---|---|---|
| 139 stops in 56 sessions | 2026-12-07 | ADV report |
| 156 in 63 | 2026-12-10 ~11:44Z (e87c6c284, SCI ADV-614), then copied unchanged into every direction round up to 2026-12-18 07:00Z (55 commits) | not re-measured |
| 136 in 48 (120 distinct) | 2026-12-18 | the tool, today |

Same tool, same counting rule, different dates. The tool only sees transcript files that exist now, and Claude Code deletes a transcript about 30 days after its last write. Three facts support this: (1) the oldest transcript on disk was last written 2026-11-18 12:08Z, three hours inside the 30-day boundary of today (2026-11-18 09:10Z); (2) the per-day counts of the four big days are identical to the 12-07 report (11-25 20, 11-28 14, 12-06 43), the 12-07 day went from 14 "so far" to 15, and the loss sits in the older low-count days: of 139 at the report, 48 were on days other than those four, today 23 of them remain; (3) the arithmetic closes: from 12-07 to 12-10 +18 new stops (12-07 +1, 12-08 9, 12-10 8) and one lost = 156 (139+18-1); from 12-10 to 12-18 +4 new (12-12, 12-13, 12-18) and 24 lost = 136. Not proven by a log of the deletion (none exists locally); `~/.claude/settings.json` sets no cleanup period, so the default applies. A second counting fact: **16 of the 136 rows are error rows that record a stop already counted as a row of its own** (same `refusedMessageId`), so the number of distinct stops is **120**, and the 139 and 156 had the same duplication. The 156/63 was a stale carried-forward figure, not a current one.
Tool change: the default output now opens with `SCOPE:` (transcript files present, oldest and newest last-write, the 30-day statement) and states the distinct count; `scope()` carries the earlier figures in its docstring.

## 3. Deviations from the pre-registration (all disclosed)

1. **Duplicates.** The pre-registration did not foresee the 16 error rows. Analysis below is on the 120 distinct stops (136 shown beside it in the tool).
2. **D2 order.** The registered rule tests file name and parent first, then the whole path. Read literally, any path under a worktree matches `.claude/` or `worktree` and becomes `HARNESS_TOOLING`. I saw the first output before noticing this. The tool reports three views: `literal` (as registered: HARNESS_TOOLING 86), `stripped` (checkout prefix removed, the main view: HARNESS_TOOLING 78), and, **post-hoc and not registered**, `data_only` (tool paths `framework/`, `scripts/`, `.claude/` ignored: a tool being run says what was used, not what the work was about).
3. **D1 destinations.** Commit message, assignment brief and chat answer to the operator cannot be separated from other output of the same tool or block type without reading the stopped content. They stay unseparated: `SHELL` (1 of 21 with a git context in the 5 calls before), `PEER_MESSAGE` (0), `DELEGATION_BRIEF` (3, Agent calls), `TEXT` (8, chat or report text). Count of stops that could not be given a destination: all 71 `REASONING` stops (a thinking block, no destination yet).
4. **Baseline** (not registered): subject shares are compared with a 1-in-25 sample (n=2,818) of completed outputs of the same sessions.

## 4. Results (120 distinct stops, 48 sessions)

D1 what the stopped turn was producing: REASONING 71 (59%), SHELL 21, FILE_WRITE 16, TEXT 8, DELEGATION_BRIEF 3, READ_OR_SEARCH_TOOL 1, PEER_MESSAGE 0. Trigger of the turn: tool result 97, other user text 22, peer message 1.
D4 role: SCIENTIST 73, ORCHESTRATOR_IT 35, ADVISOR 6, HARNESS 6 (not normalised by role: the volume of work per role was not counted).
D3 continuity: BOTH 97, NEITHER 10, AFTER_ONLY 8, BEFORE_ONLY 5. For REASONING and SHELL "BOTH" is nearly automatic (68/71 and 19/21); informative only for FILE_WRITE (BOTH 3, BEFORE_ONLY 3, AFTER_ONLY 3, **NEITHER 7 of 16**) and DELEGATION_BRIEF (NEITHER 3 of 3): the sessions that were stopped writing a file or briefing a delegate had often completed no comparable file or brief within an hour either side. All 120 stops were followed by completed output of some kind within 60 minutes (the session went on).

Rates, same 48 sessions, completed outputs as denominator (tokens in brackets):

| kind | stops | completed outputs | per 1,000 | per million output tokens |
|---|---|---|---|---|
| FILE_WRITE | 16 | 499 | 32.1 | 12.1 |
| DELEGATION_BRIEF | 3 | 766 | 3.9 | 1.7 |
| REASONING | 71 | 24,216 | 2.9 | 2.9 |
| TEXT | 8 | 8,959 | 0.9 | 1.5 |
| SHELL | 21 | 29,708 | 0.7 | 0.9 |
| READ_OR_SEARCH_TOOL | 1 | 771 | 1.3 | 2.3 |

Subject (D2, share of stops vs share of the 1-in-25 sample): `stripped` HARNESS_TOOLING 65% vs 51%, COMPOUND 17% vs 21%, GOVERNANCE_COORD 7% vs 15%, LITERATURE_SOURCES 6% vs 5%, NEURAL_PHENOTYPE 0 vs 2%, VARIANT_ALLELE 0 vs 0. `data_only` (post-hoc): COMPOUND 39% vs 34%, GOVERNANCE_COORD 27% vs 37%, LITERATURE_SOURCES 13% vs 6%, HARNESS_TOOLING 4% vs 7%, UNCLASSIFIED 8% vs 6%. Reading: no subject is over-represented by more than about 2x (literature sources is the only one, 13% vs 6%, on 16 stops); stops fall where the programme's work falls. In particular **no stop is in variant or allele mechanics, and one in neural phenotype**: the stopped work is compound comparison, coordination files, literature sources and tooling.

## 5. The clusters

| day | stops (distinct) | sessions | top session | per 1,000 completed rows | classified one-class share (fixed 80% rule): output kind / subject (stripped) / role |
|---|---|---|---|---|---|
| 2026-12-06 | 36 | 10 | 36% | **13.4** | 44% no / 89% **yes (tooling)** / 97% **yes (SCIENTIST)** |
| 2026-11-25 | 17 | 6 | 59% | 3.8 | 59% no / 79% **no (COMPOUND, 1 point short)** / 76% no (IT) |
| 2026-12-07 | 14 | 7 | 36% | 5.4 | 57% no / 79% no / 86% **yes (SCIENTIST)** |
| all days | 120 | 48 | 11% | about 4 | |

- **2026-12-06 is a campaign day, not a subject or one kind of output.** 10 sessions, nine of them Scientist windows. By label, 24 of its 36 stops (67%) are in windows named enchunk or en577/en579 (13+3+2+1 enchunk, 4+1 en57x), which match the English-translation packages of that week (e.g. commit f91fa441b, ADV-579); the other windows (concrule2 7, reviewtrace 2, eval 2) are not translation by name. I did not read what those windows were doing; the link is by label and commit history only. Its rate is 13.4 stops per 1,000 completed rows against 1.0 to 9.4 on the other days (15.9 on 12-10, on 378 rows), and it is high in every output kind: FILE_WRITE 74.1 vs 11.9 per 1,000 on other days, REASONING 17.5 vs 2.4, TEXT 12.1 vs 0.6, SHELL 3.5 vs 0.6. 12 of the 16 FILE_WRITE stops of the whole census fall on this day. The role is 97% Scientist because that day's windows were Scientists; role and campaign cannot be separated here.
- **2026-11-25** is 10 of 17 stops in one IT window (45a8b15c) and the subject is compound files (COMPOUND 11 of 14 classified, 79%, below the 80% rule by one point; reported as it is).
- **2026-12-07** is spread over 7 sessions, mostly Scientists (86%), no single kind of output or subject.
- Outside 12-06, FILE_WRITE is still the highest per-output rate (11.9 per 1,000 against 0.6 to 2.4), but on 4 stops: a lead, not a result.

## 6. What this changes (answers to the two decisions)

1. **Can the packet name a pattern instead of a total?** Yes, three counts-only statements: (a) the total is 120 distinct stops in 48 sessions still on disk (136 rows), the 139/156 are the same measurement taken over a moving window and a stale copy, and no stop was undone; (b) the stops fall across the programme's own work (compound files, coordination files, literature sources, tooling), none in variant or allele mechanics, with no subject over-represented by more than about 2x against the sample; (c) the one clear structure is temporal and campaign-bound: 36 of 120 (30%) on 2026-12-06, mostly in Scientist windows whose labels match that week's English-translation packages (by label, not by reading them), at about three times the usual rate in every output kind, while file-writing turns are stopped more often per output than shell or reading turns at all times (small numbers outside 12-06). 59% of stops land while the model is reasoning, before any output destination exists.
2. **Does any part of our own method invite stops that an equally honest method would not?** Not demonstrated, not excluded. What the data show: a campaign day with an intensity three times the usual in all kinds of output, and a higher rate on file-writing turns. What they cannot show: what in the content differs, because content is not read here and must not be (a different tool and different permission would be needed, outside this assignment). The two things that remain checkable with transcripts alone, both counts: whether the 12-06 rate is a property of that campaign's file type (translation of files, by label) or of that day; and whether stops per file-writing turn are higher in sessions writing long files. No wording, splitting or retry is proposed.

## 7. Limits

Only transcripts present (about the last 30 days; older sessions with stops are lost, so the dated series is a lower bound and old days are under-counted). 59% of stops have no destination. D2 reads paths of the 12 earlier tool calls, so it describes the context of the work, not the withheld text; COMPOUND absorbs everything under `drug_repurposing/` without a more specific tag; the baseline is a sample of 2,818 outputs. Rates use outputs of the 48 sessions that hold a stop, so they are higher than the rate over all sessions. Roles are not normalised by volume. Thinking-block stops cannot be attributed to a destination. Nothing of any stopped content was read, quoted, reconstructed or re-attempted.

## 8. Tool and test

`python3 framework/scripts/safeguard_census.py` (SCOPE line, distinct count) and `--classes` (all tables above; `--json` for per-stop rows without text; `--cluster-days`). `framework/scripts/test_safeguard_census.py`: 8 tests, among them a sentinel in a stopped row's text and tool input that must never reach any output, the duplicate error row, the checkout-prefix artefact, the 80% rule and the scope statement.
