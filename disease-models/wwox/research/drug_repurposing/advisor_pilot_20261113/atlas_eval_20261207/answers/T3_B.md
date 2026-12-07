# T3 arm B — How is perampanel connected to PMID 35654603? (reference genotype class; research only, not medical advice)

## (1) Answer
PMID 35654603 (Taniguchi et al. 2022, J Neurosci, DOI 10.1523/JNEUROSCI.2397-21.2022; read at ABSTRACT depth only, no full text) reports that perampanel inhibits GluK5-containing kainate receptors (recombinant GluK2/GluK5, DRG neurons, mossy fibre -> CA3 synapses). It is NOT in the canonical registries (registry_records.py get --pmid 35654603: "NO RECORD MATCHED" across claim, discovery, dismissal, full-text queue, literature log, paper registry, working model). The link lives only in the research layer, drug_repurposing/ (paths below relative to disease-models/wwox/research/drug_repurposing/):

Direct link (compound card -> paper):
1. continuous_compounds/README.md line 741, compound card "perampanel" (module "Seizure circuits", INV-05, role "Comparator for AMPA and kainate effects"): the caution text cites PMID 35654603 for "non-competitive AMPA-receptor antagonist and approved antiseizure drug"; research comparator only. Card links to (2) and (3).
2. continuous_compounds/perampanel/reviewed_delta_20261204.md (lines ~22, 77, 95, 110, 183): correction "neither covers kainate": 35654603 shows subunit-dependent action (GluK2/GluK5 vs GluK2) and inhibition of the mossy fibre->CA3 kainate current; contrasted with Ceolin 2012 (PMID 22433907, field potentials, no kainate effect); GluK5 relevance; ratio native/recombinant not available (full text only). Synapse distinction vs PMID 28680963 (presynaptic CA3-CA1).
3. perampanel_kainate_20261123/README.md (kainate circuit analysis; the card's first link): uses the 35654603 mossy-fibre->CA3 result as the postsynaptic arm of the two-opposing-effects prediction (Wwox GluK1c-like insert fraction, presynaptic release brake).

Evidence-extraction chain (how the paper entered):
4. ampa_comparison_it41_20261109/: output/queries.tsv Q14 (PubMed MCP metadata, 2026-11-09, abstracts read) -> output/evidence.tsv row EG01 (abstract_only, context) -> output/decisive.tsv D11 (perampanel inhibits GluK5-containing KARs; GluK5-containing assembly in layer II/III cortex not read) -> verify/audit.md (claimed with paper_packet.py, abstracts only) -> consumer_delta.md row 2 (perampanel row of the comparison), phase_note.md.
5. cycle_20261123/README.md, Perampanel row (+ dated correction 2026-12-05, ADV-497): research order for a juvenile hippocampal test; basis cites 35654603.
6. perampanel_20261122/clinical_mechanistic_update_20261126.md (Taniguchi IC50 values for mossy fibre->CA3 and recombinant constructs; "existing coordinate and electrophysiological source audits"); parent dossier perampanel_20261122/README.md (hypothesis/analysis; not itself citing the PMID by number).
7. Consolidations/audits in advisor_pilot_20261113/: brainstorm_20261116/adv396_perampanel_consolidated_sci_20261203/ (SOURCE_LINES_FINAL.md), adv382_perampanel_ampa_arm_sci_20261203/, adv467_mdt26_kainate_verification_sci_20261204/, adv341_mdt_dismech_crosscheck_sci_20261129/, mdt_five_case_arms_sci_20261129/perampanel/ (B_producer_dossier.md, B_verifier_table.md), adv444 ROUTES_ADV444.tsv and adv437 abstract-depth list (route status), adv572 review-citation audit (pubtype); ADV-466/468/474/475/482/488/501/503/508/514/518/524 results and card snapshots; research_portfolio RP-046 (perampanel kainate composition dependence, GluK2 vs GluK2/GluK5) is a consumer of the same finding (cited without the PMID in my grep of that row; not verified further).
Chain in short: perampanel compound card (INV-05, comparator) -> perampanel_kainate_20261123 / reviewed_delta_20261204 -> ampa_comparison_it41 D11/EG01 (Q14 metadata) -> PMID 35654603 (abstract only).

## (2) Commands / tool calls, in order
1. Bash: date -u; cat of ADV-586.md and PLAN_ATLAS_EVAL_20261207.md.
2. Bash: grep -rIl "35654603" . and grep -rIil "perampanel" . with exclude-dirs for atlante, graph_curator, .git, .claude, answers, keys, atlas_eval_20261207 and excluding wwox-atlas.html / scientific_graph* (listing only).
3. Bash (cd drug_repurposing): grep -n 35654603 in continuous_compounds/README.md, cycle_20261123/README.md, ampa_comparison_it41 output tsv + audit.md, continuous_compounds/perampanel/*.md; ls of the perampanel folders; grep 35654603 and perampanel in registries/*.md.
4. Bash (wwox/): grep -c 35654603 over registries and research/*.md; awk split of card row 741 of continuous_compounds/README.md; grep -o of links in that row; grep -n -i perampanel on the card README.
5. Bash (parallel with 4, research/): grep perampanel in therapeutic_hypotheses_ledger_current, discovery_ledger_current, research_portfolio.tsv, needs.json, roadmap_current, README; head of perampanel_20261122/README.md; grep Taniguchi/35654603/D11/EG01 in perampanel_20261122 and ampa_comparison_it41 files.
6. Bash: grep 35654603 in perampanel_kainate_20261123, view/work_order.json, needs.json; registry_records.py --help; registry_records.py find (invalid subcommand, error); grep -rIl 35654603 in registries, receipt_staging, needs; ls perampanel_kainate_20261123.
7. Bash: registry_records.py get --pmid 35654603 (first 20 lines).
8. Bash: grep 35654603 in perampanel_kainate README, cycle_20261123, ADV-475/466 results; registry_records.py get --pmid 35654603 (again, head); date -u.
9. Bash: registry_records.py get --pmid 35654603, lines 20-60.
10. Bash: this file written.
(+1 SendMessage.)
## (3) Number of tool calls
10 Bash calls before the SendMessage (11 including it); 0 Read/Grep tool calls; no agent.
## (4) Time (UTC)
Start 2026-12-06T23:38:55Z; finish ~2026-12-06T23:45Z (last date check 23:41:34Z).
## (5) Not found / unsure
- Not found in any canonical registry; no paper-registry/claim/read-receipt record for 35654603 (searched: registry_records get --pmid, grep registries and receipt_staging).
- Only abstract depth is held for the paper (no full text; the repository records the full text route as blocked). Exact IC50 numbers are in the dossier files, not reproduced here.
- I did not open every file in the list of ~50 ADV result/card files; items in link 7 are listed from grep file hits (and from reading hits in some), not each read line by line. RP-046 link to the PMID is inferred from its text mentioning GluK2 vs GluK2/GluK5, not from an explicit PMID there.
- The view HTML pages (view/index*.html) contain "perampanel" and probably render the card; not checked for the PMID.
## (6) Forbidden resources
None used knowingly: no scientific_graph (CLI), atlante/, wwox-atlas.html, scientific_graph.md, graph_curator, legend_map. Disclosure: the grep listings in call 2 returned file NAMES under research/scientific_atlas/ (laboratory.jsonl, annotations.jsonl, etc.) because it is a data folder; I did not open or read any of them and did not use them. Forbidden folders were excluded from greps, so ADV's own plan folder was not scanned.
