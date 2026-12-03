# ADV-404: second blind read of the outcome map, the AMPAR partial branch, category N against the release rule (SCI, 2026-12-03)

Hypothesis level. Not medical advice. Variant class only (WWOX c.410G>A is an allele class); no individual-level detail; no dose, regimen, amount or concentration of any drug in this folder (own grep of the map v1.1, the summary, the proposed line and the predictions: no hit). No mandate bound, mandate_watch not touched, SCI_CODEX not contacted, no Codex dossier opened, RP-045 and ADV-174/175 untouched, no outside contact, no spend, no classifier or safeguard event. External-contribution intake: none (no report received). Order: `assignments/ADV-404.md` (main 63bda7b42). Predictions fixed before the delegate: `PREDICTIONS_ADV404_FIXED_BEFORE_THE_DELEGATE.md`.

## Decision first

1. **The corrected map was not fit to read outcomes against as it stood; v1.1 is.** One fresh blind reader found 20 things in v1.0; I checked every one against the cited line: **18 led to a change, 2 were kept** (F08 owner column, F13 low-confidence tag). Ten were real overturns of a number, a consequence or a cross-table statement (map section 7.1). The most consequential: the slice pattern C defeats **two** of the three ADV-355 falsifications, not one; the pup PRESENT row said RP-054's resume condition was met although its text asks for a Wwox-null preparation or a held paper and Stage 1 is the neuron-targeted cross; the slice X row said P3 stays CONSTRUCTED while the same row reports a per-cell-type fraction; the RNA O row said nothing closes while section 5 listed O among the outcomes that drop RP-015's G137E arm; "the null" was used where Stage 1 is the conditional cross.
2. **Two things were already wrong in the frozen text and one moved afterwards.** Frozen: the AMPAR priors 0.6, 0.3 and 0.1 are ADV-382 decision 1 but were cited from line 7 (the item is line 6): the number was right and uncited; the 0.3 is a directional bin ("persist partly"), not the E2 zone. Moved afterwards: ADV-399 repaired the AMPAR addendum (six cited lines no longer read as quoted) and added reading zones; ADV-400 added section 15 to the RNA brief, which moves **five** RNA cells.
3. **The partial branch of the AMPAR arm is mapped (map section 2b), and a cited line does state a decision for it** (my prediction that none would was wrong): 40 to 60 percent silent "nothing is concluded"; 10 to 40 percent "E1 rejected, E2 not confirmed (a mixture)". Added with the five columns: those two zones, "at most 10 percent silent but rate ratio below 0.65" (not covered by any zone; inference), block not verified (ADV-399 G1), arms that cannot be washed out (G2). A result of 40 to 60 percent silent is where the stated sizing is largest (21 bursting slices per arm at a true share of 0.6, against 9 at 0.7).
4. **ADV-381 category N against the ADV-391 release rule: no contradiction between rules, but four differences, and one is new.** N scores one experiment; release needs NORMAL for every construct (M1, M2') in both hosts with every control. The new one: the sheet's 5 percent is absolute, the brief's call is relative to the wild type (delta below a floor L of at least 0.05, a wild type up to below 0.10 allowed): a variant at 0.08 against a wild type at 0.04 is not N (product above 5 percent) yet NORMAL by the brief, so P(N) = 0.54 does not even bound the probability of release. ADV-391 had said "the sheet's N rule governs scoring, the brief governs release", but only in its own result file. **Proposed dated line**: `PROPOSED_DATED_LINE_FOR_ADV381_SHEET.md` (the sheet was not edited; ADV applies it or not; no probability or definition changes).
5. **RNA brief section 15 against the map**: five cells moved (N rows, N earliest time, C earliest time, O surprise, 5b), no premise moved; one new case added (the never-measured c.410-2A>G positive control failing blocks release and is not the sheet's V).
6. **One-page summary**: `SUMMARY_ONE_PAGE_ADV404.md` (11 rows = decisions, about 480 words). **The long map grew from about 3,050 to about 6,600 words** (two new sections, 2b and 7): the one-page table, not the map, is what the operator page should point to.

## Files

| File | What |
|---|---|
| `OUTCOME_DECISION_MAP_ADV401_v1_1.md` | the map v1.1 (v1.0 body with 32 marked corrections, section 2b, foot section 7) |
| `MAP_AS_GIVEN_TO_THE_SECOND_READER.md` | v1.0 unchanged (the ADV-401 file was **not** edited: it belongs to a landed assignment) |
| `SUMMARY_ONE_PAGE_ADV404.md` | one-page table |
| `PROPOSED_DATED_LINE_FOR_ADV381_SHEET.md` | the proposed line and its reasoning |
| `delegate_blind/` | brief, the two inputs and `OUTPUT_READER.md` unedited |
| `CITED_LINES_CURRENT.md`, `CITED_LINES_V11.md`, `keys_current.tsv`, `keys_v11.tsv` | cited lines as held at dispatch; as rebuilt for v1.1 (21 keys) |
| `cited_lines_drift_output.txt`, `relocate_output.txt`, `scripts/` | the drift check and the fix script |

## Predictions against what came out

| Prediction | Result |
|---|---|
| 1. 3 to 8 statements overturned (median 5); at least one in the AMPAR or slice rows (75 percent) | **Missed high**: 10 overturned (kinds a, b, c), at the edge of the "more than 10" band; the second part **hit** (F05, F06, F16, F18, F19 are slice rows). |
| 2. Findings mostly in the consequence clause of P cells (60 percent) rather than numbers | **Hit**: 1 of 20 is a number or name; 9 are consequences or unlabelled inference; 6 are contradictions between cells |
| 3. At least five keys drifted; B382 the likeliest, one cited line not as quoted | **Hit**: six keys changed (B369, B373, B382, B390, B391, T365); B382 six lines and B373 one line no longer verbatim; no number of the map moved with them (the renamed quantities change wording only) |
| 4. N and the release rule do not contradict; N's text lacks the both-hosts condition | **Right on the rule, incomplete on the substance**: I had not predicted that the thresholds differ in kind (absolute against relative) |
| 5. Section 15 moves 1 or 2 RNA cells, no premise | **Missed**: five cells, no premise |
| 6. The partial branch is between E1 and E2 and no cited line states a decision for it; the 0.3 prior is the only cited number | **Falsified in the main part**: ADV-399 added the zones; the prior hit |
| 7. One page only if rows are decisions (8 to 10) | **Hit with 11 rows** (about 480 words) |

Explanations for the error pattern, with the separator: (a) residual transcription errors against (b) errors of inference in P cells. The separator (share of findings in a number or name against a consequence clause) came out 1 against 19 in favour of (b); the counterexample (mostly numbers) did not occur.

## Method

Predictions first. The cited-lines file of ADV-401 was rebuilt from the repository as it stands now (one script), so the reader met the lines the map must be read against; a second script reports per key which cited lines are no longer verbatim. One delegate (`legend-delegate`, dispatched as sonnet, effort medium; read back from its transcript by the census: `claude-sonnet-5-5` on 4 of 4 turns, effort medium on 4 of 4, peak context 107,460, cache creation 107,458, cache read 132,572, output 47,551), given the brief, the map and the cited lines only (it reports having opened nothing else). Its report is kept unedited. Each finding was then checked by me against the cited line; the RNA section 15 comparison, the AMPAR zones and the ADV-381 comparison were done by me from the repository files, not by the delegate.

## Limits

The map reads documents and adds no data. Two blind readers do not make the map correct: the first found about 11 things and this one 20 in a map already corrected, so a third reading would probably still find some. The new AMPAR cells depend on the reading zones that ADV-399 added (marked there as vetoable by ADV); the Z1 and Z3 sizing statements are inference from ADV-382 section 6 and ADV-399 G3. The proposed ADV-381 line is a proposal. "Earliest laboratory time" remains structure (UNCONFIRMED). The summary table compresses; a reader who acts on a row opens the map cell. I did not re-open any figure, supplement or full text.

## Cost

`session_model_census.py --json --dir <own project folder>` at the time of writing: 60 turns, `claude-sonnet-5-5` on 60 of 60, effort high on 60 of 60, no model change, first-turn context 32,228, peak context 207,651, cache creation 196,945, cache read 7,101,055, output 73,818. The delegate's own sidechain figures are above (its transcript sits under the subagents folder and is not in the parent total). No spend, no outside contact.
