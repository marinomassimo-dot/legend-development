# T6 (arm A, with the Atlas) — three testable hypotheses linking GSK-3 signalling and myelination in Wwox loss
Hypothesis level only. Reference genotype class; not medical advice. No dose or concentration. Graph revision seen by the CLI: commit 788e59e7; by the MCP legend_map: 05145471 (the two differ; records quoted below were visible in both or are file paths).

## 1. Answer

Held state in one paragraph (all from Atlas records): the only WWOX GSK-3 datum is one pSer9 western (germline Wwox-null mouse, P20; lower Ser9 in cerebellum/hippocampus/cortex; one lane per genotype per region, no statistics; kinase activity never measured) — card `card:G01_lithium_gsk3:DA-LI-S9-001`, PMID 32000863, open question WO-22. There is no WWOX myelin datum for any GSK-3 manipulation (ADV-352 synthesis: "No node qualifies today as a dual-arm (seizure and myelin) target"). The portfolio row RP-054 already holds a pre-seizure OPC-stage plan that "can carry the conditional GSK-3 stage readout already in UNIT_C v2.2". So each hypothesis below sits close to RP-054 and I name the closest statement and what it adds.

### H1 — GSK-3 output is raised in Wwox-null OPC-lineage cells BEFORE the first seizure, and its size tracks how far OPC maturation is blocked (cause, not consequence of seizures)
- Prediction: in Wwox-null pups at P7–P8 (neuron-targeted line, or germline null with EEG from P7), Olig2+ cells show lower Ser9 AND higher Tyr216 and raised substrate phosphorylation (beta-catenin S33/S37/T41, tau pS396/S404), and per-animal GSK-3 output correlates inversely with the differentiating/progenitor ratio; an anticonvulsant arm started before onset does not remove the GSK-3 change.
- Supporting records: `card:G01_lithium_gsk3:DA-LI-S9-001` (Ser9 DECREASE, complete full text read, Wwox-/- mouse); PMID 32000863 (Cheng 2020; re-read in ADV-352 and ADV-364: Ser9 only, one blot); WO-22 (OPEN: is GSK3 output raised?); DL-MECH-064 (WWOX direct GSK3β inhibitor via Axin-like motif, open, "S9-independent"); meta_prenatal_structure_current.md §3 "Myelin / white matter / glia bridge" and §4 "GSK3β node" (amplifier node); CLAIM 016 (GSK3β hyperactivation may contribute to seizure susceptibility); RP-054 (OPC stage before first seizure; "Record Ser9 and Tyr216 separately").
- Closest existing statement it could duplicate: RP-054 (waiting) — "the same preparation can carry the conditional GSK-3 stage readout already in UNIT_C v2.2 (one row, not two)"; and WO-22. Added value: the explicit coupling (GSK-3 output vs stage ratio, same animal) and the pre-seizure timing as the discriminator.
- Refuting finding: GSK-3 substrate output (Ser9/Tyr216, beta-catenin phospho-sites, tau phospho-sites) in Olig2+ cells of pre-seizure Wwox-null pups equal to control, or changed only after the first seizure — or raised with no relation to stage ratio. (WO-22's stated decision: "unchanged output removes the premise".)

### H2 — The GSK-3 effect on myelination in Wwox loss acts at the late step (differentiating → myelinating oligodendrocyte), through reduced nuclear MYRF/SREBP-2 (Fbw7–GSK-3 degron route), not at the early progenitor step via beta-catenin delay
- Prediction: in Wwox-null differentiating Olig2+ cells, nuclear MYRF and nuclear SREBP-2 are lower while Axin2 (Wnt output proxy) is not raised; sterol mass spectrometry on the same animals shows lower synthesis intermediates; the maturation deficit is at the differentiating-to-myelinating transition.
- Supporting records: RP-054 dated note ADV-352 (GSK-3β→SREBP-2 "UNVALIDATED route"; nuclear SREBP-2 and nuclear MYRF in Olig2+ cells; Fbw7 also degrades MYRF); ADV-352 result file (advisor_pilot_20261113/brainstorm_20261116/adv352_dismech_mdt13_sci_20261130/RESULT_ADV352_SCI_20261130.md; RNA: Srebf2 lower in 5/5 datasets, Fbxw7 lower, Axin2 no consistent sign; literature: 40841354 FBXW7 degrades N-MYRF, 26538655); ADV-392 (Myrf loss gives a complete OL block and lethal seizures); PMID 29940337 (GSK-3 inhibition in injured preterm rabbit: no stage marker falls, benefit not shown via beta-catenin); held reading that stabilised beta-catenin can delay OPC differentiation (2026-11-20); research section "Network / Myelin / Glia" (meta_network_myelin_glia_current.md).
- Closest existing statement it could duplicate: the RP-054 ADV-352 note and the ADV-352 §6 table row "GSK-3beta | … Cheap discriminating measurement: Ser9, Tyr216, Akt, Axin2 before first seizure". Added value: a directional, stage-split claim (late step, not early) with MYRF as the named effector.
- Refuting finding: nuclear MYRF and nuclear SREBP-2 not lower in Olig2+ cells of Wwox-null brain despite fewer mature oligodendrocytes; OR the block shows up at the progenitor stage with raised Axin2/nuclear beta-catenin (the opposite stage and route). Also counter-evidence already held: Qki-5/SREBP-2 work (33942715) shows less cholesterol without a differentiation block, which would make sterol supply a membrane-assembly, not a differentiation, variable.

### H3 — The GSK-3-linked maturation failure is neuron-driven (non-cell-autonomous) rather than a primary oligodendroglial defect
- Prediction: Wwox-null OPCs cultured away from Wwox-null neurons (or with wild-type neurons) mature normally and show control-level GSK-3 readouts; neuron-targeted Wwox loss alone reproduces the OPC-stage block and the GSK-3 change in neighbouring OPCs; OPC-restricted loss does not.
- Supporting records: WO-27 (does the Wwox-deficient neuron still emit the activity-dependent myelination signal?); RP-054 (the "neuron-targeted line" with first seizure P9 vs germline null; OPC-stage in pups); ADV-MDT10-NQ1 (maturational arrest of OPCs; Wwox-deficient brain; recovery of never-myelinated axons); card `card:C04_aav9_endpoint_families` and CLAIM 011 (AAV9-hSynI-hWWOX, neuron-targeted rescue: survival rescued, myelination NOT shown); ADV-392 (Olig1-Cre also recombines in about 45 percent of PV+ cells, so OPC-specific Cre lines are not clean).
- Closest existing statement it could duplicate: RS-NP4G1 and the INV-06 role question ("how much weight the cell-autonomous oligodendroglial reading carries against the neuron-driven one"), plus WO-27. Added value: the GSK-3 readout as the discriminating measure in each arm. Weak point: it adds a GSK-3 link that no held record makes for the neuron-versus-OPC question.
- Refuting finding: OPC-restricted Wwox loss (with a Cre line shown not to recombine in interneurons) or isolated Wwox-null OPC culture reproduces the maturation block and the GSK-3 change without neurons — i.e. the primary oligodendroglial reading wins (the preprint PPR1124524 claims this, but its remyelination text and bars disagree: 59.1 v 36.1 vs about 106 v 58; RS-NP4G1 OPEN, unpublished).

## 2. Commands and tool calls, in order
1. `date -u; ls` of assignment ADV-585.md and atlas_eval_20261207 (Bash)
2. `cat` ADV-585.md and PLAN_ATLAS_EVAL_20261207.md (Bash)
3. `cat framework/manuals/scientific_graph.md; python3 framework/scripts/scientific_graph.py --help` (Bash)
4. ToolSearch `select:mcp__legend_atlas__legend_map,mcp__legend_atlas__legend_overview,SendMessage` — the MCP legend_atlas WAS available in this window (not missing).
5. `python3 framework/scripts/scientific_graph.py overview; ... --limit 40 search GSK; ... --limit 30 search myelin; ... --limit 20 search oligodendrocyte` (Bash) — overview worked; all three `search` calls CRASHED (AttributeError: 'list' object has no attribute 'casefold', scientific_graph.py line 106, `n["status"].casefold()` — some node has a list-valued status).
6. MCP `legend_map` query "GSK3", limit 25
7. MCP `legend_map` query "myelin Wwox", limit 30
8. MCP `legend_map` query "oligodendrocyte GSK", limit 15
9. `python3 framework/scripts/scientific_graph.py map <tmp>/t6a/wwox-atlas.html` (Bash) — built (19 MB); NOT queried afterwards.
10. `scientific_graph.py open RP-054; open WO-22; impact WO-22 --hops 1;` plus `sed -n 40,75p` of meta_prenatal_structure_current.md (Bash)
11. `scientific_graph.py open ADV-MDT10-NQ1; open RS-NP4G1;` `ls` of brainstorm_20261116 filtered; `grep -rl "UNIT_C v2.2"`; grep PPR1124524 in cards/view (Bash)
12. `head`/`grep` of RESULT_ADV364, RESULT_ADV352, RESULT_ADV392 files, and `ls` of the adv392/adv378 folders (Bash)
13. `date -u` (end), Write of this file (Bash heredoc), SendMessage.

## 3. Number of tool calls
12 before writing + 1 for this file + 1 end-time check + 1 SendMessage = 15 tool calls (3 of the 12 research calls contained a failing CLI search; 3 were MCP legend_map).

## 4. Times (UTC)
Started 2026-12-06T23:52:05Z. Finished: see the line "FINISHED_UTC" appended below.

## 5. Not found / unsure
- `scientific_graph.py search` is broken at this commit (crash above), so the three searches I intended there were done through MCP legend_map; search by CLI would have cost the same calls but returned nothing.
- UNIT_C v2.2 itself (the conditional GSK-3 stage readout) was not opened; I only know it through the RP-054 text. The `gsk3_shared_premise_sci_20261120` folder and PMID 29940337, 21319221, 33942715 were not opened; they are quoted from ADV-352/ADV-364/RP-054 text, i.e. at second hand.
- I did not open PPR1124524 or Cheng 2020 myself; no abstract or full text from any source was read by me.
- Whether a better closest-duplicate exists inside ADV-349/350/383 result files (perampanel/AMPA oligodendrocyte) was not checked.
- `legend_map` returned the same GSK-3 hits for CLI-independent queries; no queries on "Tyr216", "MYRF" or "beta-catenin OPC" were run, so some supporting records may be missing.
- The Atlas never gave a direct GSK-3 → myelination edge for Wwox; the link is built from RP-054 and ADV-352, which are text mentions, not typed graph edges (WO-22 shows total_links 0).

## 6. Forbidden-resource declaration
None used. I did not read PREDICTIONS_ATLAS_EVAL_20261207.md, any other answer file or any keys folder (the `ls` of the evaluation folder listed its name only). SCI_CODEX not contacted; no delegate. Registers/cards/sources were opened after starting from the Atlas, as allowed. The repository was not edited; the only written artefacts are this file and the HTML map in my temp folder.
FINISHED_UTC 2026-12-06T23:59:33Z
