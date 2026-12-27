# WOREE | Can initial vitamin status explain a response without a general combination advantage?

2026-12-27T05:23:18Z · Research cycle 79 · Public evidence · No clinical use

Use the paediatric trial margins to test what is identifiable. Distinguish exposure in CSF from neuronal access and measure the relevance of a possible fuel constraint in the Wwox screen.

Lead and Keplero independently derived exposure-category bounds from the same publication. Count that as one result. Galeno checked central partition, SCI_CODEX assessed terminal transport and Lead tested transcript support in the cortical mosaic. The key rival is correction of an initial nutritional shortfall by a single component.

## A · Bound the interpretation of a treatment contrast

**An intake-defined subgroup explains why baseline status matters.** The trial classified 39 of 50 in the pair arm and 38 of 50 controls as having low vitamin E intake. Even assigning all four unobserved controls a response, at least 29 of 39 in this category responded in the pair arm versus at most 20 of 38 controls. The minimum possible observed difference is 21.7 percentage points. Tables 1 and 3. Bounds on recorded classifications under fixed published margins. They are not subgroup efficacy estimates, confidence limits or evidence of effect modification. Intake used a 24-hour recall. No measured tissue deficiency follows. [Bounds](cycle79_bounds.tsv). For adequate E intake the compatible differences span −90.9 to +100 points. Even the sign remains unidentified. The joint distribution with C intake is unknown. [PMID 39280329](https://pubmed.ncbi.nlm.nih.gov/39280329/) · queried not full read.

**Limit the weight of the trial for aetiology-specific decisions.** The sex-count entries in Table 1 sum to 53 and 47 rather than the stated 50 in each arm. The vitamin E and outcome margins used above do sum to the stated arm sizes. Treat the discrepancy as unresolved. Baseline seizure counts by arm are absent from this table. No EEG corroboration was identified in the outcome definition. Do not repair or impute the sex entries.  [PMID 39280329](https://pubmed.ncbi.nlm.nih.gov/39280329/) · queried not full read.

**The vitamin E arm remains necessary in a comparison of the pair.** An older paediatric study reported a significant seizure reduction in ten of twelve children receiving vitamin E as an adjunct versus none of twelve controls. Abstract, different study and response criterion. This does not resolve the added value of vitamin C in the more recent study.  [PMID 2643513](https://pubmed.ncbi.nlm.nih.gov/2643513/) · abstract only.

## B · Can two delivery measures disagree?

**Early appearance in CSF can coexist with little parenchymal tracer.** In the eight-person dynamic PET series, signal appeared first in the choroid plexus and increased in CSF with little parenchymal activity in 45 minutes. Figures 2–3. A fluorinated analogue and short observation. Delayed entry and local turnover remain possible.  [PMID 42934786](https://pubmed.ncbi.nlm.nih.gov/42934786/) · queried not full read.

**A large circulating increment need not increase the measured brain pool.** After intravenous ascorbate in adults with adequate baseline status, occipital measurements did not detect increased ascorbate or glutathione through 24 hours. Figure 3. Sensitivity around 15 percent. No direct comparison with deficiency or slower turnover. Tissue averaging can hide cell-specific changes.  [PMID 21674654](https://pubmed.ncbi.nlm.nih.gov/21674654/) · queried not full read.

## C · Does the target population express an entry route?

**A broad fall of the ascorbate carrier is not apparent in the matched cells.** Pvalb Slc23a2 was 1.013 at five depth bands with 474 guide molecules and an omitted-litter range of 0.975–1.042. Slc2a3 was 0.918 and Slc16a7 was 0.980. Ttpa yielded only eight guide molecules. Single mosaic screen, 98 predicted Pvalb guide profiles. The data cannot establish uptake, substrate preference or delivery of vitamin E. [Results](cycle79_supply.tsv). Ttpal and Ttpa are separate genes. No substitution was made. [PMID 42039528](https://pubmed.ncbi.nlm.nih.gov/42039528/) · dataset only.

**Terminal uptake depends on the sodium gradient.** Mouse cortical synaptosomes accumulated labelled ascorbate through sodium-dependent transport with an apparent affinity near 18 micromolar. Figure 3. Isolated mixed terminals. Carrier expression does not resolve access when sodium gradients recover slowly.  [PMID 26366722](https://pubmed.ncbi.nlm.nih.gov/26366722/) · queried not full read.

## D · How could membrane protection reduce useful work?

**A substrate switch could be costly in a terminal unable to use monocarboxylates.** In striatal slices after glucose withdrawal with monocarboxylate inhibition, evoked recovery differed between wild type and an unrelated disease model. Ascorbate affected recovery in the latter. Figure 1c. Inhibitor effects on mitochondrial pyruvate use confound attribution to membrane entry. Neither this model nor the mosaic establishes this liability in WOREE. Require absolute late inhibition at comparable axonal recruitment, labelled fuel use and ATP recovery. A lower oxidation marker with worse function defeats a recovery claim. [PMID 24336051](https://pubmed.ncbi.nlm.nih.gov/24336051/) · queried not full read.

## Reproducibility and next questions

[Code](cycle79.py) uses the cycle 72 mosaic cache structure with [new hashes](cycle79.sha256) and an output directory. Lower responder count in a category is the total response count minus all outside that category, truncated at zero. Upper count is the smaller of the category size and total responses. Combine opposite extremes across arms. No participant-level records or constructed histories. Next assess transfer of substrate dependence across tissues, ascorbate recycling cost, sodium-dependent transport under load and how to prioritize against the competing NAD and glutathione pairs.

## Decision and delivery review

Preserve the CSF-based tier while making the uncertainty of neuronal loading explicit. A child seizure result in another population cannot establish an incremental WOREE recovery effect.

| Combination | Scientific assessment | Mechanism | Galeno | What changed for delivery |
|---|---|---:|---:|---|
| Ascorbic acid (supplement) + Alpha-tocopherol (vitamin E) (supplement) | Stable | 6 → 6 | 1 → 1 (A) | A under the existing CSF rule. The tracer and MRS constraints weaken inference of neuronal loading. No evidence of superior delivery in adequately supplied children. |
| Creatine (supplement) + Pyruvate (metabolic substrate) | Stable | 3 → 3 | 9 → 9 (C) | No exposure upgrade from preserved transporter RNA in a mosaic model. |

[Decisions](cycle79_decisions.tsv)

[Mechanism order](../resilience_combinations/2026-12-27.79.json) · [Delivery order](../resilience_combinations/delivery/2026-12-27.79.json)
