# ADV-563 result: does any Pvalb direction survive a ladder of inhibitory-identity rules in GSE158684? (SCI window 2026-12-06)

Research use only. Not medical advice. Reference genotype class only. No dose, regimen or exposure figure of any drug is written here. No external report, no outside contact, no delegate. Reading depth: held deposit files recomputed (sha256 of the six files verified against `files/geo/GSE158684/SHA256SUMS`: all OK); earlier packages IT13b and IT14 p1b read at README and PRE_ANALYSIS level, their numbers quoted as theirs and not recomputed except where stated.

Unit: GSE158684, mouse hippocampal nuclei, P17, neuron-targeted deletion; one pooled matrix per genotype (control 3182 nuclei, knockout 2920), library of origin lost, so n = 1 per genotype; nuclei are not replicates. No test, no p-value, no biological direction claim.

## Answer first

1. **No single direction survives every rule, and none is reliable.** Pre-registered ladder: 12 evidence rules x 5 excitatory-exclusion levels = 60 cells (`out/ladder_results.tsv`). A cell is evaluable when the two arms together hold at least 5 Pvalb-positive nuclei: 41 of 60 are. Among them the knockout Pvalb-positive fraction is lower in 33, higher in 7, tied in 1. By the pre-registered thresholds (stable if >= 90 percent share a sign, classification-driven if each sign has >= 25 percent) the verdict is neither: **intermediate** (80.5 percent KO-lower, 17.1 percent KO-higher).
2. **The ADV-562 "flip" is a flip between an unreadable cell and the rest.** The STRICT rule (S2 x X3) holds 1 versus 2 Pvalb-positive nuclei, so its sign is thin and carries no direction; the A2 rule (18 versus 9) points the same way as 24 of 24 cells that keep nuclei carrying excitatory-marker UMI (X0 and X1 levels, every evidence rule: ratio of fractions KO/control 0.31 to 0.70). "Opposite directions under two rules" (ADV-562 section 4 and the addendum update) should read "one rule yields no readable direction".
3. **Where the sign is readable it is KO-lower, and it comes from two places that undermine it.** (a) Nuclei with any excitatory-marker UMI: of the Pvalb-positive nuclei that carry any Gad1, Gad2 or Slc32a1 UMI, 27 of 31 (control) and 13 of 16 (KO) also carry Slc17a7, Camk2a or Satb2 UMI; 59 of 70 control and 31 of 37 KO Pvalb UMI in the whole deposit sit in such nuclei. (b) The top third of total UMI per nucleus (pooled terciles, edges 2870 and 6806 UMI): in G1 the control has 24 of 213 Pvalb-positive nuclei against 9 of 184 in the KO (ratio 0.43), whereas in the lower two thirds together the counts are 2 of 287 against 5 of 307 (table 3, post hoc) and the sign alternates between strata. Pvalb is a low-count gene (one or two UMI per positive nucleus), so detection tracks depth.
4. **Sst, the contrast, is stable KO-higher: 58 of 58 evaluable cells** (2 thin). But the same direction holds in all nuclei (6.0 versus 9.9 percent) and in nuclei with no GABA-gene UMI (5.4 versus 9.1 percent), so it is a pool-level shift, not a property of inhibitory identity.
5. **Decision this changes.** The sentence "PVALB down in inhibitory nuclei" (ketamine README:16, baclofen chiral-window note:27) may **not** be carried as a Wwox datum: one pool per arm, sign alternates among low-count cells, the readable sign sits in nuclei that also carry excitatory-marker UMI (ambient RNA, doublets or a non-interneuron Pvalb source; not separated here) and in the highest-depth third. It is also not refuted: it is the sign of the permissive cells and of the whole deposit. RP-019 row: "PV is not a target on held data" and the 2026-11-20 addendum conclusion ("cannot inform the PV question") stand; one refinement (wording for ADV below).

## 1. Duplicate check by content (done before the ladder)

ADV-563's duplicate_check says no assignment ran a ladder or a third rule. By content that is true for a ladder, and not true for rule variants: IT13b (`snrna_it13b_pv_20261031`) ran PV-A and a Pvalb-independent proxy PV-B on its own class rule and a post hoc doublet variant S2, and IT14 p1b (`gse158684_verify_it14_p1b_20261101`) ran five rules (R0, R1, R2, NAIVE, R3) with Pvalb-positive inhibitory nuclei 4 versus 2 (R0, R1) and PV-A 3/80 versus 5/125 in the producer (the verifier recorded that the sign of PV-A is opposite between producer and verifier, and that no rule gives a Fisher p below 0.2). Not found after: strings "GSE158684" and "ladder" across `.md` and `.tsv` under `drug_repurposing/`, README and PRE_ANALYSIS of the two packages read in full, 2026-12-06: no package that varies the excitatory exclusion and the evidence threshold together, or that uses a lineage panel disjoint from Gad1, Gad2 and Slc32a1. Overlap with earlier work: the IT14 R0/R1 count 4 versus 2 and this ladder's S1 x X0 count 31 versus 16 are different sets (nucleus classifications differ); nothing was reused.

## 2. Pre-registration and its fate

`PREREGISTRATION_20261206.md`, commit 8029bcdd1, written and committed before the script ran (git order, not a tool timestamp). What was known before: ADV-562 counts and the IT13b/IT14 statements quoted there; no ladder cell.

| Prediction | Outcome | Evidence (rule ids as in `ladder_results.tsv`) |
|---|---|---|
| P1 Reading C: KO-higher or tie at X3, X4 with evidence >= 2; KO-lower at X0 and X1; flip tracks exclusion more than threshold | **Partly holds, weakly.** X0, X1: 24 of 24 KO-lower. Reading C as defined does not hold (KO-higher is 17.1 percent of evaluable cells, below 25 percent). At X3 and X4 only 8 cells are evaluable: 5 KO-higher, 2 KO-lower, 1 tie, each with 3 or 4 Pvalb-positive nuclei per arm | `ladder_summary.json` |
| P2 evaluable cells under X3/X4 at most 40 percent | **Holds**: 8 of 24 (33 percent) | |
| P3 Sst stable KO-higher | **Holds**: 58 of 58 evaluable | Sst contrast |
| P4 Gad1-only, Gad2-only and S2 sets differ by more than 2-fold | **Half**: Gad1 500 versus Gad2 311 nuclei (control; 1.6-fold), but both are 6.8 to 10.9-fold the strict set (46) | overlap block of `ladder_summary.json` |
| Counterexample to independence of the lineage panel (overlap > 90 percent) | **Not met**: L2 x X3 holds 385 (control) and 308 (KO) nuclei, containing 45 of 46 and 51 of 58 strict nuclei; Jaccard 0.12 and 0.16 | lineage panel Dlx1, Dlx2, Dlx5, Dlx6, Arx, Erbb4 (all present in the feature table) |

Two readings stated in advance: classification-driven or stable. The observed pattern is a third one: **count-limited and depth-carried** (sign readable only where there are at least 8 Pvalb-positive nuclei per pool, and there it is KO-lower and sits in nuclei with excitatory-marker UMI and in the high-depth third).

## 3. Tables

**Table 1: Pvalb-positive fraction of inhibitory nuclei per rule (control, KO; counts of positive nuclei in parentheses).** Evidence rules by exclusion level; "thin" = fewer than 5 positive nuclei in the two arms together (no sign). Source: `out/ladder_results.tsv`, one row per cell. Replicate unit: one pool per arm.

| Evidence rule | X0 none | X1 inh > exc | X2 E <= 1 | X3 E = 0 | X4 E+ = 0 |
|---|---|---|---|---|---|
| G1 Gad1 >= 1 | .052 (26) / .029 (14) | .064 (14) / .032 (8) | .028 (5) / .018 (4) | .018 (2) / .023 (3) KO-higher | .020 (2) / .033 (3) KO-higher |
| G1b Gad1 >= 2 | .097 (17) / .046 (8) | .089 (10) / .040 (5) | thin | thin | thin |
| G2 Gad2 >= 1 | .077 (24) / .034 (10) | .079 (14) / .032 (6) | .039 (5) / .028 (4) | thin | thin |
| G2b Gad2 >= 2 | .088 (14) / .039 (6) | .064 (8) / .029 (4) | thin | thin (0 / 0) | thin (0 / 0) |
| V1 Slc32a1 >= 1 | .137 (10) / .042 (4) | .132 (5) / .046 (3) | .111 (3) / .039 (2) | thin (2 / 0) | thin (2 / 0) |
| S1 sum >= 1 | .047 (31) / .025 (16) | .060 (16) / .029 (9) | .033 (8) / .020 (6) | .027 (4) / .017 (3) | .032 (4) / .023 (3) |
| S2 sum >= 2 | .096 (26) / .045 (12) | .079 (13) / .042 (8) | .043 (4) / .033 (4) | thin (1 / 2; **STRICT**) | thin (1 / 2) |
| S3 sum >= 3 | .109 (21) / .049 (9) | .082 (12) / .039 (6) | .040 (3) / .024 (2) | thin (1 / 0) | thin (1 / 0) |
| S5 sum >= 5 | .103 (12) / .057 (7) | .101 (10) / .045 (5) | thin | thin | thin |
| T2 two of three genes | .115 (22) / .047 (9) | .093 (13) / .040 (6) | .052 (4) / .033 (3) | thin | thin |
| L1 lineage panel >= 1 | .029 (32) / .019 (20) | .066 (14) / .033 (8) | .014 (9) / .014 (9) KO-higher | .0089 (4) / .0089 (4) tie | .0076 (3) / .0114 (4) KO-higher |
| L2 lineage panel >= 2 | .041 (32) / .029 (18) | .070 (14) / .036 (8) | .017 (9) / .020 (9) KO-higher | .010 (4) / .013 (4) KO-higher | .009 (3) / .015 (4) KO-higher |

Cells without a remark are KO-lower. Anchor, from ADV-562 (not re-derived): A2 rule 18 of 246 versus 9 of 293 (.073 versus .031), KO-lower. Inhibitory set sizes (control / KO) run from 500 / 491 (G1 x X0) down to 16 / 33 (V1 x X3). L-rule sets at X2 to X4 are 337 to 640 nuclei with Pvalb fractions of about 1 percent: with the exclusion applied the lineage panel selects many nuclei without a GABA gene, so these cells are not clean inhibitory sets (Erbb4 and Dlx genes are not exclusive to interneurons in a nuclear matrix; not tested).

**Table 2: Sst for contrast (same sets).** KO-higher in 58 of 58 evaluable cells; for example G1 x X0 38 of 500 versus 66 of 491 (.076 versus .134), S1 x X0 55 of 658 versus 81 of 648, S2 x X3 (STRICT) 5 of 46 versus 10 of 58 (as in the 2026-11-20 addendum). Sst fraction among all nuclei .060 versus .099 and among nuclei without a GABA-gene UMI .054 versus .091 (table 3), so the Sst shift is not specific to inhibitory nuclei.

**Table 3 (POST HOC, not pre-registered; `posthoc_depth_and_excitatory_split.py`, `out/posthoc_depth_and_excitatory_split.tsv`).** Pvalb-positive nuclei, control / KO, with the fraction in parentheses.

| Universe | all depths | low third of total UMI (to 2870) | middle third (2870 to 6806) | top third (above 6806) |
|---|---|---|---|---|
| all nuclei (3182 / 2920) | 53 (.0167) / 33 (.0113), ratio 0.68 | | | |
| any GABA-gene UMI (658 / 648) | 31 (.047) / 16 (.025), 0.52 | S1: 2 of 115 / 3 of 158 | S1: 3 of 260 / 4 of 249 | S1: 26 of 283 / 9 of 241 (.092 / .037, 0.41) |
| GABA-gene UMI and E = 0 (151 / 182) | 4 (.027) / 3 (.017), 0.62 | | | |
| GABA-gene UMI and E > 0 (507 / 466) | 27 (.053) / 13 (.028), 0.52 | | | |
| no GABA-gene UMI (2524 / 2272) | 22 (.0087) / 17 (.0075), 0.86 | | | |
| G1 | | 0 of 74 / 1 of 110 | 2 of 213 / 4 of 197 | 24 of 213 / 9 of 184 (.113 / .049, 0.43) |
| G2 | | 1 of 40 / 2 of 41 | 2 of 105 / 1 of 99 | 21 of 166 / 7 of 158 (.127 / .044, 0.35) |

Reading: most Pvalb-positive inhibitory-evidence nuclei fall in the top depth third (S1: 26 of 31 control, 9 of 16 KO), and in the lower two thirds the counts are 5 versus 7 (S1) with ratios on both sides of 1 (1.09 and 1.39). The knockout deficit is therefore carried by the high-depth third in this deposit, where the control pool also has the larger share of Pvalb-positive nuclei. Whether depth is a technical difference between pools, a property of which nuclei express Pvalb, or an ambient effect is not separable with one pool per arm.

## 4. What this changes, and what it does not

- Carried as a Wwox datum: nothing. Carried as an observation about the pools: "In the two GSE158684 pools the Pvalb-positive fraction among nuclei with any Gad1, Gad2 or Slc32a1 UMI is lower in the knockout pool (S1 x X0: 31 of 658 against 16 of 648), the sign is KO-lower in 33 of the 41 rules that have at least 5 positive nuclei and in every rule that keeps nuclei with excitatory-marker UMI, and it is not readable in the strict rule (1 against 2); most positive nuclei also carry excitatory-marker UMI and sit in the top third of total UMI; one pool per genotype, no test."
- For the two cards: the "30 to 10 UMI" sentence is the A2 cell of this ladder and is consistent in sign with the permissive cells; a dated line from the card owner would add: one pool per arm, the rule, and the fact that the strict set has 1 versus 2 positive nuclei. Not edited here (no card, no continuous_compounds file touched).
- ADV-562 correction to carry: its section 4 and the addendum update call the two rules "opposite"; the strict rule is count-limited (3 positive nuclei in total), so its sign is undefined, not opposite.
- RP-019 row: unchanged in conclusion. The revival trigger (fate-mapped interneuron count with the PV fraction per animal; a second independent report; PV-identified physiology) is untouched.
- Not shown: that the Pvalb signal in nuclei with excitatory-marker UMI is ambient or doublet (a Pvalb-expressing non-interneuron source, for example in the hippocampal pyramidal compartment, is not excluded by these files; no source was opened on that question); that depth is technical; that either direction is biology.

## 5. Path and cost

(a) First useful finding: the ladder table (60 cells), in which the strict cell proved to be thin; second, the post hoc split that located the sign in the top depth third. (b) Route: held files only, numpy, two scripts (`ladder_inhibitory_rules.py`, `posthoc_depth_and_excitatory_split.py`), runtime about a minute each; no web, no PubMed, no delegate; one command was refused at the classifier stage once for lack of a verdict and was rerun as instructed; the worktree guard refused one compound shell command, split and rerun; no content refusal, no 403 or challenge. (c) Lateral link: the same pooled-count limit that makes Pvalb unreadable here (1 or 2 UMI per positive nucleus) affects any marker-level claim from the deposit; Sst moves the same way in all nuclei, which suggests an ambient or pool-level contribution that a replicate design would separate. (d) Comparable earlier search: IT14 p1b ran five rules at one level of exclusion; this ladder adds the exclusion axis and a lineage panel; no time estimate for the earlier packages is held. (e) Own cost (`session_model_census.py --json --dir`, measured before this line was added): 26 turns, model claude-sonnet-5-5 throughout, effort high, no delegate; birth context 32810, peak context 113072, output 33487 tokens, cache read 1840084, cache creation 102367 (the transcript is the orchestrating window only; a few turns after the census, the commit and landing, are not in it).

## 6. Validation rule

- Decision named: whether "PVALB down in inhibitory nuclei" may be carried as a Wwox datum from GSE158684, and what the RP-019 row says about the nuclear deposit.
- Minimum useful result: the 60-cell table with sign per rule, Sst contrast and the stability verdict; met.
- GO action: ADV keeps RP-019 unchanged, corrects the "opposite" wording of ADV-562 and the addendum update, and sends the card owner the dated line of section 4 (pool count, rule, thin strict cell). The next measurement that would settle direction is per-library counts (SRA SRP285669 re-aggregation) or PV-identified physiology, as already stated in RP-019.
- NO-GO consequence: if ADV judges the nuclear deposit irrelevant to RP-019, nothing changes; the sentence remains an A2-cell observation on one pool.
- Inconclusive use: the verdict "intermediate" is a count-limited result; do not quote a ratio from a cell with fewer than 5 positive nuclei in the two arms together, and do not quote any ratio as a Wwox finding.
