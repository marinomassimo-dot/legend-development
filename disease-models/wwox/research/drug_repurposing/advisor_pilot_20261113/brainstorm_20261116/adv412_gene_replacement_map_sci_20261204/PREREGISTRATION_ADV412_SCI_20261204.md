# ADV-412 preregistration (SCI, 2026-12-04): allele-agnostic gene-replacement evidence map

Written BEFORE reading the held files in detail. What I had already seen when writing: the file list
from a content grep (titles only), the TX-007 heading in `therapeutic_strategies_current.md`, and the
RP-040 row text (low cerebellar WWOX after neonatal ICV AAV9 with a human synapsin promoter; a "partial
restoration" framing). I had read no result body.

## Duplicate check by content (first act)
Query: case-insensitive grep `AAV9|gene replacement|gene therapy|gene-replacement` over `disease-models/`
(`*.md`, `*.tsv`), then title lines of the hit files, 2026-12-04. Result: no file whose subject is a
consolidated map of WWOX replacement experiments. Partial neighbours exist and are NOT such a map:
`CC-20261004W8-B-RESTORATION-SPEC-01` and `batch_sci_20261105/r1_restoration_ndd`, `r2_restoration_dee`
(vector-engineering bounds from non-WWOX sources), the `tx007_*` analyses of 2026-09-21/22 (dose,
window, animal flow, delivery chain: one benchmark, deep), and `rescue_window_it6_20261029`. The window
therefore proceeds. Whether any of these already contains a table with the ADV-412 columns is checked
again when each is opened.

## Two explanations for "the replacement evidence looks thin and scattered"
- E1 (the evidence is thin): the WWOX-specific replacement experiments are few (a handful), come from
  one or two groups, one vector class, neonatal delivery; none states the expression level needed.
- E2 (the evidence is richer but unread as a body): more experiments exist (organoid, other species,
  other vector classes, adult delivery) than the programme remembers; each file kept only the number it
  needed.
Predicted observable: E1 -> at most about 5 WWOX-specific replacement experiments in the held material,
at least 2 of 3 from a single group, 0 with an adult-onset delivery arm that rescues, 0 with a
needed-versus-reached expression ratio. E2 -> 6 or more, 3 or more groups, at least one non-neonatal
arm. My expectation: E1, with E2 only for the non-WWOX vector-class safety rows.
Counterexample that would break E1: a held WWOX study with a rescue arm delivered after the P0-P5
window, or a measured expression threshold (needed level).

## Other predictions fixed now
1. The published age window will be "neonatal, roughly P0 to P5 in mouse" and will rest on 1 to 2 sampled
   ages, not a continuous interval (the held `tx007_window_and_ceiling` note says so for its own axis).
2. "Expression needed" will be NOT MEASURED in every row; "expression reached" will be reported
   relative to wild type or a control, with a denominator that is a region-level blot or section count.
3. Regional reach (RP-040) will show cerebellum lower than cortex; the number I will carry has a
   denominator from a Fig 5 panel, not from the text.
4. WWOX-overexpression safety: little or nothing specific; the vector-class safety rows (DRG
   toxicity of CSF routes, liver injury in primates) will come from non-WWOX sources and will be
   labelled so.
5. Replacement versus allele-specific levers: replacement loses nothing to allele class (it is
   allele-agnostic) but loses on timing (window), reach (cerebellum) and the unknown expression
   threshold; it beats allele-specific levers only for alleles with no lever (frameshift, null
   structural) where the lever class has no held evidence.
6. The critic will find the weakest premise to be "partial restoration is enough", not the vector.

## Validation rule (stated now, filled in the result)
Decision the map informs; minimum useful result; GO action; NO-GO consequence; use of an inconclusive
result. All in the result file; GO means only the next research decision under existing authority.

## Constraints kept
No dose, amount, titre, regimen or concentration anywhere (dose class as a ratio or named class only);
no individual-level detail (a news-level first-in-human item is cited at class level only); no outside
contact; no mandate binding; Codex dossiers read-only.
