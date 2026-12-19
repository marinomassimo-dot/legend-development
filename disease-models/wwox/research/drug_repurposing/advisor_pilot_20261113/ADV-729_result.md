# ADV-729 — result: the Figure 2 statement withdrawn and the dose wording applied (`BATCH_20261219_007`, MINOR, WM_v8.0 → WM_v8.1)

Actor `orchestrator` (IT 59 successor), 2026-12-19. Candidate: [`CC-20261219-IT-ADV729-DOSE-FAMILY-01`](../../../commit_candidates/CC-20261219-IT-ADV729-DOSE-FAMILY-01.md). Text from ADV-723 §§2-4, repaired by ADV-726, followers from ADV-728. No fetch, no outside contact, no clinical photograph and no Figure 4B opened, no dose figure in anything written, SCI_CODEX material untouched.

## 1 · Part A — the false statement of the source (landed first, its own commit)

The held text of PMID 42422765 reports for Figure 2: the lower WPRE-free dose «insufficient to rescue lethality», the WPRE-containing vector at the same dose «survival rates comparable to WT», and the higher WPRE-free dose «associated with improved outcomes, including rescue of lethality and normalization of growth and glucose levels». The paper's manifest (`PMID42422765.json` L593 and L608) has carried that since 2026-10-23. The Figure 2B treated arms are plotted only to about day 25 to 31 (that manifest), so they say nothing on durability.

**One blind, text-only audit** (a `legend-delegate`, sonnet, given the XML and the withdrawn clause but not my replacement wording): verdict **UNSUPPORTED** (the text contradicts the clause). Its report also confused which arms are the lower doses because it was given no dose figures; the verdict is read for the clause only. Recorded as `audit {auditors: 1, verdicts: [UNSUPPORTED]}`.

| Record | Before | After |
|---|---|---|
| `claim_registry_current.md` CLAIM 011 (the sentence ending «still unresolved in favour of the text.», L251; L250 rests on it) | «strengthened, not established, by four dose levels across two figures (Fig 2B's … arms, no survivors; …)» | unchanged, followed by a dated bracket: «no survivors» withdrawn, held text and manifest cited, arms plotted to about day 25-27, the «strengthened» withdrawn with it; sentence stays as history |
| `therapeutic_repair_candidates.md` L259 | «4 × 10¹⁰ and 8 × 10¹⁰ rescue nothing»; `NOT_RESCUED at LD and below` | unchanged, dated bracket at the end of the row |
| `therapeutic_translation_second_pass.md` L544 (C4) | «rescue nothing» | unchanged, dated bracket |
| `therapeutic_translation_second_pass.md` L586 (DOSAGE) | «none survive» at both Figure 2 doses; «The threshold is therefore not an artefact of comparing two doses» | unchanged, dated bracket. **Not on ADV's list of four:** ADV-728 classed it only as superseded, but it carries the same false statement, so it is corrected too |
| `therapeutic_canonical_repair_package.md` L335 | `NO_RESCUE` at LD and at the two Figure 2 doses | unchanged, dated bracket |

**Append-only places, appended and never edited:**
- `deepdive_manifests/PMID42128308.json`: **`verbatim_locators.entries[25]`** (25 insertions, no line changed). `contradicts_locator {manifest PMID42128308.json, entry 4, what_changed, audit}`; snippet «Increasing the dose of the WPRE-lacking vector to» matched in the held XML (`--verify-artifacts` raises no block on it; the only blocks are 6 old artefacts absent from this checkout, unchanged). The held XML is declared as `source_artifacts[7]`. Entry 4 (L142) is untouched and the pathograph still carries it, now paired with the correction (export L1842).
- `registries/fulltext_read_receipts.jsonl`: **`FTR-20261219-42422765-01`**, a `receipt_correction` of `FTR-20260810-42422765-03` (the line that says «no treated arm survives»), immutable fields copied. `record --dry-run` first; the chain verifies (4207 events, tail anchored; state manifest §6.1 moved by the tool). **Side effect of the append:** the paper stays `complete_fulltext_read`, but the reading-state «latest receipt alone» count moves 9849 → 9848 and the paper now shows three receipts sharing a parent; nothing regressed on best state (reading_state.md, coverage_report.md regenerated).
- `PMID42395553.json` L62 left as history, as instructed.

## 2 · Part B — the dose wording (ADV's MINOR adjudication; one commit and its regeneration)

Wording as drafted in ADV-723 with the five ADV-726 repairs, with LD and HD defined as the Figure 3 arms and no dose figure. **Corrections to the drafted text found while applying:** (a) the Figure 2 sentence now says explicitly that the two lower doses are of the construct without the post-transcriptional element and that the WPRE-containing arm is a separate arm (the text also says it gave survival comparable to wild type; this is in the manifest entry, not in the working-model bullets); (b) the pointer at `CLAIM 011` L224 also records «a clear dose-response relationship» (ADV-726); (c) nothing else needed to lose to the sources: every sentence was re-checked against the held XML.

| Record | Change |
|---|---|
| WM AAV9 bullet (BLOCK 1; ADV said L103) | replaced from «Not a graded continuum — a threshold.» to the end of the line (folds in the notes of 2026-11-20 and 2026-12-19); lead now «Only HD gave a survival plateau; the one lower dose followed long enough (LD) postponed death…» |
| WM dose-calibration bullet (L148) | replaced; lead «Do not infer what a lower dose would do from this model…»; the two refused inferences; «plotted too briefly to say» for the two lower doses; the intermediate arm stays the experiment (card C01) |
| WM BLOCK 3 AAV9 bullet (L251) | replaced; the other families listed as drafted |
| WM floor/ceiling premise copy (L152) and TX-007 SAFETY 1 (L255) | dated clause: «a floor» not located, «a measured efficacy floor» withdrawn as worded; the absence of a ceiling stands |
| WM BLOCK 2 mirror row 011 (L179) | English cell as drafted, Status `in observation`, other cells unchanged |
| WM header | `WM_v8.0` → `WM_v8.1_2026-12-19`; Last update; one short «Previous update» line for `BATCH_20261219_006` (the join tests pin a batch id in the hot header, the batch-028 line stays) |
| `working_model_history.md` | new note on top and a changelog row; MINOR, no narrative section |
| `CLAIM 011` | Status `flagged for review` → `in observation`; pointers after the flag sentence, after «a step, not a gradient», PREMISE_TAG («concerns clearing a threshold» withdrawn as worded) and Extension («fixes the FLOOR», «minimum effective dose is known»); the weight leg of the 2026-10-21 adjudication narrowed («false of weight» withdrawn, «untested for body weight» stands) |
| Ten superseded living records | dated line each: `canonical_impact_and_negative_audit` L40, `dismech_legend_evidence_crosswalk_v2` L563, `mechanism_intervention_map` L197 (item 1), L475, L476, `therapeutic_routing_and_endpoint_hardening` L126, L829 (NULL_RESULT_CHANGES, not L830, which is the CONFOUNDERS row), L832, `therapeutic_translation_second_pass` L788, `discovery_ledger_current` L3513 (direct edit; not record-scoped) |
| C04 card L767 / packet L533 and `status_reason` L757 / L523 | «not dose-graded» replaced by «the endpoints on which dose-grading is untested or not shown (…; an absent test marker means untested, not that the arms are equal)»; `status_reason` «have no dose-grading test or are not quantified»; the card's `input_sha256` rebuilt through `repurposing_bridge.build_card` (live == build_card(packet) holds) |

**Left as history, as instructed:** `PMID42422765.json` L577, `woree_rescue_reference_scaffold.md` (already bannered), `CC-20261021-…DOSE-ADJUDICATION-01.md` L165, the pathograph carry of manifest entry 4, the card note that quotes the withdrawn phrase «not dose-graded at any age» as withdrawn, the second-pass line L853 (a summary «threshold without expression correlate», named in the bracket at L788). **The ADV-724 line numbers were stale by +2 (batch 2); every target was located by content.**

**Follower accounting (ADV-728, 433 rows by its own count):** every row of a living class was handled as listed above or is by-design unchanged: the registries, the WM and the eight live reasoning notes edited; the ledger receipt and the PMID 42128308 manifest appended; the derived surfaces (pathograph, join, ranking, the ten view pages, DEPLOY.md, the shareable package) regenerated; the cards C01 and `needs.json` classed hedged-correct and left; the frozen benchmark records, the other-paper context matches and the dated history rows left. The exact-words search after the edits (`rescue nothing`, `none survive`, `no treated arm survives`, `no survivors`) finds only history, benchmark fixtures, the brackets and this batch's own quotations.

## 3 · Regeneration and checks

Order: pathograph (`--verify` CURRENT), batch_queue, coverage_report, reading_state, `repurposing_coverage run`, `ranking_it8 run`, `repurposing_join run` (+ check), `view titles --refresh`, `view run --lang all` (full and shareable), `view package`, run a second time after the card hash was rebuilt. `join check` OK, `view check` current, `candidate_tree_freshness --merge development/main` FRESH, `copied_card_sentences --base development/main`: 4 replaced texts, 21 surfaces, **0 still held**; `check_cards.py` 30 packets, 0 problems; `test_documented_commands` OK; ranking suite OK; i18n suite OK; join suite: one failure on the first run, a test that pinned `CLAIM 011` as `flagged for review` — the Status move is the adjudicated change, so the test's expectation was updated (comment in the test), re-run 93/93 OK; `legend_lint` WARN (no BLOCK; the known UNLINKED_SUPPORT warns), `fulltext_receipts verify` OK, `growth_anchors check` PASS. The built pages carry the old wording nowhere except the card note quoting the withdrawn phrase.

## 4 · Open caveats

- The supplement P90 labelling (Figure S5/S7I labels LD tissue at P90 against the text's «did not survive to P90») is unreconciled and stays a stated caveat in the WM bullet.
- The K01 «mimic» direction-control repair is queued after ADV-729 and is not in this batch.
- The ex-post Mirror consultation is recorded against RP-022 (batch 2) and does not gate this batch.
- The blind audit was given no dose figures, so it could not tell the lower from the higher Figure 2 dose by number; the bracketing of the doses comes from the paper's manifest, not from the audit.
- The 21 REVIEW-on-added lines of the landing gate: see the landing note appended below by the landing step.
