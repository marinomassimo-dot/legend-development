# Route 2 result: held developmental data do not separate inflammatory target engagement from loss of trophic support (SCI window BK, 2026-11-28)

Hypothesis level; reference genotype class only; not medical advice. Rule frozen first: [PREREG_ROUTE2_SCI_20261128.md](PREREG_ROUTE2_SCI_20261128.md) (sha256 cdb281ca8431439905ebf8e46fdae90749e7d381ba5a86c4fca06e1a55b4ba4e, commit e0cf07b4a), written before any bar of Tochigi Figures 4 or 5 was read; the directions printed in the text were already seen and are declared there. One window read both figures by eye from the held images; no second reader, no pixel measurement, no delegate, no spend.

## Answer
**Not decidable from held data.** No held Wwox-deficient system measures, before the first seizure, a ligand, receptor activity, phosphoprotein or cytokine: so neither engagement of a JAK or IL-1 pathway nor loss of CNTF/LIF-type support can be observed. This is scoped to the sources listed under "Duplicate check" and to the two dated PubMed queries of ADV-305 step 0 (2026-11-28: `(Wwox OR WWOX) AND (STAT3 OR JAK2) AND (neuro* OR brain OR oligodendro* OR astrocyte)`, 1 hit; `(Wwox OR WWOX) AND (microglia OR interleukin-1 OR "IL-1" OR interferon) AND (brain OR cortex OR hippocamp*)`, 4 hits).

What the data do decide is narrower: **GFAP and Iba1 cannot serve as the engagement readout of a developing-Wwox test.** In the one held pre-seizure series they sit at or below control, so a drug that lowers them cannot be told apart from one that deepens the deficit.

## The pre-seizure series: values
Source: Tochigi 2019, PMID 31340538, lde/lde rat (Wwox 13-bp exon 9 deletion) against +/+, **males**, cerebral cortex. Unit: mean ± SD of three independent experiments, at least three rats per genotype (Methods); animals per plotted bar are not printed. All values below are **read by eye** from the published bars (approximate, about ±5 to 10 per cent); stars are the paper's (`*` p < .05, `**` p < .01, Student t test). Written as +/+ then lde/lde.

| Figure, panel | Readout (unit) | PND 5 | PND 10 | PND 15 | PND 21 |
| --- | --- | --- | --- | --- | --- |
| 5B | GFAP-positive cells (per mm2) | 465 / 250 ** | 615 / 320 ** | 1110 / 535 ** | 1570 / 840 ** |
| 5D | Iba1-positive cells (per mm2) | 50 / 42, no star | 190 / 135 * | 380 / 215 ** | 320 / 190 ** |
| 5E, middle | GFAP protein over beta-actin | 0.01 / 0.00, no star | 0.04 / 0.04, no star | 0.43 / 0.12 ** | 0.62 / 0.51, no star |
| 5E, right | Iba1 protein over beta-actin | 0.07 / 0.02 * | 0.90 / 0.04 ** | 1.24 / 0.71 ** | 0.96 / 0.44 ** |
| 4B | MBP-positive area (pixels per mm2) | no visible bar in either | 9 / 3 ** | 57 / 13 ** | 107 / 16 ** |
| 4D | CNP-positive area (pixels per mm2) | 3 / 1 ** | 5 / 1.5 ** | 29 / 8 ** | 61 / 15 ** |
| 4I | APC-positive cells (per mm2) | near zero in both | about 8 / 1, no star | 195 / 12 ** | 380 / 45 ** |

**Seizure timing, from other measurements.** Suzuki 2007 (PMID 17803050, same strain; held dossier and manifest locators, PDF not held): spontaneous seizures detected in 22 of 65 mutant males, first detected at 16 to 63 days; the authors call the incidence a floor; the age at which observation began is not stated in the held record. Tochigi's Discussion, citing that paper and Suzuki 2009: sound evokes seizures after PND 16. So PND 5 and 10 are before the first documented seizure; PND 15 only by one day. No EEG exists.

## Verdict on the frozen rule
**E2 direction.** Iba1-positive cells at PND 5: about 0.84 of control (rule: 1.0 or below), no star, overlapping error bars. No quantified glial count or protein is above control at PND 5, 10 or 15. E1 (an excess to engage before the first seizure and the first myelin deficit) is not supported in this series. E2's second clause holds for CNP only: MBP is not measurable in either genotype at PND 5.

**What E2 does not establish.** Fewer GFAP-positive cells can mean fewer astrocytes or late-maturing ones that do not yet stain. A count says nothing about secretion or signalling per cell. "Loss of trophic support" is therefore a compatible reading, not a measured one.

**Strong counterexample.** The germline-null mouse hippocampus at two weeks has higher IBA1 and GFAP areas and higher Il6 transcript (PMID 30290271). Other species, region, allele and age, sampled after the early seizures reported for that line. A rat deficit before seizures and a mouse excess after them would fit one sequence, but no study follows one line across both phases.

## What changes
* **Compound role: unchanged for both.** Baricitinib and an IL-1 receptor antagonist stay conditional laboratory probes. Neither has a measured pre-seizure target. For a microglial comparator the held rat data give no pre-seizure excess to remove.
* **Next experiment, one added condition.** Card J01 already asks for GFAP and Iba1 at PND 5 to 17 with recording. For a drug arm that is not enough: the same pups need a pathway-specific readout (pSTAT3 and pSTAT1 by cell class for a JAK inhibitor; an IL-1 receptor signalling readout for the IL-1 arm), a CNTF or LIF response as the trophic countercheck, CNP and MBP onset, and each animal classed before or after its first seizure.
* **Priority of the open question: unchanged.** The glial axis stays a readout, not an arm. ADV-104's promotion test (a documented rise before the first seizure) is not met; in this series the direction is the opposite.
* **Registered missing observation:** per-animal pathway-specific signalling in a Wwox-deficient developing cortex at ages bracketing seizure onset, with myelin onset in the same animals. The rat series gives group means of state markers only.

## Sentences the reading contradicts or narrows (for IT, one batch)
Card J01 is `partial_benefit_it6_p10_20261029/J01_glial_reactivity_modulation.{card,packet}.json`; its strings also reach the public view (evidence-graph node, notes and "against" list).

| # | Where | Quoted | Status | Proposed wording |
| --- | --- | --- | --- | --- |
| 1 | J01 `evidence_against[0]` and `p4_card.evidence_for_and_against.against[0]`; view node "Mutant rat cortex" | "has about half the GFAP-positive and Iba1-positive cells of wild type from PND 5" | **contradicted for Iba1** (Fig 5D PND 5: about 42 against 50, no star; the card's own note says "Iba1 cells equal at PND 5") | "about half the GFAP-positive cells of wild type from PND 5, and fewer Iba1-positive cells from PND 10 (about 0.6 to 0.7 of wild type)" |
| 2 | J01 `p4_card.novelty_for_woree` | "the rat deficit is present from the first age measured (PND 5, about half of wild type)" | narrows: holds for GFAP-positive cells only | name GFAP |
| 3 | J01 `p4_fields.temporal_or_model_limit` | "A time course over the pre-seizure days exists in none of them." | narrows: the rat series samples PND 5, 10 and 15 | "No series follows glia and seizure recording in the same animals over the pre-seizure days." |
| 4 | ADV-104 result, point 1 (`glia_axis_adv104_sci_20261120/`) | "Every glial measurement held is at P14 to P20" and "no held text measures GFAP, Iba1 or a cytokine before the first seizure in any line" | **contradicted** for GFAP and Iba1 (lde rat, PND 5 to 15, read since 2026-08-06, receipt FTR-20260806-31340538-01); still true for a cytokine. Its verdict (readout, not arm) is unaffected | dated correction line under the note, not a rewrite |
| 5 | ADV-137 `HELD_READ_ADV137_IT_20261121.md`, ADV-104 row and "What is held" line | "no Wwox pre-onset glial or energy value" | contradicted for glial; the energy part was not checked here | dated correction line |
| 6 | Minor, optional: claim registry evidence boundary on Tochigi | "hypomyelination at PND5–21" | narrows: the paper's own text says so, but at PND 5 only CNP is measurably lower; MBP is absent in both | "CNP lower from PND 5, MBP from PND 10"; a BATCH_COMMIT matter, not a view edit |

`locator_audits/2026-11-20_packet_fifth_it59` repeats the ADV-104 sentence as a historical audit input: not to be edited.

## Duplicate check
Read: `continuous_compounds/baricitinib/README.md` and `pretest.md` (SCI_CODEX, a0c601e37), `anakinra/README.md` (head and checkpoints), ADV-305 step 0 and result, ADV-321 and ADV-322 mentions, ADV-104, ADV-137 held read and result, ADV-309 table, card J01, portfolio row RP-039. **Not new:** the rat sign, its values and its precedence over seizures (J01, 2026-10-29); the absence of a JAK-inhibitor developmental dataset and the conflicting trophic results (baricitinib dossier, ADV-305). **New here:** the frozen test of an early excess on the one value the text left open; the consequence that GFAP and Iba1 cannot be engagement readouts for a drug arm before seizures; the sentence list above. RP-039's negative (no per-animal pre-deficit observation) stands.

## Not done
No IL-1 gene scoring in the held Wwox transcriptomes (post-onset RNA could not decide the question). Suzuki 2007 and 2009 were not re-opened (the 2007 PDF is not held). No new literature search beyond the dated ADV-305 queries. The values are not independently re-read; card J01 repairs need a blind reader on the final text.
