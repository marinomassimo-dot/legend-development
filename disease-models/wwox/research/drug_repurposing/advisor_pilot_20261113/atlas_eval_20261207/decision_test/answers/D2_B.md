# D2_B — ADV-595, RP-024, arm B (no Atlas). Reference genotype class only; hypothesis level; not medical advice.

## (1) Experiment to run first (about 245 words for items 1-4)
Competitive-antagonist (d-APV class) graded-block panel, Stage 1 (graded NMDAR block), in the one platform that exists: neuron-targeted Syn1-Cre Wwox-deleted mouse, acute neocortical slices, P13-P17, layer II/III, recorded per slice.
Groups: vehicle time control; complete block (must reproduce burst abolition, else the session is discarded); partial block titrated to a measured 0.25, 0.5 and 0.75 of the complete-block delayed field amplitude, in the same slice. Cre-positive wild-type slices as control. A GABA-A+B block arm repeated in separate slices.
Readout: per-slice burst rate and silent fraction (uniform slowing versus silent slices), delayed evoked field amplitude. Decision rules fixed before data. Whole-cell native GluN2B-NAM fraction (pyramidal versus PV/SST) and gramicidin E_GABA come second, on the same animals.

## (2) Rejected
- Pore blocker (ketamine, memantine): use-dependent, so the block fraction depends on burst activity and cannot be matched across arms. Memantine's non-burst rationales were lowered (RP-024 notes of 2026-11-23). No ketamine datum in any WWOX system.
- GluN2B NAM (radiprodil): no Wwox datum. The external MDT_20 model implies P13-P17 is the wrong age for a GluN2B NAM. A null result would be uninformative. Slow dissociation allows one slice per arm.

## (3) Evidence
- PMID 34634460 (Breton 2021): bursts in 36/42 KO slices from 24 mice, 0/11 WT; the competitive antagonist abolished them (5 slices, 3 animals).
- RP-024 ADV-368: the printed numbers do not choose between graded and threshold mapping, so graded block is the discriminating design.
- PMID 24065886 (Maheshwari 2013): the direction of the NMDAR-antagonist effect depends on whether interneurons carry the NMDAR dependence, hence the GABA-block arm.
- ADV-373 brief, section 3: a negative NAM-alone result cannot be interpreted.

## (4) Against
- d-APV alone already abolishes the bursts, so it adds no subunit information. I kept it first because it is the platform check and the matched-comparator baseline for the other arms.
- The only datum is one laboratory, 5 slices.
- Cost is large: about 33-57 slices for Stage 1 of the AMPAR-arm design; the full design is 164-327 animals. I kept a staged design.

---
## (5) Commands and tool calls, in order (11 total)
1. Bash: date; grep RP-024 row in research_portfolio.tsv (cut to 3000 chars)
2. Bash: same row, chars 3000-9000; ls drug_repurposing/
3. Bash: same row, chars 9000-14000; ls | grep adv373; find *BRIEF*
4. Bash: ls cards | grep radiprodil/ketamine/memantine/apv (empty)
5. Bash: head of COLLABORATOR_BRIEF_WWOX_P13_P17_SLICE_PANEL.md (adv373 folder)
6. Bash: grep headings of the same brief
7. Bash: sed sections 0-1 and 3 of the brief
8. Bash: sed section 13 of the brief; grep -rIl radiprodil in cards and catalog (empty)
9. Bash: date; ls answers/
10. Write: this file
11. ToolSearch + SendMessage (below)
## (6) UTC
Start 2026-12-07T15:27:04Z. Second logged stamp 15:27:31Z. Finish: when this file was written, no later than about 15:35Z. The clock stamps are as logged.
## (7) Not found or unsure
No radiprodil, ketamine or memantine card found (the card-name grep was empty). I did not read the memantine dossiers or the radiprodil continuous record #216, and I did not verify the MDT_20 age claim in its source. I relied on the portfolio row and the brief.
## (8) Forbidden resources
None used. The Atlas, scientific_graph, the HTML pages, the graph manual and legend_map were not used. I did not read the PLAN, PREDICTIONS or atlas_eval files, or other answers. A listing of the answers folder showed file names only (D1_A, D1_B, D2_A); I did not open any file.
