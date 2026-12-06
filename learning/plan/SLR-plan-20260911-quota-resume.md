# Resumption after a quota limit — configuration and first audit of the native path

> **Translation note (2026-12-06, operator order).** Translated into English in place; the Italian
> original stays in git history at commit `28613dd37`.

**Later deepening, directive 2:** [independent audit of the panel](SLR-plan-20260911-quota-panel-audit.md).
The interactive restriction detected here concerns the native CLI path and, on its own,
does not demonstrate the behaviour of the panel. The second report verifies the panel's commands,
URIs, transport and events, and circumscribes the limitation of the integration.

Date: 2026-09-11 UTC. ACTOR_ID: `plan`, role assigned by the operator:
HARNESS ENGINEERING; Codex runtime; SESSION_PROFILE HARNESS.
Assignment: `ledger/tasks/plan/HARNESS-QUOTA-RESUME-001.json` (ACK, claim and baseline).
Governance 3.1.1; fingerprint in the contract. Manifest READY; LINT PASS.

**Outcome:** `autoContinueAtUsageLimit: true` is saved and the change was
detected by the existing processes. However, the native mechanism inspected does not cover
the current VS Code panels: it requires an interactive terminal. No real restart
has been tested. The configuration alone does not satisfy the GUI objective.

## Change and restore

- User file: `/home/desktop/.claude/settings.json`.
- Private backup: `/home/desktop/.claude/settings.json.bak-quota-resume-20260911T100631Z`, permissions 0600.
- Atomic modification with a concurrency check before the replacement. Valid JSON;
  boolean value true; structural comparison of all the other properties PASS;
  backup compared byte for byte PASS. Hashes before/after in the contract.
- Model, subscription, extra usage, credentials,
  authorisations, hooks, scientific settings or other preferences were not modified.
- To disable: change **only** this property to `false` in the user file.
  Removing it is not necessarily equivalent to disabling it: in the supported terminal
  the function is normally active by default. The backup serves to recover the
  previous state; do not restore it in full after further user changes.

## Version, processes and coverage

Local snapshot of 2026-09-11, not a permanent inventory:

| Surface | Evidence | Coverage of automatic resumption |
|---|---|---|
| Claude process 291356 | executable in the 2.1.267 extension, parent 279105 (VS Code); session `d9ba7473…`; transcript with assignments addressed to the Orchestrator | excluded by the interactive condition |
| Claude process 291537 | same executable and parent; session metadata `b1601d03…`; role identity not ascertained | same limitation; not counted as an independent Scientist |
| Observed Scientists | `Agent` tool, `subagent_type: claude`, `run_in_background: true`; child transcripts under `subagents/` of the coordinating conversation | no autonomous waiting demonstrated; resumption of the parent does not prove resumption of the child |
| Installed 2.1.268 extension | schema present; binary keeps the interactive requirement | an update to 2.1.268 does not solve the limitation found |
| Possible interactive terminals of the same user | they inherit the user file unless prevailing admitted settings apply; none observed in the census | pertinent configuration, real behaviour still to be verified |

Both active processes have `CLAUDE_CODE_ENTRYPOINT=claude-vscode`, HOME
`/home/desktop`, the project cwd, `stream-json` input/output and
`--setting-sources=user,project,local`. Stdout is a socket, not a TTY. No pertinent
`CLAUDE_CONFIG_DIR`, `--settings` or launch override observed.
No concurrent CLI conversation was opened.

The historical transcript `3e1bc608…` contains other assignments and subagents; it was not
mistaken for a third active session. In the transcripts of the coordinator and of two
children there are quota errors of 2026-09-11 around 06:48 UTC, **preceding**
the 10:06:31 UTC change: they do not constitute a test of the new setting.

## Prevailing settings and effectiveness

The property was absent from the user file and from the project file. Local file absent;
no `/etc/claude-code/managed-settings.json` nor fragment
`managed-settings.d/*.json` detected. No occurrence of the property in
`~/.claude.json` or in the VS Code user settings. The account's credentials or remote
policies were not queried: the local check does not certify the
administrative state of the service.

The key has its own consent rules: it is not to be treated as a generic
preference that the repository can switch on. The documentation also describes
a veto by the repository when an applicable user/CLI/managed value is missing.
Here it was set explicitly by the user through the assignment.
[Precedence and updates](https://code.claude.com/docs/en/settings).

The existing log
`~/.config/Code/logs/20260909T170316/window1/exthost/Anthropic.claude-code/Claude VSCode.log`
reports detections of the change at **10:06:32.839 and 10:06:32.845 UTC**.
It is evidence of the watcher, not of the arming of the timer. The setting is read by the
native module at the moment of arming; it does not require a restart for its normal
supported path. Switching it on after an error that has already ended does not prove that that error
is retroactively re-armed.

No agent was stopped or restarted. No reopening is necessary to
save this preference. For a future update that explicitly adds
GUI support: wait until the chats and the children have completed or deposited a
checkpoint, reopen the conversations from the history in the same panel and
recheck executable and ID. Do not reload VS Code during work or quota waiting.

## Why the schema is not enough

Static inspection of the JavaScript included in the installed binaries, without executing them:

1. In 2.1.267 `hu()` reads `launchOptions.isInteractive()`.
2. `zmr()` identifies as non-interactive also a non-TTY stdout; startup calls
   `YBn(!O)` with that result.
3. The quota module uses `F() = hu() && !_t()`; `_t()` identifies the background.
   `_de()` requires that condition, pertinent login/billing and a rejected quota
   with a finite reset. `TKn()` also checks consent, window and deduplication.
4. The corresponding module in 2.1.268 keeps the interactive condition.
5. In the webviews of both versions the `rate_limit_event` handler updates the
   warnings; no occurrence of `autoContinueAtUsageLimit`, `quota_auto_resume` or
   `auto-continuation`. This absence is only evidence complementary to the positive
   condition of the binary, not a universal proof of the absence of every automation.

SHA-256 of the binaries examined:

| Version | SHA-256 |
|---|---|
| 2.1.267 | `0399c793ff571d5946ef923d80b4f330d05ac4b6842a6b0775468f5d389403c0` |
| 2.1.268 | `9691a2b7bd796712ca8cffb8e32e54ff7fc45b662540233171a16a94a0425653` |

The [documentation of interactive mode](https://code.claude.com/docs/en/interactive-mode#wait-for-a-usage-limit-to-reset)
confirms the perimeter: claude.ai subscription, open session, exclusion of
background and of non-interactive executions. The waiting uses the reset, not periodic
requests to the model. The continuation is a normal turn with ordinary consumption and
permission requests. A reset beyond 24 hours, prolonged suspension, closure or
transfer of the session and repeated limits can prevent the continuation.

## Distinguishing the stops, and tests executed

| Case | Static evidence / outcome |
|---|---|
| Temporary quota | requires quota error, rejected state, finite numeric reset and compatible billing |
| Work concluded | an ordinary completion is not the quota trigger |
| Voluntary stop | cancellation paths for Escape/Ctrl+C, manual send, conversation change and exit; deduplication of the cancelled window |
| Expired authentication | not treated by the predicate as a quota with reset; login recovery not implemented by this assignment |
| Unrecoverable error | not a quota trigger; a failure of the continuation can cancel the waiting |
| Duplicates | continuation UUID and reset-key dedup in the module; not an exactly-once guarantee of the scientific operations |

JSON, backup and preservation of settings: PASS. Watcher: change detected.
Isolated check of seven cases of the transcribed predicates: PASS (quota, success,
auth, fatal error, reset absent, overage, non-interactive mode). It is a check
with simulated dependencies, not an execution of the product nor a proof of classification
of backend errors. The initial attempt with a local Node did not start because
`node` is missing; repeated in the JavaScript engine of the tools, without installations.
Cancellation, real resumption, ID preservation, absence of double executions,
Scientists and disconnected viewer: **NOT TESTED**.

## Minimal test at the next natural event — PENDING

No service, cron, LLM loop or periodic message added. The test is observational;
it does not induce consumption in order to reach the limit. With these versions it is expected that
the panel shows the limit without arming the waiting: record it as lack of
coverage, not as a successful test, and do not start repeated attempts.

1. Note the version actually running, the conversation ID, PID,
   TASK_ID/generation and the last already durable milestone. Identify separately
   the IDs of the Scientist children; the chat title is not enough.
2. At the natural limit, record the UTC timestamp, quota type and reset shown.
   Look for the explicit indication of waiting/automatic continuation. A simple
   quota warning, an inactive chat or a live PID do not attest the timer.
3. If the waiting is actually armed, leave VS Code and the VPS desktop open;
   disconnect only the TurboVNC viewer and note disconnection/reconnection.
   Then verify that the messages after the reset have timestamps falling
   within the interval without a viewer. Existing Xvnc, XFCE and Code processes confirm
   the persistent architecture, not this operational result.
4. After the reset, check the same conversation and the same transcript,
   the first automatic turn and the outputs produced without human sending. Note
   whether an approval prompt correctly stops the work.
5. For each interrupted Scientist verify identity, state and resumed milestone.
   A child left terminated by quota is a FAIL even if the Orchestrator restarts.
6. Count resumptions/UUIDs, tool calls and milestones: no parallel process on the
   same chat, no second claim and no repetition of outputs already completed.
   Contract A.6–A.7 remains the reference for the work, not the timer alone.
7. Record PASS/FAIL/NOT OBSERVED for each row below; conclude
   `RIPARTENZA_REALE_VERIFICATA` only if all applicable conditions are PASS.

| UTC event / version / session / Scientist | Waiting armed | Resumption after reset | Same ID | No duplicates | Viewer disconnected | Permissions respected |
|---|---|---|---|---|---|---|
| PENDING | NOT OBSERVED | NOT OBSERVED | NOT OBSERVED | NOT OBSERVED | NOT OBSERVED | NOT OBSERVED |

Use the Claude Code log already present and the local transcripts under
`~/.claude/projects/-home-desktop-legend-development/`, including the subtrees
`<session-id>/subagents/`. Keep only the test metadata in the report;
do not copy conversations or credentials. No automatic observer is installed.

## Deterministic alternative: not implementable within the demonstrated perimeter

A local check every 30 minutes would be cheap, but its actuator is missing:
no supported public method has been demonstrated to send the resumption to a
precise conversation **already open in the panel** without duplicating it. The commands
contributed by the extension include reopening and tab management, not a documented
command for quota resumption of the active chat. The
[VS Code guide](https://code.claude.com/docs/en/vs-code) describes history and
user interaction, not that automation contract.

It is not inferred from this that no future API can exist. The evidence today is
insufficient for the requirement imposed by the operator: no daemon was built,
no automatic clicks or internal protocols were used and
`claude --resume` was not launched against a live chat. The residual limitation requires native
support of the panel or a supported interface with identity and deduplication;
a timer alone does not solve it. Migrating to the terminal would change the required
interface and was not done.

## DEFAULTS_TAKEN / DECISIONS_TAKEN / STOP_LOG

- Preserved the identity of every peer and the HARNESS-SELFTEST-001 task already present;
  none of their changes included. Separate registration, no Orchestrator role.
- Chose the authorised user configuration, reversible with false. No
  paid alternative or change of model/permissions considered necessary.
- No reopening to apply the preference; watcher observed and impossibility
  of the GUI documented. No promise of retroactive re-arming.
- STOP_LOG class 3: premature question about identity, withdrawn after reading the
  explicit mapping HARNESS ENGINEERING → plan. No waiting blocked the work.
- Final technical limitation: the supported capability of resuming the panel is missing;
  it is not a wait for approval to build a system forbidden by the perimeter.
- Weekly scout W37 missing at startup: recorded, not taken on as a new task.

## Session learning and micro-scout

Applied `legend-capability-scout` and `legend-session-takeaways` in technical form.
Micro-upgrade: reusable acceptance procedure with verification of the actual
runtime and of the parent/children topology before declaring a function operational.
AUDIT verdict on the native function; no external component imported.
Lesson: schema, configuration loading, eligibility of the runtime and real
restart are four distinct pieces of evidence. No scientific result produced.
