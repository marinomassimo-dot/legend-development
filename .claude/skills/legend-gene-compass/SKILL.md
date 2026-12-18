---
name: legend-gene-compass
description: Run Gene Compass 2.1 to rank public drug signatures within comparable RNA strata, verify chemical identity and assess pharmacology. Use for LINCS, ReFRAME and cortical screens, exposure, pediatric precedent, risk, genotype interactions, isoforms, compensation, matched genes, control sensitivity and cell composition.
---

# LEGEND Gene Compass

## Gene Compass 2.1

For pharmacological prioritization, first verify the frozen 2.0 screen below. Use the [2.1 decision contract](references/pharmacology.md) and [replay guide](references/review_replay.md). Bind public reviews to an exact source, ID, context, program and receipt. Preserve unresolved identities, failed controls and the unreviewed population. Keep confidential comparisons outside this workflow. State the comparator, cheapest informative test and stopping result for each research question.

## Gene Compass 2.0 RNA screen

For a compound library, start with the [screening and replay guide](references/screening.md) and its [directional plan](references/screening.json). Lock the biological question, input hashes, evidence types and rules before ranking. Generate separate queues by context and coverage. Verify the result receipt before any independent comparison. Keep the unscorable population, failed checks and conflicting conditions visible. A search result can nominate a follow-up. It cannot change a therapeutic rank.

The [public replay](references/validation.md) tests transcript retrieval, incomplete markers and a generic activity challenge. Use the existing checks below when adjudicating a lead. A signed gene list cannot substitute for measured exposure, matched baseline, cell composition or the relevant functional product.

Start with the genetic lesion and a functional question. A transcript can be compensatory. Specify which response must improve and which must be preserved before selecting a pathway or compound. Useful for comparing drugs with different targets or a parent, metabolite and class control.

## Anchor the question

1. Check the existing dossier, nearest comparison and strongest objection. In LEGEND use the [lookup route](../../../framework/manuals/scientific_graph.md#choose-the-lookup), existing data and [reading protocol](../../../framework/protocols/fulltext_read_receipt.md). Record the revision and prior exposure to the result. Mark any choices made after inspection.
2. Freeze the reference and lesion (allele, cell type, developmental stage, organ and species), unit of replication, direction or acceptable band and the counterexample that would reverse a decision. Keep tissue surrogates, for example nasal RNA, separate. Check whether a comparator has the deficit before calling anything a rescue. Distinguish late intervention after a measured deficit from prevention.
3. Build the signature without using the candidate response. Keep accession, contrast, abundance, exclusions, orthology, raw inputs or hashes, uncertainty and drop-one-unit stability. Report discordances by age and region. Counts from many nuclei in one pool still describe one pool. If composition could change the sign, recheck within cell classes and with matched depth or state.

## Check the functional product in every comparison

Before interpreting the gene total, [audit isoforms and coding potential](references/isoforms.md) separately for the untreated lesion and the matched exposure. Define which product could mediate the function. Compare all transcripts, exact protein matches and models retaining the required segments. Verify transcript assignment, coding starts, allele, compartment and unit sensitivity. Keep decay-prone, retained-intron, truncated and alternative products visible. Use `--isoforms` with matched data. Always report `isoform_status` and `isoform_flags`. When only gene counts exist, name the missing product measurement. Withhold product-specific conclusions for unresolved or discordant profiles. Sequence compatibility alone cannot establish translation or activity.

## Decide which direction matters

Before evaluating a reversal, use the [functional direction guide](references/direction.md). Keep damage markers, potential drivers, possible protective responses and unresolved changes separate. Order adverse processes by functional consequence and show causal evidence independently. For WWOX use the [context-specific reader](./scripts/direction.py) and review all compensation warnings even when the average signature improves. Never infer a therapeutic direction from correlation. Shared LEGEND examples use public disease-level data only.

## Test directional transfer

Use one assay stratum per comparison. Separate exact drug, salt, metabolite, formulation and class. Include free exposure when measured, duration, batch and vehicle. Rank neither unmeasured genes nor missing compounds as zero. For wild-type drug screens report opposition to the signature as a prediction. For another genotype verify baseline concordance and state the missing transfer step.

For **every** comparison use the [matched gene control](references/matching.md) or report which input is missing. For a full WWOX comparison use `direction.py --matrix` with the appropriate context and model. This automatically compares each marker with genes of similar untreated expression and signed starting deficit. For shifts alone use `--shift-matrix` with an independent disease baseline for a projection. Never call an exceptional shift a rescue. Keep scarce controls, discordant starting states and possible compensation visible.

For a falling potential compensation, [check the starting excess and residual](references/stability.md#when-a-potential-compensation-falls). A smaller response could reflect relief of the upstream disturbance or loss of protection. Keep the warning in either case.

For bulk data with a lineage or maturation rival, [contrast the target against both marker sets](references/marker-axes.md) within each unit. Keep the unadjusted change, check the same contrast in the untreated disease and report differences in marker coverage. A disappearing residual may reflect a shared state change that matters for function. Test that state separately with `marker_axes.py --coordinated` and cross marker omissions with unit omissions.

Before opening treated responses, [check baseline overlap](references/stability.md#before-screening-compounds) with `preflight.py`. Do this separately for each anchor and stage. Before comparing hit rates, [check which routes could have passed](references/stability.md#report-the-denominator-before-interpreting-a-screen) with the available markers, matched controls and guards. In sparse assays, count units reaching a prespecified detection floor per arm. A high mean can come from one unit. Distinguish an unavailable measure from an absent response.

When biological units are available, [check reference and unit sensitivity](references/stability.md) with `stability.py`. Hold the matched genes fixed, omit each biological unit across its arms and challenge plausible alternative vehicles. Distinguish a missing check from a negative one. A large interaction can be driven by reference drift even when the treated mutant barely improves.

With four arms use the [calculator](./scripts/gene_compass.py) on a tab-separated table of already normalized log expression means, one row per gene, in this exact order. The loss column is an independent disease-minus-reference difference.

    gene	loss	reference_vehicle	reference_drug	mutant_vehicle	mutant_drug
    example	-1	5	3	3	3

    python3 -B .claude/skills/legend-gene-compass/scripts/gene_compass.py means.tsv

Output goes to stdout. Positive distance gain means closer to untreated reference. Check the crossing flag and reference drift. The example has a positive interaction and a closed treated gap entirely because the reference fell. Its distance gain is zero. Group means support descriptive contrasts. Use independent biological units and the actual design for inference.

- Separate selection and evaluation samples if selecting on an abnormal baseline. With limited units report each split and withhold replication claims. Keep the selected background fixed during evaluation, including genes whose deficit does not recur. Do not count dependent genes or overlapping splits as independent experiments.
- Check other early response genes, metabolic and synaptic modules, stress and viability, and an adverse perturbation that produces the desired signature. Retain the unadjusted contrast too. A covariate changed by treatment can remove a real effect.
- Compare preservation of evoked response and energy under matched work with spontaneous activity. A quiet culture, excessive firing or loss of one cell population can each counterfeit rescue. For a developmental claim separate retained function after the intervention from suppression of events.

## Return a decision

Give the measured lesion, drug direction, distance to reference, matched counts and excess over the matched median, strongest rival, matched comparison, source locator and one disqualifying observation. Distinguish direct disease results, transfers, inference and unknowns. When inputs are insufficient, identify the missing measurement and stop that inference. No automatic score or promotion follows. Apply the project's existing scoring rubric only when requested. A worked [WWOX comparison](../../../disease-models/wwox/research/drug_repurposing/pioglitazone_20261215/README.md) includes splits and a drug-class control.
