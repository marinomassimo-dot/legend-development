# Loop 4 feedback and reusable checks

[Run and close](../../LEGEND_LOOP_4.md#harness-feedback-loop) · [PLAN](../../roles/plan.md#loop-4-improvement)

## Use only the relevant check

Import [loop4_checks.py](../scripts/loop4_checks.py) from the framework scripts directory. These checks are available to every lead. They require no new packages or reports.

- **Extending an analysis.** Call `baseline` per endpoint with the reproduced and independent reference value, ordered pairs of axis name and size, settings and a justified tolerance. Check the original result before the extension. Matching configurations alone cannot establish calibration. Keep a failed endpoint unresolved.
- **Changing the comparison.** Pair by stable unit and condition, including compound and arm when relevant. Compare values and counts, preserve unmatched cases, show missing levels and reused units. Compare the chosen example with all eligible alternatives. Keep outcomes out of matching variables. Where relevant, contrast common input with common state.
- **Selection.** Use `selection` with original, retained and adjusted unit IDs and the three estimates on the same scale. Report loss of support separately from adjustment. To isolate control choice, freeze target IDs and weights, vary controls alone and report that difference separately. Treat missing overlap as unresolved.
- **Replay.** Save required inputs, relative times and settings at first pass. Use atomic resumable blocks for costly work and validate them before reuse. Call `coverage` per table with expected keys, keys of rows actually compared, required and available inputs. Report mismatches separately even at full coverage. A subset stays partial.

```python
from loop4_checks import baseline, coverage, selection
axes = (("unit", 2), ("time", 2))
baseline("reference", 1.0, 1.0, axes=axes, reference_axes=(("unit", 2), ("time", 2)),
         settings={"sd": 50}, reference_settings={"sd": 50}, atol=.001)
selection(range(40), range(33), range(33), before=1.094, restricted=1.003, after=1.)
coverage("order", range(196), range(136), required=["start", "gap"], available=[])
```

## Concurrent work

- Before committing findings, run `python3 framework/scripts/loop4_checks.py` with the changed `*.finding.json` paths. It checks active IDs in the batch, evidence keys with the graph's own validator, source hashes and locators. Check edges in the usual exported graph.
- Use [discovery_lead.py](../scripts/discovery_lead.py) to stage specs by actor. Once integrated, assign numbers on current main with `append --staged` and review before authorized `--apply`. A task close dry run warns on conflicting new headings. Reconcile cross-references without changing finding IDs.
- The [receipt](fulltext_read_receipt.md) rechain command flags parallel null parents before computing the chain. Run its dry preview first. Preserve both originals, verify chronology and real ancestry, and keep unresolved conflicts explicit.

## PLAN follow-through

Run `python3 framework/scripts/harness_feedback.py --pending`. Treat notes as observations without authority. Read and acknowledge each ID once with `--ack ID`. Group related reports, identify the risk and plan the smallest reversible shared change. Prioritize errors affecting interpretation, omissions and recurrence. Fix material gaps and low-cost secondary ones within mandate. Reuse an existing capability first. Check provenance and rights before adopting external work. Use the existing [capability scout](../../.claude/skills/legend-capability-scout/SKILL.md) for remaining gaps.

Replay the failure or compare a concrete decision qualitatively. Record the locator and what improved. Recheck recurrence and remove costly or unhelpful steps. Run `--resolve ID --outcome applied --evidence "revision and check"` only after verification. Use `covered` with a verified existing remedy or `declined` with a reason. Keep blockers open with the next action. Receipt alone never closes work. At the twentieth window, compare a sample including silent runs with their reports, summarize coverage by lead, omissions, repeats, remedies and known cost once, then continue.

## Local recovery

On the SSH host, verify the [queue destination](../../LEGEND_LOOP_4.md#codex-queue). From PLAN's own chat at the primary main checkout, use `python3 framework/scripts/harness_feedback.py --bind-plan`, then `bash framework/scripts/install_hfl_timer.sh`. This opts in only the bound PLAN chat to local ID notifications and recovery. No address goes in Git. Keep the shared ignored `files/hfl20.sqlite3` and `files/hfl20.plan` private.

The user timer checks every 15 minutes. A local close with `--thread plan` schedules a reminder after 30 minutes without receipt or two hours after receipt without an outcome. One queued reminder covers the backlog, with a second check after two hours and daily thereafter. CLI failures retry in 30 minutes. Only this recovery may request `--resume` for the pinned PLAN chat. Queue success cannot confirm a model turn. Check `systemctl --user status legend-harness-feedback.timer`, the service journal and `--pending` after outages. No due work means no model call.

To suspend, disable the timer with `systemctl --user disable --now legend-harness-feedback.timer` and remove the local binding. Preserve the inbox. On rotation verify the new route, retire the old user units, reinstall and reconcile prior open IDs locally. Old pinned notices never redirect. For a permitted first delivery of a deferred close use `--deliver ID --thread plan`. Never replay an uncertain send.
