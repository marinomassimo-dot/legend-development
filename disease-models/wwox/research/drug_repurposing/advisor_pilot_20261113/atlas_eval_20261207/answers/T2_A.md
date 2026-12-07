# T2 (arm A, with the Atlas) — parvalbumin-positive cell counts in Wwox loss

Reference genotype class only; not medical advice. No doses quoted.

## (1) Answer

**Only ONE held source measures PV-positive cell counts in a Wwox-loss model: PMID 30290271** (Hussain et al. 2019, Neurobiol Dis; systemic Wwox KO via BK5-Cre oocyte recombination, mixed background; hippocampus; 2-week-old mice, both sexes pooled).
- Measures: design-based stereological counts (optical fractionator) of PV-immunopositive cells in dentate gyrus, CA1, CA3 and whole hippocampus. KO n=7 vs WT n=7. PV+ lower in DG (p<.005), CA1 (p<.05), whole hippocampus (-44%, p<.005); CA3 carries no significance mark. Some KO areas showed no PV-positive cells at all (absent marker vs absent cell cannot be told apart). Same paper, same method: NPY+ counts (n=6/6) lower in DG only (-30%); combined GAD65/67 Western (n=5/5) lower; IBA1/GFAP are area fractions, not cell counts; neurosphere RNA-seq (KO n=2, WT n=3) is a separate, non-replicating evidence type.
- Limits recorded in the registers: counts estimate marker-positive cells only (no death, lineage, birth-dating or pan-GABAergic denominator; so lost cells, PV-low cells and immature cells are not separable); unpaired t-tests; one systemic model/age; the CA3 panel was never viewed as an image. Held as a PAPER record, deepdive manifest (21 locators, receipt FTR-20260806-30290271-01), full-text dossier research/fulltext_dossiers/PMID30290271.md, extra audit rows P01-P08 in drug_repurposing/pv_inv15_20261107/output/evidence.tsv. Registry wording: claim 005 / DL-MECH-072; analysis/mechanism_intervention_map.md, meta/meta_gaba_paradox_current.md.

**Held sources that look relevant but do NOT count PV cells in Wwox loss (PV counts exist only in non-Wwox models, or no counts):**
- PMID 34634460 (Breton 2021, Synapsin-Cre conditional KO, cortex L2/3, P13-P17): sIPSC/sEPSC and intrinsic properties; recorded interneurons NOT PV-identified (5 vs 6 cells); no PV count (string search of held XML: parvalbumin 0 matches).
- GSE158684 pooled snRNA (neuron-targeted deletion, P17; snrna_it13b_pv_20261031): Pvalb transcript, 70 UMI in 3182 control nuclei vs 37 in 2920 KO nuclei; one pool per arm, undecidable; a transcript, not a cell count (RS-NP3A1 asks whether it means fewer cells, less Pvalb per cell, or delay; per-animal cortex transcripts lean to delay/state, ADV 2026-11-19). PMID 34268881 (Repudi 2021) has Pvalb in a gene list only.
- PMID 41477840 (Stamouli 2026): WWOX transcript along a PV-fate trajectory in human reprogramming; no Wwox loss.
- Non-Wwox PV counts, held but NOT Wwox: PMID 35079122 (MAM-model PV and PNN counts, Fig 3/4), 28919853 (status epilepticus PV loss), 35243344 (PV-ArchT), 42536722, 39847501, 42349402, 40834072, 32546684.
- Register statements of the gap: IT-ADV236-NQ1 ("Cortical PV counts are not held for any Wwox model; only hippocampal stereology is (Hussain 2019)"), IT-ADV562-NQ1, RP-019 ("one PV count, Hussain 2019, no denominator"), measurements.tsv M09.

## (2) Commands and tool calls, in order
1. Bash: date -u; cat ADV-585.md; ls atlas_eval_20261207 (listed PREDICTIONS file name only; NOT opened)
2. Bash: cat PLAN_ATLAS_EVAL_20261207.md; cat framework/manuals/scientific_graph.md
3. ToolSearch select legend_atlas MCP tools + SendMessage (schemas)
4. Bash: python3 framework/scripts/scientific_graph.py overview | head -60; scientific_graph.py --limit 40 search parvalbumin; search 'PV interneuron'  -> BOTH SEARCHES CRASHED (AttributeError: n["status"] is a list at scientific_graph.py:106)
5. mcp legend_map query=parvalbumin limit=30 -> "Error executing tool" (error at limit 30)
6. mcp legend_sources query=parvalbumin limit=20 -> total 0
7. mcp legend_map query=parvalbumin (default limit) -> 5 records (35079122 x2, 42536722 x2, 35243344; none Wwox)
8. Bash: scientific_graph.py map <tmp>/atlas.html (built OK; not opened/grepped); sed of scientific_graph.py search code
9. Bash: python3 <tmp>/s.py (my own script importing scientific_graph.graph_at to run the same search with the list-status bug bypassed; regex for parvalbumin/PV/Pvalb over all 87 hits; flagged those also naming Wwox)
10. Bash: scientific_graph.py open PMID:30290271; grep open_questions_map.tsv (RS-NP3A1, IT-ADV236-NQ1, IT-ADV562-NQ1); grep RP-019 research_portfolio.tsv; python -I read of deepdive manifest PMID30290271.json
11. Bash: grep -rilE parvalbumin|pvalb|PV+... over disease-models/wwox and framework (file list); ls files
12. Bash: grep/head of fulltext_dossiers (30290271, 34268881, 42157962, 41477840, 39847501, 42349402) and pv_inv15_20261107/output/evidence.tsv + README.md
13. Bash: head interneuron_null_explanandum_audit; grep analysis files; grep measurements.tsv
14. mcp legend_evidence pmid=30290271 limit=25
15. Bash: this file write (+ final date)
16. SendMessage to ADV

Total tool calls before the final write/send: 14 (incl. 1 ToolSearch, 1 failed MCP call, 1 empty MCP call); 16 counting write and send.

## (4) Times (UTC)
Start 2026-12-06T23:37:39Z; finish 2026-12-06T23:42:24Z

## (5) Not found / unsure
- Did not open HTML map contents; used graph via own script instead (CLI search broken). Did not open atlante Pages page. legend_map MCP WAS available in this window (not missing), but failed once at limit 30.
- Did not open the PDFs or figure images; the CA3 PV panel was never viewed by the lab either. Did not check fulltext original for the exact age/sex split beyond the dossier.
- Possible misses: PV counts inside unread/abstract-only items or in non-indexed supplementary files; Pvalb-related rows in 4 other papers' receipts (36834863, 36834863, 33914858, 35966957, 42583891) were only listed by the grep, not read; I judged them non-Wwox-count from their titles in the registry hits, which is uncertain.
- The 5 files with "PV" in cerebellar analyses mention no PV count in Wwox loss (Purkinje census says no parvalbumin marker used).

## (6) Forbidden-resource use
None declared: arm A may use everything. I did not open PREDICTIONS_ATLAS_EVAL_20261207.md, the keys folder, or other answer files. No delegate; SCI_CODEX not contacted. No repository edits (outputs only under the job tmp folder).
