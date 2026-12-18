# COMMIT CANDIDATE — CC-20261207-ORCHESTRATOR-IT54-CLAIM017-01

**Actor:** `orchestrator` (IT, successor 54) · **Task:** ORCH-ROADMAP-IT59-20261119 (ADV approval of 2026-12-07) · **Date:** 2026-12-07 · **State:** NOT APPLIED. No `BATCH_COMMIT` while the translation branch (`worktree-it47-g01-it52q01-20261206`) is unlanded. Apply against the translated text.

> Public, disease-level, de-identified. Nothing here is medical advice.

## 1 · CHANGE CLASS
**MINOR, no version bump.** Links, labels and one boundary sentence. No `Status`, `Type` or `Summary` change.

| Record | Field | Change |
|---|---|---|
| `PAPER 015` | `Claim links` | `none` becomes `017 · 020` |
| `PAPER 018`, `025`, `040`, `042`, `043`, `117` | `Claim links` | add `017`; keep existing links and annotations. For `PAPER 117` this replaces the "none declared" wording of its creating batch |
| `CLAIM 017` | `Source` | add Weisz-Hubshman 2019 and Mallaret 2014; "Piard 2018" becomes "Piard 2019" (PMID 30356099) |
| `CLAIM 017` | `Wikilinks` | `PAPER 025` labelled (Weisz-Hubshman); add `PAPER 117` (Piard), `PAPER 042` (Mallaret), `PAPER 043` (Abdel-Salam); remove the "not in registry" note |
| `CLAIM 017` | new `Evidence boundary` line | W1 below |
| `CLAIM 017` | `Summary` (added 2026-12-09, ADV) | replace the implied allele-level footing by W2 |
| `PAPER 007` | boundary sentence (added 2026-12-09, ADV) | W3 |
| `working_model_current` | `Condition` line, "hypomorphic" (added 2026-12-09, ADV) | W4 |
| `CLAIM 018` | `Wikilinks` | label `(Piard)` becomes `(Weisz-Hubshman)` |
| `CLAIM 019` | `Wikilinks`, `Source` | same label; "Weisz-Hubshman-Piard 2019" becomes "Weisz-Hubshman 2019". The "abstract-supported" qualifier is not judged here |

## 2 · Composed wording

- W1. Among the cited papers, the SCAR12 description of the milder end (less severe developmental delay, later seizure onset, no death reported at last report) rests on six patients in two families ([[paper_registry_current#PAPER 042]]); walking, speech and onset months are given only for the four siblings of the first family (9 to 12 months, which overlaps one severe-end patient with onset at 10 months). The patient tables of [[paper_registry_current#PAPER 040]] and [[paper_registry_current#PAPER 117]] list the same six and add no SCAR12 case. Adults are also reported at the severe end (one patient each in [[paper_registry_current#PAPER 015]] and [[paper_registry_current#PAPER 018]], both homozygous for a missense variant), so reaching adulthood does not by itself separate the two. No status change.

- W2 (ADV lead, 2026-12-09, from ADV-610 `allele_interface_adv610_20261209_sci/RESULT.md` section 8 item 2; replaces the implied allele-level footing of the `CLAIM 017` `Summary`). The association is a pooled class association: within-allele survival spread is as large as the severe-end between-allele spread, and the milder end rests on two families. No dose, no individual linkage.
- W3 (ADV lead, 2026-12-09; boundary sentence for `PAPER 007`). The title phrase "phenocopying human SCAR12" compares the P47T mouse with the human SCAR12 description whose P47T reference in the held corpus is the four siblings of one family ([[paper_registry_current#PAPER 042]]); the phenocopy statement therefore rests on that one family, not on an allele-level series. (Derived from the held PAPER 042 record and the W1 count; the Hussain text itself was not re-read for this line.)
- W4 (ADV lead, 2026-12-09; boundary sentence for `working_model_current`, `Condition` line, the word "hypomorphic"). Mechanism data for a hypomorphic reading are held for one SCAR12 allele only: P47T, protein present in patient fibroblasts and PPPY-peptide binding lost in vitro ([[paper_registry_current#PAPER 042]]); the same paper gives G372R a structural location only (C-terminal part of the dehydrogenase/reductase domain), no functional datum.

## 3 · Sources and checks
`drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/it_claim017_020_20261207/`: `PREREGISTRATION.md`, `SECOND_READER_TABLE.md`, `RESULT_CLAIM017_020_IT_20261207.md`. Edges: producer and independent reader agree on all eight pairs. W1: a second verifier (asked sonnet/high, read back claude-sonnet-5-5 / high, 13 turns, 13,085 output tokens, 684,108 cache-read tokens) tried to refute the first draft; it kept the count of six and the severe-end adults and rejected "slower development" and the strength of "later onset" and "longer survival". The wording above follows it; the onset-overlap clause is the producer's addition from the verifier's own table.

## 4 · Consumer
`trace_claim_foundation.py` (CLAIM 017 and 020 gain evidence edges). On landing: `claim_registry` copies in cards or views (`copied_card_sentences.py --base <old tip>`), and re-run `consumer_count.py` if a reading queue uses it.

## 5 · Open point for the next BATCH_COMMIT (ADV, 2026-12-07; not changed by this candidate)
The `CLAIM 017` `Summary` says the milder phenotypes go with "slower development". Against the severe end the six SCAR12 patients have a less severe delay, so the wording is ambiguous. Decide it when this candidate is applied.

## BATCH DISPOSITION — `BATCH_20261218_001` (2026-12-18, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, ADV-635), append-only

**Status:** PROPAGATED (MINOR, WM_v7.29 preserved)

W1 added as an Evidence boundary line, W2 as a dated note after the Summary (the Summary sentence is kept; the open point on the phrase slower development stays open), W3 on PAPER 007, W4 on the working-model Condition line, label corrections on CLAIM 018 and 019, Claim links on the PAPER records. No status change.
