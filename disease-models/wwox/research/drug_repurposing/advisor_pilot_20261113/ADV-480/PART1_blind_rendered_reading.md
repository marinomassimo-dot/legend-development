# ADV-480 part 1: blind reading of the rendered cards (written before any source, register row or ADV-466 note was opened)

Built from landed main b1c1638f8 (fd534ad01 is an ancestor), 2026-12-04, with
`repurposing_view.py package --pages-out <empty dir>` (42 files); the three cards were extracted from
`index.html`, section `compound-analyses`, as plain text including the collapsed "Evidence and scientific
detail" part (a visitor who expands it sees it). Card ids: baricitinib, creatine, radiprodil.

Rule for numerals in this file: a measured drug concentration, exposure or dose-like figure is described by kind and
location only, never written (operator limit). Percent inhibition, point differences and counts are results and are written.

## What I had seen before writing this part (complete list)
- The ADV-480 assignment text, the CLAUDE.md router, the roadmap Standing-method bullets (external contributions; three checks).
- The directory listing of `advisor_pilot_20261113/` (file names only: ADV-464, ADV-466, ADV-474 ... exist; I opened none of
  their contents, and I opened no ADV-466 table, no ADV-477 or ADV-478 file).
- `ADV-464/section_check.py` (the card extractor regex; it names two other cards, amlexanox and btx_a51, irrelevant here).
- The list of the 241 card ids of the section (printed by an extractor error) and the file list of the Pages build
  (a PDF report exists for baricitinib; the build listing I saw had no creatine or radiprodil PDF).
- The three rendered cards (text and their link targets) and nothing else about them.
- My own predictions file (`PREDICTIONS_before_build.md`).

## Baricitinib card (with the peficitinib arm line)

(a) What a visitor learns. The card is a "targeted comparison" for myelin and glia and calls baricitinib a "conditional
JAK pathway probe". The visitor learns: (1) a measured CSF median in an interferonopathy ("AGS", never expanded) exists
for this JAK inhibitor, from 11 samples from five participants; (2) potencies on phospho-STAT1 and phospho-STAT3 differ by
ligand and endpoint in peripheral cells; (3) knockout of Stat3 in development gives conflicting myelin results;
(4) Wwox-null mouse hippocampus has more GFAP+ and Iba1+ cells (Repudi Fig. 3E-G, "P19"), explicitly not a proof that glia cause the
myelin deficit nor a pointer to an interferon or JAK route; (5) a second JAK inhibitor, peficitinib, attenuates the
nanofibre-wrapping response of human oligodendroglia under TNF and IFN-gamma (Mohammadnia 2026 Fig. 6A, donor
cultures), a peficitinib-alone arm sits in the same panel "with no annotated comparison", and it is "a comparator arm in
one panel, not a peficitinib analysis"; (6) the programme position: retain as a conditional laboratory probe, defer
pediatric WWOX development, reopen for local STAT engagement and first-sheath and conduction recovery at measured exposure;
(7) the research question; (8) links to a PDF report, the investigation INV-14, a README and a "reviewed_delta" note.

(b) Claim readings.
- Efficacy: no sentence claims efficacy in WWOX. "Peficitinib attenuates the nanofibre-wrapping response" is a directional
  in-vitro effect with no size, no n of donors and no statement that this is not an efficacy result: a fast reader can take it as
  "JAK inhibition protects myelination" (the card's own "this is a comparator arm in one panel" sentence follows, so it is
  partly qualified).
- Availability / recommendation: "Retain as a conditional laboratory probe and defer pediatric WWOX development" is a
  programme-prioritisation sentence; "defer pediatric WWOX development" presupposes that a pediatric development exists
  or is planned and can be read as a development recommendation by a non-specialist.
- Dosing: "at measured exposure" and the CSF median (a drug concentration in a different disease and population) sit on a WWOX card
  without a sentence saying that it is not a WWOX exposure, not a CNS target-engagement result and not a dose guide.
  The card never says the AGS patients are a different disease from WWOX.
- Gaps: "AGS" and "CSF" unexpanded; the replicate unit is missing for the Wwox-null counts (animals? sections?) and for
  the "donor cultures" (how many donors); "nominal" potency is not defined.

(c) Numbers on the card, and what each appears to rest on (sources not yet opened):
1. Measured CSF median of the drug (kind: concentration, location: "Why it matters" line and again in the detail paragraph; numeral withheld) with "11 samples from five participants" - rests on a published AGS CSF measurement paper.
2. "11 samples", "five participants" - same paper, replicate unit = CSF samples vs participants (both given).
3. "Repudi Fig. 3E-G, P19" - a figure reference to a Wwox-null mouse hippocampus paper held as paper-registry number P19; GFAP+ and Iba1+ cell counts, no numbers printed.
4. "Mohammadnia 2026 Fig. 6A" - panel reference, no numeric value.
5. "INV-14" - investigation id, not a measurement.
6. "2026-12-04" - date of the reviewed correction note.
No other numerals. No dose figure is written on this card.

## Creatine card

(a) What a visitor learns. Status label "Follow-up deferred". The card says a transcript screen did not meet its
"two-model criterion" (undefined). A trial in healthy children measured water-referenced total creatine. In a
separate older, SSRI-treated population an apparent +9.76-point increase versus placebo in resting PCr/total phosphate in "the highest
arm" became -0.10 points when beta-NTP was the reference. An independent review found a negative Gamt contrast under
every single-class omission, and the share attributable to class weights depends on the weighting scheme. The
missing measurement is a WWOX ATP/PCr time series with functional recovery at comparable measured load and controlled pH;
that is "a gap, not a negative". The single WWOX metabolic datum (resazurin signal, knockdown progenitors, Kosla Fig. 2) is
raw fluorescence without cell-number normalisation and does not measure ATP, PCr or respiration. Two open questions.
Links: README, an MRS note, reviewed_delta, a dossier and "pediatric evidence and controls".

(b) Claim readings.
- Efficacy: none claimed. The "apparent +9.76 ... became -0.10" sentence teaches that a reference choice can flip an MRS ratio.
  A fast reader may still keep "+9.76 versus placebo" as an effect of the supplement; the unit "points" (of what: percent
  of ratio? percentage points?) is not stated and the SSRI population is not named as unrelated to WWOX in the same sentence.
- Dosing: "the highest arm" is a dose-level descriptor without a numeral (kind: dose-arm rank, location: the SSRI-population
  sentence); it is not a dosing figure but it is a dose-adjacent phrase. "comparable measured load" refers to exercise or
  activity load, not a dose.
- Availability / recommendation: none; "Follow-up deferred" is the only status line.
- Gaps: "Gamt contrast", "two-model criterion", "single-class omission" and "class weights" are undefined to a visitor (species,
  tissue, dataset and comparison direction missing; the species of the "transcript screen" is not stated); the species and
  replicate unit of the resazurin datum are not stated (human or mouse progenitors? wells or batches?); the "healthy-child
  trial" has no n, no citation; "negative" in "negative Gamt contrast" may be read as "no effect" vs "lower in knockout".
  The card has no "Why it matters" block, unlike the other two (structure differs).

(c) Numbers:
1. "+9.76 points", highest arm vs placebo, resting PCr/total phosphate, older SSRI-treated population - appears to rest on a 31P-MRS placebo-controlled creatine study in depression.
2. "-0.10 points" with beta-NTP as reference - same study, re-referenced (this recomputation is stated as the card's/dossier's, not the paper's; unclear).
3. "Kosla Fig. 2" - figure reference for resazurin signal; no numeric value.
4. "2026-12-04" - date.
No dose figure is written. (Unclear if the +9.76 and -0.10 are both printed in the paper or one is recomputed.)

## Radiprodil card

(a) What a visitor learns. "Targeted comparison", "conditional ex vivo functional comparator". Recombinant rat 2A/2B
"ceilings" are 29% and 45% in two protocols; GluN2B-only rat 1a gives 82% in Banke. Native early recruitment, free neural
exposure and the late GluN2B-sensitive fraction in WWOX are unresolved; "the three-infant series was uncontrolled"
(content of that series is not stated); the native precedent (neonatal rat substantia nigra neurons, partial maximal
inhibition about 40%, no added Mg) is not a ceiling that transfers to WWOX cortex; a late NMDA-dependent evoked signal is
larger in the knockout (Breton Fig. S3) with subunit and location open. Next step: match partial total NMDA charge and early recruitment across
parallel preparations with physiological Mg, then compare late charge and recurrence; "radiprodil moves up only if it
reduces recurrence ...". Detail: "retain as a conditional ex vivo Q05 comparator and defer pediatric WWOX priority";
at a stated concentration (kind: in-vitro drug concentration, location: first sentence of the detail; numeral withheld)
reconstructed rat 2B/2B and 2A/2B current inhibition is 74% and 24%; two protocols place the mixed-receptor fitted ceiling on opposite
sides of 40%.

(b) Claim readings.
- Efficacy: none claimed for WWOX; the "three-infant series" is mentioned only as uncontrolled, but a visitor is not told it
  existed for a different condition or what it showed, so the sentence both hints at clinical use and withholds the content.
- Dosing: the in-vitro concentration next to the drug name in the detail paragraph is a drug-concentration figure on the card
  (kind: concentration; location: detail paragraph, first sentence); not a clinical dose but it is the type of figure the
  operator limit names. "free neural exposure" is a concept, not a figure.
- Availability / recommendation: "defer pediatric WWOX priority" and "moves up only if" are prioritisation language, readable
  as a development ranking.
- Gaps: "ceilings" (of inhibition) undefined; "2A/2B" and "2B/2B" (receptor assemblies) undefined; "rat 1a" ambiguous
  (GluN1a?); "Banke" without year or reference; "Q05" and "Mg" unexplained; species of the "knockout" in the Breton
  figure and the replicate unit (slices, neurons, animals) are not stated for any number.

(c) Numbers:
1. 29% and 45% - "recombinant rat 2A/2B ceilings", two protocols - rest on two recombinant-receptor electrophysiology papers or one paper with two protocols.
2. 82% - GluN2B-only rat 1a, "in Banke" - rests on a recombinant-receptor paper by that author.
3. "three-infant series" - count 3, a clinical case series.
4. "about 40%" - neonatal rat substantia nigra neurons, partial maximal inhibition, no added Mg - a native-tissue paper.
5. "Breton Fig. S3" - supplementary figure reference, no numeric value.
6. 74% and 24% at a withheld in-vitro concentration - "reconstructed" (so recomputed or read from a curve, not a printed value) for rat 2B/2B and 2A/2B.
7. "opposite sides of 40%" - derived from the two ceilings, cites no number of its own.
8. "Q05" - an id, not a measurement. "2026-12-04" - date.

## Link-target observations (visitor-visible)
- The radiprodil card's "Reviewed corrections, 2026-12-04" link points to the perampanel `reviewed_delta_20261204.md` path, not a radiprodil one:
  looks like a mislinked note (to be checked in part 2).
- The baricitinib card carries a PDF report link; creatine and radiprodil carry none (the Pages build has no PDF for them).

## Predictions check handle
P1 (at least two of three cards carry a missing-qualifier repair): from this blind reading I already expect all three.
P2 (no number fails): untested until part 2.
