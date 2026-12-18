# ADV-663 — Step 1 of the burial discriminator pre-registration: the six-row table, and the verdict

**Window:** IT Orchestrator, 2026-12-18. Held inputs only (the AlphaFold model `analysis/data/WWOX_Q9NZC7_AlphaFold.pdb`, sha256 prefix `ccbc3367c4fe`, and the held script `analysis/scripts/residue_context.py`, NumPy only, no network). No new dependency, service or window. No individual-level datum, no dose, no treatment claim. Every value below is a geometric model output on a monomer, not an experimental result. The classifier was fixed and committed **before** any value was computed: `ADV-663_classifier_definition.md` (commit `0419434b9`). Files: `ADV-663_compute.py`, `ADV-663_compute_output.txt`.

## Verdict, stated first
**By the pre-registration's own rule the classifier is FALSIFIED: the first falsifier trips, and no family count is derived.** The second falsifier passes. The first one trips **by construction**, not because of anything in the data (section 3).

## 1 · The six-row table (plus the named comparator)

Classifier: ACTIVE_NEAR if the distance to the catalytic triad (281, 293, 297) is at most 10 Å; otherwise BURIED if relative accessibility is below 0.10; otherwise PARTIAL if below 0.30; otherwise EXPOSED_FAR. Pre-registered expectation: ACTIVE_NEAR or BURIED goes with loss of abundance or function; EXPOSED_FAR does not; PARTIAL no prediction.

| Variant | Residue | relSASA | Distance to triad (Å) | Class | Measured protein-level result (census 6.1) |
|---|---|---|---|---|---|
| P47T | 47 | 0.286 | 51.4 | PARTIAL | normal abundance, two matrices |
| A141T | 141 | 0.000 | 21.3 | BURIED | reduced abundance, blood lysate |
| P282A | 282 | 0.058 | 3.9 | ACTIVE_NEAR | no stability defect (transgene, positive control) |
| G372R | 372 | 0.163 | 17.8 | PARTIAL | "barely any signal", organoid |
| Q230P | 230 | 0.000 | 8.2 | ACTIVE_NEAR | not detected, patient fibroblasts |
| P252A | 252 | 0.461 | 25.7 | EXPOSED_FAR | accelerated degradation, lysosome-rescued, transgene |
| *P47R (comparator only)* | 47 | 0.286 | 51.4 | PARTIAL | *not one of the six: severe phenotype, never tested at protein level* |

Descriptive reading, no statistic (n = 6, and the six measurements are not commensurable with one another, as the census says): A141T and Q230P go in the predicted direction; P252A (EXPOSED_FAR) contradicts the prediction, since its turnover defect is demonstrated, although it is ClinVar Benign and was measured as a transgene in carcinoma lines; P282A is ACTIVE_NEAR with no stability defect, which the pre-registration's "abundance or function" cannot assess, because that source measured stability and not function; P47T and G372R are PARTIAL, where no prediction was made.

## 2 · The two falsifiers

- **P47T against P47R: same class (PARTIAL) — falsifier 1 TRIPS.** The two substitutions are at the same residue (47), whose accessibility and distance are one pair of numbers.
- **P47T against Q230P: different classes (PARTIAL against ACTIVE_NEAR) — falsifier 2 PASSES**, and it passes for every combination of the cut-offs I tried as a check (distance 5 to 12 Å, burial 0.10 or 0.20): P47T stays PARTIAL, Q230P is BURIED or ACTIVE_NEAR. This is the pair the withdrawn window grouped, and a position classifier does separate it.

## 3 · Why falsifier 1 cannot be passed by this classifier (a design point, not a result)

Burial and distance to the active site are properties of the **position**. Any classifier built on them alone gives every substitution at a residue the same class. P47T (protein normal) and P47R (severe) are the same residue, so the first falsifier is **tripped for every position classifier, whatever the structure says**. The pre-registration describes it as asking whether the classifier "is measuring the residue, not the substitution"; the answer for this classifier is yes, by definition. What the pre-registered claim ("a buried position, or a position close to the active site, is associated with loss of abundance or function") can be tested against is the **second** falsifier, which it passes. So the outcome is two readings, which I do not adjudicate:
- *Reading 1 (the rule as written):* falsified, stop. In-silico ordering by this classifier is closed.
- *Reading 2:* the position claim is not falsified (falsifier 2 passes, of the 3 buried or near-active variants, 2 match and 1 (P282A) cannot be assessed; one contradicting row among the exposed ones, P252A); what is falsified is the idea that any position classifier can also resolve substitutions at one residue, which nobody claimed.
A substitution-aware classifier (burial together with the type of change at that position) would be a different classifier; **its pre-registration is ADV's to write**, with its own falsifier fixed in advance. I did not build or run one.

## 4 · What I did not do, and why
No family count, no reach, no extension to the ADV-659 and ADV-661 table: the pre-registration forbids it after a falsification. No statistic on the six rows. No second classifier. The reference class's own allele is not in the held table and stays a class statement.

## 5 · What I checked, beside what I infer
**[checked]** the structure's hash, the script run (NumPy only, exit 0), the seven classes and the cut-off sweep, in `ADV-663_compute_output.txt`. **[checked]** the six variants and their measured results against census section 6.1; P47R is not one of them there. **[inferred]** that P282A's source did not measure function (the census records "no stability defect"); the two readings in section 3.
