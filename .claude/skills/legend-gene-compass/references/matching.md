# Is the movement unusual for genes that started in the same state?

A large initial difference leaves more room for apparent recovery. A global state change or a noisy vehicle measurement can therefore make a marker look selective. Compare each marker with other genes of similar untreated abundance, initial direction and distance from the reference. Keep the unadjusted evidence, protective flags and adverse functional observations visible.

## Input and commands

Use one assay, region, genetic comparison, stage, batch strategy and exposure at a time. Use TSV, one unambiguous gene symbol per row, same normalization and log₂ units within a comparison. Preserve replicate metadata separately. Before inspecting treatment response, declare the universe, low-expression rule and any further matching strata. For example, restrict controls to unique protein-coding genes averaging at least 1 CPM in each selection vehicle arm. For an independent selection, apply this rule there. Resolve duplicates and orthology before export. A list truncated by significance or drug response cannot supply the background.

**Complete four-arm matrix.** Use this header. Give means of the normalized log values across biological units. Include all eligible controls and targets.

    gene	reference_vehicle	reference_drug	mutant_vehicle	mutant_drug

    S=.claude/skills/legend-gene-compass/scripts
    python3 -B "$S/direction.py" --context ctx --model transfer --matrix assay.tsv --pairs-out audit.tsv

Use `--model wwox` for direct WWOX data. The reader takes the independent lesion sign from the requested WWOX context. It excludes the **entire** WWOX panel from the background even when displaying a subset. Absent panel genes appear as missing. If targets have their own independent `loss` column, use `--means targets.tsv --background controls.tsv` instead. The controls file has the five columns above. The generic four-arm calculator also accepts these controls.

    python3 -B "$S/gene_compass.py" targets.tsv --background controls.tsv

Supply the full signature in the generic targets file or remove all its members from the controls file yourself. Treat `loss` as an independent signed change. It supplies direction only. Match on the measured deficit in the assay being assessed.

**Separate selection.** When there are enough independent units, add `--selection start.tsv` with the following columns for all targets and eligible controls.

    gene	reference_vehicle	mutant_vehicle

Choose membership with these vehicle arms. Use distinct vehicles to evaluate the four-arm contrast. Keep paired donors, animals and all their technical replicates together. Record the assignment outside the tables, since means cannot prove independence. Without this file `same_baseline` means that selection and evaluation reuse controls, so regression to the mean can inflate convergence. Repeating the same data in two files provides no protection. Report every prespecified split, with the selected denominator unchanged. Where the treated samples recur, splits are dependent.

**Only shifts available.** For a complete drug screen in a reference culture, provide a two-column matrix (`gene`, `drug_shift`) and the independent disease baseline above, mapped to the same genes. The selection table supplies both matching coordinates in the disease context. This is projection across preparations. An unmatched cell type or developmental stage weakens transfer. Neither gain nor genotype interaction is estimable.

    python3 -B "$S/direction.py" --context ctx --model reference --shift-matrix screen.tsv --selection disease.tsv

Alternatively use `--shifts targets.tsv --background controls.tsv --selection disease.tsv` with the same two-column shift schema for both exposure tables. If the necessary universe or baseline is unavailable, use the original target-only invocation. Record the missing control indicated in `match_status`. Never manufacture starting values from an anchor sign, zero, a treated culture or a different tissue.

## How to read the comparison

- Freeze the sign from the independent anchor. The starting gap is mutant vehicle minus reference vehicle. Require the anchored direction and an absolute gap of at least 0.25 in the selection data for targets and peers (`--min-gap`). A higher RNA value can also represent a deficit. Rank using untreated measurements only.
- **Primary** (`bounded_*`). Include every peer within ±0.50 of the target reference level and ±0.15 of its signed gap. Set `--level-window` and `--gap-window` before testing. These are exploratory log₂ tolerances. `--min-controls` defaults to 20 as a reporting warning. It is not a power calculation. Leave zero or sparse support unresolved. Never widen the interval after seeing the response.
- **Sensitivity** (`nearest_*`). Take the closest 100 eligible genes, or all if fewer. Use Euclidean distance after dividing the two differences by their respective windows. Break ties by symbol. Rerun with `--neighbors 50` and `--neighbors 200` to check dependence on the chosen size. Inspect `within_n`, median signed level and gap differences from the target and the optional new pairs file. Neighbors outside the windows cannot repair missing support.
- **Four arms.** Gain is the decrease in absolute distance from the untreated reference. Oriented effect is the interaction multiplied by minus the sign of the lesion. Positive values oppose the initial direction. For each set, report its size, number closer, median gain, target gain minus that median, median oriented effect, counts at least as large as the marker on each metric and `joint_ge` on both simultaneously. Count ties. A large gain alone can accompany a general response. Inspect crossing, reference drift, activity, stress and composition. Never call a nonpositive gain or unfavorable interaction a selective reversal.
- **Stability.** Check `confirmed_n` against `n` before reading a small `joint_ge`. If few peers retain their signed deficit in evaluation, the marker may simply have a more reproducible baseline. Keep those peers in the denominator. `baseline_not_confirmed` on the target, `anchor_mismatch`, an unstable sign or a small or discordant initial gap precludes a reversal claim.
- **Projection.** Only the oriented drug shift and its background distribution are available. `oriented_ge` counts genes that move at least as far against the disease direction. Unknown quantities remain `NA`.
- **Decision.** Report numerator and denominator, matched median, excess, stability across splits and normalizations, strongest alternative and the functional measurement that would change the decision. `matched` means sufficient local comparators under the chosen convention. It assigns no benefit. These counts are descriptive, with correlated genes and repeated backgrounds. They provide no p-value, multiplicity correction, independent replication, efficacy estimate or automatic priority change.
