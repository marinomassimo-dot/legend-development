# Which direction is worth changing?

Use the disease process and the specific cell, stage and endpoint as the unit of interpretation. A gene can mark harm, mediate harm, or report the response that limits it. Test all three explanations. Score none by the size of its RNA change. Use only public disease-level data in the shared workflow. Keep individual tables, identifiers, private gene lists, derivatives and search terms outside the project, tools connected to third parties and shared outputs.

## Read the evidence in two directions

1. **Disease → change.** Establish the abnormality before examining exposure. Require within-stage comparisons, marker-independent cell assignment where feasible, and a negative control for altered cellular composition. Retain tissue-specific findings even if another tissue lacks the relevant cells. A nasal contrast stays nasal. Ensembl gene IDs, gene-level counts and transcript isoforms are different units. An isoform claim needs mapped transcript or junction evidence. Preserve reference direction, unselected universe, uncertainty and multiplicity correction when available. Do not recover false discovery rates from a truncated list of nominal p-values.
2. **Change → function.** Seek independent manipulation of the putative mediator with function measured in the same disease context. Does counteracting it help without silencing, changing cell survival or damaging another endpoint? Does preventing a suspected adaptation worsen function, and does restoring it help? A molecular return after upstream genetic correction can reflect less damage and less need for compensation. An intervention on another genotype is a transfer. Correlation with disease severity can increase for both injury and protection.
3. **Choose a decision.** A verified downstream driver requires a selective, directionally informative intervention, a matched control and replicated functional improvement in that context. Confirmed protection requires the complementary loss-of-protection contrast. Do not promote either by RNA alone. A robust transcript with no independent functional test stays a hypothesis. Keep opposing functions, null effects with adequate controls, untested hypotheses and missing coverage separate. A discrepancy in direction reopens the cell and stage question. Preserve the function, even when it no longer requires elevated expression.

## WWOX research cards

The [catalogue](wwox.json) is a set of bounded judgments. Each card covers one process, includes the rival explanation and the measurement that could overturn it. Sources are PMIDs or GEO accessions. Consult the [evidence and replay](../../../../disease-models/wwox/research/drug_repurposing/gene_compass_20261215/README.md) for units, sample counts, secondary selections and limitations. The command needs this repository's public tables. It works offline with the Python standard library.

From the repository root, ask for processes by endpoint or inspect the existing pioglitazone transfer.

    python3 -B .claude/skills/legend-gene-compass/scripts/direction.py --context ctx --endpoint seizures
    python3 -B .claude/skills/legend-gene-compass/scripts/direction.py --context hip --pioglitazone --genes NPTX2 ARFGEF1 GAMT SLC7A11
    python3 -B .claude/skills/legend-gene-compass/scripts/direction.py --context org --means means.tsv --model wwox
    python3 -B .claude/skills/legend-gene-compass/scripts/direction.py --context ctx --shifts shifts.tsv --model reference
    python3 -B .claude/skills/legend-gene-compass/scripts/direction.py --context ctx --four-ap --genes ARC EGR1 NPTX2

Use `org` for week-15 human cerebral organoids, `ctx` and `hip` for P17 neuronal deletion cortex and hippocampus, `nestin` and `null` for P17 hippocampus with neural progenitor or constitutive deletion. The context names the WWOX comparator. Use separate calls for each. The four-arm input uses the same columns as the base calculator. The operator specifies model identity. Use `--model transfer` for a different genetic lesion. Verify age, compartment, unit and exposure independently. The stored pioglitazone case uses another genotype. A single endpoint filter keeps protective and cellular interpretation warnings for the other goal. An explicit gene selection does restrict warnings to those genes. Run without endpoint filtering for a complete cross-goal review. Multiple rows for one gene are competing or linked explanations, never additive evidence.

For systematic [matching on untreated expression and initial deficit](matching.md), supply the whole eligible matrix using `--matrix` or `--shift-matrix`. For target-only inputs, add `--background` from the same assay. The compact examples omit the genome-wide background, so their unadjusted results cannot establish specificity.

For an aggregate shift without the four means, supply exactly two tab-separated columns, `gene` and `drug_shift` (drug minus vehicle, log scale). This mode can test opposition only. Use `--model reference` in reference cultures. Set `--function adverse` if a simultaneous functional counterexample was documented. Otherwise the command reports function as unknown. Compare magnitudes with the distribution of vehicle shifts. A compensation alert is sign-based even for a small change, a mismatched model or a noisy screen. It is a request to check, never a claim of harm. Aggregate inputs cannot demonstrate replication.

| Output | Interpretation |
|---|---|
| severity 3 | Potential major consequence at network or tract level, including spontaneous discharges, impaired conduction or progressive axonal loss |
| severity 2 | Specific deficit in synaptic or cellular function, energetic reserve, maturation or learning |
| severity 1 | Reserved for a more limited adverse process with functional support |
| severity 0 | Unranked. Includes possible protective responses, mixed effects, controls and insufficient evidence. No implication of safety |
| damage_marker | A harmful process measured in WWOX. Markers do not inherit causality. Confirm the preparation in the card, especially for transfer across genotypes or regions |
| harm_hypothesis | A possible contributor, supported by related experiments. A serious consequence can still be weakly supported here |
| protect_hypothesis | Possible compensation. Opposing the observed direction triggers a review. Neither maintaining nor maximizing the RNA level is an objective |
| dual, unresolved, control | Opposing effects, insufficient adjudication, or genetic control. No benefit assignment |
| WWOX_function, WWOX_marker, transfer, RNA | Strongest anchor for the named process. These are independent of severity. A transferred physiological consequence remains transferred |
| direction +1, −1, 0, NA | Higher, lower, fails the descriptive stability filter, or absent from the bundled evidence. Absence of a card leaves the role unresolved |
| assessment | Descriptive checks. A closer distance, even robust to held libraries, confers no functional credit. Inspect reference drift, overshoot, baseline mismatch and guard flags independently |

**Cell identity.** `sparse_cell_source` flags a tissue signal with few positive nuclei across all nine assignments. `opposing_cell_states` flags different directions across assigned maturation states. `check_composition_and_possible_adaptation` marks a tissue decrease that could represent cell mixture or, in another system, aid differentiation. A drop in RNA can be adaptive too. For a useful counterexample, run the pioglitazone comparison for RAB7B and SETD7 in both regions. The [five strongest shared changes](../../../../disease-models/wwox/research/drug_repurposing/gene_compass_20261215/README.md#five-strong-tissue-signals) illustrate why these flags survive a closer RNA result.

**Adverse control.** The [4-AP comparison](../../../../disease-models/wwox/research/drug_repurposing/arc_egr1_screen_20261214/extension13/four_ap.tsv) raises ARC, EGR1 and NPTX2 during epileptiform activity. Reject any rule calling this a functional rescue. For development evaluate discrimination after repeated demand and after exposure ends. For seizure research measure spontaneous burden and preservation of evoked responses separately. Compare against vehicle, untreated and treated reference, a mechanism-matched comparator and a perturbation that produces the misleading RNA pattern.

**Extension.** Revisit the cited evidence before editing a card. Records marked as transferred do not authorize an unqualified correction target. Add a new context only with its reference and stability analysis. A gene outside the catalogue can still use the basic calculator. Keep its role open until the same appraisal is possible. Do not silently add an evidence tier or an automatic treatment score.
