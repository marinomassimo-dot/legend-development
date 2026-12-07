# D1 arm A (RP-054) - reference genotype class only; not medical advice

## (1) First experiment
Stage-1 pup panel in the NEURON-TARGETED Wwox deletion line (Synapsin-Cre; onset ~P9), not the germline null. Groups: KO untreated, KO with a seizure-suppressing non-AMPA anticonvulsant started before onset, litter-matched controls (untreated and treated). Timepoints: P6 (pre-seizure), P12 (post-onset, the one-vs-two-blocks point), P17. Readout: absolute OPC-lineage counts per animal (Olig2/SOX10, PDGFRa, CC1/BCAS1, S-phase label, MBP) plus stage ratio, same animals carrying the conditional Ser9/Tyr216 GSK-3 columns. EEG satellite cohort confirms suppression. Pilot of the first 5 pairs supplies the SD. Rule: deficit at P6 = primary block; deficit at P12 that the suppressed arm removes = epilepsy-associated; both = two blocks.

## (2) Rejected
- Row's own readout (germline null, P7-P8 cross-section, anticonvulsant arm): ADV-380 says a pre-seizure cross-section alone cannot separate one from two blocks, and nothing is recorded below P14 in the germline null, so "pre-seizure" is unanchored.
- Perampanel/AMPAR block in WT pups first (ADV-383/386/396): the two routes predict opposite signs, the model is not Wwox, and it tests a drug, not the block.

## (3) Evidence
- RP-054 row, ADV-380/390/395: stage-1 design and the need for P12 plus a suppressed arm.
- RS-NP4G3: OL census before first seizure in the Synapsin-Cre line is an open question.
- PMID 35501379: myelin equals control pre-onset and rises after onset in two epilepsy models (consequence).
- PMID 40673958: Olig1-Cre Myrf block gives lethal seizures (OL-first is possible).

## (4) Against
In this line OPC keep Wwox, so any deficit is neuron-mediated, not cell-autonomous; a null at P6 is an age claim only (ADV-390). ADV-395: the brief is not ready for first tissue harvest; power (G1) and litter number (G2) are open. Kept the choice; named these limits as the pilot's job, and the germline null is stage 2.

---
## (5) Commands (in order): 6 Bash calls, 0 MCP
1. date -u; grep RP-054 in research_portfolio.tsv
2. sed -n 56p ... cut -c3000-7500; scientific_graph.py search --kind card "OPC"
3. sed row cut -c7500-10500; scientific_graph.py overview; search --help
4. scientific_graph.py search --kind "open question"/"esperimento"/"research record" "oligodendrocyte maturation seizure"; sed row cut -c10500-13500
5. mkdir + this file write (Bash)
6. date -u (finish)
Plus SendMessage to ADV.
## (6) UTC: start 2026-12-07T15:24:03Z; finish see last line below
## (7) Unsure
Did not open the pup brief, the cards or any source body; relied on the portfolio row's dated notes (second-hand). Nothing read on which Cre line is Synapsin-Cre onset beyond the row. legend_map MCP appeared available but unused. Row text beyond ~13500 characters unread.
## (8) Forbidden resources: none used.
finish: 2026-12-07T15:24:55Z
