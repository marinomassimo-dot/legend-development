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
