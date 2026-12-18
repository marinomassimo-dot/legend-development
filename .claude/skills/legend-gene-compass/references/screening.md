# Gene Compass 2.0 screening and replay

Use this workflow for a set of compounds, including those with no disease publication. The unit is a change in an RNA profile under a specified exposure. The output is a research queue. Review the [public checks and limitations](validation.md) before interpreting a position.

## Decide what should move

Begin with an untreated contrast, age, anatomical region, cell state and functional question. Record what supports changing each transcript, what might be compensatory and what could disprove the proposed direction. In [screening.json](screening.json) the default directions come from the [WWOX functional assessment](../../../../disease-models/wwox/research/drug_repurposing/gene_compass_20261215/README.md) and [cortical plan](../../../../disease-models/wwox/research/drug_repurposing/gene_compass_screen_20261215/plan.md). The reference is juvenile mouse cortex after neuronal Wwox deletion. Human symbols are approximate bridges. The plan selects ten target genes from a wider audit. The 184-symbol extraction panel includes controls.

| Program | Core direction | Support to inspect | Main rival |
|---|---|---|---|
| Inhibition | KCNC1, GAD1, SLC32A1 up | ARFGEF1 or ATP1A2 | Interneuron proportion, firing without effective output |
| Axonal support | MBP, PLP1, MAG, CNP, MYRF up | CMTM5 | Oligodendrocyte abundance or stage |
| Plasticity | ARC and EGR1 up | SLC16A7 or GAMT | General activity induction |

No lower target is justified in this preset. For another question copy the plan to a new file, set context, define up and down arrays and lock it independently with `--plan`. Supply matching long inputs. The raw cortical replay is restricted to its original plan. Never derive desired directions from drug responses. Preserve and watch lists cannot become core by accident. SLC7A11, for instance, carries a substrate and glutamate trade-off. Keep it visible without assigning a reward for either sign.

## Inputs

Use Python 3.10+ and local files. The cortical and masking scripts use NumPy. HDF5 readers also require h5py. Use a separate working directory outside the checkout for large inputs and outputs. No reader downloads files or requires a service. Run from the repository root in Bash.

```bash
S=.claude/skills/legend-gene-compass/scripts
C=disease-models/wwox/research/drug_repurposing/gene_compass_screen_20261215/coverage.tsv
T=/path/to/local/public-data
```

A long UTF-8 TSV has the columns below. Keep one source per release, assay scale and study design, with distinct filenames. Use exact compound IDs and contiguous, unique profiles. Keep salts, stereochemistry and formulations distinct. Never join by row position. Do not mix individual cells with independent units.

```text
profile_id	compound_id	compound	source	context	dose	time	gene	effect	evidence
s001	study:001	Example	study-v1	neurons	1 uM	6 h	ARC	0.23	measured
```

Use one finite signed contrast per exact symbol per profile. Input effects must already reference their matched controls. Omit unobserved values. Evidence is `measured`, `inferred` or `membership`. Membership is restricted to signed units in paired thresholded lists. Unlisted genes remain unknown. Generic profiles must supply their own coverage and exposure evidence. Standardize units upstream and retain originals. Split differing baselines, cell types, biological preparations and exposure units into separate contexts.

### Recreate public inputs

1. Place the [GSE110256](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110256) combined counts and series matrix in `$T/cortex` with their original compressed names. The reader verifies both against pinned hashes. The deposited 107-gene table alone lacks several early-response comparators.
2. Obtain [GSE92742](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE92nnn/GSE92742/suppl/) and [GSE70138](https://ftp.ncbi.nlm.nih.gov/geo/series/GSE70nnn/GSE70138/suppl/) Level 5 compound matrices, matching gene, perturbation and signature metadata. Verify compressed bytes against the corresponding release SHA512SUMS. Use the standard gene file, excluding the delta list. Set `T` to contain the compressed original names. A verified decompressed GCTX works too.

```bash
for g in GSE92742 GSE70138; do
    suffix=""
    if [ "$g" = GSE70138 ]; then suffix=_2017-03-06; fi
    prefix="$T/${g}_Broad_LINCS"
    python3 -B "$S/lincs_v2.py" --source "$g" \
      --gctx "${prefix}"_Level5_*.gctx.gz --coverage "$C" \
      --sig-info "${prefix}_sig_info${suffix}.txt.gz" \
      --gene-info "${prefix}_gene_info${suffix}.txt.gz" \
      --pert-info "${prefix}_pert_info${suffix}.txt.gz" --out "$T/$g.tsv"
done
```

3. Use the [ReFRAME continuous archive](https://perturbseqr.s3.amazonaws.com/ginkgo-reframe-deseq2.h5ad.zip) as `$T/profiles.zip` and optionally the [paired GMT](https://perturbseqr.s3.amazonaws.com/ginkgo-reframe.gmt.gz) as `$T/r.gmt.gz`. These are two views of the **same observations**. The first uses PubChem CIDs, the other uses exact source labels. The latter is a coverage check only. See [release and verification](https://github.com/MaayanLab/PerturbSeqr/tree/1ce1c0b68bf63f624d62ba79355a52e444af3391/libraries/ginkgo-reframe). Attribution under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) goes to Ginkgo Datapoints / Virtual Cell Pharmacology Initiative and the ReFRAME collection from Calibr-Skaggs at Scripps Research. LEGEND extracts a subset and computes directional projections.

```bash
python3 -B "$S/reframe_v2.py" --archive "$T/profiles.zip" --coverage "$C" --out "$T/reframe_dense.tsv"
python3 -B "$S/perturb_gmt.py" --gmt "$T/r.gmt.gz" --source Ginkgo-ReFRAME \
  --sha256 ed239d4bb0d543febba7a0ead558a63f63c35b982e724794cb63ef0011e774a7 --out "$T/reframe.tsv"
```

### Lock, run and verify

Any subset works. Keep sidecars adjacent to each input. Lock before viewing results, retain the first digest outside the output directory and record subsequent versions separately. A hash allows integrity checks. It is neither a signature nor proof of prospective registration.

```bash
common=(--cortex "$T/cortex" --input "$T/GSE70138.tsv" --input "$T/GSE92742.tsv"
        --input "$T/reframe.tsv" --input "$T/reframe_dense.tsv" --lock "$T/public-v2.lock")
python3 -B "$S/compass_v2.py" lock "${common[@]}"
python3 -B "$S/compass_v2.py" run "${common[@]}" --out "$T/public-v2"
# Set EXPECTED to the digest printed by run, retained independently.
python3 -B "$S/compass_v2.py" verify --out "$T/public-v2" --sha256 "$EXPECTED"
python3 -B "$S/concordance_v2.py" --out "$T/public-v2" --sha256 "$EXPECTED" \
  --provenance "$T/GSE92742.tsv.provenance.tsv" --provenance "$T/GSE70138.tsv.provenance.tsv"
```

Run independent public diagnostics as appropriate.

```bash
python3 -B "$S/benchmark_v2.py" --details
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 -B "$S/masked_v2.py" \
  "$T/cortex" "$T/GSE92742_Broad_LINCS_gene_info.txt.gz"
python3 -B "$S/light_check.py" --urls
# Place the ten listed GEO files in $T/light without renaming them.
python3 -B "$S/light_check.py" "$T/light"
python3 -B -m unittest discover -s "$S" -p 'test_*.py'
```

## Read the outputs

* `profiles.tsv` records the profile identity, raw trace, unavailable and inferred genes, direction counts, guard falls and missing product evidence. Coverage is ordered up, down, background. Codes m, i and - mean measured, inferred and missing. An unlisted sparse observation is unknown. A control row never enters the queue. Cortical v1 fields include the original rule, changed normalization, omission count, identifier-group comparison, and frequencies from matched panels for a single drug and the entire library. These frequencies refer to the **original core**. A blank numeric result is unavailable. See its basis, missing symbols and exposure count. NA marks an inapplicable or unavailable v1 check.
* Multiply down-target effects by −1. Require every core member. Use median for the first two programs and minimum for the third. For plasticity compute margin as the minimum minus the mean of nine early-response comparators. Rank by the smaller of minimum and margin. Both must be positive for a positive score. With at least 80% of comparators and at least two available, partial margins are separate exploratory strata. Membership, missing cores and inadequate backgrounds have no numerical rank. Preserve, stress and energy indicators remain visible alongside each score. A decline in a protected gene is a review flag, with no universal harm threshold.
* `compounds.tsv` takes the median within dose and time, then the median across distinct conditions. Keep release, context, program, evidence basis and coverage separate. Higher values have smaller ranks, ties share competition rank. Raw rank omits the margin. A positive count counts conditions. Check conflict both within and between conditions. The omission field detects whether any single condition can change positive versus nonpositive status. Weakest rank places each rival at its best observed condition and the focal entry at its worst. Top-ten stability under this bound is defined only for multiple conditions and more than ten entries. This stress test does not estimate uncertainty.
* `audit.json` reports assay denominators. Identities are local to a source. The cortical GSM represents one tested preparation per compound. Do not sum source-specific counts as unique compounds. `plan.lock.json` and `receipt.json` bind the inputs, scoring code and result bytes. Cross-release checks retain exact full chemical identity, comparable coverage, cell context and nominal exposures. They report both literal labels and a sensitivity to equivalent micromolar spellings. Retrieve the actual nominal condition before interpreting a median.
* The tables describe RNA opposition under the selected conditions. A ranking does not resolve cell abundance, maturation, timing, protein product, free brain exposure or function. Treat unmeasured checks as unresolved. Keep compounds from unrelated tissues in a separate review stream. Screening creates no clinical, pediatric or prescribing classification. Before changing a decision, review the original direction, matched controls, exposure evidence, counterevidence and functional endpoints using [the rest of the skill](../SKILL.md). For external comparisons use only independently frozen outputs. Keep the comparator outside this workspace and log no external names, scores or results here.
