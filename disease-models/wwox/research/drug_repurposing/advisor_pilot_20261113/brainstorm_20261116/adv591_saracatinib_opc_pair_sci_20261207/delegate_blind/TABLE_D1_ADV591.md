# TABLE D1 — ADV-591 blind reading (source: INPUT_ABSTRACTS_MASKED.md only)

Paper A = PMID 43130847 (Cenpe). Paper B = PMID 41364203 (NOTCH1). Quotes are verbatim from the input. No dose, concentration or exposure figure is written here.

## Q1. Species, strain, age, sex; replicate unit; n

| Paper | Answer | Verbatim locator |
|---|---|---|
| A | Mouse. The strain (ICR) and the age (neonatal) are stated for the primary OPC cultures only. For the in vivo TLE mice, strain, age and sex are NOT IN ABSTRACT. Sex (any arm): NOT IN ABSTRACT. Replicate unit: NOT IN ABSTRACT. n per group or cell type: NOT IN ABSTRACT. | "Primary OPCs isolated from neonatal ICR mice and a pilocarpine-induced TLE mouse model were used." |
| B | Mouse. Strain, age, sex: NOT IN ABSTRACT. Replicate unit: NOT IN ABSTRACT. n: NOT IN ABSTRACT. The species of the cell culture is NOT IN ABSTRACT. | "in a mouse model of epilepsy" |

## Q2. Seizure/epilepsy model and timing of first drug dose

| Paper | Model | Timing of first dose relative to induction and to first seizure |
|---|---|---|
| A | "a pilocarpine-induced TLE mouse model" | NOT IN ABSTRACT. The only in vivo drug sentence is "In TLE mice, SAR administration ([dose omitted]) reduced seizure severity (Racine score), and restored myelin integrity in the hippocampus." |
| B | Only "a mouse model of epilepsy" / "Epileptic Mouse Model". The induction method is NOT IN ABSTRACT. | NOT IN ABSTRACT. |

## Q3. OPC / oligodendrocyte-lineage readouts, direction, comparator

| Paper | Readout (marker, method, tissue/culture) | Direction and comparator as stated |
|---|---|---|
| A | MBP, in vitro, primary OPC culture. The methods named are CCK-8, immunofluorescence and western blot; the abstract does not link a method to a readout. | Up. Drug vs comparator, with the comparator not named: "SAR ([concentration omitted]) significantly promoted OPC differentiation in vitro, increasing MBP expression approximately 3-fold." |
| A | CNPase-high/MBP-low vs MBP-high states, oligodendrocytes (culture implied, not stated). Cell-cycle readout: G0/G1 fraction. | Cenpe silencing shifted cells toward the mature state. The comparator is not named. "Silencing Cenpe mimicked the effects of SAR by promoting cell cycle exit (increased G0/G1 fraction) and shifting oligodendrocytes from a CNPase-high/MBP-low pre-myelinating state to an MBP-high mature state, whereas Cenpe overexpression reversed these therapeutic benefits." |
| A | In vivo hippocampal "myelin integrity". Marker and method: NOT IN ABSTRACT. No OPC-stage marker is named in vivo. | "restored myelin integrity in the hippocampus" ("restored" implies a model deficit, but no model-vs-control OPC readout is stated). |
| B | MBP+ mature ODCs and PDGFRα OPCs, by immunofluorescence. The tissue is not named in that sentence. The abstract earlier mentions hippocampal myelin. | Drug effect, with the comparator not named: "Immunofluorescence showed that Saracatinib increased MBP expression and decreased PDGFRα expression, promoting the differentiation of OPCs into ODCs." |
| B | Myelin structure by Fast Blue staining and transmission electron microscopy, hippocampus. This is a myelin readout, not an OPC-stage readout. | Model vs control: "Epileptic model mice exhibited significant hippocampal myelin damage, characterized by thinning of myelin sheaths, reduced myelin quantity, and increased axonal exposure." Drug vs comparator (not named): "Saracatinib treatment significantly improved myelin structure, restored myelin thickness and continuity, and alleviated axonal atrophy." No model-vs-control change is stated for MBP or PDGFRα. |
| B | Cell culture OPC differentiation. Marker: NOT IN ABSTRACT. | Direction NOT IN ABSTRACT: "Cell culture experiments verified the effects of Saracatinib on OPC differentiation". |
| B | NOTCH1 pathway, western blot and immunofluorescence. | "Saracatinib promoted OPC maturation by inhibiting the NOTCH1 signaling pathway, and this effect could be reversed by the NOTCH1 agonist JAG1." Whether in vitro or in vivo: NOT IN ABSTRACT. |

## Q4. Any measurement of a Src-family kinase or its phosphorylation

| Paper | Answer | Locator |
|---|---|---|
| A | NOT IN ABSTRACT. Src is mentioned only as a drug descriptor. Measured targets are Cenpe, cell-cycle genes and MBP. | "Saracatinib (SAR), a Src kinase inhibitor, has exhibited neuroprotective properties" |
| B | NOT IN ABSTRACT. Targets were predicted by SwissTargetPrediction and GSEA. No Src-family member is named. | "SwissTargetPrediction and GSEA were used to predict its targets" |

## Q5. Drug arm in non-epileptic animals; second Src-family inhibitor; Src-family knockdown

| Paper | Non-epileptic drug arm | Second Src-family inhibitor | Src-family knockdown |
|---|---|---|---|
| A | NOT IN ABSTRACT | NOT IN ABSTRACT | NOT IN ABSTRACT. A Cenpe knockdown is reported, which is not Src-family: "Overexpression and short hairpin RNA (shRNA) knockdown of Cenpe were performed to validate its role." |
| B | NOT IN ABSTRACT | NOT IN ABSTRACT | NOT IN ABSTRACT. A NOTCH1 agonist is used, which is not Src-family: "reversed by the NOTCH1 agonist JAG1". |

## Q6. Causal sentences: tested or not

| Paper | Sentence (verbatim) | Mark |
|---|---|---|
| A | "SAR ([concentration omitted]) significantly promoted OPC differentiation in vitro, increasing MBP expression approximately 3-fold." | STATED AS TESTED. The experiments named are CCK-8, immunofluorescence and western blot in primary OPCs. The comparator is not named. |
| A | "Transcriptomic analysis revealed that SAR downregulated cell cycle-related genes, with Cenpe showing the most pronounced suppression." | Descriptive. Transcriptome sequencing is named. It identifies a candidate and does not itself test causality. |
| A | "Silencing Cenpe mimicked the effects of SAR by promoting cell cycle exit ... whereas Cenpe overexpression reversed these therapeutic benefits." | STATED AS TESTED. Cenpe shRNA knockdown and Cenpe overexpression are named. |
| A | "These protective effects were accompanied by decreased Cenpe expression and were abrogated by Cenpe overexpression." | STATED AS TESTED for Cenpe, by overexpression. The sentence follows the in vivo sentence, but the abstract does not say explicitly that the overexpression was done in vivo. No Src-family step is tested. |
| A | "SAR facilitates OPC maturation and attenuates epileptic seizures, at least in part, by downregulating Cenpe and promoting cell cycle exit." | Partly tested through the Cenpe manipulations above. The link from Src inhibition to Cenpe is STATED WITHOUT A TEST NAMED. |
| A | "The SAR-Cenpe axis represents a potential therapeutic strategy for epilepsy that targets myelination failure rather than neuronal hyperexcitability alone, warranting further evaluation." | STATED WITHOUT A TEST NAMED. This is an interpretation. |
| B | "Saracatinib promoted OPC maturation by inhibiting the NOTCH1 signaling pathway, and this effect could be reversed by the NOTCH1 agonist JAG1." | STATED AS TESTED. Western blot, immunofluorescence and the JAG1 rescue are named. The setting (culture or animal) is not named. |
| B | "Saracatinib significantly promotes hippocampal myelin regeneration and OPC maturation in epileptic mice by inhibiting the NOTCH1 signaling pathway" | The in-mouse NOTCH1 mediation is STATED WITHOUT A TEST NAMED. No in vivo NOTCH1 manipulation is named. |
| B | "promoting the differentiation of OPCs into ODCs" | STATED WITHOUT A TEST NAMED as causal or lineage evidence. Only the MBP and PDGFRα immunofluorescence counts are named. |
| B | "Saracatinib significantly promotes hippocampal myelin regeneration" | STATED WITHOUT A TEST NAMED for regeneration or remyelination as a process. Structure at one time point (Fast Blue, TEM) is the readout named. |

## Q7. Is the myelin change said to be independent of seizure reduction?

| Paper | Answer |
|---|---|
| A | NOT IN ABSTRACT. Seizure and myelin outcomes are listed side by side: "reduced seizure severity (Racine score), and restored myelin integrity in the hippocampus". |
| B | NOT IN ABSTRACT. Seizure outcomes ("Saracatinib Reduced the Racine Score, Prolonged Seizure Latency, and Decreased Seizure Duration in an Epileptic Mouse Model.") and myelin outcomes are both reported, with no dissociation. |

## Verdict (from these two abstracts alone)

Can one say a Src-family inhibitor reverses an OPC maturation block at animal level?

**CLAIMED WITHOUT THE SEPARATING CONTROLS NAMED.**

- Both abstracts report that saracatinib-treated epileptic mice show better myelin and a shift toward MBP-positive cells. That is an association in drug-treated epileptic mice.
- Neither abstract names a vehicle arm or any comparator for the drug effect. Paper B does not name an OPC-stage model-vs-control change either.
- Neither names a drug arm in non-epileptic animals.
- Neither names a second Src-family inhibitor or a Src-family knockdown.
- Neither names any measurement of Src-family kinase activity, so attribution of the effect to Src inhibition (as opposed to off-target action) is not tested.
- Neither says the myelin effect is independent of the reduction in seizure severity. Both report fewer seizures, so seizure reduction is an unseparated explanation.
- Dosing time relative to induction is not stated, so prevention cannot be told from reversal.
- The downstream mechanism tests (Cenpe, NOTCH1/JAG1) are named, but their setting (culture vs animal) is unclear in B, and they do not address Src dependence.

Tool calls made: 3 (two reads, one write).
