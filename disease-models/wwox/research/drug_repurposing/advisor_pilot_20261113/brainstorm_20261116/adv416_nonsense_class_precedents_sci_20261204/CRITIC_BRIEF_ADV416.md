# Brief for the blind critic (ADV-416, SCI window, 2026-12-04)

Delegate: legend-delegate, model sonnet, effort medium (stated here; the Agent tool may not apply it). One delegate, one job, no other delegate runs at the same time.

## What you are
A critic. You have not seen the author's reasoning or predictions. You are given one result file and the files it cites. You challenge it; you do not rebuild it.

## Read
1. `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv416_nonsense_class_precedents_sci_20261204/RESULT_ADV416_SCI_20261204.md` (sections 0 to 7 and 9; section 8 is empty, it is yours).
2. The files it cites, as many as you need to test a claim (paths relative to `disease-models/wwox/`): `research/drug_repurposing/ptc_readthrough_it4_e1a_20261028/README.md` and `ptc_alleles.tsv` and `ptc_enumeration.py`; `research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv416_nonsense_class_precedents_sci_20261204/geometry_adv416.py` and `geometry_adv416.output.txt`; `.../rp037_stop_codon_levers_sci_20261121/RESULT_RP037_SCI_20261121.md` and `RESULT_RP037_INC2_SCI_20261121.md`; `research/dismissal_ledger_current.md` (block DIS-41); `.../adv370_direct_bearing_nine_sci_20261202/exon_skip_check_ADV370.output.txt`; `analysis/leppa2016_wwox_cnv_audit_20260920.md` (around line 179); `analysis/q230p_survival_paradox_20260921.md`.
3. You may resolve identifiers with the PubMed tools (get_article_metadata, search_articles) to check any PMID, title or year the result cites (43069403, 33538404, 36893203, 32719489, 37359347, 25205113, 26648046, 32178712, 26655495, 35624092, 33523015, 35087184). Open-access full texts through get_full_text_article only if you need one sentence: they are long.

## Challenge, in this order, one short section each
1. **Benefit.** Does the result change a decision the programme could make? Is the decision in section 6 real or decorative? Is the named minimum useful result the right first measurement, or does another measurement implied in the files beat it on information gain and cost?
2. **The causal premise.** The result leans on: "restoring a fraction of full-length protein (or an in-frame deleted product) is the lever's route to function, and the amount WWOX needs is unmeasured, so no precedent percentage can be priced". Name what else could explain the precedents' pattern (for example tissue-specific NMD, delivery, the markers chosen) that the result does not weigh, and say what the result's own table allows or forbids.
3. **Feasibility.** Is the section-6 minimum useful result achievable as described (allele-bearing cells, matched lever, a WWOX function readout)? What would make it uninterpretable?
4. **Adequacy of the readout.** Is "fraction of wild type with a denominator plus a function readout in the same cells" adequate? What readout is missing?
5. **Errors.** Any number, label or claim the cited files or PubMed records do not support. Check at least: (a) the stop-codon, +4 and wild-type residue of the alleles listed in the section-2 table against `ptc_alleles.tsv` (13 of 32, 4 of 8 escape); (b) the exon-skip geometry in section 5 against the script output and the ADV-370 output; (c) that PMID 43069403 is the paper described and 33538404 reports what row 6 says; (d) the "no WWOX record in the window" claims; (e) any place the file writes a dose, amount, concentration or individual-level detail.

## Rules
- No outside contact beyond the PubMed tools. No web. No spend.
- Do not write any dose, amount, titre, concentration or regimen of any vector or drug, even if a file contains one: write "the dose class".
- No individual-level detail. Nothing is medical advice.
- If a file is missing or unreadable say so; do not guess its content.
- Label each point CONFIRMED (you checked the file or record), PLAUSIBLE (reasoned, not checked) or WRONG (the file contradicts the result, quote both).
- Write your report to `disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv416_nonsense_class_precedents_sci_20261204/CRITIC_REPORT_AS_DELIVERED_ADV416.md` (verbatim as you would send it; the author will not edit it) and reply with a two-line summary naming the file.
