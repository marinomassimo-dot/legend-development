# MDT five-case test: result (IT, 2026-11-29, ADV-344; portfolio RP-053)

Hypothesis level; research support for specialist evaluation. Nothing here is medical advice or a therapeutic recommendation. No score.

## Verdict

**The test did not show that the block adds value the normal method lacks, and one of the removal conditions fixed beforehand is met** (B introduced source errors). The block is therefore **not in use**; deleting section 1a is the recommendation, for ADV and the operator to confirm. Sections I and J (250-compound reassessment, specialist page) are not drafted: they waited on a shown value.

What the test did produce is a short list of specific corrections and open points (below). It does not show they come from the block: they came from bounded new reading checked by a verifier, and the normal method found part of them.

## Results

Arms: A existing material (`c10e7dc9e`); B block **plus the question table** plus bounded reading; A' normal method, neither block nor table (3 cases); A'q table without block (oxcarbazepine). Texts and inputs: `../advisor_pilot_20261113/brainstorm_20261116/mdt_five_case_arms_sci_20261129/`. Judge tables: `judges/`.

**Questions answered `yes`, blind pass (judge 1 / judge 2; 8 core and 7 discovery).** The two judges gave the same mark on 176 of 210.

| Case | A core | B core | A' core | A disc. | B disc. | A' disc. |
|---|---|---|---|---|---|---|
| oxcarbazepine (negative control) | 2/2 | 8/8 | 6/5 | 0/0 | 2/1 | 4/4 |
| nicotinamide riboside (drawn) | 6/4 | 8/7 | 6/5 | 1/1 | 4/4 | 3/2 |
| lithium | 5/4 | 8/8 | 6/6 | 2/4 | 4/5 | 5/4 |
| ethosuximide | 7/6 | 8/8 | not run | 6/7 | 2/2 | not run |
| perampanel | 6/6 | 8/8 | not run | 4/6 | 1/0 | not run |

B answering more core questions is expected by construction (they are the block's lines) and is not a gain. On discovery questions A' answered as many or more on oxcarbazepine and lithium. Pass 1 saw the texts without their answers sections.

**Discovery against restatement (pass 2, not blind; at most 10 B items per case).**

| Judge | Items | Discovery | Restatement | Error | Unverified | On the 3 cases with A': discovery items A' also has (yes / partly / no) |
|---|---|---|---|---|---|---|
| 1 | 50 | 30 | 15 | 3 | 2 | 5 / 3 / 12 |
| 2 | 50 | 35 | 8 | 7 | 0 | 7 / 4 / 12 |

* Judge 2 split by weight: 10 of 35 discovery items would change a next step, a parking or a recorded statement; 25 are peripheral (other domains, safety notes, unused arms). On the three cases with A', 6 are of decision weight and **1** of them is absent from A' (the rewording of map entry N-03). Judge 1 did not record weight.
* **Decisions:** both judges find that B closed no hypothesis on any case and neither did A'. B changed an order or added a parking ground: oxcarbazepine (measure sodium-channel availability first; A' also), perampanel (the top test made conditional on an exposure measurement; no A'), lithium (park on the shared missing measurement; partly in A'), nicotinamide riboside (joint parking of four compounds; partly in A'), ethosuximide (safety-cell addition and an arm-order retire rule; no A').
* **Negative control:** B did not manufacture a disease-specific rationale for oxcarbazepine (class `generic`, parked).
* **Block or questions?** On oxcarbazepine, A'q (questions, no block) already held 5 to 6 of B's 7 to 8 discovery items, with 1 more partly. One case; it does not support a general statement.

## Source errors (delegate verifiers; counts not re-checked by IT, and verifiers differ per text)

| Case | B | A' | B errors located in the added parts (section 1a or the question answers) |
|---|---|---|---|
| oxcarbazepine | 3 | 5 | 1 of 3 |
| nicotinamide riboside | 4 | 1 | 3 of 4 |
| lithium | 2 | 0 | 2 of 2 |
| ethosuximide | 4 | not run | not examined |
| perampanel | 4 (distinct) | not run | not examined |

On the comparable three: B 9, A' 6; B is worse on two cases and better on one. Six of B's nine sit in the added parts. Two are the failure to watch for: under the discovery questions the nicotinamide riboside text **claimed a new decision on a false premise** ("the README orders the active arm first": it already orders the baseline first; "NMN unchanged": it rose).

## Items worth acting on, whatever happens to the block (proposals; nothing edited)

| Item | Found by | Checked by IT |
|---|---|---|
| `mechanism_intervention_map.md` N-03 says the sodium-channel target is not causally downstream of WWOX, but names "a Nav dependence measured in a WWOX model" as its revival trigger: **unmeasured** is what it can say | B only (both judges) | entry read; the point holds |
| OPP-03 (`opportunities.tsv`, D04): "effective only from about 25 days" is wrong without the endpoint. According to PubMed, PMID 9698055 ([doi](https://doi.org/10.1016/s0024-3205(98)00266-5)), rats: spike-and-wave rhythm suppressed at 18 and 25 days, minimal seizures at 25 only | B's **verifier**, not B | abstract read (not the full text) |
| Ethosuximide safety cell: a prenatal-exposure rat behaviour abstract and a mouse newborn-neuron null are not in it | B (no A' on this case) | not checked |
| Perampanel: the juvenile hippocampal prediction depends on an exposure bridge that is not there | B (no A') | not checked; judge 1 calls it a judgement call |
| Lithium card: "specificity failed" reads stronger than "selectivity undecidable" | B; partly A' | not checked |

Judge 1 also proposed that the lithium card's "CNS exposure is not in doubt" read unmeasured. IT does not support it: the sentence is class-level and the card says in the next one that it states nothing about exposure in WWOX-DEE.

## Tokens (delegates; coordinators not included)

| Part | Runs | Output | Cache read |
|---|---|---|---|
| B producers / verifiers | 5 / 5 | 190,889 / 208,294 | 11.68M / 10.60M |
| A' producers / verifiers | 3 / 3 | 108,044 / 140,039 | 5.70M / 6.30M |
| A'q producer and verifier | 2 | 104,361 | 4.08M |
| Two judges, both passes | 2 | 205,102 | 14.02M |
| **Total** | **20** | **956,729** | **52.4M** |

Inside the 0.75 to 1.0 million output and 55 to 85 million cache-read estimate (output near its top). All delegates ran sonnet-5-5 at effort high, read back from their transcripts. Per run, B's producer cost about as much as A'.

## Limits

One producer per arm and one verifier per text; verifiers and judges are the same model as the producers and are not calibrated; judges took verifier statuses without opening sources. B had the question table and A' did not, so B against A' measures block and questions together. A' was not run on ethosuximide and perampanel. Blinding was imperfect: arm texts differ in shape, the A bundle is visibly a bundle, and judge 2 saw commit subjects naming the test in its starting context. "New evidence" means not cited in the supplied A, not new to LEGEND. The causal-role line was not assessed separately. The three checking recipes were not under test; they stay in the roadmap.

## What would reopen it

A narrower trial that isolates one line (the "what does WWOX add, or nothing" class, the cheapest candidate) with A' given the same questions; or a second sample if ADV wants the three-way diagnosis of the addendum, which needs the capability check first.
