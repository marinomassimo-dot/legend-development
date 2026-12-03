# Joint resource plan and funder decision sheet for the four collaborator briefs (ADV-406, SCI, 2026-12-03)

Hypothesis level. Mouse-line, allele-class and cell-culture questions; nothing here is medical advice; no individual-level detail; no dose, regimen, concentration or exposure figure of any compound. Source keys: RNA = the RNA brief (adv369), SLC = slice brief (adv373), ADD = its AMPAR addendum (adv382), PUP = pup-cohort brief (adv390, v1.2), MYE = myelin Stage 1 brief (adv405), S398 and S403 = the two sizing sheets, R393 = the class-line feasibility result, R405 = the myelin result; `KEY:n` is the line number in that file. Every number carries its line; **recomputed** means `receipts/recompute_totals.py` (84 rows: 78 stated numbers recomputed, 78 match, 0 differ, 6 new sums marked NEW). Anything not so marked is **inference**. Tables: `TABLE_A_RESOURCES.tsv`, `TABLE_B_SHARING.tsv`, `TABLE_C_DECISIONS.tsv`. Predictions: `PREDICTIONS_ADV406_FIXED_BEFORE_THE_TOTALS.md`. Duplicate check repeated 2026-12-03: no cross-brief resource or decision document exists.

## 0. Predictions first, and how they were scored

Two explanations for "the briefs share little": E1 their age and genotype ladders differ; E2 one brief's handling, unit or exposure rule forbids another's use. E2 predicts every rejection names a rule, not an age. Scored: (1) no pup-to-myelin tissue sharing survives: **hit** (SC1, SC2, SC3 rejected). (2) the order's "P8 pup-cohort animals" and "knockout P8 animals of Stage 1" do not exist: **hit**, see section 1. (3) 2 or 3 sharings survive, all at protocol, colony, rig or add-on level: **partly missed**, 4 survive (SC4b, SC5, SC6, SC8b); the "no animal counted twice" part held. (4) a shared colony needs a different cross: **hit** (SC5, D14). (5) stated totals recompute: **hit** (78 of 78); a brief-against-sheet naming conflict exists: **hit** (section 1). (6) null Stage 2 and the sized AMPAR arm dominate: **partly**: the null is the largest single animal item (up to 68 litters), the sized AMPAR arm is the second term of the slice stage (S403:29-32). (7) 15 to 25 decisions, more than half laboratory-owned: **half missed**: 21 decisions, 8 laboratory-owned. (8) only the order sheet and the line supply block a first experiment: **missed**: the FLAT reach (D2) also blocks the first counted myelin animal (R405:10). E1 and E2 both hold (inference): rejections SC1, SC8a and SC10 cite an age or line mismatch, SC2, SC3, SC4a, SC7, SC9 and SC11 cite a handling, unit, gate or exposure rule, and SC1, SC2 and SC8a cite both; no pair of arms with the same line, age and handling exists, so the counterexample did not occur.

## 1. Two premise corrections and two naming conflicts (read first)

- The order speaks of "the neuron-targeted line's P8, P12 and P17 animals of the pup cohort": the pup arms are **P6, P12, P17** (neuron-targeted) and **P7, P17** (null) (PUP:31, 53-60). There is no P8 pup arm.
- It speaks of "wild-type or knockout P8 animals of the myelin Stage 1": Stage 1 is **healthy wild type only**; a Wwox mutant line enters only at Stage 3, ages not fixed (MYE:7, 9, 198).
- "Stage 1" means two designs: the slice brief's 5 arm-levels (SLC:154: 65 slices, 38 animals at 11 bursting) and the addendum's three arms (ADD:55: 33 slices, 19 animals at 9 bursting). Do not add them.
- MYE:126 calls the extension to 14 per arm "Stage 2 of Section 14", but MYE:197 defines Stage 2 as P14 at 14 per arm. Same 42 animals, different age (inference: the P8 extension is a separate option, D2).

## Part A. Joint resource plan

### A.1 Per brief (full rows in `TABLE_A_RESOURCES.tsv`)

| Brief | Preparation | Totals as stated (line) | Earliest time as stated |
|---|---|---|---|
| RNA (rank 1) | human cell lines only: host 1 HEK293T, host 2 neural (SH-SY5Y preferred); minigenes M1, M2', exon 8 control, two COL4A5 controls; Gateway vector | 13 constructs, 78 preparations at two hosts (RNA:310-318), 39 at one host (inference), 26 clones, at least 160 capillary samples; optional +24, +6, +3+3 per UNDECIDED construct and host; **no animal** | none stated; the vector sequence file needs a login (RNA:153): UNCONFIRMED |
| Slice (rank 2) | neuron-targeted Syn1-Cre knockout, P13-P17, acute slices; 1.75 knockout slices per animal (SLC:95) | Stage 1 (5 arm-levels) 65 slices / 38 animals; Stages 1-3 195 / 112; full design with GABA block 286 / 164 (SLC:153-157). Addendum Stage 1: 33 / 19; sized 57 / 33; at verified share 0.68 74 / 43; 0.45 100 / 58 (S403:29-32); tiers 19, 38, 51, 82, 88 animals at the reference size and 43, 62, 121, 176, 182 with the AMPAR arms sized (S403:34). Knockout slices only: control animals are in no table (inference) | none stated. The platform's allele has 0 catalogue strains (R393:8); via the catalogue allele week 28 to 32 from ordering (R393:94), inference for this line; UNCONFIRMED if the originating laboratory supplies mice |
| Pup cohort (rank 3) | neuron-targeted P6, P12, P17 (+A4 suppressed arm, S1 satellites); null P7, P17 (+S2) | Stage 1 76 animals (40 knockouts, 36 controls), about 23 litters; Stage 2 44 animals, 53-68 litters (18 at 19.5 percent) (PUP:62, 117); A1/A2 at 12, 16, 20, 24 per arm: 92, 108, 124, 140 animals (S398:22-26). Stage 1 + 2 = 120 animals (NEW) | none stated; the 5-pair pilot is inside the 8 (S398:91); no live null strain (R393:33): UNCONFIRMED |
| Myelin Stage 1 | healthy wild-type pups, P8, three arms from the same litters | 24 counted from 8 litters + 8 sentinels = 32 (NEW), 24 litters if dosed through the dam, +8 for a second comparator; later Stage 2 42, Stage 3 168 (MYE:54, 60, 87, 197-198) | none stated; first animal waits for the order sheet, calibrated activity index and engagement floor (R405:10): UNCONFIRMED |
| Class-selective line (optional, not a brief) | Syn1-Cre bridge + two class arms | 82 animals, 328 pups, 55 litters (R393:9) | week 28-32 after ordering (R393:94; ADV-393 arithmetic) |

Programme view (NEW sums, `SUM` rows): Stage 1 of each mouse brief is 127 animals at the reference sizing (76 + 19 + 32) and 151 with the AMPAR arm sized at verified share 0.68 (76 + 43 + 32), before the null (44 animals, up to 68 litters), the later slice tiers (up to 182 animals) and the class option (82). Nothing in the four briefs gives a calendar; the only clock is R393:94.

### A.2 Where one preparation could serve more than one question (full rows in `TABLE_B_SHARING.tsv`; 13 candidates)

**Survive (4), none counts an animal in two briefs:**
- **SC4b** the same laboratory reuses antibody validation (Pdgfra, Olig2, NeuN), section protocol, scorer team and counting software across the pup and myelin briefs. Saves set-up, not animals. Risk none for animals; each brief freezes its own thresholds (PUP:145; MYE:116).
- **SC5** one colony serving slice and pup briefs (different animals). Saves one line-supply and bridging effort and one genotype and germline-Cre pipeline (R393:8, 58). Risk: the slice brief's primary control is Cre-positive wild type (SLC:60, 88); the pup brief's suggested cross (one parent flox/flox, PUP:30) gives none. A flox/+ x flox/+ cross gives 1/8 knockouts (R393:19), doubling pup Stage 1 litters from 23 to 46 (NEW). Kept only after decision D14.
- **SC6** slice animals carry a second readout: immersion-fix the remnant for the per-animal WWOX deletion check (the slice brief has none) and the stage counts. Saves one deletion check per animal and an unplanned P13-P17 count series without animals. Risk: it is not the A3 positive control (P17 only, paired, video from P4); fixing a remnant after slicing is UNCONFIRMED; exploratory, outside the pup Holm family (PUP:76, 99, 103).
- **SC8b** the same rig and the same slope definition for the myelin sentinels' AMPA-evoked response and the slice brief's g (MYE:18; ADD:5, 14). Risk: E (between pups, against vehicle) and g (within slice) are different fractions; do not pool.

**Rejected (9), with the rejecting observation:**
- **SC1** pup tissue arms as myelin Stage 1 animals: no P8 arm (PUP:31); Stage 1 is wild type and drug-exposed (MYE:7, 41).
- **SC2** spare non-knockout pup littermates as Stage 1 pups, or shared litters: not wild type (PUP:47, 214); dosing in a litter that holds untreated A1-A3 animals breaks identical handling and video (PUP:103; MYE:43, 60).
- **SC3** A4 using the test compound class: the pup brief excludes classes with a known direct action on oligodendrocyte maturation (PUP:64, 169), which is Stage 1's question. *Ordering finding kept:* choose the A4 compound after Stage 1 is read.
- **SC4a** shared threshold-calibration pups: both briefs require pups of the study's own cross (PUP:145, 177; MYE:116).
- **SC7** slice animals as pup tissue animals or A3: slicing, 30 min recovery at 35 C and 60 min at room temperature (SLC:86), against PUP:97, 105 (time-to-freeze, interleaved order, +/-2 h).
- **SC8a** myelin sentinel slices as the slice AMPAR block-curve pilot: P8 against P13-P17, in vivo exposed, the class may not wash out (MYE:89).
- **SC9** RNA host cells also carrying the protein follow-on, ungated: the brief releases it only after NORMAL in both hosts with controls passed (RNA:264), and the protein arm needs a WWOX-null host not verified (RNA:103). The gated form in RNA:129 saves nothing new.
- **SC10** mouse tissue for the RNA brief: c.410G>A is a human variant; the mouse lines delete exon 1 (RNA:11; PUP:206).
- **SC11** pup video-EEG satellites as slice animals: satellites are never used for tissue (PUP:105).

## Part B. One decision sheet (21 decisions, de-duplicated; full rows in `TABLE_C_DECISIONS.tsv`)

| Who decides | Decisions (cost) |
|---|---|
| **Funder** (11) | D1 order sheet of Stage 1 (compound, comparator, background; 0 animals). D2 reach of FLAT: 24 animals / 8 litters, or 42 / 14 litters, or margin 26 percent (MYE:125, 211). D3 how far to buy ABSENT: 76 / 92 / 108 / 124 / 140 animals and 23 / 28 / 32 / 37 / 42 litters at 8 / 12 / 16 / 20 / 24 per arm (S398:22-26). D4 margin: n 9, 18, 32 per arm at 1.5, 1.0, 0.75 SD. D5 A4 decision or exploratory: 16 animals inside the 76, 5 litters per pup (10 shared with A2), 9-10 if the dam is dosed. D6 block-table rows: full table unreachable; rows 3 and 5 at 20-24 per cell. D7 run the null: 44 animals, 18-68 litters. D8 slice cap and its unit: 43 to 182 animals by tier. D9 verified-block floor after the pilot (9 to 12 curve slices + 3 vehicle). D10 whether the AMPAR arm outranks the subunit arms. D13 RNA scope: 78 or 39 preparations, optional +24 / +6 |
| **Brief owner or ADV** (2) | D12 class-selective optional stage (82 animals, 328 pups, 55 litters). D14 the colony cross (1/4: 23 litters, or 1/8: 46) |
| **Laboratory** (8) | D11 floxed-line source (R393:94); L1 q0 and the silent cut; L2 window, last step or plateau, slices per animal (14-26 animals against 24-45); L3 native-fraction cut-offs (SD up to 15.6, 13.1, 10.7 at 18 cells); L4 A4 route and class; L5 pup video, EEG, CC1 floor, deletion threshold; L6 myelin index, engagement floor, route, window; L7 RNA host 2, pair V2 or V1, platform |

**What blocks which first experiment.** RNA host 1 round 1: only L7 (the vector sequence read comes first); D13 blocks the release, not the round. Slice platform gate (time control + complete block): D11, then D8; the AMPAR arm also waits for D9. Pup A1/A2 pilot (5 pairs, no extra animal): D11 and L5; D3 and D4 only size beyond 8 per arm; D7 and D5 do not block it. Myelin first counted animal: D1, D2 and L6 (index, engagement floor). D11 therefore gates three of the four briefs at once.

## Limits

Counts are the briefs' own planning values (7 pups per litter, 1.75 slices per animal, 0.857 bursting); no variance was measured; all costs are animals, slices, litters or preparations, never money or calendar, except the one ADV-393 clock. The slice totals exclude control animals. SC5's 1/8 cross and 46 litters, SC6's feasibility and the 39-preparation single-host plan are inferences. No outside contact; the originating laboratory's supply of the platform allele was not asked.
