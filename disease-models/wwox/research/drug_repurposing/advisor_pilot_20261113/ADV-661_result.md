# ADV-661 — Protein-directed reach restricted to the held "stability (rescuable window)" class

**Window:** IT Orchestrator, 2026-12-18. Public sources and held files only. Unit = the independent family (ADV-616 / ADV-659 count rule). Aggregate counts; no per-individual row, no individual linkage, no dose or regimen, no treatment claim. **Every class in this file is a computed prediction (ThermoMPNN ΔΔG, distance to the catalytic triad), never a measurement; every count that uses it is a prediction-weighted count, not a measured reach.** The reference genotype class appears only as a class statement (section 7).

Files: `ADV-661_compute.py`, `ADV-661_compute_output.txt` (rerun: `python3 -I ADV-661_compute.py`; reads `ADV-659_setB_families.tsv`, `ADV-616_families.tsv` and three held files under `analysis/data/`; writes nothing).

---

## 0 · The first thing to know: the classifier is one the repository has already withdrawn

The brief reads the held triage as saying that a missense allele in the "stability (rescuable window)" class is a stabiliser target. **[checked]** The repository itself says otherwise, in four places:
1. **`CLAIM 033`** carries the summary **"il ΔΔG non discrimina"** and **`DL-MECH-037`** in `research/discovery_ledger_current.md` is the propagation; the argument "7 of 13 pathogenic missense fall in the recoverable window, therefore misfolding dominance", which `CLAIM 019` had cited in support of the proteostatic hypothesis, is **explicitly demoted** there (`analysis/wave7_verification_mallaret_chain_20260922.md`, findings 1 and 2). Corrected 2026-12-18 after ADV's check: an earlier draft of this file attributed the correction to CLAIM 019; CLAIM 019 is where the withdrawn argument was cited, and I did not check whether it also carries the correction.
2. The same window classes P47T (the mildest phenotype, protein normal) and P47R (severe) as one class, and Q230P (protein not detected) as the same class again; the predicted ΔΔG ranks P47T above both.
3. `analysis/wwox_missense_stability_census_20260922.md` section 6.1: against the six WWOX missense variants that have any protein-level measurement, **the predicted ΔΔG ranking is inverted**; only one of the six has a measured turnover, and that one is ClinVar Benign.
4. `analysis/q230p_true_frontier_20260922.md` (SUP-3): the heuristic is marked SUPERSEDED; `wave7_verification_mallaret_chain_20260922.md` finding 3 says what does discriminate: burial and distance to the active site, not ΔΔG.

So the restricted count below is **what the withdrawn heuristic would count**, kept because it was asked for and because the comparison is informative; it must not be read as the number of families with an actionable allele. **Dated disagreement line, both readings, not adjudicated here (2026-12-18).** *Reading 1 (the brief):* the held allele-level triage separates rescuable-window alleles from catalytic and tolerant ones, so restricting to the window gives a predicted-actionable reach. *Reading 2 (this window):* that triage is a heuristic the repository demoted for lack of discrimination; the restriction is a defined, reproducible filter, and its output is a count of predictions that have never matched the measured abundance data held.

## 1 · Can the triage be joined to the table? (the brief's stop condition)

- The held allele-level file (`WWOX_pathogenic_missense_classified.csv`) has **13** alleles. Set B carries **19 distinct missense alleles**; **5** are in the held file (P47R, P47T, Q230P, T12M, G372R). **13 of 30 families** have at least one allele in it and **8 of 30** have all their missense alleles in it. The join covers fewer than half the families on the held rows alone, so it cannot stand by itself.
- **The held residue-level file** (`WWOX_residue_rescuability.csv`, 414 residues) covers every position, and **the held saturation file** (`WWOX_ThermoMPNN_saturation.csv`) gives the predicted ΔΔG for every substitution. **[checked]** The rule "catalytic if the residue class is catalytic; otherwise stability if the allele's ΔΔG is at least 0.8; otherwise tolerant/other" **reproduces all 13 held allele rows exactly** (class and ΔΔG; asserted in the script). I therefore extend the held classification to all 19 alleles with that rule, and **label the extension as derived**, not as the held classification. The brief's stop rule is not triggered: the join is possible, through the rule, and the held-only bounds are shown beside it.
- Alleles outside the substitution triage: **in-frame exon deletions** (A: 7 families; B: 1, B02), the **start-loss allele** of B30, and the two families with a second allele unstated (B16, B18) and the pair of B09 (handled as bounds over the three possible pairs).

## 2 · The 19 missense alleles of set B and their classes

| Class (rule-extended) | Distinct alleles | Which |
|---|---|---|
| stability (rescuable window) | 11 | P47R, P47T, Q230P, G137E, H150P, K200E, T358I, G372R, L239R, C362R, A363P |
| catalytic/active-site | 1 | S259P (B25) |
| tolerant/other | 7 | S318L, E17K, S304F, S304Y, T12M, I136V, H78Y |

All 19 are reported as pathogenic in the compilations. **Seven of 19 reported-pathogenic alleles are called tolerant by the predictor: that is a predictor miss, not a result about the alleles** (section 5). I136V is stability in the held residue file but tolerant by allele (ΔΔG 0.59); H150P is the reverse (residue class tolerant, allele ΔΔG 2.60); both are stated in the output.

## 3 · Protein-directed reach, restricted

Set B (30), substitution alleles only; "any" = at least one allele in the class; "both" = every allele in the class; ranges are lower-upper over the unknown alleles (B09 pair, B16 and B18 second allele):

| Class restriction | any-allele | both-allele |
|---|---|---|
| ADV-659 reference: any missense (no restriction) | 30/30 | 15-17/30 |
| **stability window, rule-extended (derived)** | **21/30 (52-83 %)** | **11-13/30 (lower 22-54 %)** |
| stability window, held classification only (allele absent = unknown) | 11-29/30 | 7-16/30 |
| not catalytic (stability or tolerant/other) | 29/30 | 15-17/30 |
| tolerant/other only (questions, not reach) | 9-11/30 | 3/30 |
| catalytic/active-site only | 1-3/30 | 0/30 |

**Lineage-collapsed (23 lineages, the ADV-659 groups; ranges over the representative chosen per lineage):** stability window any 14/23, both 5-8/23 (against 23/23 and 9-12/23 unrestricted).

**On the resolved 72 families (A + B).** Set A has no substitution allele (its 7 in-frame families are outside the triage). So the restriction only changes the B contribution:

| Protein-directed class | any-allele | both-allele |
|---|---|---|
| unrestricted, missense or in-frame (ADV-659) | 37/72 (40-63 %) | 17/72 (15-35 %) |
| unrestricted, missense only | 30/72 (31-53 %) | 15/72 (13-32 %) |
| **stability window, rule-extended (prediction-weighted)** | **21/72 (20-41 %)** | **11/72 (9-25 %)**, upper 13 |
| stability window, held classification only | 11-29/72 | 7-16/72 |

## 4 · What the restriction does to the comparison between modality classes

On the both-allele bound, the cleaner comparison adopted in ADV-659:

| Class | both-allele on the resolved 72 | Wilson 95 % |
|---|---|---|
| protein-directed, unrestricted | 17/72 | 15-35 % |
| **protein-directed, stability window (prediction-weighted)** | **11/72** | **9-25 %** |
| canonical splice | 9/72 | 7-22 % |
| nonsense (readthrough) | 7/72 | 5-19 % |

**With the window applied the three intervals overlap almost completely.** On reach, the protein-directed class is no longer separated from the splice and nonsense classes (11 against 9 and 7). On the any-allele bound the same happens (21/72 against 16/72 splice and 15/72 nonsense). The ordering "protein-directed ahead on reach" therefore survives **only if the withdrawn window is not applied**, and applying it does not make the class actionable, because the window did not discriminate. **Net:** reach cannot order these classes; what would is a measurement on set B alleles, of which only a handful exist (the census lists six variants with any protein-level datum across the gene).

## 5 · The tolerant/other calls on pathogenic alleles

Of the 30 families, 9 to 11 carry at least one allele called tolerant/other by the rule (S318L in B02 and B08; E17K in B06, B22, B24; S304F in B06; T12M in B26; S304Y in B27; I136V in B29; H78Y in B30). Each is a published, reported-pathogenic allele; the predictor calls it tolerant. As the brief says, this is **a question, not a reach**. Two readings the data do not separate: the predictor misses a destabilising effect, or the mechanism is not stability (splice proximity for E17K, S318L, I136V is annotated in ADV-659; a charge change before the first WW domain for E17K; a function loss for catalytic-region alleles). S318L is the one tolerant call with an RNA examined (negative, in leukocytes).

## 6 · What the restriction does and does not carry

- **Prediction-weighted:** ΔΔG from a deep-learning predictor never calibrated on a WWOX measurement; distance to the catalytic triad from a monomer model (WWOX homodimerises through the SDR and the interface was not modelled, the repository's own limit).
- **Protein abundance is only one of several things a missense allele can break.** An active-site or cofactor-site substitution is not rescued by stabilising the fold; a "stable but inert" protein is a demonstrated WWOX phenotype (P282A, held). The catalytic class holds only B25's S259P here (1 to 3 families by the rule's bounds).
- The restriction removes 9 of 30 families on the any-allele bound, but **14 of the 21 retained families carry Q230P or L239R** (9 and 5 families, B09's Q230P membership unresolved; collapsed to lineages, 14 of 23 are retained). The retained count is dominated by two recurrent alleles whose fold fate is unmeasured or, for Q230P, discordant with its prediction.

## 7 · The reference genotype class (a class statement, never a share)

The reference genotype is an N/M class (canonical acceptor of the terminal exon 9 plus a destabilising missense). In the N/M subgroup of set B (12 families), the missense partner is a stability-window allele in 7, tolerant/other in 4 and catalytic in 1 (B25). This describes how the predictor sorts the missense alleles of published N/M families; it says nothing about the reference allele, whose own call is a prediction and which is not in the held classification. **[prediction]** If the reference genotype's missense allele is a stability-window allele, it would sit with the larger part of the published N/M families; no measurement of it exists.

## 8 · Residual

- 14 of 19 set B missense alleles are not in the held classification (rule-extended only).
- 7 in-frame families in A, B02 in B, B30's start-loss allele: outside the substitution triage.
- B16, B18: second allele unstated; B09: pair unresolved. All handled as bounds.
- Two of the 19 alleles (H150P, I136V) get a different class from the held residue-level file than from the allele-level rule; the output lists them, and the rule's allele-level class is the one used.
- No wet or structural analysis was added; the burial discriminator the repository names (relative accessibility) was **not** recomputed here. A follow-up that uses burial and distance to the active site, which the repository says do discriminate, would be a different classifier and should be pre-registered before its output is read.

## 9 · What changes, and what does not

- **Decision effect:** the statement "protein-directed class ahead on reach alone" holds for the unrestricted count and **does not hold once the held window is applied** (section 4), and the window is one the repository withdrew. Whether to order laboratory briefs by reach is therefore weaker than ADV-659's headline suggested; the both-allele unrestricted bound (17/72) is a count of alleles of a protein-directed type, not of actionable ones.
- **No rank, qualification or evidence label changed; no commit candidate; no propagation.** RP-064 receives a pointer. A dated line on RP-015 is owed only if ADV agrees that the "stability window" sentence there depends on the withdrawn heuristic; I did not check RP-015's text for that.

## 10 · What I checked, beside what I infer

**[checked]** the held 13-row classification against the saturation file and the residue file (rule reproduces 13/13; the saturation index is residue number minus one, verified on the held rows); the self-declassification in the four places of section 0. **[checked]** the unrestricted reference numbers equal ADV-659's. **[inferred]** the catalytic/stability threshold of the held rule (any value between 3.4 and 6.8 for the distance gives the same 13 rows; I used the residue file's own class instead of a distance threshold); the explanations of section 5; the lineage groups (inherited from ADV-659).
