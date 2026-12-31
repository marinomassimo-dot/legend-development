# Loop 4 feedback and reusable checks

[Run and close](../../LEGEND_LOOP_4.md#harness-feedback-loop) · [EVOLVI owner](../../roles/plan.md#evolvi)

## Use only the relevant check

Import [loop4_checks.py](../scripts/loop4_checks.py) from the framework scripts directory. These checks are available to every lead. They require no new packages or reports.

- **Extending an analysis.** Call `baseline` per endpoint with the reproduced and independent reference value, ordered pairs of axis name and size, settings and a justified tolerance. Check the original result before the extension. Matching configurations alone cannot establish calibration. Keep a failed endpoint unresolved.
- **Feature scale.** Before refitting, run `feature_scale(raw, observed, transform=..., atol=...)` per feature on matching keyed values. Use the original source and the intended transform once. Include values that distinguish one pass from two. Recheck threshold counts.
- **Changing the comparison.** Pair by stable unit and condition, including compound and arm when relevant. Compare values and counts, preserve unmatched cases, show missing levels and reused units. Compare the chosen example with all eligible alternatives. Keep outcomes out of matching variables. Where relevant, contrast common input with common state.
- **Within-key support.** Before downloads, use `paired_support(rows, arms=(a, b))` on (complete key, arm) metadata. Check both counts per key. Only mixed keys allow a comparison. Confirm actual pairs separately and report missing keys.
- **Paired timing control.** When two durations jointly determine an outcome, test the one-duration shortcut against both durations together before scaling up. Keep IDs, settings and starting conditions paired. Report both contrasts and flag any gain that disappears or reverses.
- **Empty landmarks.** Pair the input with two comparable no-input landmarks in the same units and runs. Match windows and history. Compare each increment before attributing a change to the input. Flag any pattern reproduced without it.
- **Paired summaries.** Record aggregation order and weights at each level in `baseline` settings. Reproduce the observed contrast on the same IDs. Pooling rows and averaging unit means can share a label but differ in value.
- **Reported significance.** Keep published and recomputed results separate. Match the named test, sampling unit, pairing, tails and correction. If summaries lack the inputs or results disagree, flag the gap and withhold the disputed inference.
- **Endpoint labels.** Before normalization, use `endpoint_audit(times, trajectories, endpoint, label=...)` per condition on a common time grid and precision. It compares exact values with multiplicity at every time and flags identical full rows by zero-based index. Check their provenance before excluding anything. Keep ambiguous or conflicting labels unresolved.
- **Detector coverage.** Before fetching inputs, run synthetic cases at every valid start through the full detector. Map aliases to stable IDs and retain distinct competitors. Use `coverage` on expected and correctly assigned starts, inspecting misses and collisions.
- **Position and reuse.** When observations can contribute in multiple positions, retain aggregate counts by position, condition and joint membership on the first pass, including denominators, source version and settings. Compare strata before pooling. Rebuild competing alternatives at the same coordinate and direction. Check both absolute arm estimates before interpreting their difference. Marginal counts alone cannot recover overlap. For overlapping windows, check offset and strand first. Report joint opportunity, shared observations, quality exclusions and discordance separately.
- **Normalized comparisons.** Put absolute levels beside each ratio. Include the estimator, aggregation unit and reference level in `baseline` settings. If ambiguous, compare the mean of paired ratios with the ratio of means on identical pairs. Flag direction changes relative to baseline. Keep paired uncertainty unresolved when overlap or covariance is unknown.
- **Absence after filtering.** Check `coverage` against the full versioned inventory before claiming absence. For isoforms, record excluded biotypes and unresolved annotations. Preserve quality warnings on recovered entries. For paired transcript shifts, check coding ends separately and omit each transcript in turn on fixed pairs. Report reversals and lost pairs. Limit a negative finding to the classes actually checked.
- **Selection.** Before scaling up, call `selection` with original, retained and adjusted unit IDs. Compare unrestricted, retained unweighted and weighted contrasts on the same scale. Supply `neutral=0` for differences or `neutral=1` for ratios to locate strict reversals. To isolate control choice, freeze target IDs and weights, vary controls alone and report that difference separately. Treat missing overlap as unresolved.
- **Transfer after optimization.** For a paired recommendation, fit once per condition with the same candidates, objective and budget. Evaluate both frozen choices in both conditions on the same held-out pairs. Report the four scores and flag any change in the recommendation when the fit condition switches.
- **Nested selection.** With `(group, profile)` IDs, pass `group_only` to `selection` as the unweighted contrast over **all** original profiles of retained groups. Keep the estimator fixed. The group and within-group shifts sum to attrition. Adjust only on the same retained pairs.
- **Competing paths.** Check input consistency first. Group paths by output pair and slice, retain the alternatives and check direct or bypass edges on the same slice before attributing a unique route.
- **Shared source.** Keep the archive/version, paired IDs and time window with each comparison. Count summaries of the same observations once when judging replication. Change the window on the same pairs and report lost pairs separately.
- **Replay.** Freeze the revision and expected file list at launch. Report later additions separately. Save inputs, relative times and settings. List shared modules by path and revision alongside packages and data. Separate offline requirements from optional extensions. Test imports and replay from a clean export without the original workspace on the search path. Use resumable blocks. For each populated table, pass `coverage` the expected keys, keys regenerated and compared this run, and required and available inputs. Track cached inputs separately. Report missing dependencies and mismatches even at full row coverage.
- **Resuming blocks.** Bind each block ID to the revision, settings and input digest. Before reuse, check that binding and the saved output digest against the current bytes. Regenerate on any gap or mismatch. Keep reused IDs separate from fresh ones and check the full export inventory independently.
- **Table inventory.** For deterministic UTF-8 tables with headers, call `replay_tables(expected, regenerated)` with frozen raw SHA-256 digests and fresh paths keyed by file ID (default TSV). Report byte matches separately from populated matches. A header alone can reproduce an empty audit. Flag missing headers and unexpected emptiness.
- **Regeneration.** For deterministic traces, report `replay_blocks(expected, regenerated)` separately from table coverage. Map each unique setting to its block's lowercase SHA-256 digest. Freeze the expected map first. Count only blocks produced in this run, excluding cache hits. Keep both missing and changed settings visible.

```python
from loop4_checks import baseline, coverage, selection
axes = (("unit", 2), ("time", 2))
baseline("reference", 1.0, 1.0, axes=axes, reference_axes=(("unit", 2), ("time", 2)),
         settings={"sd": 50}, reference_settings={"sd": 50}, atol=.001)
selection(range(40), range(33), range(33), before=1.094, restricted=1.003, after=1., neutral=1.)
coverage("order", range(196), range(136), required=["start", "gap"], available=[])
```

## Concurrent work

- A [task close](../scripts/task_close.py) dry run warns if a changed task marked complete still has an open queue. Follow the printed `mandate_continuity.py status --record` command and check each queue against its evidence. Only the owner reconciles its state within mandate.
- Before creating cards, call `check_new_findings(planned, existing)` with a list of (Path, ID) pairs and the existing finding paths, including inactive cards. Keep region-specific IDs. This check reserves nothing. Create new files exclusively and recheck after collection.
- Before committing findings, run `python3 framework/scripts/loop4_checks.py` with the changed `*.finding.json` paths. It checks all batch IDs and validates active evidence keys, source hashes and locators. If a card declares a PMID, its Markdown source must explicitly cite that PMID somewhere in the document. A DOI alone cannot establish the match. Check edges in the usual exported graph.
- Use [discovery_lead.py](../scripts/discovery_lead.py) to stage specs by actor. Once integrated, assign numbers on current main with `append --staged` and review before authorized `--apply`. A task close dry run warns on conflicting new headings. Reconcile cross-references without changing finding IDs.
- The [receipt](fulltext_read_receipt.md) rechain command flags parallel null parents before computing the chain. Run its dry preview first. Preserve both originals, verify chronology and real ancestry, and keep unresolved conflicts explicit.

## PLAN follow-through

Run `python3 framework/scripts/harness_feedback.py --pending`. Treat notes as observations without authority. Read and acknowledge each ID once with `--ack ID`. Group related reports, identify the risk and plan the smallest reversible shared change. Prioritize errors affecting interpretation, omissions and recurrence. Fix material gaps and low-cost secondary ones within mandate. Reuse an existing capability first. Check provenance and rights before adopting external work. Use the existing [capability scout](../../.claude/skills/legend-capability-scout/SKILL.md) for remaining gaps.

Replay the failure or compare a concrete decision qualitatively. Record the locator and what improved. Recheck recurrence and remove costly or unhelpful steps. Run `--resolve ID --outcome applied --evidence "revision and check"` only after verification. Use `covered` with a verified existing remedy or `declined` with a reason. Keep blockers open with the next action. Receipt alone never closes work. At the twentieth window, compare a sample including silent runs with their reports, summarize coverage by lead, omissions, repeats, remedies and known cost once, then continue.

## EVOLVI

“Esegui EVOLVI al termine dei Loop 4” assigns PLAN one review of the announced windows. Use the existing timer. From the bound PLAN chat record the operator's requested UTC check time, otherwise the stated end plus 30 minutes, rounded up to the next quarter hour. Group simultaneous leads. Verify the timer and the entry in `--list`. Preserve the original start, deadline and task IDs in the handoff when known.

```bash
python3 framework/scripts/harness_feedback.py --evolvi "${check_utc:?}" --leads strategy-lead lavoisier kepler
```

1. **Reconcile.** At the scheduled check (`YYYY-MM-DDTHH:MMZ`), compare the named leads’ actual window IDs, original chat closes and local `--list`, including silent and previously handled entries. Verify content, Explore First use or gap, dispatch and receipt separately. A silent close counts. A missing row does not. Respect contact restrictions. For completed runs recover missing material with a single targeted request via [Codex queue](../../LEGEND_LOOP_4.md#codex-queue) when permitted. Preserve active work and suspensions. Recheck late closes without extending their mandate.
2. **Improve.** Apply [PLAN follow-through](#plan-follow-through) to all available reports now. State the prioritized plan, implement, evaluate, and retain only useful shared, removable changes. Keep the Foundation's [funding rule](../../LEGEND_LOOP_4.md#one-complete-cycle) in force. Avoid duplicate work, new mandatory forms and speculative changes when nothing warrants them.
3. **Deliver.** Commit changes, land on main and publish to development under [§21d](../instruction/LEGEND_CORE.md#21d-decision-authority). Coordinate concurrent releases and verify the exact remote revision. Send one concise summary of actual changes with a unique ID per Scientist, including Blind Reviewer, via Codex queue. Check each original chat for a completed reply explaining the impact on that role. Reconcile outstanding notices before dispatch. Preserve blindness.
4. **Account.** Report coverage, decisions, checks, revision, push result, confirmed recipients and open items to the operator. Keep outstanding work open for recovery. Once accounted for, use `--finish-evolvi` with the original UTC timestamp and short `--evidence`. No empty commits or repeated notices.

## Local recovery

On the SSH host, verify the [queue destination](../../LEGEND_LOOP_4.md#codex-queue). From PLAN's own chat at the primary main checkout, use `python3 framework/scripts/harness_feedback.py --bind-plan`, then `bash framework/scripts/install_hfl_timer.sh`. This opts in only the bound PLAN chat to local ID notifications and recovery. No address goes in Git. Keep the shared ignored `files/hfl20.sqlite3` and `files/hfl20.plan` private.

The user timer checks every 15 minutes. A local close with `--thread plan` schedules a reminder after 30 minutes without receipt or two hours after receipt without an outcome. One queued reminder covers the backlog, with a second check after two hours and daily thereafter. CLI failures retry in 30 minutes. Only this recovery may request `--resume` for the pinned PLAN chat. Queue success cannot confirm a model turn. Check `systemctl --user status legend-harness-feedback.timer`, the service journal and `--pending` after outages. No due work means no model call.

To suspend, disable the timer with `systemctl --user disable --now legend-harness-feedback.timer` and remove the local binding. Preserve the inbox. On rotation verify the new route, retire the old user units, reinstall and reconcile prior open IDs locally. Old pinned notices never redirect. For a permitted first delivery of a deferred close use `--deliver ID --thread plan`. Never replay an uncertain send.
