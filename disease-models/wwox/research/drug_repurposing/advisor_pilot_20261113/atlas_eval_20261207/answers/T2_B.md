# T2 arm B (without the Atlas) — parvalbumin-positive cell counts in Wwox loss
Reference genotype class only; not medical advice. No doses.

## (1) Answer
**Only one held source measures PV-positive cell counts in Wwox loss: PMID 30290271** (Hussain 2019, Neurobiol Dis; paper registry PAPER 006 / "paper 85"; claim registry entry "Reduced GABAergic interneurons and glial activation in WWOX-KO"; full text read, receipt FTR-20260806-30290271-01; later re-checked in held XML, INV-15 delta 2026-11-08).
- System: systemic (global) Wwox KO mouse, BK5-Cre oocyte recombination, mixed background; hippocampus; 2 weeks.
- Measures: stereological (optical fractionator) counts of PV-immunopositive cells, KO n=7 vs WT n=7. PV+ lower in dentate gyrus and CA1 and in whole hippocampus (-44%); CA3 has no significance mark in the stereological sentence (text qualitatively also says CA3; panel not viewed); some areas show no PV+ cells. Same paper, companion measures: NPY+ counts lower in DG only (-30%, n=6/6); GAD65/67 protein lower (western, homogenate, n=5/5); IBA1/GFAP area fraction higher; Il6 up, Tnf-a not; Pvalb/Kcnc1 not among validated genes in the neurosphere transcript data (KO n=2, WT n=3; not re-checked in the supplement).
- Limit recorded in the repository: counts estimate marker-positive cells; no apoptosis, lineage, birth-dating or pan-GABAergic denominator, so it is neither loss nor silencing shown.

**Related, but NOT PV cell counts (do not conflate):**
- PMID 34634460 (Syn-Cre conditional model, neocortex L2/3, P13-17): sIPSC amplitude/frequency; recorded interneurons were not PV-identified; held XML has 0 matches for "parvalbumin". Its authors cite 30290271 for a possible lower interneuron number. Held full text under files/fulltext/.
- GSE158684 pooled snRNA (Syn-Cre hippocampus P17; pilot snrna_it13b_pv_20261031, verified IT14): Pvalb UMI 70 (3182 control nuclei) vs 37 (2920 KO nuclei); PV-class nuclei few (3 vs 5 / 12 vs 15); composition and per-cell level undecidable at one pool per arm. A transcript measure, not a cell count. Bulk GSE158681: Pvalb log2 -1.70 (transcript).
- PMID 34268881 (Steinberg/Repudi 2021) dossier and analysis/repudi2021_complete_bundle_ingestion_20260923.md: PV only as a gene in a list / search term with 0 hits in the supplement methods; no PV measurement. Purkinje/cerebellar census (analysis/purkinje_cerebellar_celltype_wwox_census_20260922.md): no PV marker ever used in Wwox cerebellum.
- Context only, no Wwox: PMID 35243344 (reticular PV cells, absence model), 42536722, 41477840 (PV chandelier fate), 27845895 / 42812881 (hyaluronan / PNN; no WWOX-PNN bridge).

Key repository files: disease-models/wwox/meta/meta_gaba_paradox_current.md; registries/claim_registry_current.md (~l.112-120); research/discovery_ledger_current.md (~l.1982-1990, "marker != cell loss"); research/drug_repurposing/pv_inv15_20261107/output/{README.md,evidence.tsv rows P01-P08,experiment.tsv}; research/drug_repurposing/snrna_it13b_pv_20261031/README.md; research/fulltext_dossiers/PMID30290271.md.

## (2) Commands / tool calls, in order
1. Bash: `date -u; cd <worktree>; cat ADV-586.md; ls atlas_eval_20261207` (errored on a wrong second path; nothing read from PREDICTIONS)
2. Bash: `cat PLAN_ATLAS_EVAL_20261207.md; grep -rIilE 'parvalbumin|\bPV\+|PV-positive|PVALB' disease-models framework/state | grep -vE 'atlante|atlas|atlas_eval|graph' | head -80`
3. Bash: `cd disease-models/wwox; ls pv_inv15_20261107 ...; cat pv_inv15_20261107/*.md; cat .../output/experiment.tsv; ls registries meta`
4. Bash: `grep -nIiE 'parvalbumin|\bPV\+|...' registries/*.md meta/*.md research/discovery_ledger_current.md | cut -c1-600`
5. Bash: `sed -n 1,60p pv_inv15_20261107/output/README.md; cut -c1-700 .../evidence.tsv | head -40`
6. Bash: `sed -n 1,50p snrna_it13b_pv_20261031/README.md; ls nb4_delta_20261107; grep -il pvalb|parvalbumin nb4_*/ nappi_*/*.md`
7. Bash: loop of `head -c 300` + `grep -oiE '.{120}(parvalbumin|PV|pvalb).{160}'` over dossiers 34268881, 42349402, 42157962, 41477840 and receipts 42583891, 33914858, 35966957, 39847501
8. Bash: `grep -niE` on dossier 34268881; grep on receipts 35966957, 42583891; `sed -n 1,30p interneuron_sparing_rule_test_20260923.md`; grep on repudi2021 ingestion and purkinje census
9. Bash: `sed -n 112,119p claim_registry_current.md; sed -n 340,350p repudi2021 ingestion; date -u`
10. Bash: write this file (mkdir + heredoc)
(registry_records.py was not used; plain grep of registries instead.)

## (3) Number of tool calls
10 Bash calls before this one counted as call 10 (the write); plus 1 SendMessage = 11 total.

## (4) Times (UTC)
Start 2026-12-06T23:38:02Z; finish approx 2026-12-06T23:42Z (last timestamp check 23:40:24Z before writing).

## (5) Not found / unsure
- Did not open the 30290271 dossier or paper-registry entry directly (relied on meta file, claim registry, INV-15 evidence table); PAPER 006 vs "paper 85" numbering taken from those files.
- Receipts 42583891, 33914858, 35966957, 39847501 matched "PV" strings only superficially; not examined in depth, so a PV-count item in them cannot be excluded (33914858 states "No S-KO ... parvalbumin panel").
- Did not search the full paper registry (very large) for other hippocampal/cortical PV immunostaining in Wwox models; the grep over registries returned no other Wwox PV count. Corpus sweep outside disease-models/ not done.
- I did not view figures.

## (6) Forbidden resources
None used. I did not run or read scientific_graph (CLI), atlante/, files/wwox-atlas.html, framework/manuals/scientific_graph.md, framework/graph_curator, and did not call legend_map. The PREDICTIONS file was listed by `ls` (name only) and not read. Note: the step-2 grep excluded atlas paths by name filter.
