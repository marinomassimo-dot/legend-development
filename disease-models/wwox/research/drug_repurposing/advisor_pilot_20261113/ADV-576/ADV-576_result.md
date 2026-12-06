# ADV-576 result (2026-12-06): English translation, slice A

Harness text only. No scientific content decision; nothing here is medical advice.

## Outcome
`governance/design_records/sviluppo_lettori.md` is in English. It was the whole slice; nothing remains OPEN in it.
The Italian original stays in git history at commit `ece82d93d` (sha256
`14d0b82bbf4f879eff847e4b4c2a92aa969b57159f14f2fa915dfd7741751410`, 10,612 lines).

## What changed
- 1,869 lines replaced by their English rendering, one line for one line; four lines added (the dated
  translation note under the title and its blank line). Most of the 282 KB was already English.
- Checked by script on every rendered line: same Markdown prefix, same count of backticks, bold and table
  marks, same inline code spans, same digit strings. All fenced code blocks are byte-identical.
- Headings are translated; their section numbers are unchanged. Not found on 2026-12-06 in the repository
  (`grep sviluppo_lettori`): any link to a heading anchor of this file.
- One dated paragraph added to `governance/design_records/README.md`, because its byte-identity and
  "no added header" statements would otherwise describe a file that no longer exists in that form.

## Italian left on purpose
Three inline code spans, kept byte-identical under the protocol: lines 59, 63 and 471 of the current file.
The file name `sviluppo_lettori.md` and its title line are unchanged (four files link to it:
`roles/plan.md`, `framework/master/harness_development_principles.md`, the W40 harness scout and the
design-records README).

## Blind back-check
- Sample: 228 of 1,372 rendered distinct lines (16.6 percent): a seeded random 10 percent (138) plus 90
  drawn from the lines carrying a negation, limit or hedge word.
- Reader: one `legend-delegate`, sonnet, effort medium (read back from its transcript). It wrote an Italian
  back-translation from the English alone, then opened the originals. The transcript shows that order.
- Result: 228 FAITHFUL, 0 MINOR, 0 CHANGED. No repair.
- I re-read the 18 longer rows whose back-translation differed most from the original: same meaning in all.
- Limits: reader and translator are the same model; no error was planted, so the reader's sensitivity is not
  measured; unsampled lines were checked only by the script invariants above.

## Method note for the other slices
After the first translation round, two further screens found 88 more distinct short Italian lines (182 line
occurrences, for example `poi fa fan-in.`): a vocabulary listing of the untouched lines, then a list of the
output's words absent from the Python standard library's vocabulary plus a function-word grep. A first
function-word filter alone is not enough: screen the output before declaring a file English.

## Checks (2026-12-06)
`legend_lint.py` VERDICT WARN (registry linkage warnings; no registry file was changed);
`test_section_references.py` 13 OK; `governance_fingerprint.py compose --all` composes six roles;
`test_governance_fingerprint.py` 27 OK; `test_link_targets.py` 5 OK; `test_structured_data_integrity.py` 5 OK.

## Not touched
`governance/candidates/HARNESS-SCOUT-2026-W40.md` quotes this ledger in Italian; it belongs to another slice.
No file classed CODEX_TOUCHED or DATA_OR_I18N was edited. No drug concentration or dose figure was met in the
file (unit-pattern screen).

## Cost (session_model_census.py, read before landing)
Producer: sonnet 5.5, effort high, 42 turns, output 61,360, cache read 4.54 M, cache creation 0.16 M, peak
context 173 k. Delegate: sonnet 5.5, medium, 6 turns, output 9,669, cache read 0.17 M, cache creation 0.04 M.
