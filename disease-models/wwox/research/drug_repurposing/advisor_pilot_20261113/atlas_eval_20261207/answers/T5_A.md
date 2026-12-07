# T5 (arm A) - chloride gradient / GABA-A polarity in Wwox models
Repository revision read: 788e59e7fe7772efc5e80a68e693ae37a86834c6 (worktree adv_successor_a_20261120). Reference genotype class only; not medical advice; no doses.

## (1) Answer
Standing need: **NEED-GABA-CHLORIDE-GRADIENT** (needs/needs.json:3687, "Chloride gradient and GABA polarity (NKCC1/KCC2): premise unmeasured", family Network excitability, basis observed). Its core observation: no WWOX system has a measurement of E_GABA, intracellular chloride, NKCC1/KCC2 protein or GABA response in the sources read; "depolarizing GABA" in the organoid paper (PMID 34268881) is an interpretation. The only WWOX slice inhibitory recording (PMID 34634460) used a high-KCl pipette (so it cannot report the native gradient). Organoid transcripts: SLC12A2/SLC12A5 ratio not higher in any of 4 knockouts vs 2 wild types (transcript level, composition confound). Atlas lists it only through mentions (it is not a graph node: `open NEED-GABA-CHLORIDE-GRADIENT` = unknown node; `search --kind 'research need'` crashes, see (5)).

Open-question rows (open_questions_map.tsv) that concern it, with status (all statuses are as recorded; none has a WWOX measurement):
| ID | Question (short) | Status |
|---|---|---|
| WO-18 (line 19) | Is E_GABA shifted in Wwox-deficient neurons (gramicidin perforated patch)? P17 transcripts give no NKCC1:KCC2 support. Decision at stake: premise of bumetanide card F03. | OPEN, kind monitor; last touched 2026-11-20; "no WWOX chloride-gradient measurement exists" |
| IT57-Q01 (213) | E_GABA by perforated patch, depolarising or hyperpolarising in Wwox-null neurons at matched maturity ~P11-P17; moves with region/preparation? | OPEN, wet_lab_measurement; 2026-11-18; needs a lab with the line and perforated patch; Kasahara 2019 withdrawn as evidence after full-text reading; KCC2 branch judged more promising than NKCC1 blocker on evidence level only, not rankable; both gated by unmeasured E_GABA/KCC2 |
| IT46-Q01 (143) | GABA reversal potential by genotype, L2/3 slices P13-17, gramicidin-perforated, vs rest/threshold/input conductance | OPEN; 2026-11-11; specification exists, no recording; only transferred value is from other mouse models (pooled regions, different temperature); same measurement as IT42-Q02 |
| IT42-Q02 (122) | E_GABA in L2/3 pyramidal cells, Wwox-deleted slice P13-P17 vs littermates | OPEN; 2026-11-10; no recording exists; reopen condition M01 measured |
| IT46-Q10 (152) | sIPSC reduced under physiological-chloride pipette, confirmed GABA-A, evoked IPSC and E_GABA in same cells? | OPEN; 2026-11-12; only measurement used a high-chloride pipette; "same cells" conflicts with SCI47 nested cohorts, not adjudicated (ADV-006) |
| WO-15 (16) | Is lost sIPSC current receptor- or release-limited (mIPSC in TTX, physiological-chloride internal)? | OPEN; 2026-11-01; needs electrophysiology lab; closure reading-dependent (ADV-006) |
| IT-ADV562-NQ1 (237) | Baseline inhibitory output juvenile circuit: PV counts plus PV-identified evoked IPSCs under native chloride | OPEN; 2026-12-06; no such data public; ADV-562 premise 1 status A (unmeasured); a pointer to premise 2 (GABA-A driving force in recorded cells; 5 cards) |
| IT42-Q03 (123) | Is halved sIPSC amplitude reproduced under glutamate block, fixed threshold, per-animal summary? | OPEN (reopen condition M03 done) - adjacent (not read in detail) |
| IT46-Q04 (146) | Compare Kv7 opener, GABA-supply arm and a non-specific hyperpolarising manipulation in same slices (answers IT45-Q01 and IT46-Q01) | OPEN; 2026-11-20; needs GABA reversal measurement; phase 0 drug-free |
| IT56-Q10 (207) | Add pre/post split condition (fractional block of GABA-A + mIPSC) to the E_GABA slice series | CONCLUDED (decided YES, 2026-11-17) |
| IT56-Q10R (206) | Remainder: that condition under slice pilot, knockout vs wild-type | OPEN; needs lab; pilot brief section 13.9 |
| IT30-CQ2 (113) | Bumetanide effect not reproduced across contexts; what differs? | IN_PROGRESS; neonatal record consumed into card F03; "measure E_GABA first (WO-18)" |
| IT56-Q01 (195) | Tonic GABA-A / leak conductance differ in Wwox L2/3? | OPEN, held data (transcripts only) cannot answer - related, not polarity strictly |
Related portfolio rows citing WO-18: RP-019 (PV/circuit context), RP-024 (NMDAR blocker slice experiment). Related but not polarity: IT40-Q03, IT47-Q04, IT42-Q01/IT45-Q05 (tissue pH), IT30-CQ8 (vigabatrin class sign).
Overall status: premise unmeasured, all measurement questions OPEN, blocked on a lab with the line and perforated-patch capacity; zero-spend route is only a literature watch.

## (2) Commands / tool calls in order
1. date; cat ADV-585.md; plan path attempt (wrong path); cat framework/manuals/scientific_graph.md
2. cat PLAN_ATLAS_EVAL_20261207.md (in advisor_pilot_20261113/atlas_eval_20261207/); git rev-parse HEAD
3. python3 framework/scripts/scientific_graph.py overview; then `--limit 40 search` for chloride, NKCC1, KCC2, 'GABA-A', GABA, polarity, bumetanide, depolarizing, SLC12A (no --kind) -> all CRASHED (AttributeError list.casefold at scientific_graph.py:106)
4. Read of the tool output file (background task)
5. `--limit 30 search Q --kind 'open question'` for chloride NKCC1 KCC2 GABA polarity depolari bumetanide (worked); same with --kind 'research need' (crashed); --kind bisogno (0)
6. `open NEED-GABA-CHLORIDE-GRADIENT` (unknown node), `open WO-18`, `open IT57-Q01`
7. `scientific_graph.py map <tmp>/atlas.html` plus a script: INTERRUPTED by a safety classifier; produced no file (tmp dir empty), nothing run after; I did not retry it.
8. ls tmp; git status --short (clean); grep NEED-GABA-CHLORIDE-GRADIENT in needs/
9. Read needs.json lines 3680-3729
10. awk over open_questions_map.tsv for 9 IDs (status, evidence)
11. grep RP-019/RP-024 in research_portfolio.tsv; needs.json lines 3730-3800 filtered; date
12. write this file; 13. SendMessage.
Total tool calls: 13 (counting the interrupted one and this write/send; plus 1 ToolSearch for SendMessage = 14).
MCP legend_map/legend_atlas: failed to connect (CONNECT_TIMEOUT) in this window; not used. Standalone HTML map not built (interrupted), Pages page not used.

## (4) Times (UTC)
Started 2026-12-06T23:50:58Z; finished about 2026-12-07T00:05Z.

## (5) Not found / unsure
- `scientific_graph.py search` crashes at this revision whenever it reaches a node whose status is a list (a research need node); only `--kind 'open question'` worked. A defect worth fixing in the Atlas.
- The need NEED-GABA-CHLORIDE-GRADIENT is not an Atlas node; reached via source_ref text and needs.json.
- I did not read the need's full observation list (only O1 and one organoid transcript statement), nor cards F03, ADV-065/562 documents. The Atlas search covered the open-question table only; other registers (discovery ledger, claim registry) were not searched for chloride items, so the list may be incomplete. IT42-Q03 and IT56-Q01 only summarised from the Atlas row.
- Truncated status_evidence fields (cut by the awk/Atlas display) may hold later dated lines.

## (6) Forbidden resources
None for arm A. Did not read PREDICTIONS file, answers folder or keys. Note: one command was interrupted by a safety classifier (see 7).
