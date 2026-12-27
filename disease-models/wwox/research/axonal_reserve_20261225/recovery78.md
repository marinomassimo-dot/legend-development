# WOREE | How stable is the first delivery tier?

2026-12-27T05:20:35Z · Research cycle 78 · Public evidence · No clinical use

Challenge the leading pairs against individual components, baseline nutrient status, choice of denominator and the distinction between joint and separate evidence.

Galeno reviewed central exposure, SCI_CODEX sought seizure outcomes and adverse functional comparisons, Keplero examined methyl use and Lead recalculated sensitivity to assumptions. The alternative to a single preferred pair is a decision conditional on what must be demonstrated first.

## A · Separate documented exposure from a superiority claim

**Lipid normalization changes the apparent exposure advantage.** In two groups of ten adults, the reported CSF alpha-tocopherol fold changes were 1.56 with both vitamins and 1.23 with vitamin E alone. Dividing by the cholesterol fold changes gives 1.328 and 1.505. Using total fatty acids gives 1.533 and 1.112. Figures 1–2 and Table 3. Sensitivity using aggregate values, baseline lipid imbalance and initially low vitamin C. No individual covariance or privileged reference. The absolute joint exposure observation survives. [Three readings](cycle78_lipid.tsv). Neither ratio measures neuronal membrane delivery. [PMID 11461772](https://pubmed.ncbi.nlm.nih.gov/11461772/) · queried not full read.

**Serial CSF measurements strengthen persistence more than replication.** The follow-up report describes eight adults with serial CSF measurements including one and twelve months. Shared investigators and regimen. Overlap with the earlier participants is unresolved. Keep a single evidence family until independence is demonstrated.  [PMID 22878647](https://pubmed.ncbi.nlm.nih.gov/22878647/) · abstract only.

## B · Can a seizure observation support a recovery claim?

**The responder contrast persists across missing binary classifications.** A paediatric trial in drug-resistant epilepsy reported at least 50 percent seizure reduction in 40 of 50 versus 16 of 50 over eight weeks, a difference of 48 percentage points. Treating the eight and four outside the per-protocol populations as unknown yields a difference from 40 to 64 points across all 45 allocations. Methods and Tables 2–4. This range addresses binary outcome assignment only. It cannot resolve outcome ascertainment, baseline imbalance, treatment changes or disease transfer. No individual component, WWOX-specific group or repeated output measurement. [Bounds](cycle78_bounds.tsv). The reported 70 percent relative reduction pertains to nonresponse. The MDA change did not establish the proposed mechanism. [PMID 39280329](https://pubmed.ncbi.nlm.nih.gov/39280329/) · queried not full read.

**Vitamin E alone has a contrary adult seizure result.** A crossover comparison in 43 people with uncontrolled epilepsy reported mean seizure frequencies of 11.8 under placebo and 13.7 under vitamin E, without a significant benefit. Different age and endpoint from the paediatric trial. Cross-study subtraction cannot isolate the contribution of ascorbate.  [PMID 8156959](https://pubmed.ncbi.nlm.nih.gov/8156959/) · abstract only.

**A lower evoked field can reflect lower recruitment.** In mouse CA1, ascorbate reduced the field response and the axonal volley at the low end of the tested range. Burst-induced plasticity was also lower. Figures 1–2 and 4. Acute slice context and one component. The finding cautions against measuring only spontaneous events or the ratio between pulses.  [PMID 35276972](https://pubmed.ncbi.nlm.nih.gov/35276972/) · queried not full read.

## C · Challenge an alternative role for creatine

**Lower precursor abundance does not establish a methyl reserve.** At twelve weeks, plasma guanidinoacetate changed by −10.6 percent with creatine versus +3.7 percent with placebo. No corresponding significant difference in blood SAM or SAH was established. Table 2. Peripheral measures and creatine alone. AGAT produces the substrate. GAMT consumes the methyl donor. Functional overlap with nicotinamide methylation in the same neural compartment is unverified.  [PMID 26311810](https://pubmed.ncbi.nlm.nih.gov/26311810/) · queried not full read.

**An injury comparison retains the reserve question.** In the rat striatal malonate study the pair improved lesion protection compared with creatine alone. Figure 2. Same structural result previously cited. It cannot establish a methyl mechanism, a formal interaction, fractional phosphocreatine recovery or next-train output.  [PMID 10727643](https://pubmed.ncbi.nlm.nih.gov/10727643/) · queried not full read.

## D · Make the delivery assumptions auditable

**The Galeno tie depends on how joint evidence is valued.** All 35 active positions and tiers reproduce under the current rule. Assigning one extra barrier to separate central observations leaves C plus E alone first. Discounting the low-baseline context by one band instead leaves nicotinamide plus creatine alone first. This is a LEGEND policy sensitivity using edition 77. The paper anchors only the central exposure observation. These scenarios are not measured differences in efficacy. [Every active row](cycle78_sensitivity.tsv). Moving the boundary of the leading mechanism band to exclude rank six creates four co-leaders. Applying that change together with the separate-observation penalty leaves three. All 26 holds stay outside ranking. [PMID 11461772](https://pubmed.ncbi.nlm.nih.gov/11461772/) · queried not full read.

## Reproducibility and next questions

[Code](cycle78.py) reads the frozen edition 77 from the repository and takes an output directory. The scenarios add a single band to the specified evidence class or the groups starting at mechanism rank six. The cap remains D. No experimental score replaces either published order. Next clarify whether the vitamin response depends on a starting deficit, where the ascorbate fuel switch alters recovery, which evidence would establish genuine methyl sparing and whether the paired intervention trial can inform the seizure question independently of resilience.

## Decision and delivery review

Retain the first delivery tie with explicit reasons. Strengthen interest in the C plus E seizure comparison and preserve the distinction from functional recovery. Do not rely on methyl sparing to support nicotinamide plus creatine.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| Ascorbic acid (supplement) + Alpha-tocopherol (vitamin E) (supplement) | Strengthened | 6 → 6 | 1 → 1 (A) | A retained for measured joint central increases. The apparent advantage over vitamin E alone changes with lipid reference. Treat the adult reports as one family. |
| Nicotinamide (NAM) (supplement) + Creatine (supplement) | Stable | 6 → 6 | 1 → 1 (A) | A retained on separate human observations only. An explicit cost for separate measurements removes the first-place tie. |

[Decisions](cycle78_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.78.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.78.json)
