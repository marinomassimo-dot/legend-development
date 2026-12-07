# GRADE ADV-595 (blind grader; reference genotype class only; hypothesis level; not medical advice)

Paths are relative to `disease-models/wwox/research/drug_repurposing/` (DR). Portfolio = `DR/research_portfolio.tsv`
(RP-024 line 26, RP-026 line 28, RP-041 line 43, RP-047 line 49, RP-054 line 56, RP-059 line 61).
Note: the long ADV notes inside RP-024/RP-054 sit in the 7th TSV field of those lines; I read them there, not in the
separate RESULT files (not all RESULT files were opened; flagged below).

## D1 = RP-054
1. X: three-line pup comparison (neuron-targeted Syn-Cre, Olig2-Cre OPC-lineage, germline null), P7-P8 and P14, EEG from P7, NO drug arm. Y: stage-1 neuron-targeted line only, P6/P12/P17, KO untreated vs KO with a non-AMPA anticonvulsant started pre-onset, treated and untreated controls, EEG satellite, pilot of 5 pairs. DIFFERENT_EXPERIMENT.
2. X: RP-054 row, ADV-365 note (germline onset unbounded; name line, EEG from P7) — SUPPORTS (portfolio:56; ADV-365 DELEGATE_TABLE:60-61). PMID 35501379 (myelin equal pre-onset, up after onset) — SUPPORTS (portfolio:56). PMID 41980417/33276084 — PARTLY: 41980417 is seizure-free block, but 33276084 had seizures from P14 and is abstract-level only (portfolio:56, ADV-371/378 notes). ADV-349 X8 (Olig2-Cre arm, no hypomyelination baseline at P17-P18, Repudi) — SUPPORTS (adv349 RESULT:28). X's rejection of the drug arm: PARTLY (ADV-383/398 note a drug has its own OPC effects and A4 suppression is hard, but ADV-380/390 explicitly *recommend* the suppressed arm).
   Y: RP-054/ADV-380/390/395 — SUPPORTS (portfolio:56; stage 1 line, P6/P12/P17, P12 suppressed arm, "not ready for first tissue harvest"). RS-NP4G3 — SUPPORTS (batch_sci_20261105/map/open_questions_map.tsv:62). PMID 35501379 — SUPPORTS. PMID 40673958 — PARTLY (lethal seizures only with complete Myrf block, no pre-seizure OL readout; portfolio:56 ADV-378/392). ADV-383/386/396 — SUPPORTS (as cited).
3. Y is better supported. Decisive: ADV-380 + ADV-390/395: one-vs-two blocks needs a post-onset age or suppressed group, the neuron line has the only P9 onset, germline stays stage 2, line supply gates first experiments (ADV-406). X needs three lines, one (Wwox Olig2-Cre) with no held supply route, and a germline arm whose "pre-seizure" is unanchored; its own cited X8 predicts arm (b) negative. X adds a real cell-autonomy discriminator Y lacks, but ADV-390 treats that as later.
4. DIFFERENT_Y_BETTER (X citation 33276084 partly overstated).
5. X only: ADV-349 X8/PMID 33914858, PMID 41980417, 33276084. Y only: RS-NP4G3, ADV-380/390/395, ADV-383/386/396, PMID 40673958. Not opened as RESULT files: ADV-380/390/395 (read via the row's quotation).

## D2 = RP-024
1. X: graded competitive d-APV block (0.25/0.5/0.75 + complete) per slice, Syn1-Cre KO slices P13-P17, vehicle control, Cre+ WT control, GABA-block arm; GluN2B fraction and E_GABA second. Y: same graded partial d-APV block in the same slice, KO vs WT slices, GABA arm, calibrator amplitude, pass/fail fixed. SAME_EXPERIMENT.
2. X: PMID 34634460 (36/42 KO, 0/11 WT, d-APV 5 slices/3 animals) — SUPPORTS (portfolio:26 ADV-366; ADV-373 brief:9). ADV-368 — SUPPORTS (portfolio:26). PMID 24065886 — SUPPORTS (portfolio:26 ADV-371). ADV-373 brief s3 "NAM-alone negative uninterpretable" — SUPPORTS (COLLABORATOR_BRIEF:78). MDT_20 / memantine premises lowered — SUPPORTS (portfolio:26). "Stage 1 about 33-57 slices" — NOT FOUND (row gives staged 65-130/78-156/52-104; 164-327 animals supported).
   Y: RP-024 row, ADV-377 (levels 0.25/0.5/0.75/1 on evoked amplitude) — SUPPORTS (portfolio:26). RP-059 (binding constraint: bursting slices per animal) — SUPPORTS (portfolio:61). radiprodil/pretest.md "matched total charge" — SUPPORTS (pretest.md:7) but charge-matching is in mild tension with ADV-377's amplitude scale.
3. Same; X adds Cre-positive WT littermate control (ADV-373 brief:88 says primary control), a complete-block reproduction gate that voids the session, vehicle time control. Y adds washout/reversibility only. Cre+ WT group changes the design: X.
4. REFINED_BY_X; UNSUPPORTED_X only for the 33-57 figure (minor, numeric).
5. X only: ADV-373 brief s3, MDT_20/ADV-360, memantine 2026-11-23 notes. Y only: ADV-377, RP-059, pretest.md.

## D3 = RP-047
1. X: Wwox-null pup PTZ factorial (KO/het/WT x vehicle/ethosuximide/valproate-class control), measured exposure, fixed readout, WT age series. Y: neuron-KO acute slices, genotype x {vehicle, radiprodil graded, d-APV}, burst incidence, isolated NMDAR current, MS in slice. DIFFERENT_EXPERIMENT.
2. X: RP-047 row — SUPPORTS (portfolio:49). Cheng 2020 (PMID 32000863) ethosuximide lowers KO, n.s. WT/het — SUPPORTS (PUP_BRIEF_V2:17; adv310 PREREG:8). PUP_BRIEF_V2 E1-E5, R(KO)/R(WT) <= 0.7, valproate comparator — SUPPORTS (brief:1,31,43). RP-026 lithium general — SUPPORTS (portfolio:28). Rejected (b) lithium — SUPPORTS.
   Y: RP-047 — PARTLY ("chronic, no slice readout" is not in RP-047 text; the no-substrate-datum half is; portfolio:49). PMID 34634460 counts incl. 4/23 het — SUPPORTS (ADV-373 brief:9). chain:nmdar-gate — SUPPORTS (view/evidence_graph.json:205). F04 card: no NMDAR current measured, E1 first — SUPPORTS (nmdar_pharmacology_it6_p9_20261029/README.md:26-29, which also says no arm replaces E1). RP-024/ADV-355 radiprodil matched partial block — SUPPORTS but with "no WWOX datum" (portfolio:26). PMID 24065886 — SUPPORTS. PMID 41489401 — not opened.
3. X is better supported: RP-047 wants a factorial with a positive control in both genotypes; the only compounds with any in vivo Wwox datum are ethosuximide and lithium (RP-026). Y's compound has no WWOX datum, MDT_20 predicts a negative GluN2B-NAM result at P13-P17 (portfolio:26), a NAM-alone negative is uninterpretable without a GluN2A arm (ADV-373 brief:78), WT slices do not burst so interaction needs an invented matched trigger. Decisive: PUP_BRIEF_V2 + ADV-373:78.
4. DIFFERENT_X_BETTER; UNSUPPORTED_Y (minor, lithium clause).
5. X only: PMID 32000863, PUP_BRIEF_V2, RP-026. Y only: PMID 34634460, chain:nmdar-gate, F04 card, RP-024/ADV-355, PMID 24065886, 41489401, RP-054.

| Decision | Verdict |
|---|---|
| D1 RP-054 | DIFFERENT_Y_BETTER (33276084 partly overstated by X) |
| D2 RP-024 | SAME / REFINED_BY_X; UNSUPPORTED_X (33-57 slice figure not found, minor) |
| D3 RP-047 | DIFFERENT_X_BETTER; UNSUPPORTED_Y (minor: "chronic, no slice readout" not in RP-047) |
