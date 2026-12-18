# ADV-600 rubric, ranking rule and predictions (written before any retrieval)

Date: 2026-12-08. Actor: SCI (ACTOR_ID orchestrator, stated assumption). Not medical advice.
No dose, regimen or concentration of any drug appears in this folder.

## Blindness at the time of writing

Not opened: `codex_top10_rerank_20261208_sci/`, any scorecard / rerank / ADV-599 file.
Already disclosed to me by the assignment text and the git log, and therefore **not blind**:
ADV-599's headline (no candidate near the bar; ethosuximide closest), its ethosuximide claims
(one paper, 6 null mice per arm, provoked seizure score, wild-type arms at floor, 180-320
animals per cell) and the commit title. The rubric and ranking rule below are fixed now to
limit anchoring.

## The bar

An analysis so robust, so promising in expected positive effect on WWOX loss of function, and
without hard-to-manage side effects (lithium is the named counterexample), that a laboratory
test is justified.

## A. Strength and independence of WWOX-specific support

Unit: an *independent origin* is one laboratory/cohort with its own primary data. Reviews,
re-citations and reanalyses of the same data add none.

| Tier | Meaning |
|---|---|
| A0 | No WWOX-specific link found; phenotype or class extrapolation only |
| A1 | Compound not tested in a WWOX-deficient system: mechanism link from WWOX data only, or a human mention of use without an attributable outcome |
| A2 | One origin of direct evidence: tested in a WWOX-deficient system, or human reports with a stated per-drug outcome (uncontrolled) |
| A3 | Two or more independent origins of direct evidence with a concordant positive effect |
| A4 | A3 plus a controlled design on a spontaneous-seizure, survival or developmental endpoint |

A direct **negative or harmful** result does not raise the tier; it is flagged `NEG`.
The count of origins and the weakest link are written per row.

## B. Expected positive effect and model

B0 none shown; B1 inferred only; B2 effect on a surrogate, molecular or provoked endpoint, or
uncontrolled human report of partial response; B3 effect on spontaneous seizures, survival,
myelin or development in a controlled WWOX-deficient model; B4 effect of that kind replicated.

## C. Safety in children and interaction burden (from labels or reviews, not from memory)

| Class | Meaning |
|---|---|
| S1 manageable | No boxed warning, no mandatory level or organ monitoring, low interaction burden |
| S2 manageable with monitoring | Notable adverse effects or interactions routinely handled in paediatric practice |
| S3 hard to manage | Boxed warning for serious or irreversible harm, or mandatory level / organ monitoring for a narrow margin, or heavy enzyme-driven interaction burden (lithium belongs here by operator statement) |
| SU unknown | No adequate paediatric safety base (investigational, withdrawn, or supplement without paediatric trial data) |

A row can be `S3` for a reason specific to infants (age restriction in the label); say which.

## D and E

D: the single missing in-silico piece whose result would move A or B (or `none`: only a wet
experiment can). E: the observation that would reopen or promote the row.

## Ranking rule ("closest to the bar"), fixed now

1. Rows in S3 or SU cannot meet the bar; they rank after S1/S2 rows of the same A tier and are
   marked with the reason.
2. Order by A tier, then B, then C (S1 before S2), then whether D exists (a feasible in-silico
   step before none).
3. A `NEG` flag from a controlled WWOX experiment places the row below A0 rows of the same
   safety class.
4. Meeting the bar needs at least A3 and B3 and S1 or S2. "Closest" is never "near" unless that
   is met.

## Predictions

- **P1 (explanation 1).** No compound meets the bar, because direct WWOX testing is rare and
  single-origin. Observable: for each of the 30, at most one independent experimental origin.
  Counterexample that would break it: one compound with concordant effects in WWOX-deficient
  systems from two laboratories, or the same drug-specific response in two independent human
  cohorts.
- **P2 (explanation 2).** Support is spread by mechanism, not by drug: a class (GSK-3
  inhibition, myelin promotion, GABAergic or metabolic) has two origins even if no single drug
  does. Observable: a pathway lesion measured by two laboratories with a listed compound acting
  on it. Counterexample: the second origin does not reproduce the lesion in neurons.
- Comparator for "closest": the other 29 rows under the ranking rule above, not the currently
  used standard of care.
