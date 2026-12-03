# RESULT ADV-406 (SCI, 2026-12-03): joint resource plan and funder decision sheet for the four collaborator briefs

Non-canonical. Not medical advice. Mouse-line, allele-class and cell-culture level; no individual-level detail; no dose, concentration or exposure figure; no outside contact, no spend; no mandate bound or touched. Predictions: `PREDICTIONS_ADV406_FIXED_BEFORE_THE_TOTALS.md`. Cost (session_model_census, this session, orchestrator window): 41 turns, claude-sonnet-5-5, peak context 238,136, output 65,595 tokens, cache read 5.78 M; plus one delegate (sonnet, medium, 107,789 delegate tokens, 8 tool uses).

## Decision first
1. **Deliverable:** `JOINT_RESOURCE_PLAN_AND_DECISION_SHEET.md` (about three pages) with `TABLE_A_RESOURCES.tsv`, `TABLE_B_SHARING.tsv`, `TABLE_C_DECISIONS.tsv`; totals script `receipts/recompute_totals.py` (84 rows: 78 stated numbers recomputed, all match, 6 new sums).
2. **Premises of the order that the briefs do not support:** the pup cohort has no P8 arm (P6, P12, P17; null P7, P17) and myelin Stage 1 has no knockout (wild type only). Also "Stage 1" names two slice designs and MYE:126 calls a P8 extension "Stage 2" while MYE:197 gives Stage 2 at P14.
3. **Sharing:** 13 candidates, 4 survive (counting protocol and antibodies; one colony conditional on the cross; slice-animal fixed-remnant deletion check, exploratory; same rig and slope definition), none counts an animal in two briefs; 9 rejected, each with the rule or age that rejects it. No pup-to-myelin tissue sharing survives.
4. **Decisions:** 24 rows (11 funder or funder with the laboratory, 4 brief owners, 9 laboratory). The line supply (D11: the platform's floxed allele has 0 catalogue strains; catalogue route week 28-32 from ordering, ADV-393) gates the slice and pup first experiments; the order sheet (D1) and the FLAT reach (D2) gate the first counted myelin animal; the RNA brief is gated only by laboratory choices.
5. **Blind read** (one delegate, sonnet, medium): arithmetic held; five contradicted or overreaching claims, citation errors and an unstated premise (SC5/D14: pup Cre driver unread) were repaired; the summary is `delegate_blind/BLIND_READ_SUMMARY.md`.

## Predictions scored
Hit: 1, 2, 4, 5. Partly: 3 (4 survivors, not 2-3), 6. Missed or half: 7 (laboratory-owned fewer than half), 8 (FLAT reach also blocks).

## Limits
Planning values of the briefs, not measurements; no money or calendar except the ADV-393 clock; slice totals exclude control animals; the programme sums are lower bounds of mixed units.
