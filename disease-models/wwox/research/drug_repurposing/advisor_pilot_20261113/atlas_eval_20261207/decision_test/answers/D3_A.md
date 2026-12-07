# D3_A (ADV-595, RP-047, arm A). Reference genotype class only; not medical advice.

**(1) Experiment.** Acute cortical slices (P13-P17), layer II/III pyramidal cells, from neuron-specific Wwox-knockout mice and matched controls (heterozygote and wild-type littermates). Groups: genotype x {vehicle, radiprodil (GluN2B negative allosteric modulator, graded sub-maximal arms), d-APV positive control}. Wild-type slices get the matched burst trigger (F04). Readout fixed before the run: burst incidence per slice. Same slices: isolated NMDAR current (amplitude, decay, GluN2B share) and resting potential. Compound concentration measured by mass spectrometry in the slice tissue. Unit: animals (3 or more per arm). Timing: acute, pre-incubated, washout checked.

**(2) Rejected.** (a) Lithium/GSK3: no substrate-level phospho datum; chronic, no slice readout (RP-047 text). (b) Soticlestat/CYP46A1 in pups: needs in vivo breeding, exposure and sterol work before any contrast; no held preparation (RP-054).

**(3) Evidence.** PMID 34634460: bursting in 36/42 knockout, 4/23 het, 0/11 wild-type slices. Same paper: d-APV abolishes bursts, which return on washout (positive control). chain:nmdar-gate: three readings (gain, permissive, AMPAR-led) fit one datum. F04 card: no NMDAR current measured in any WWOX system; E1 first. RP-024/ADV-355: radiprodil is a matched partial-block arm. RP-047: the factorial needs measured concentration.

**(4) Against.** Maheshwari 2013 (PMID 24065886): NMDAR antagonists can raise bursts when PV interneurons depend on NMDAR. I added graded partial block and a GABA-block arm. The GRIN gain-of-function memantine benefit (PMID 41489401) does not transfer. No WWOX datum for radiprodil. Nobody in LEGEND holds the preparation.

---
**(5) Calls (10, in order).**
1. Bash: date; grep RP-047 row. 2. Bash: scientific_graph --help, overview. 3. Bash: rankings (failed: no SCI_CODEX snapshots); search "positive control" --kind "research portfolio"; search --kind "experimental context" (0 hits). 4. Bash: open chain:nmdar-gate; read RP-024 row. 5. Bash: search memantine --kind compound; search --kind "research strand" (0). 6. Bash: python read of evidence_graph.json nmdar-gate nodes. 7. Bash: ls drug_repurposing; read F04 card; grep 34634460. 8. Bash: write this file. 9. ToolSearch select:SendMessage. 10. SendMessage.

**(6) UTC.** Start 2026-12-07T15:27:24Z; finish: see the end of this file.

**(7) Unsure.** I did not open the 34634460 full text, only the chain nodes, so the subunit and age details rest on the card. I did not check whether radiprodil is obtainable. The positive-control choice (d-APV) is mine. rankings is unavailable here. The legend_map MCP was listed but I did not use it.

**(8) Forbidden resources.** None used. I did not open the plan, predictions or atlas_eval files.
finish 2026-12-07T15:28:02Z
