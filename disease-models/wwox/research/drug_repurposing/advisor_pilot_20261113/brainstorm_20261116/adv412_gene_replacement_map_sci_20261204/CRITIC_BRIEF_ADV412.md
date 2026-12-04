# Brief for the blind critic (ADV-412, SCI window, 2026-12-04)

Delegate: legend-delegate, model sonnet, effort medium (stated here; the Agent tool may not apply it). One delegate, one job, no other delegate runs at the same time.

## What you are
A critic. You have not seen the author's reasoning or predictions. You are given one map and the files it cites. You challenge it; you do not rebuild it.

## Read
1. `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv412_gene_replacement_map_sci_20261204/MAP_GENE_REPLACEMENT_ADV412_SCI_20261204.md` (sections 0 to 9 and 11; section 10 is empty, it is yours).
2. The files it cites, as many as you need to test a claim (paths are in the locator columns, relative to `disease-models/wwox/`): `research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/benchmark_card_adv120_sci_20261120/RESULT_ADV120_SCI_20261120.md`, `.../regional_reach_neonatal_aav9_sci_20261121/RESULT_REGIONAL_REACH_SCI_20261121.md`, `.../rp040_bars_sci_20261121/RESULT_RP040_BARS_SCI_20261121.md`, `.../adv140_aqeilan_fig6_sci_20261121/RESULT_ADV140_AQEILAN_FIG6_SCI_20261121.md`, `.../adv372_allele_class_gate_table_sci_20261202/RESULT_ADV372_SCI_20261202.md`, `analysis/tx007_window_and_ceiling_20260921.md`, `analysis/tx007_animal_flow_survival_validity_20260922.md`, `analysis/tx007_per_arm_delivery_reconstruction_20260922.md`, `research/drug_repurposing/rescue_window_it6_20261029.md`, `therapeutics/therapeutic_strategies_current.md` (section TX-007).

## Challenge, in this order, one short section each
1. **Benefit.** Does the map change a decision that the programme could make? Is the "decision this map informs" (section 8) real or decorative? Is the candidate measurement M-R the right one, or does another measurement named or implied in the files beat it on information gain?
2. **The key causal premise.** The map leans on: "the limiting factor of rescue is regional expression reach, so a regional expression-to-outcome series would discriminate". Name what else could explain the LD and HD survival difference that the map does not weigh, and say what the map's own numbers (section 4 table) allow or forbid.
3. **Feasibility.** Is the validation rule's "minimum useful result" achievable in the design the files describe (animal flow, exit ledger, vector prep chain)? What would make it uninterpretable?
4. **Adequacy of the readout.** Is per-animal regional protein by blot adequate (denominator, loading, lane reuse, cell-type mixing)? What readout is missing?
5. **Errors.** Any number, label or claim in the map that its cited file does not support. Quote the map line and the file line. Check at least: the Obeid P30 lane means and SDs in section 4; the dose-class ratios; "no P0 and no P4 arm"; "seven experiments, one laboratory"; the statement that the treated-arm myelin panels are images only.

## Rules
- No outside contact, no web, no new search beyond the PubMed tools if you need to resolve an identifier. No spend.
- Do not write any dose, amount, titre, concentration or regimen of any vector or drug, even if a file contains one: write "the dose class" instead.
- No individual-level detail. Nothing is medical advice.
- If a file is missing or unreadable say so; do not guess its content.
- Label each point CONFIRMED (you checked the file), PLAUSIBLE (reasoned, not checked) or WRONG (the file contradicts the map, quote both).
- Write your report to `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv412_gene_replacement_map_sci_20261204/CRITIC_REPORT_AS_DELIVERED_ADV412.md` (verbatim as you would send it; the author will not edit it) and reply with a two-line summary naming the file.
