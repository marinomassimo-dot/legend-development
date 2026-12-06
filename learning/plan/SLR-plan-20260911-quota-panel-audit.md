# Quota: independent audit of the VS Code panel

> **Translation note (2026-12-06, operator order).** Translated into English in place; the Italian
> original stays in git history at commit `28613dd37`.

2026-09-11 · HARNESS ENGINEERING / ACTOR_ID `plan` · Codex runtime · HARNESS.
Continuation of HARNESS-QUOTA-RESUME-001, directive_version 2, generation 1.
The requirement remains the existing Claude Code panel in VS Code.

**Circumscribed outcome:** in the surfaces examined no supported method was
found to send a continuation automatically to the already open chat.
There is instead a public URI to open/show a session and pre-fill text:
it does not send it. The inspected quota path of the panel updates the visual state,
with no identified link to the send path. This is not a demonstration
of the impossibility of the whole objective, nor a deduction from the TTY requirement of the CLI.

## Identification of the version

- `/proc/291356/exe` and `/proc/291537/exe`: private binary of the **2.1.267** extension.
- Both belong to the VS Code extension host 279105; stream-json input/output.
- The Claude VSCode log records the launches from the 2.1.267 path on 2026-09-10;
  the last path detected is at 20:58:26.706. The references to 2.1.266 in earlier
  logs were not used to identify the current processes.
- No custom wrapper detected in the previous check. The path
  of the launched resources and the logs identify 2.1.267 as the pertinent bundle.
  The extension object inside the live extension host was not queried:
  the identification of the JS bundle is corroborated by the launch, not by a dump of the
  panel's memory. The version of the live binary is observed directly.
- **2.1.268** is installed, not substituted for the active processes. Its
  open and pre-fill handlers also keep the limitations described below.

The [evidence inventory](SLR-plan-20260911-quota-panel-evidence.json) contains
SHA-256 of the bundles, commands and reproducible locators. The offsets are indices of
decoded UTF-8 characters, not byte offsets. The sources are under
`~/.vscode/extensions/anthropic.claude-code-<version>-linux-x64/`.

## Interfaces examined, beyond the settings

| Surface | Actual path | Limit for this assignment |
|---|---|---|
| Public URI `/open?session=ID&prompt=TESTO` | `registerUriHandler` → `claude-vscode.primaryEditor.open` → `createPanel` | opens/shows the chat; does not send text |
| Session already in the panel registry | `sessionPanels.get(ID)` → `reveal()` and return | the prompt is explicitly refused |
| Session not already open | session loading → `initialPrompt` → `setInputText` | draft only; if the ID is not found a new chat may be born |
| Registered VS Code commands | 27 literal registrations in 2.1.267, including those not in the manifest; full list in the inventory | no command to send to or quota-resume an identified session |
| `newConversation` | `create_new_conversation` notification | creates another conversation |
| `reopenClosedSession` | reopens the last closed tab or falls back to the VS Code command | does not send a continuation and does not address the quota task |
| Extension export | module with `activate`/`deactivate`; `activate` initialises the panel without returning a session API | no send API returned to the caller identified |
| Webview → host | `send` → `sendInput` → `io_message` → `transportMessage` → channel queue | private transport, not a public command/API for an external process |
| IDE MCP server | `openDiff` registrations, diagnostics, files/editor/selection, save and notebook | no tool to send to a chat; no test client was connected |

The [official VS Code guide](https://code.claude.com/docs/en/vs-code#launch-a-vs-code-tab-from-other-tools)
documents `session` and `prompt`: the latter only pre-fills the field; an
already open session is shown, while an absent ID may open a new chat.
In the bundle, the branch for the already open session also exposes the message:
“Session is already open. Your prompt was not applied — enter it manually.”
This branch precedes the creation of the webview. It was not circumvented.

The IDE MCP server admits a single active client and its handler can disconnect
the previous one: the inspection remained static in order not to interfere with the agents.
An internal method present in the bundle does not thereby become a supported API;
internal sockets were not called, no JavaScript was injected and no extension
files were modified. No click or keyboard automation.

## Quota path of the panel, independent of the CLI

The tracing was done in the 2.1.267 bundle:

1. The host forwards `rate_limit_event` into the `io_message` channel. If
   `unifiedWindows` are present, it calls `onRateLimitWindows`, then the relay of the quota bars.
   The relay produces `panel_usage_update`; it does not produce a user message.
2. In the webview, `readMessages` receives the event, updates the windows and calls
   `setUsageLimitGrace`. `DN1` decides show/clear/keep-hidden; `YF0` formats
   the warning and the reset time. The possible overage notification is another visual branch.
3. `setUsageLimitGrace` handles finishing/stopped/covered/dismissed. The reactive
   effect turns finishing into stopped when `busy` ends. It does not schedule
   a send at reset.
4. The dependencies `shownRateLimit`, `frameRateLimitWarning`, `rateLimitWarning` and
   the 18 occurrences of `resetsAt` were followed: deduplication of the warnings,
   reconciliation of the windows, formatting and bars. No
   passage from those data to `sendInput` was found.
5. The references to send, retry and timers in the application part
   were also checked. The retries identified concern, among other things, synchronisation of the
   session list, quota reading and other UI; they were not mistaken for retries of the task.
   The timers of the included libraries were not all analysed in full.
6. The path that sends a turn is distinct: `session.send()` builds a
   user message with a UUID, reuses `claudeChannelId` if present, updates
   `busy` and passes to `connection.sendInput`. The application callers examined are
   user send and specific actions such as an approved answer to a restored
   question or debugger/notebook help. It is not exposed to the local process as a
   supported quota continuation.

These are static evidences of the panel. No complete dynamic test is declared,
nor the absolute absence of every possible behaviour behind feature flags.
The exclusion of the interactive CLI path, documented in the previous report,
is a **separate** piece of evidence and not the premise of this conclusion.

## Other supported routes considered

- `claude --help` and `claude agents --help` run only to read the help,
  without prompt, new session or inference. Agent management/discovery
  does not offer there a deterministic command to send to the active VS Code chat.
- [Cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging)
  documents `ListAgents` and `SendMessage` as tools that Claude uses. The page
  does not document an external client without an LLM for the socket of a session. No
  protocol derived from the internal files was implemented.
- [Channels](https://code.claude.com/docs/en/channels) are a real API for
  external events; they were not ignored. They require per-session opt-in through
  `--channels`; the presence of an MCP server is not enough. The live processes do not have
  that flag. No supported command was found in the panel to enable it
  on the live conversation. The documentation also warns that non-interactive
  channels use disables some tools that ask for input: equivalence
  to the panel's approvals was not presumed. No alternative plugin, launcher or server
  was introduced to force this route.

It is not claimed that channels or a future API can never cover the GUI. What is missing
today, in the verified surfaces, is the demonstrated contract of sending to the same
open chat with the current authorisations.

## Subagents: separate verification

In the panel `task_started` records the child's ID and the originating tool-use;
`task_updated` removes completed/failed/killed states from the list;
`task_notification` removes the notified ID. `background_tasks_changed`
reconciles the list. No quota recovery timer or request to resume the child
was identified in these handlers.

The [subagent documentation](https://code.claude.com/docs/en/sub-agents#resume-subagents)
describes a real capability: Claude can send `SendMessage` to the ID/name of a
resumable agent, starting a new run under the same ID and with the previous
history. An agent cancelled by the user does not restart automatically; the
messages do not constitute approval for pending requests. A new generic
invocation of `Agent`, which may create another instance, is not enough.

**Outcome:** child resumption capability documented; automatic quota recovery
of the laboratory's Scientists NOT TESTED. No messages were sent
to the real children or to the coordinator. The future test must observe the same ID
of the child, new running state, continuation of the transcript and skip of the
milestones already concluded; a single new turn of the parent does not pass the test.

## Testing, state and exact limitation

No test session was started: no candidate emerged that supports
the required send. The URI route is excluded already by its documented contract and by the
application branch. A test with mocks or a pre-filled draft is not presented
as proof of real continuation. **No timer introduced.**

| Verification | State |
|---|---|
| true configuration and backup of the first intervention | unchanged |
| Identification of the live binary and audit of the pertinent bundle | performed, limitation of JS observation declared |
| Commands, URI, export, quota event path and send | inspected |
| Supported method to submit to the same live chat | NOT FOUND in the verified surfaces |
| Real test on a test chat, without duplicates | NOT PERFORMED: that method is missing |
| Real resumption of Scientists after quota | NOT VERIFIED |
| Local timer / extension modification / migration to the terminal | NOT IMPLEMENTED |

The natural test of the previous report remains available, but it is not presumed
that it can rescue a function absent from the verified path. To proceed, what is needed is a
command/API that accepts the identity of the live chat and really sends a turn,
or a documented and observable native waiting of the panel. Only after the identity
test would a single pending restart per session be added, admitted
exclusively on the explicit quota state and cancelled by activity, conclusion,
cancellation or pending approval. No change to model or spending.

## Correction of the first report and session learning

The earlier formula «GUI not covered» was broader than its main proof:
the interactive requirement excluded the native CLI path, it did not by itself demonstrate
the behaviour of the panel. This deepening adds the autonomous audit
of the panel and the concrete limitation of its public URI. The register keeps the
first evidence and distinguishes the new one, without turning them into an absolute impossibility.

DEFAULTS_TAKEN: all sessions and the configuration maintained; no timer
without a demonstrated actuator. STOP_LOG: no request for approval; circumscribed
technical limitation, documented according to directive 2. DECISIONS_TAKEN: no
alternative infrastructure, no reopening of real agents, no change
to others' harness tasks.

capability-scout micro-upgrade: reproducible inventory of the entry points
with separation between **showing**, **pre-filling**, **sending** and **resuming a
child**. Documentary/static verification, no scientific conclusion.
