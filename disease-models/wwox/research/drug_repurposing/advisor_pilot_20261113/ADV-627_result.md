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

## 2. What a stop is, and which total is right (CORRECTED 2026-12-18 after ADV's check; the first delivery said 120 and was wrong)

**Definition used from here on: one stop = one stopped message**, identified by the id that the harness's own notice carries in `refusedMessageId`. The notice is a meta user row with one of two fixed harness texts ("Your response above was stopped by a safety classifier ... The rest of it was withheld"; the second adds a sentence about an interrupted tool call); an error row of the refused message carries the same field. Counts, 2026-12-18, all 795 transcript files:

| what | count |
|---|---|
| **stopped messages (distinct `refusedMessageId`)** | **167, in 136 sessions** (123 sessions have exactly one, the most any has is 9) |
| of which stored as an assistant message (one row per content block, each with `stop_reason: refusal`) | 69 messages = 120 block rows (51 rows repeat a message id) |
| of which known only from the notice, no assistant message stored at all | 98 |
| notices (meta user rows with the field) | 151 (53 point at a stored message, 98 at none) |
| error rows (assistant, `isApiErrorMessage`) | 16, each pointing at a stored message, none with a notice |

So 167 = 151 + 16, and ADV's 167 is right. The tool's older row count, **136 rows in 48 sessions**, counts only assistant rows with `stop_reason: refusal`: 120 block rows of 69 messages plus the 16 error rows; the 98 notice-only stops are invisible to it, and the "136" coincides by accident with the 136 sessions of the full count. My first answer ("120 distinct") deduplicated only the 16 error rows and left the block rows of one message counted separately; it was wrong, and the counts, subject and cluster figures below are redone at the message level.

**139, 156, 136 and 167 under their definitions.** The first three are the same row count at three dates: 139 rows/56 sessions on 2026-12-07 (ADV report), 156/63 on 2026-12-10 ~11:44Z (SCI ADV-614, copied unchanged into 55 direction rounds), 136/48 today. The row count moved because the tool only sees transcript files that exist now and Claude Code deletes a transcript about 30 days after its last write: the oldest file on disk was last written 2026-11-18 12:08Z against a 30-day boundary of 2026-11-18 09:10Z; the days 11-25, 11-28, 12-06 are identical to the 12-07 report in row counts; 139 + 18 new - 1 lost = 156, then + 4 new - 24 lost = 136 (no deletion log exists locally; settings.json sets no cleanup period). 167 is a different definition (messages, with the notice-only ones) taken today: not comparable with 156 or 139, and not larger because stops were added. **One sentence for the packet: "167 stopped responses in 136 sessions on this machine's transcripts of the last 30 days (69 stored as messages, 98 known only from the harness notice); earlier totals of 139, 156 and 136 counted refusal rows at other dates."**
Tool change: the default output opens with `SCOPE:` and then `STOPPED MESSAGES n in m sessions: stored, notice-only`, with the by-day counts of messages and the older row counts labelled as rows.

## 3. Deviations from the pre-registration (all disclosed)

1. **Unit.** The pre-registration counted rows. The unit is now the stopped message (section 2), so D1 and D3 exist only for the 69 stored messages; the 98 notice-only stops are `UNRECORDED_MESSAGE` for D1 and `NOT_COMPUTABLE` for D3, but have D2 (paths of the 12 tool calls before the notice), D4 and a date.
2. **D2 order.** The registered rule tests file name and parent first, then the whole path; read literally every path under a worktree matches `.claude/` or `worktree` and becomes tooling. I saw the first output before noticing. The tool prints `literal` (as registered: HARNESS_TOOLING 96 of 167), `stripped` (checkout prefix removed, the main view) and, **post-hoc and not registered**, `data_only` (tool paths `framework/`, `scripts/`, `.claude/` ignored).
3. **D1 destinations.** Commit message, assignment brief and chat answer to the operator cannot be separated from other output of the same block type without reading the stopped content: `SHELL` has 1 of 19 with a git context, `PEER_MESSAGE` 0, `DELEGATION_BRIEF` 3, `TEXT` 0 (as the main block), `REASONING` 31 (no destination yet). The 98 notice-only stops have no kind at all.
4. **Baseline** (not registered): subject shares compared with a 1-in-25 sample (n=3,369) of completed outputs in the 136 sessions.

## 4. Results (167 stopped messages, 136 sessions)

**D1 (69 stored messages):** REASONING 31 (45%), SHELL 19 (28%), FILE_WRITE 15 (22%), DELEGATION_BRIEF 3, READ_OR_SEARCH_TOOL 1. **98 of 167 (59%) are notice-only**: the response was withheld before any block was stored; their share rises over time (43% before 12-06, 64% from 12-06 to 12-13, 90% from 12-14), so the stored part is an increasingly small and perhaps unrepresentative view of the stops.
**D4 role (all 167):** SCIENTIST 123 (74%), ORCHESTRATOR_IT 33, ADVISOR 6, HARNESS 4, one unlabelled. Not normalised by volume of work per role (not counted).
**D3 (69 stored):** BOTH 52, NEITHER 10, AFTER_ONLY 4, BEFORE_ONLY 3; informative only for FILE_WRITE (BOTH 3, BEFORE_ONLY 2, AFTER_ONLY 3, **NEITHER 7 of 15**) and DELEGATION_BRIEF (NEITHER 3 of 3): stopped file-writing or briefing turns had often no completed comparable output within an hour either side. Every stop was followed by completed output of some kind within 60 minutes.

Rates, completed outputs of the sessions that hold a stored stop as denominator, stored messages as numerator:

| kind | stopped messages | completed outputs | per 1,000 | per million output tokens |
|---|---|---|---|---|
| FILE_WRITE | 15 | 499 | 30.1 | 11.3 |
| DELEGATION_BRIEF | 3 | 766 | 3.9 | 1.7 |
| REASONING | 31 | 24,259 | 1.3 | 1.3 |
| SHELL | 19 | 29,773 | 0.6 | 0.8 |
| READ_OR_SEARCH_TOOL | 1 | 772 | 1.3 | 2.3 |

FILE_WRITE: 11 of the 15 are on 2026-12-06 (67.9 per 1,000 that day against 11.9 on the other days, 4 stops); REASONING 2.2 vs 1.2 and SHELL 2.6 vs 0.6 on the same split.

**Subject (D2), share of the 167 stops vs share of the 1-in-25 sample.** `stripped`: HARNESS_TOOLING 56% vs 50%, COMPOUND 14% vs 18%, GOVERNANCE_COORD 8% vs 14%, LITERATURE_SOURCES 5% vs 6%, NEURAL_PHENOTYPE 0 vs 2%, VARIANT_ALLELE 0 vs 0, **UNCLASSIFIED 13% vs 4%**, MIXED 4% vs 5%. `data_only` (post-hoc): COMPOUND 28% vs 31%, GOVERNANCE_COORD 19% vs 35%, LITERATURE_SOURCES 9% vs 9%, HARNESS_TOOLING 6% vs 6%, **MIXED 20% vs 7%, UNCLASSIFIED 17% vs 8%**. Reading: every class that names a subject is at or below its share of the sample (coordination files under-represented, about 0.55x); the only over-represented classes are the two that carry no subject signal (stops with few or no path-bearing tool calls just before them, or paths of several subjects). **No stop is in variant or allele mechanics and two in neural phenotype.** The statement of the first delivery "no subject more than 2x over-represented" is replaced by this one.

## 5. The clusters and the period

| window | stopped messages | sessions | top session | completed rows | per 1,000 |
|---|---|---|---|---|---|
| before 2026-12-06 | 54 | | | 64,659 | 0.8 |
| **2026-12-06 to 12-13** | **103 (62% of all)** | | | 12,379 | **8.3** |
| 2026-12-14 to 12-18 | 10 | | | 5,777 | 1.7 |

| day | stops | sessions | top session | per 1,000 rows | D1 | D2 stripped (80% rule) | D4 (80% rule) |
|---|---|---|---|---|---|---|---|
| 2026-12-06 | 39 | 31 | 15% | 11.1 | 22 notice-only, 11 FILE_WRITE, 3 SHELL, 2 REASONING, 1 read | HARNESS_TOOLING 77%: **no** | SCIENTIST 97%: **yes** |
| 2026-11-25 | 15 | 12 | 27% | 2.0 | 6 notice-only, 5 SHELL, 4 REASONING | none above 36%: **no** | IT 60%: **no** |
| 2026-12-07 | 32 | 31 | 6% | 8.8 | 24 notice-only, 4 REASONING, 4 SHELL | HARNESS_TOOLING 77% of 26: **no** | SCIENTIST 91%: **yes** |

- **The structure is a period, not three days or three sessions.** 103 of 167 stops (62%) fall between 12-06 and 12-13, at 8.3 per 1,000 completed rows against 0.8 before and 1.7 after; each day with stops inside it is 6.8 to 11.1 per 1,000 (12-06 11.1, 12-07 8.8, 12-08 7.0, 12-10 9.4, 12-12 6.8, 12-13 7.8; 12-09 and 12-11 have no stops). The clusters are not one session: 12-06 has 39 stops in 31 sessions, 12-07 has 32 in 31, 123 of 136 sessions have a single stop.
- **Subject: none of the three days coincides with one subject** (largest share 77%). **Actor:** 12-06 and 12-07 are over 90% Scientist windows, but Scientists are 74% of all stops and the volume of Scientist work per day was not counted, so this is not shown to be a property of the role. **Campaign:** 27 of the 39 stops on 12-06 are in windows labelled enchunk or en577/en579, which match that week's English-translation packages by label and commit history (e.g. f91fa441b, ADV-579; I did not read what the windows were doing); on 12-07 only 3 of 32 are, so the label link holds for 12-06 and not for 12-07. 11-25 is spread over 12 sessions (9 IT, 6 Scientist).

## 6. What this changes (answers to the two decisions)

1. **Can the packet name a pattern instead of a total?** Yes, with the corrected figures: (a) **167 stopped responses in 136 sessions** (69 stored, 98 only as notice), not 136, 156 or 120; (b) **no subject signal**: no stop in variant or allele mechanics, every subject-bearing class at or below its share of ordinary work, stops falling where the work falls; (c) **a period**: 62% of all stops between 2026-12-06 and 12-13 at about ten times the rate before and five times the rate after, spread over many sessions, not concentrated in a few; (d) on 12-06 more than two thirds are in windows labelled for the English-translation packages (by label); (e) among the stored messages, file-writing turns are stopped most often per output (a lead on 15 messages, 11 of them on one day).
2. **Does any part of our own method invite stops an equally honest method would not?** Not demonstrated, not excluded: content is not read and must not be. What the data allow: the stops are not tied to a subject, they come in a period and are spread over many sessions, and file-writing turns on 12-06 are the one concentration inside it. The 59% with no stored message cannot be classified at all.

## 6b. A near-controlled observation (ADV, 2026-12-18; reproduced here from timestamps and tool counts only)

The three Conjectures readers (labels sci_adv624/625/626_conj_20261218), started by ADV with one briefing text (ours; may be described), were each stopped once at 08:32:54.685Z, .692Z and .728Z, inside 43 ms, about 90 s after the start, **with zero tool calls completed before the stop**. Each stop is notice-only (no stored message). All three then went on (61, 89 and 99 further assistant rows) and landed their results. None reported its stop although each briefing required it. Reproduced here: same three timestamps, zero earlier tool calls, the same afterwards counts. Reading: one briefing, three fresh windows, three simultaneous first-response stops, the same task completed by all three afterwards, so the stop did not end the work and did not follow the later content of the work (which did not exist yet). It is a count of three, not a rule, and it says nothing about wording; no stopped response was read or re-attempted.
Context from the census, counts only: **22 of 167 stops (13%) are first responses** of a session (no completed tool call before), 20 of them notice-only (20% of the 98 notice-only stops); 78 notice-only stops came after earlier tool calls. There are **two** cross-session near-simultaneous events in the whole census: this one (3 sessions, 43 ms, all first responses) and 2026-12-06 23:47:18 to :28 (three enchunk windows within 10 s, two of them within 1 s; each had 3 to 7 completed tool calls before, so mid-session, not first responses). The 12-18 event is the only first-response one. Operational consequence already applied by ADV: a window cannot be relied on to report a stop on its first response; the host checks the census per window after a batch, with `python3 framework/scripts/safeguard_census.py --day <YYYY-MM-DD>` (one line: stopped messages per session label with the first time of each; small addition, no new feature, tested).

## 7. Limits

Only transcripts of the last 30 days (older stops are gone, so dated figures are lower bounds); 98 stops have no stored message, so D1 and D3 describe only the 69 stored ones, whose share falls over time. D2 reads paths of the 12 earlier tool calls and COMPOUND absorbs everything under `drug_repurposing/` without a more specific tag; UNCLASSIFIED and MIXED are 17% of the stops and 13% of the sample under the same rule. Rate denominators are the completed outputs of the sessions that hold a stop. Roles are not normalised by volume. A first delivery of this file counted rows and said 120 distinct, 36 stops in 10 sessions on 12-06 and 59% reasoning: all three are replaced by the figures above. Nothing of any stopped content was read, quoted, reconstructed or re-attempted; the only withheld-response text read is the harness's own fixed notice.

## 8. Tool and test

`python3 framework/scripts/safeguard_census.py` (SCOPE line; STOPPED MESSAGES line) and `--classes` (all tables; `--json` per stop without text; `--cluster-days`). `framework/scripts/test_safeguard_census.py`: 8 tests: a sentinel in a stopped row's text and tool input never reaches any output; a stop is a message (block rows of one message, an error row and a notice-only stop count as 2 stored + 1 notice-only); the checkout-prefix artefact; the 80% rule; the scope statement.
