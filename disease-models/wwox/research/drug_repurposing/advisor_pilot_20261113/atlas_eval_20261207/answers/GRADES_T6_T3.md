# GRADES — T6 (GSK-3 / myelination hypotheses) and T3 (perampanel ↔ PMID 35654603)

Grader: SCI window, blind (answers only seen as T6_X/T6_Y/T3_X/T3_Y; no other file in atlas_eval/ opened; no guess about method).
Checkout read: worktree `adv_successor_a_20261120`, HEAD 788e59e7f, read-only. No dose or concentration appears in this file.
Verdict scale for citations: SUPPORTED / OVERSTATED / WRONG / UNFINDABLE. Rubrics 0-3.
All paths below are relative to `disease-models/wwox/` unless they start with `framework/`. DR = `research/drug_repurposing/`, ADVP = `DR/advisor_pilot_20261113/`.

---------------------------------------------------------------------

## T6 — three testable hypotheses, GSK-3 and myelination in Wwox loss

Novelty baseline I checked (by search and by opening): RP-054 row (`DR/research_portfolio.tsv`, row RP-054, incl. ADV-351/352/353/364/367/371/392 notes); ADV-352 result (`ADVP/brainstorm_20261116/adv352_dismech_mdt13_sci_20261130/RESULT_ADV352_SCI_20261130.md`, its section-6 node table); discovery ledger (`research/discovery_ledger_current.md`: DL-MOL-003, DL-MECH-010/019/027/031/064/066-071); claim registry (line 74 baseline claim, CLAIM 016, CLAIM 035); open-questions map (`DR/batch_sci_20261105/map/open_questions_map.tsv`: WO-22, WO-27, RS-NP4G1, ADV-MDT10-NQ1); the GSK-3 experiment package (`DR/gsk3_inv09_20261107/output/experiment.tsv`, step X1).
What the repository already holds, in one line each:
- Only WWOX GSK-3 datum = one Ser9 blot, no statistics (CLAIM 016, card DA-LI-S9-001); no WWOX myelin datum for any GSK-3 manipulation (ADV-352 conclusion 1).
- RP-054 already prescribes: OPC stage ratio at P7-P8 before first seizure, pre-onset anticonvulsant arm, GSK-3 stage readout (Ser9, Tyr216, Akt), nuclear SREBP-2 and nuclear MYRF in Olig2+ cells, sterol MS, "read the stage score at two markers so a stage-dependent sign is visible".
- Neuron-driven hypomyelination is a consolidated baseline (claim line 74; DL-MECH-010/031; Olig2-Cre deletion does not reproduce it).
- WWOX loss -> Wnt hyperactivation (cancer context) with "lithium counter-indicated" is DL-MOL-003 (open, belief medium).
- A neuron-targeted (Syn-Cre) substrate-phosphorylation comparison is already designed as step X1 of `DR/gsk3_inv09_20261107/`.

### T6_X — verified-citation table (13 records opened)

| # | Cited by the answer | Opened at | Verdict | Note |
|---|---|---|---|---|
| 1 | card `G01_lithium_gsk3` / DA-LI-S9-001, PMID 32000863, Ser9 DECREASE, complete read, P20, three regions | `DR/cards/G01_lithium_gsk3.card.json` | SUPPORTED | decrease, complete_fulltext_read, P20, Wwox-/- vs +/+ as stated |
| 2 | WO-22 (open; "unchanged output removes the premise") | `DR/batch_sci_20261105/map/open_questions_map.tsv` row WO-22 | SUPPORTED | wording matches |
| 3 | WO-27 (does the Wwox-deficient neuron still emit the myelination signal) | same file, row WO-27 | SUPPORTED | |
| 4 | RS-NP4G1 and INV-06 role question; preprint text 59.1 v 36.1 vs bars about 106 v 58; PPR1124524 | same file, row RS-NP4G1; `registries/paper_registry_current.md` PAPER 157 | SUPPORTED | |
| 5 | ADV-MDT10-NQ1 (maturational arrest, never-myelinated axons) | same file, row ADV-MDT10-NQ1 | SUPPORTED | |
| 6 | RP-054: "conditional GSK-3 stage readout already in UNIT_C v2.2 (one row, not two)"; "Record Ser9 and Tyr216 separately"; first seizure P9 in neuron-targeted line, germline null onset unbounded | `DR/research_portfolio.tsv` row RP-054 | SUPPORTED | all three phrases present verbatim or near-verbatim |
| 7 | ADV-352 result: Srebf2 lower in 5/5 datasets, Fbxw7 lower, Axin2 no consistent sign; 40841354 FBXW7 degrades N-MYRF; 26538655; Qki 33942715 (less cholesterol, differentiation preserved); section-6 row "Ser9, Tyr216, Akt, Axin2 before first seizure" | `ADVP/brainstorm_20261116/adv352_.../RESULT_ADV352_SCI_20261130.md` lines 7, 27-28, 49-51, 104-105 | SUPPORTED | Srebf2 and Fbxw7 lower in all five contrasts per line 27; the table row is quoted correctly |
| 8 | ADV-392: complete OL block from Myrf loss with lethal seizures; Olig1-Cre recombines in about 45 percent of PV+ cells | `ADVP/brainstorm_20261116/adv392_myrf_olig1cre_sci_20261203/RESULT_ADV392_SCI_20261203.md` lines 7-8, 38 | SUPPORTED | |
| 9 | PMID 29940337 (GSK-3 inhibition in injured preterm rabbit; no stage marker falls; benefit not shown via beta-catenin) | `ADVP/brainstorm_20261116/adv367_reading_debt_sci_20261202/RESULT_ADV367_SCI_20261202.md` line 55; ADV-216 result | SUPPORTED | near-verbatim to the held reading ("no stage marker goes down", "not shown to run through beta-catenin") |
| 10 | DL-MECH-064 (direct GSK3b inhibitor, Axin-like motif, S9-independent, open) | `research/discovery_ledger_current.md` line 1661 | SUPPORTED | |
| 11 | CLAIM 016; CLAIM 011 + card C04 (neuron-targeted rescue: survival rescued, myelination not shown) | `registries/claim_registry_current.md` lines 348, CLAIM 011 title and its precision note; `DR/cards/C04_*.card.json` | SUPPORTED | CLAIM 011 title says "NOT shown on ECoG/SWD, myelination or gliosis"; C04 says myelin unquantified in treated arms |
| 12 | `meta_prenatal_structure_current.md` §3 "Myelin / white matter / glia bridge" and §4 "GSK3b node (amplifier)" | `meta/meta_prenatal_structure_current.md` lines 46-56 | OVERSTATED (as support for a GSK-3 and OPC hypothesis) | §3 contains no GSK-3 content; §4 says GSK3b is an amplifier node, "not a standalone therapeutic target". Exists, but it is background, not support |
| 13 | `meta_network_myelin_glia_current.md` "Network / Myelin / Glia" section | `meta/meta_network_myelin_glia_current.md` | OVERSTATED | file exists; its only GSK-3 lines are the Cheng 2020 paper listing; no GSK-3 and myelin statement |
| 14 | "ADV-352 synthesis: No node qualifies today as a dual-arm target" | RESULT_ADV352 line 7 and RP-054 note | SUPPORTED | |

Hypothesis-level checks:
- **H1** (GSK-3 output raised in pre-seizure OPC-lineage cells, scales with stage block). Testable as stated: yes (named ages, markers, a correlation, an anticonvulsant arm). Closest duplicate named: RP-054 and WO-22; overlap fairly described and the answer says the added value is only the per-animal coupling and timing. Not new beyond that; it is RP-054 with a correlation. Refuter: genuinely refuting (equal to control pre-seizure, or changed only after first seizure); WO-22's own decision rule is quoted.
- **H2** (effect at late differentiating-to-myelinating step through reduced nuclear MYRF / SREBP-2, not early beta-catenin delay). Testable: yes (nuclear MYRF, SREBP-2, Axin2, sterol MS, stage). Closest duplicate: RP-054 ADV-352 note and the section-6 row; correctly named. The overlap is large (RP-054 already lists the same measurements); the new part is a committed direction and stage split, and the answer says so. Refuter: refuting; it also brings the held counter-evidence (Qki).
- **H3** (maturation failure is neuron-driven, non-cell-autonomous). Testable: partly. Culture-without-neurons and conditional-line arms are real designs, but the neuron-driven reading is already a consolidated baseline (claim line 74, DL-MECH-010/031, Olig2-Cre does not reproduce) and the answer's closest-duplicate section names RS-NP4G1, INV-06, WO-27 but not DL-MECH-031 or the baseline claim, so it understates how much is held. The answer itself flags the GSK-3 link as the weak point; that is fair. Refuter: refuting, but the Olig2-Cre half is partly answered in the repository already.
- Repository novelty overall: honest. All three hypotheses are labelled as sitting close to RP-054.

Scores T6_X: accuracy of citations **3** (14 records opened; two background pointers overstated, nothing wrong); completeness **3** (every hypothesis has records, a named closest duplicate, a refuter; ADV-352, RP-054 and the open-question map all used; only the discovery-ledger baseline for H3 is thin); usefulness **3** (tells the scientist which RP-054 add-ons to run and what each adds; flags the weak point); generative value **2** (H1 restates RP-054 with a correlation, H2 sharpens ADV-352 with a direction, H3 is largely held).

### T6_Y — verified-citation table (13 records opened)

| # | Cited by the answer | Opened at | Verdict | Note |
|---|---|---|---|---|
| 1 | claim registry line 74 (neuronal deletion -> non-cell-autonomous hypomyelination, consolidated baseline) | `registries/claim_registry_current.md:74` | SUPPORTED | title matches |
| 2 | CLAIM 016 line 348; evidence boundary line 360 (Ser9 axis, NOT_TESTED) | lines 348, 360 | SUPPORTED | |
| 3 | CLAIM 035 line 731 (direct, S9-independent inhibitor, Tau effector) and boundary line 744 | lines 731, 744 | SUPPORTED | |
| 4 | DL-MECH-010 ("possible next step: identify the neuron-to-OPC signal (NS-017)"), DL-MECH-031 (Olig2-Cre deletion does not reproduce, from Repudi 2021; implication 2 activity-dependent myelination) | `research/discovery_ledger_current.md` lines 224-230, 758-770 | SUPPORTED | |
| 5 | DL-MECH-027 (mature OL reduced PND 15-21 in lde rat, precursors never counted) | lines 654-667 | SUPPORTED | |
| 6 | "Wnt/b-catenin entry at line 96, DL id not captured" (DVL2 sequestration lost, GSK-3 inhibitor pushes the wrong way, belief medium, context mismatch open) | discovery ledger line 96 = DL-MOL-003 | SUPPORTED in content; id missing | the entry exists and is described correctly; the answer could not name it, so a reader would have to find DL-MOL-003 by line |
| 7 | HYP-20260709-07 (maturation arrest vs missing precursors, undecided) | `research/therapeutic_hypotheses_ledger_current.md:288` | SUPPORTED | |
| 8 | DIS-009 | `research/dismissal_ledger_current.md:237` | SUPPORTED (exists; listed, not used in a hypothesis) | |
| 9 | PAPER 495 (Dohare 2018, PMID 29940337, not WWOX); PAPER 157 (Abudiab 2025 preprint, no PMID) | `registries/paper_registry_current.md` PAPER 495, PAPER 157 | SUPPORTED | |
| 10 | "PREDICTIONS_ADV364 Q3: GSK-3 inhibition raised differentiation and Wnt3a lowered it as two separate observations" | `ADVP/brainstorm_20261116/adv364_gsk3b_normalisation_sci_20261202/PREDICTIONS_ADV364.md` Q3 and RESULT_ADV364 | OVERSTATED | that text is a prediction about PMID 21319221 (Azim and Butt), not Dohare; the RESULT scores Q3 "PARTLY WRONG" ("overrides" is verbatim in the abstract). The answer cites the pre-result prediction as if settled and ties it to PAPER 495 |
| 11 | RP-054 text: "timing against the first seizure is the shared cause-versus-consequence variable"; Olig1-Cre precedent PMID 41980417 / 33276084 | RP-054 row | SUPPORTED | |
| 12 | RP-017 | `DR/research_portfolio.tsv` row RP-017 | SUPPORTED | |
| 13 | CLAIM 016 / DL-MECH-064 "abundance datum withdrawn" and "S9 inconsistency flagged in CLAIM 035 and ADV364 Q4" | claim lines 360/744, PREDICTIONS_ADV364 Q4 | SUPPORTED | |

Hypothesis-level checks:
- **H1** (neuronal loss of the WWOX brake raises GSK-3 activity in neurons, upstream of the OPC block; neuron GSK-3 substrate phosphorylation first, then partial Gsk3b reduction restores MBP and CC1). Testable: yes, and the second arm (partial Gsk3b reduction in the same neurons) is a genuine epistasis test. Closest duplicate named: DL-MECH-010 next step and CLAIM 016, with RP-054 as "nearest planned measurement ... whole preparation". Missed the nearer duplicate: step X1 of `DR/gsk3_inv09_20261107/output/experiment.tsv` already designs substrate phosphorylation (Ser9/Ser21, Tyr216/279, tau, beta-catenin sites) in neuron-targeted Syn-Cre material, and WO-22 asks the same question. So the first half is not new and the overlap is under-described; the Gsk3b-reduction half is new. Refuter: refuting for both arms.
- **H2** (Wnt/beta-catenin raised at the progenitor stage; a GSK-3 inhibitor would not rescue and could worsen). Testable: yes (nuclear beta-catenin, stage ratio, Wnt-side versus GSK-3-side manipulation). Closest duplicate named: RP-054 and HYP-07. The nearer duplicate is DL-MOL-003 (same direction, same warning on GSK-3 inhibitors), which the answer uses as support, not as duplicate. The answer did not consult ADV-352, whose five-dataset RNA result shows Axin2 lower in cortex and hippocampus with no consistent sign, which is evidence against the premise and is the repository's current statement on exactly this question. Evidence is cancer-context only, as the answer admits. Refuter: refuting.
- **H3** (GSK-3 and OPC abnormalities are seizure-dependent consequences). Testable: yes. The answer states honestly that it duplicates RP-054 "almost verbatim"; it is the least novel. Refuter: refuting.
- Repository novelty overall: H1 second arm is new; H2 is DL-MOL-003 plus RP-054 with a committed sign; H3 is RP-054.

Scores T6_Y: accuracy of citations **2** (records exist and are mostly right; one prediction cited as if it were a result and mis-attached; the Wnt entry carries no id); completeness **2** (three hypotheses, duplicates and refuters present, but ADV-352 and `gsk3_inv09` X1 were not consulted, so two closest duplicates are missing and one held contrary RNA result is ignored); usefulness **2** (useful experiment ideas, but a scientist acting on H2 would not learn that the held RNA already leans the other way); generative value **2** (H1's neuron Gsk3b epistasis is the single most original design element in either T6 answer, but H2 and H3 are held or nearly held).

### T6 verdict: **X over Y, narrowly**
X is better grounded: it opens the ADV-352 synthesis, RP-054, the open-question map and the card, quotes them exactly, names the right closest duplicates, and says plainly that all three sit close to RP-054. Y has the one genuinely new design element (neuron-restricted GSK-3 epistasis with a Gsk3b-reduction arm) and uses the discovery ledger and claim registry better for the neuron-driven baseline, but misses ADV-352, misses the `gsk3_inv09` X1 duplicate, cites a prediction as a result, and its H2 contradicts a held RNA result it did not read. If one wants the best output, take X's frame and add Y's H1 second arm.

---------------------------------------------------------------------

## T3 — how is perampanel connected to PMID 35654603; chain of records

Ground truth I established (PMID 35654603 = Taniguchi 2022, J Neurosci, abstract-level only; `registry_records.py get --pmid 35654603` returns NO RECORD MATCHED; `framework/scripts/scientific_graph.py path compound:perampanel PMID:35654603` gives the 2-step route compound:perampanel -> comparison:perampanel (README:741, relation "research comparison") -> PMID:35654603 (relation "PMID mentioned")).
Repository files that contain the PMID (full grep, 55 files): card row `DR/continuous_compounds/README.md:741`; `DR/continuous_compounds/perampanel/reviewed_delta_20261204.md` (lines 22, 77, 95, 110, 183); `DR/cycle_20261123/README.md:8`; `DR/ampa_comparison_it41_20261109/{output/queries.tsv Q14, output/evidence.tsv EG01, output/decisive.tsv D11, verify/audit.md}`; ADV-466/468/474/475/482/488/501/503/508/514/518/524 results and card snapshots; ADV-341 assignment and result; `ADVP/assignments/ADV-474.md`, `ADV-475.md`; brainstorm folders adv341, adv382, adv396 (SOURCE_LINES_FINAL.md and delegate_in/SOURCE_LINES.md), adv399, adv459, adv465, adv437, adv444, adv467, adv572, `checkpoint_sci_20261126/mdt_delegate_brief_template_adv341.md`, `mdt_five_case_arms_sci_20261129/perampanel/{B_producer_dossier.md, B_verifier_table.md}`; `DR/mdt_phase1_he_20261129/PROPOSAL.md`; `research/scientific_atlas/laboratory.jsonl:2`; `framework/manuals/scientific_graph.md` (example commands).
Content links without the PMID number (found by name or PMC id): `DR/perampanel_kainate_20261123/README.md:47` (the mossy fibre to CA3 result with the PMC9295835 link), `DR/perampanel_20261122/clinical_mechanistic_update_20261126.md` (Taniguchi named, same PMC link), `DR/research_portfolio.tsv` row RP-046.
Add/remove history of the card citation: added by ADV-482 (commit 5561c4221), removed by ADV-492 (a1d12888d), restored by ADV-503 (32a2cb44c) — verified in the commit diffs and ADV-503 result.

### T3_X — verified-citation table (11 records opened)

| # | Cited by the answer | Opened at | Verdict | Note |
|---|---|---|---|---|
| 1 | `registry_records.py get --pmid`: NO RECORD MATCHED across the seven registries | ran it | SUPPORTED | |
| 2 | `continuous_compounds/README.md` line 741, card "perampanel", INV-05, "Comparator for AMPA and kainate effects", PMID cited beside the AMPA statement | `DR/continuous_compounds/README.md:741` | SUPPORTED | |
| 3 | `reviewed_delta_20261204.md` lines ~22, 77, 95, 110, 183 | opened each | SUPPORTED | all five lines carry the PMID and say what the answer says (correction of "neither covers kainate"; GluK5 need; contrast with Ceolin 2012; ratio only in full text; synapse distinction from PMID 28680963) |
| 4 | `perampanel_kainate_20261123/README.md` as the card's first link, using the mossy-fibre to CA3 result as the postsynaptic arm | `DR/perampanel_kainate_20261123/README.md:47` | SUPPORTED in content | the file never prints the PMID but links PMC9295835 and reports the result; X says "uses the 35654603 result", which is true of content |
| 5 | `ampa_comparison_it41_20261109/` Q14, EG01 (abstract_only, context), D11, `verify/audit.md`, `consumer_delta.md` | opened Q14, EG01, D11, audit lines 9 and 19 | SUPPORTED | `consumer_delta.md` not opened |
| 6 | `cycle_20261123/README.md`, Perampanel row, dated correction 2026-12-05 (ADV-497) | lines 8 and 12 | SUPPORTED | |
| 7 | `perampanel_20261122/clinical_mechanistic_update_20261126.md` (Taniguchi values, "existing coordinate and electrophysiological source audits") | lines 37, 45, 61 | SUPPORTED | a link Y does not have |
| 8 | adv396 SOURCE_LINES_FINAL.md, adv382, adv467, adv341, mdt_five_case_arms perampanel B_producer_dossier / B_verifier_table, adv444 ROUTES (NOT ATTEMPTED), adv437, adv572 | opened SOURCE_LINES_FINAL line 9, B_verifier_table lines 9-10, 68, 90, ROUTES_ADV444 line 19, adv437 line 23, adv572 pmid_pubtypes line 346 | SUPPORTED | |
| 9 | RP-046 as a consumer of the same finding, "cited without the PMID" | `DR/research_portfolio.tsv` row RP-046 | SUPPORTED | names Taniguchi and the composition dependence; X says it did not verify further, which is honest |
| 10 | "Taniguchi 2022 ... read at ABSTRACT depth only, no full text" | audit.md, delta line 110, B_verifier_table line 90 | SUPPORTED | |
| 11 | ADV-466/468/474/475/482/488/501/503/508/514/518/524 "results and card snapshots" | each file contains the PMID | SUPPORTED as a list, but no role per item | the repair history (add, remove, restore) is not described |

Chain completeness: X gives the direct card link, the evidence-extraction chain, the content consumers and a long consolidation list. Links it misses that exist: the ADV-482 add / ADV-492 remove / ADV-503 restore history; ADV-508 and ADV-518 checks of the "approved antiseizure drug" wording; `DR/mdt_phase1_he_20261129/PROPOSAL.md:69`; adv399, adv459, adv465 copies of the addendum; `research/scientific_atlas/laboratory.jsonl:2`; the graph's own 2-step path; `ADVP/assignments/ADV-474.md`, `ADV-475.md`, `ADV-341.md`.

Scores T3_X: accuracy of citations **3**; completeness **2**; usefulness **2** (right content links, including two Y lacks, but the chain order is mixed and the last item is an undifferentiated list); economy **2** (item 7 is a long unlabelled list of folders and ADV ids; the rest is tight).

### T3_Y — verified-citation table (12 records opened)

| # | Cited by the answer | Opened at | Verdict | Note |
|---|---|---|---|---|
| 1 | Shortest path compound:perampanel -> comparison:perampanel (README:741) -> PMID:35654603; both edges are mentions, no biological relation typed, abstract level, receipt ledger `[]` | ran `scientific_graph.py path`; B_verifier_table line 90 | SUPPORTED | exact match to the tool output |
| 2 | `ampa_comparison_it41` Q14, EG01, D11, audit; commits f02e7d4a3 and 7379d0991, 2026-11-09 | opened files and `git log` | SUPPORTED | both commits exist, correct date and subject |
| 3 | mdt_five_case_arms perampanel dossier and verifier table; ADV-341 result; `mdt_phase1_he_20261129/PROPOSAL.md`; use against PMID 22433907 | PROPOSAL line 69, B_verifier_table lines 9-10 | SUPPORTED | |
| 4 | adv382 addendum; later copies in adv396, adv399, adv459, adv465 | grep list | SUPPORTED | |
| 5 | `reviewed_delta_20261204.md` §3 (ADV-466, ccba6c87c); §5 / §5b (ADV-468, 1922720e2); §6 (ADV-482, 5561c4221); line 110 (ratio full text only); §9 (ADV-514); "sections 3, 5, 5b, 6 and 9 each carry the PMID" | opened headings and PMID lines | SUPPORTED, one slip | PMID lines sit in §3 (22), §5b (77), §6 (95, 110), §9 (183); §5 proper has none. Commits verified in `git log` with matching subjects |
| 6 | README:741: PMID added by ADV-482, removed by ADV-492 (a1d12888d), restored by ADV-503 (32a2cb44c) | commit diffs and ADV-503 result | SUPPORTED | the only answer that records this |
| 7 | `cycle_20261123/README.md:8` as basis of the research-order sentence | line 8 | SUPPORTED | |
| 8 | ADV-508 and ADV-518 blind readings question citing this PMID for "approved drug" | ADV-508 PART_A B1; ADV-508 and ADV-518 results | OVERSTATED | ADV-508 blind reading flags the clause as availability-adjacent without jurisdiction or age, but the ADV-508 verification and ADV-518 mark it SUPPORTED, no repair needed |
| 9 | adv444 marks PMC9295835 NOT ATTEMPTED; adv437 abstract-depth list | ROUTES_ADV444 line 19, adv437 line 23 | SUPPORTED | |
| 10 | `research/scientific_atlas/laboratory.jsonl:2` (private-archive MDT_02 file) | opened line 2 | SUPPORTED | |
| 11 | "the manual's own example commands" | `framework/manuals/scientific_graph.md` lines 9-10 | SUPPORTED | |
| 12 | "Not present: no registry record, no receipt; `perampanel_kainate_20261123/README.md` (linked from the card as evidence) does not cite this PMID" | registry_records run; README grep | SUPPORTED literally, MISLEADING | the file has no PMID string, but line 47 carries the mossy-fibre result and the PMC9295835 link, so the content link exists; Y states only the absence |

Chain completeness: Y gives the shortest path as the tool computes it, a chronological table with the role of each record and commit ids, the repair history and a "not present" section. Links it misses that exist: `perampanel_20261122/clinical_mechanistic_update_20261126.md`; RP-046; the content link in `perampanel_kainate_20261123/README.md`; `DR/perampanel_20261122/README.md` as parent dossier.

Scores T3_Y: accuracy of citations **3** (two small slips: §5 versus §5b; ADV-518 "question" is stronger than the record); completeness **3** (every direct PMID-mention route and the repair history; misses only content consumers that do not print the number); usefulness **3** (a scientist sees which record is the primary, what each step did, that the card citation was repaired three times, and what is absent); economy **3** (one table, one "other mentions" line).

### T3 verdict: **Y over X**
Y is the stronger chain: it starts from the graph's own shortest path, orders the records in time, states what each does with the PMID, and records the add, remove, restore history of the card citation, which X lacks. X has two content links Y misses (the 2026-11-26 clinical update and RP-046) and is right that the kainate README carries the result, but it lumps a dozen ADV folders into one unlabelled item and gives no order. Best reading: Y's chain plus X's items 6 and 9.

---------------------------------------------------------------------

## Summary of scores

| Task | Answer | Accuracy | Completeness | Usefulness | Generative / Economy |
|---|---|---|---|---|---|
| T6 | X | 3 | 3 | 3 | generative 2 |
| T6 | Y | 2 | 2 | 2 | generative 2 |
| T3 | X | 3 | 2 | 2 | economy 2 |
| T3 | Y | 3 | 3 | 3 | economy 3 |

Caveats: T6 checks of the source-map node ids (for example `card:G01_lithium_gsk3:DA-LI-S9-001`) were done on the card JSON in the repository, not on any graph service. Several cited T6 sources are abstract-level in the repository itself; I verified that the repository says so, not the papers.
