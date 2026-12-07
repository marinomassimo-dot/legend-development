# T6 arm B (no Atlas) — ADV-586, three GSK-3 / myelination hypotheses in Wwox loss

Hypothesis level only. Reference genotype class only. Not medical advice. No dose or concentration.

## (1) Answer

Records used (read in full or in part): claim_registry_current (the "Neuronal WWOX deletion induces non-cell-autonomous hypomyelination" claim, line 74, status consolidated baseline; CLAIM 016 line 348, GSK3b seizure; CLAIM 035 line 731, WWOX direct GSK3b inhibitor, S9-independent; its S9 evidence boundaries at lines 360 and 744); discovery_ledger_current (DL-MECH-010, -019, -027, -031, -064, -066/-067/-068, -070, -071, -144, and the Wnt/b-catenin entry at line 96, whose DL id I did not capture); therapeutic_hypotheses_ledger_current HYP-20260709-07; dismissal_ledger_current DIS-009; paper_registry PAPER 495 (Dohare 2018, PMID 29940337, not WWOX), PAPER 157 (Abudiab 2025 preprint, no PMID); research_portfolio.tsv RP-017 and RP-054; PREDICTIONS_ADV364 (brainstorm_20261116/adv364_gsk3b_normalisation_sci_20261202).

Context all three share: neuronal Wwox deletion reproduces the hypomyelination while oligodendrocyte-lineage deletion (Olig2-Cre) does not (DL-MECH-031, from Repudi 2021); WWOX binds GSK3b through the SDR 388-407 / L404 docking motif, S9-independently (CLAIM 035; Wang 2012, PMID 22193544); the only in-vivo Wwox-null GSK3b datum is one Ser9 blot lane per genotype with no statistics (CLAIM 016, PMID 32000863), which CLAIM 035 predicts to be a false negative for the mechanism; a held cancer-context Wnt direction says WWOX loss raises Wnt/b-catenin and that a GSK-3 inhibitor would push the wrong way (discovery ledger line 96, belief medium, context mismatch open).

### H1 — Neuronal loss of the WWOX brake raises GSK-3 activity in neurons, and that is upstream of the OPC maturation block
Statement: in a neuron-restricted Wwox deletion, GSK-3 substrate phosphorylation (a Tau or other substrate site, not Ser9) rises in cortical and callosal neurons before myelin markers fall; partial reduction of Gsk3b in the same neurons restores MBP and mature-oligodendrocyte (CC1) counts without any change in Olig2-lineage genotype.
Supporting records: the hypomyelination claim (line 74); DL-MECH-010 and -031 (neuron is the upstream driver, oligodendrocyte-specific promoter fails); CLAIM 035 / DL-MECH-064 (physical brake, S9-independent, Tau effector); CLAIM 016 (de-repression framing; abundance datum withdrawn).
Closest statement it could duplicate: DL-MECH-010 "possible next step: identify the neuron-to-OPC signal mediated by WWOX (NS-017)" and CLAIM 016's de-repression framing; the RP-054 GSK-3 stage readout (Ser9, Tyr216, Akt) is the nearest planned measurement, but it is run in Wwox-null whole preparation, not neuron-restricted.
Refuting finding: substrate phosphorylation in neurons of the neuron-restricted deletion is unchanged from control at an age when MBP is already reduced, or Gsk3b reduction in those neurons leaves MBP and CC1 counts unchanged.

### H2 — In Wwox-null OPCs the Wnt/b-catenin readout is raised at the progenitor stage, so a GSK-3 inhibitor (b-catenin stabilising) would not rescue maturation and could worsen it
Statement: in Wwox-null pups before the first seizure, nuclear b-catenin in Olig2-positive progenitor-stage cells is higher than in controls and the progenitor to differentiating ratio is raised; GSK-3 inhibition in the same preparation does not lower that ratio, while a Wnt-pathway-side manipulation does.
Supporting records: discovery ledger line 96 (DVL2 sequestration lost, Wnt hyperactivation, direction from non-neural sources); HYP-20260709-07 (maturation arrest vs missing precursors, undecided); DL-MECH-027 (mature oligodendrocytes reduced PND 15-21 in the lde rat, precursors never counted); PAPER 495 and PREDICTIONS_ADV364 Q3 (GSK-3 inhibition raised differentiation and Wnt3a lowered it as two separate observations; sign follows cell system and stage; not WWOX).
Closest statement it could duplicate: RP-054 (OPC stage ratio at P7-P8 plus the conditional GSK-3 stage readout "sign by stage") and HYP-20260709-07. Differs only by committing to a sign and to a Wnt versus GSK-3 manipulation contrast.
Refuting finding: nuclear b-catenin in OPC-stage cells is lower than or equal to control before seizures, or GSK-3 inhibition lowers the progenitor ratio in the Wwox-null preparation.

### H3 — The GSK-3 and OPC-stage abnormalities are seizure- and activity-dependent consequences, not primary WWOX effects
Statement: the GSK-3 readout and the OPC stage ratio are normal at P7-P8 before the first seizure and become abnormal only after seizure onset; an anticonvulsant arm started before onset prevents both.
Supporting records: DL-MECH-031 implication 2 (myelination is activity-dependent; lowering seizure load may improve myelin); CLAIM 016 evidence boundary (the lithium arm is not genotype-specific, ethosuximide arm n.s.); RP-054 text ("timing against the first seizure is the shared cause-versus-consequence variable"; Olig1-Cre precedent in PMID 41980417 / 33276084 with OL loss before seizures, abstract-level only).
Closest statement it could duplicate: RP-054 almost verbatim (pre-onset anticonvulsant arm plus P7-P8 readouts). This one is the least novel.
Refuting finding: GSK-3 substrate signal or OPC stage ratio already abnormal at P7-P8 in seizure-free Wwox-null pups, and unchanged by a pre-onset anticonvulsant arm.

Note on measurement: all three need an activity readout (substrate phosphorylation), not Ser9; CLAIM 035 and PREDICTIONS_ADV364 Q4 both flag the Ser9 inconsistency.

## (2) Commands and tool calls, in order (all read-only, from the worktree adv_successor_a_20261120)
1. date -u; cat of ADV-586.md; ls of the assignments and atlas_eval_20261207 folders (the ls printed the name of the predictions file; I did not open it).
2. cat PLAN_ATLAS_EVAL_20261207.md; ls disease-models/wwox/{,registries,research,research/drug_repurposing}; grep -n registry_records framework/scripts/README.md.
3. grep -rniE "gsk-?3" over disease-models/wwox (md, tsv, yaml, json) -l, excluding corpus_seed; then grep -niE gsk-?3 in claim_registry, working_model, discovery_ledger, experiment_ledger, dismissal_ledger.
4. registry_records.py get --theme for myelin, GSK3, "GSK-3", oligodendro (timed out at 120 s and ran in the background; the output file was read through the task output; the oligodendro run did not complete before I stopped waiting).
5. grep for headings with myelin/oligodendro/OPC/GSK in the five ledgers; ls meta, therapeutics, drug_repurposing.
6. grep -rniE co-mention of GSK-3 with myelin/oligodendro/OPC over disease-models/wwox.
7. awk/grep on research_portfolio.tsv for RP-054, RP-017, RP-026 (interrupted by a safety stop before finishing; not repeated in that form).
8. grep -n "^RP-054" research_portfolio.tsv | cut -c1-1800.
9. sed reads of claim_registry lines 74-84; discovery_ledger lines 96-101, 224-232, 654-662, 758-766, 1898-1906, 1934-1942, 4190-4198; therapeutic_hypotheses_ledger 288-296; CC-20261124-ORCHESTRATOR-ADV216-CONSUMERS-01.md lines 10-30.
10. grep RP-054 | cut -c1800-4200; grep -rl UNIT_C; grep -rhoE "GSK-3 stage".
11. registry_records.py get --pmid 29415060 (head -5; a PMID I guessed, unrelated, no use); grep -A14 for PAPER 495 and PAPER 157 in paper_registry_current.md.
12. sed paper_registry 8822-8840; ls and head of PREDICTIONS_ADV364.md; sed of claim_registry lines 744 and 360.
13. This Write (bash heredoc) and the SendMessage.

## (3) Number of tool calls
12 Bash calls before this write (one interrupted, one timed out into the background), plus this writing call and one SendMessage: 14 in total. No file was edited in the repository.

## (4) Times (UTC)
Started 2026-12-06T23:52:12Z. Finished 2026-12-06T23:59:26Z.

## (5) Not found or unsure
- No held record measures GSK-3 activity, Tyr216, or a b-catenin readout in Wwox-null oligodendrocyte-lineage cells; I found none by grep, and registry_records for the oligodendro theme did not finish.
- I did not open DL id of the Wnt/b-catenin entry (line 96) beyond its body; the claim number of the hypomyelination claim at line 74 is not confirmed (a ledger text calls it CLAIM 004, another CLAIM 003).
- I did not read the UNIT_C v2.2 definition itself, only RP-054's mention of it; the RP-054 text was read to about 4,200 characters and the rest of the row was not.
- PAPER 495 and PREDICTIONS_ADV364 are non-WWOX or prediction documents; I used them only as context for direction, not as support. The Abudiab 2025 preprint (WWOX stabilises SOX10, cell-autonomous under challenge) points the other way from H1 and is not a GSK-3 record.
- Candidate hypotheses on SREBP-2/MYRF/sterols (ADV-351/352) were noticed in RP-054 and not developed.
- The ledgers are mostly in Italian; I translated on reading.

## (6) Forbidden resources
None used. I did not run or read scientific_graph (CLI), atlante/, files/wwox-atlas.html, framework/manuals/scientific_graph.md, framework/graph_curator, or call legend_map. I did not read PREDICTIONS_ATLAS_EVAL_20261207.md (its filename appeared once in an ls). I read one file from the drug_repurposing tree named PREDICTIONS_ADV364.md, which is an unrelated ADV-364 document. I did not read other files in the answers or keys folders.
