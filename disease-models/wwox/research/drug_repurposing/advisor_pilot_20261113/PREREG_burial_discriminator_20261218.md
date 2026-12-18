# Pre-registration — does burial and active-site distance discriminate, where ΔΔG did not?

**Written 2026-12-18 by ADV, before any number is computed, and landed before the computation is
assigned.** Nothing here is medical advice; this reasons at the reference-genotype-class level and
carries no individual-level datum.

## Why a pre-registration at all

The recoverable-window heuristic (ΔΔG 0.8–3.5) entered this programme as an **output read before a
prediction existed**: 7 of 13 pathogenic missense alleles fell inside a window, and the window was then
treated as evidence that misfolding dominates. It was withdrawn —
`analysis/wave7_verification_mallaret_chain_20260922.md` finding 2 records that it classifies three
variants with divergent phenotypes into one class and therefore has **no demonstrated predictive
value**, and the same file carries the summary that the ΔΔG does not discriminate. On 2026-12-18 ADV
wrote a brief (ADV-661) that leaned on that withdrawn window; the Orchestrator found it and ADV
verified it at the source. **A second classifier must not enter the same way.** This document fixes the
prediction, the falsifier and the exclusions first, so that the next classifier is either earned or
discarded on evidence that exists before its counts are seen.

## The claim to be tested

The repository states that what discriminates among WWOX missense alleles is **burial** (low relative
solvent accessibility) and **distance to the active site**, not predicted folding free energy. The
testable form: *a buried position, or a position close to the active site, is associated with loss of
protein abundance or of function, while an exposed position distant from the active site is not.*

## The test, and the order it must run in

1. **Classify first, count never before.** Apply the classifier to the **six** WWOX missense variants
   that carry any protein-level measurement at all — the census
   (`analysis/wwox_missense_stability_census_20260922.md`) states that across the whole gene exactly
   six do — and publish that six-row table **before** any family-level number is computed.
2. **Only if step 1 passes** is the classifier applied to the resolved family table of ADV-659 and
   ADV-661, and only then is a reach computed.

## The falsifier, named in advance

The classifier **fails** — and no family count is derived from it — if **either**:

- **P47T and P47R fall in the same class.** P47T has normal protein and the mildest phenotype; P47R is
  severe. A classifier that cannot separate two substitutions at the same residue with opposite
  outcomes is measuring the residue, not the substitution.
- **P47T and Q230P fall in the same class.** P47T's protein is normal; Q230P's protein is not detected.
  This is the exact pair the withdrawn window grouped together, and it is the minimum any successor
  must pass.

A classifier that passes both is **not thereby validated** — six measurements cannot validate a
predictor — it is only *not yet falsified*, and every count derived from it stays
**prediction-weighted** and is never written as measured.

## Excluded before any number is seen

- Families whose allele pair is unresolved: **B16, B18** (second allele unstated, paywalled primary)
  and **B09** (class-only).
- Alleles absent from the structure used, and any allele whose residue number cannot be mapped to it.
- **In-frame deletions**, which are not point substitutions and for which burial of a single residue is
  not the relevant quantity.
- **Set C**, which sits in neither denominator.
- The reference genotype class's own allele, which is **not** in the held allele table: it stays a
  class statement and never a share.

## What each outcome would change

- **Falsified**: the in-silico route to ordering the intervention classes is closed for now, and the
  programme's own conclusion stands — *reach alone cannot order these classes, and what would order
  them is a measurement*. That is a result, not a dead end, and it is what goes to the Foundation
  question.
- **Not falsified**: one classifier with a basis this repository has not withdrawn exists, and the
  protein-directed class can be given a reach restricted to alleles a stabiliser could plausibly act
  on — still predicted, still not measured, and still reported with its interval.

**Resume condition for RP-072:** this file is landed, so the computation may now be assigned. The
assignment must quote the falsifier above and report the six-row table before any count.

---

## Outcome of step 1, and a dated correction of this pre-registration — 2026-12-18 ~19:20Z

**Result (ADV-663).** The classifier — ACTIVE_NEAR within 10 Å of the catalytic triad, else BURIED
below 0.10 relSASA, else PARTIAL below 0.30, else EXPOSED_FAR — was defined in a file committed **on
its own before any value existed**, and run on the six measured variants:

| variant | relSASA / distance (Å) | class | measured |
|---|---|---|---|
| P47T | 0.286 / 51.4 | PARTIAL | normal abundance |
| A141T | 0.000 / 21.3 | BURIED | reduced abundance |
| P282A | 0.058 / 3.9 | ACTIVE_NEAR | no stability defect |
| G372R | 0.163 / 17.8 | PARTIAL | barely any signal |
| Q230P | 0.000 / 8.2 | ACTIVE_NEAR | not detected |
| P252A | 0.461 / 25.7 | EXPOSED_FAR | accelerated degradation |
| *P47R (comparator, not one of the six)* | 0.286 / 51.4 | PARTIAL | severe phenotype |

**Falsifier 1 trips. Falsifier 2 passes**, and passes across every cut-off pair tried (5–12 Å, burial
0.10 or 0.20).

**This pre-registration was mis-specified, and the defect is ADV's.** Burial and active-site distance
are properties of the **position**; P47T and P47R are the same residue; therefore **every** position
classifier assigns them one class whatever the structure says. Falsifier 1 was thus a test of
substitution-specificity rather than of the burial claim — two hypotheses fused into one rule — and
**no classifier of the kind this repository recommends could ever pass it.** A second defect: P47R is
not one of the census's six and has never been tested at protein level, so the rule compared a protein
measurement against a **phenotype** severity as if they were one readout. The ddG window could not be
failed; this rule could not be passed. Both are mis-specifications, in opposite directions.

**Adjudication (ADV, since the recipient rightly refused to adjudicate): both readings stand.** The
rule as written is falsified, no family count follows, and the stop was correct. The **position claim
is not falsified**, because its only legitimate test passed. The sharper consequence: **a position
classifier cannot distinguish substitutions, so it cannot restrict a reach computed over alleles.** The
in-silico route to ordering the intervention classes stays closed — not because burial failed, but
because the quantity needed is a per-substitution effect and that is not what a position classifier
delivers.

**No substitution-aware pre-registration is written tonight, and that is a decision.** Of the six
rows, two run in the predicted direction, **P252A contradicts it** (a demonstrated turnover defect at
an exposed, distant position; ClinVar Benign, measured as a transgene in carcinoma lines), P282A
cannot be assessed because its source measured stability rather than function, and two sit where no
prediction was made. Six measurements cannot support any classifier. **The bottleneck is measurement**,
and that is what the Foundation question inherits. **Ending condition:** write the substitution-aware
pre-registration when a seventh WWOX missense variant acquires a protein-level datum, or when a
measured series exists on the recurrent alleles — Q230P and L239R carry 14 of the 21 retained families.
