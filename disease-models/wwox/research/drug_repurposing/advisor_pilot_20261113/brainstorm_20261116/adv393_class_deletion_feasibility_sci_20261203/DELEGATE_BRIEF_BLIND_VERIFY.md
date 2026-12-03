# Delegate brief: blind recompute and verbatim check (ADV-393, SCI, 2026-12-03)

You are an independent verifier. Hypothesis-level mouse-genetics bookkeeping only: no drug, dose, regimen or individual-level information is involved, and nothing here is medical advice. Do not contact anyone, do not buy anything, do not fetch any web page: you read local files only. Do NOT open any file under `disease-models/` (stay blind to the producer's numbers); the only paths you may read are the ones named below. Write your answer to `delegate_blind/RESULT_BLIND_VERIFY.md` in the folder `/home/desktop/legend-development/.claude/worktrees/sci_adv393_20261203/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv393_class_deletion_feasibility_sci_20261203/` (create `delegate_blind/`). Report with the cost line: your model and effort as you can read them back.

## Part A: recompute from the inputs (write your own small stdlib script, run it with `python3 -I`, keep it in `delegate_blind/compute.py`)

Inputs: S1 = 36 bursting slices of 42 knockout slices from 24 mice (reference incidence p_ref = 36/42). Slices per animal m = 42/24. Threshold incidences p_hi = 0.43 and p_lo = 0.17. Two-sided alpha 0.05 (z = 1.959964), power 0.80 (z = 0.841621).
Formula (two proportions, equal groups, normal approximation): n per group = (z_a * sqrt(2 * pbar * (1 - pbar)) + z_b * sqrt(p1 * (1 - p1) + p2 * (1 - p2)))^2 / (p1 - p2)^2, with pbar = (p1 + p2) / 2. Round up after multiplying by the design effect DE = 1 + (m - 1) * rho.
Compute, for rho = 0, 0.3 and 0.6: (A1) slices per group and animals (slices / m, rounded up) to separate p_hi from p_lo; (A2) the same to separate p_ref from p_hi; (A3) pups to breed per arm for a genotype fraction of 1/4, 1/8 and 1/2, from the animals of A1 (animals / fraction, rounded up), and litters needed at 5, 6 and 8 pups per litter (rounded up); (A4) the total knockout animals for two class arms (A1 at rho 0.3) plus one reference arm (A2 at rho 0.3), the pups at fraction 1/4 and the litters at 6 per litter.
Timeline (A5), weeks: carriers arrive at week 12 or week 16; generation-1 pups are born 3 weeks later; they are breeders 8 weeks after birth; generation-2 pups are born 3 weeks after that; slices are cut 2 weeks after birth of generation 2. Give the week of the first slice for both arrival weeks, and in months at 4.345 weeks per month.
State every ambiguity you met in one line each.

## Part B: verbatim checks of saved public-catalogue pages (read-only, local)

Raw pages are under `/home/desktop/.claude/jobs/20c9eb55/tmp/` (subfolders `mgi/`, `imsr/`, `jax/`, `impc/`). HTML pages embed JSON with escaped characters (for example `<` for `<`), so search for plain words, not symbols. For each numbered claim below, say VERIFIED (the quoted words occur in the named file, give the exact surrounding string up to 200 characters), NOT VERIFIED, or DIFFERENT (what the file says instead). Do not reconcile two statements that disagree: report both.

1. `mgi/MGI_5499851.html` (allele Wwox tm2Ria): the text says "0 strains available" for mouse strains and "0 lines available" for cell lines.
2. `mgi/MGI_4415791.html` (Wwox tm1Mald): "1 strain available"; and `imsr/al_MGI_4415791.tsv` has a data row with Strain ID JAX:028057, repository JAX, state sperm.
3. `jax/s028057.html`: contains the words "Cryorecovery", "recovered in 12-16 weeks", "Heterozygous or Wildtype for", "2 carriers minimum", "viable and fertile with no reported abnormalities", and "could vary from that originally described on a mixed".
4. `jax/s005628.html` (Emx1-Cre): contains "Available for Registering Interest" and "Not available for ordering yet"; and `imsr/cre_MGI_2684610.tsv` has a row with Strain ID JAX:005628 and state `live`. Report both as found.
5. `jax/s005359.html`: contains "third to fourth postnatal week".
6. `jax/s017320.html` contains "unwanted germline recombination"; `jax/s003966.html` contains "male germline".
7. `mgi/phenoallele.rpt`: the line for `Wwox<tm2Ria>` has the words "Conditional ready" and the PMID 23254685; the line for `Wwox<tm1Mald>` has "Conditional ready" and PMID 19936220.
8. `mgi/rosa.html` contains "52.73 cM"; `mgi/c_MGI_2684610.html` contains "37.21 cM"; `mgi/MGI_4415791.html` contains "60.99 cM".
9. `impc/wwox_gene.json`: the field `null_allele_production_status` is "Withdrawn".
10. `/home/desktop/legend-development/files/fulltext/PMID33914858_Repudi2021_Brain_operator_supplied.txt` (two-column text, words may be interleaved with the neighbouring column): contains "Rosa26-loxp-STOP-tdTomato" and "mixed genetic background", and "Olig2" and "GFAP-Cre".
11. `/home/desktop/legend-development/files/fulltext/PMID34634460_PMC8609180_efetch_2026-12-01.xml` (XML, strip tags): contains "Abdeen et al., 2013", "JAX stock #003966", and "between 3 and 4 postnatal weeks".
12. `imsr/wwox_states.tsv` (IMSR gene-level report): among rows whose Allele Symbol column starts with `Wwox<`, how many distinct (Strain ID, State) pairs are there and what are they? Does any of those rows have Strain ID starting with `JAX:`? Report plainly.

Return a table with one line per claim and the Part A numbers. Do not write anything outside `delegate_blind/`.
