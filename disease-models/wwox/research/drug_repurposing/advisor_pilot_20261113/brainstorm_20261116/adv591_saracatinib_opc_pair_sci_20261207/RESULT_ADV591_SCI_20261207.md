# ADV-591: the saracatinib OPC pair (43130847 with 41364203), one held comparator (SCI, 2026-12-07)

Hypothesis level. **Depth: ABSTRACT ONLY for both papers; no panel, figure, n or number below the abstract was seen.** Nothing here is medical advice. No individual-level detail. No dose, concentration or exposure figure is carried (the abstracts print some; the delegate input has them masked).

**Header.** Outcome: CHECKED (both papers resolved by PMID, DOI and PMC id; access routes tried; abstract statements tested against fixed predictions and a blind reader); CONFIRMED (the abstract-level statements of ADV-350 and ADV-590 stand; ADV-590's "progenitors up after seizures" is an inference, as it said); CHANGED (three corrections below: the pair measures no seizure-versus-control OPC stage change in its abstracts; the two papers assign two different mechanisms to one compound; the held Src-family/Fyn picture is two-directional). Cost, measured by `session_model_census.py --json --dir` on this window's project folder before the closing writes: 43 turns, one model (claude-sonnet-5-5), effort high, 26 883 output tokens, 121 123 cache-creation tokens, 4 259 171 cache-read tokens, peak context 146 735; one delegate (sonnet, medium, blind source-first reader): 3 tool calls, 32 541 subagent tokens. The final figure is in the message to ADV.

## 1. Access: what was tried (a result, not a failure)

| Route | 43130847 (Neurochem Res 2026-12-03, DOI 10.1007/s11064-026-04966-6) | 41364203 (Neurochem Res 2025-12-09, DOI 10.1007/s11064-025-04621-6) |
|---|---|---|
| Europe PMC core record (2026-12-07) | abstract; isOpenAccess N, inEPMC N, no PMCID; sha256 a024c547ad9688b07d50b6e9a52bf1955dd4de60298336f9d20e2fcae2b14cf1 | abstract; same flags; sha256 0e570958037895a716b365b9627843555c987bd30bea480ecd527b2fa0e3728e (identical to the ADV-350 receipt) |
| PubMed copyright record | "under exclusive licence to Springer"; not OA | no statement; not OA |
| OpenAlex | closed, no repository copy | closed, no repository copy |
| PubMed connector full-text call | no article returned | not attempted (no PMC id) |
| Publisher article and PDF URLs | HTTP 200, 3 038 bytes, a "Client Challenge" page, identical for both; **recorded, not circumvented** | same |

Held-status (resolved before saying "not held"): PMID, DOI and title fragment of both papers were found only in ADV-350, ADV-356, ADV-590 and the 2026-10-22 sweep note; no dossier, no body read, one abstract-only receipt (41364203, FTR-20261129-41364203-03). A draft abstract-only receipt for 43130847 is handed back, **not recorded**, in `receipts/FTR-20261207-43130847-01.DRAFT_NOT_RECORDED.json` (the integrator records receipts in event order; the abstract JSON is persisted under `files/fulltext/`).

Same group: PubMed lists Luo X (corresponding), Wu W, Yu B, Zhao J, Min J and Gu X on both papers, Department of Neurology, Second Affiliated Hospital of Nanchang University. **One lineage, not two independent confirmations.** PubMed MeSH (indexing, not the abstract text) lists Male for both; strains differ in the indexing (ICR for the 43130847 cultures; C57BL/6 for 41364203).

## 2. Statements (mine first, then the blind reader; both from the abstracts)

Predictions were fixed before reading (`PREDICTIONS_FIXED_BEFORE_READING.md`), my statements were written before the delegate was dispatched (`MY_STATEMENTS_BEFORE_DELEGATE.md`), and the delegate saw only the masked abstracts (`delegate_blind/`).

| Question | Statement from the abstracts | Stated or inferred | Delegate agrees? |
|---|---|---|---|
| Which OPC stage changes after seizures? | **No seizure-versus-control OPC-stage measurement is named in either abstract.** 43130847: impairment of OPC differentiation in TLE is background; in vivo the only named myelin readout is "myelin integrity" (marker and method not named). 41364203: model mice show myelin thinning, reduced quantity, axonal exposure (Fast Blue and EM, model versus control); MBP and PDGFRa are reported under the drug only. Stage readouts that are measured: PDGFRa down and MBP up under drug (41364203, immunofluorescence, tissue not named in that sentence); MBP about 3-fold up in culture, CNPase-high/MBP-low to MBP-high shift and more G0/G1 cells on Cenpe knockdown (43130847, cultures from neonatal mice) | Stated for drug effects; the seizure-induced stage change is background or inference | Yes (Q3) |
| Arm design | 43130847: primary OPCs from neonatal ICR mice (culture unit, n not in abstract); pilocarpine TLE mouse (strain, age, sex, n, timing of first dose: not in abstract); 7 days of treatment is stated, not carried further. 41364203: "a mouse model of epilepsy" (induction method, age, n, timing: not in abstract). Replicate unit: not in either abstract | Stated where present; the rest is NOT IN ABSTRACT, not absent from the paper | Yes (Q1, Q2) |
| Stated versus inferred | Tested as named: Cenpe knockdown and overexpression (43130847); JAG1 reversal of NOTCH1 effect (41364203; culture or animal not named). Without a test named: any Src-family step (43130847 calls the drug "a Src kinase inhibitor" in the background; 41364203 predicts targets by SwissTargetPrediction and GSEA and names no Src or Fyn); in-mouse NOTCH1 mediation; "regeneration" as a process (one time point) | Mixed, as listed | Yes (Q4, Q6) |
| Is Src-family-inhibitor reversal of a maturation block shown at animal level? | **CLAIMED WITHOUT THE SEPARATING CONTROLS NAMED.** Both abstracts claim better myelin and fewer seizures in drug-treated epileptic mice. Not named in either: a vehicle comparator for the drug effect, a drug arm in non-epileptic animals, a second Src-family inhibitor or a Src-family knockdown, a Src-family readout, independence from the fall in seizure score, first-dose timing (prevention versus reversal) | Claim, not shown at abstract depth | Yes (verdict, Q5, Q7) |
| One mechanism or two? | 41364203 assigns the effect to NOTCH1 inhibition; 43130847 to Cenpe downregulation and cell-cycle exit; neither measures the drug's Src-family target. Two mechanisms for one compound and one outcome from one group | Stated; their relation is not tested in the abstracts | My statement; delegate not asked |

Where the blind reader and I differed: only in emphasis (it adds that the comparator of the drug effect is not named at all, which I had assumed to be vehicle; and that the JAG1 setting is not named, which tightens my wording). No substantive disagreement; no statement of mine was withdrawn.

## 3. The comparator (held, full text): Knowles 2022, PMID 35501379 (ADV-367 P497; read in full, 15 figures)

Rat Wag/Rij against its Wistar parent strain (not littermates) and mouse Scn8a+/mut against wild-type littermates; the animal is the unit, n 3 to 9; callosal OPC proliferation, mature oligodendrocytes and myelin are **equal to control before onset and increased after onset** (generalised absence seizures, corpus callosum). That is the opposite sign to a "seizure-induced maturation block" and a different model class (absence, not pilocarpine status epilepticus; callosal, not hippocampal). **In what LEGEND holds, the direction of OPC-stage change after seizures depends on the model class**; the pair does not measure it, so it cannot arbitrate. ADV-379 item 1 (43077262, kainate, abstract) is a third datum, on glutamine synthetase in the lineage, not on stage.

## 4. Src-family literature (not held before today; abstract level, PubMed connector, 2026-12-07; PMID and DOI of each searched over `disease-models/`, `framework/state/`, `governance/`: 0 files except 19208690, held at partial full text)

| PMID | System | What the abstract says | Direction for the question |
|---|---|---|---|
| 15528192 | Fyn-null mouse brain | Fyn deficiency: OPC morphogenesis defects, CNS hypomyelination, lower MBP mRNA accumulation at P13 to P20 | Fyn promotes |
| 19812040 | PTPa-null mouse OPCs, CG4 cells | PTPa activates Fyn; loss inhibits differentiation; PTPa-null brain hypomyelinated | Fyn promotes |
| 22354965 | PTPa-null OPCs, CG4 | Fyn is required for p27Kip1 accumulation; loss raises proliferation, lowers cell-cycle exit, delays maturation | **Fyn promotes cell-cycle exit** |
| 12791269 | OPC cultures, FcRgamma-null mice | FcRgamma-Fyn-MBP cascade; null mice hypomyelinated | Fyn promotes |
| 11170180 | fyn-/- glial cultures | fewer oligodendroglia, fewer mature; the SFK inhibitor PP2 was toxic to both genotypes | Fyn promotes; PP2 not Fyn-specific |
| 20844127, 22437915 | rat and mouse OPC cultures | PP2 or Fyn knockdown inhibits differentiation steps (Sam68; myosin II) | Fyn promotes |
| 19208690 (held, partial full text) | rat OPCs with myelin debris | Fyn-RhoA-ROCK mediates myelin-debris inhibition of differentiation; ROCK or PKC inhibition releases it | Fyn restrains, in that context |

Reading: the Src-family evidence points both ways. A Fyn-dependent step makes cell-cycle exit and MBP rise **less** likely under Src-family inhibition, which is the opposite of the pair's claim. This is a tension, not a refutation: saracatinib may act on other targets (the pair does not identify one; ACK1 README IT11 P2.4 already records that SRC-family inhibitor effects cannot identify one kinase), at a concentration range not examined here, or in a different cell stage.

## 5. Bearing on the named rows

- **RP-055 (Src-family lever for WWOX missense).** No bearing on its question (WWOX protein stability, Tyr33 phosphorylation, exposure). Bearing on its developing-brain gap (ADV-356): abstract-level data now point both ways (drug promotes MBP in an adult epilepsy model and in neonatal OPC cultures; genetic Fyn loss impairs OPC differentiation). Saracatinib stays surveillance only; the dated line is "second paper of one group, abstract only, mechanism untested at the Src-family level, one-direction claim against a two-direction literature". It carries no WWOX datum and **none is claimed**.
- **RP-054 (OPC stage readout).** A measured template it does not give: marker names are visible (PDGFRa and MBP by immunofluorescence; CNPase, MBP and G0/G1 in culture), but no unit, n, timing or blinding is reachable. It supports a two-marker stage score; it does not supply a seizure-versus-control ratio.
- **Seizure-amplified half of P10.** Neither paper is a measured seizure-induced stage change; Knowles 2022 is, with the opposite sign in absence models. The amplified half should cite the model classes as discordant, not as one direction. Nothing here touches the Wwox-dependent half.
- **ADV-350 statement "LEGEND never studied saracatinib".** Now: studied at abstract level, two papers, one group, one lineage, still no full text and no Src-family measurement named.

## 6. What would refute the link, and what would move it

Refuting "Src-family inhibition releases an OPC maturation block": a second, structurally distinct Src-family inhibitor or a Fyn/Src knockdown in OPCs that does not reproduce the MBP rise; a non-epileptic drug-treated arm with the same effect (then not a seizure-specific block); a treated epileptic arm in which myelin does not differ from an arm matched for seizure score by another anticonvulsant (seizure control explains it). A persisting benefit when the first dose follows the end of the seizure phase would favour an OPC-intrinsic reading; none of this is reachable at abstract depth.
Reopen condition (unchanged from ADV-350, sharper): a text that states induction method, first-dose timing against first seizure, a drug-treated non-epileptic arm and a Src/Fyn readout. The operator is not asked for a PDF (standing rule); a library or author route is the operator's to take.

## 7. Prediction scoring and limits

Predictions 1 to 3 and 5 cannot be tested at abstract depth (the abstracts name no Src/Fyn readout, no non-epileptic control, no n; panel sharing unknown); prediction 4 partly: the drug direction (PDGFRa down, MBP up) matches, the seizure-versus-control ratio is not stated. E-2 (myelin follows seizure control) is not separated from E-1 by anything the abstracts name; I do not favour either. Every "not in abstract" is not "not in paper". The Fyn rows of section 4 are abstract-level and from the connector in this session; none is promoted to a receipt. No individual-level detail, no outside contact, no spend, no mandate bound.

## Files

`PREDICTIONS_FIXED_BEFORE_READING.md`; `MY_STATEMENTS_BEFORE_DELEGATE.md`; `delegate_blind/` (`DELEGATE_BRIEF_ADV591.md`, `INPUT_ABSTRACTS_MASKED.md`, `TABLE_D1_ADV591.md` as delivered); `receipts/FTR-20261207-43130847-01.DRAFT_NOT_RECORDED.json`.
