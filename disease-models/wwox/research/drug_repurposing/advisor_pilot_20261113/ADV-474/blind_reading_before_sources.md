# ADV-474 — blind reading of the rendered perampanel card (written BEFORE any source file was opened)

Date: 2026-12-04. Build: `repurposing_view.py package --pages-out <empty dir>` on the worktree merged to `main` b88ded5f2 (exit 0, 42 files).
Section `<section id="compound-analyses">`: 241 cards, 443,977 bytes, SHA-256
`d9e5913cd20549379dc8d901ec20d7736ff69c5622f15bfe93e5f15d3f1eb322` = the hash stated in ADV-468 (full 64 hex match).

Blindness caveat (stated, not hidden): before building I had read the "Measured" and table part of `ADV-468_result.md` to find the section hash
and the build command, and that table names the card's content in outline (ratio band and exclusions, contrast signs, three limits, obligate-partner
rule, Neto as hypothesis). I did NOT open the delta, the register row, the ADV-467 out/ files or any PubMed record before writing this file.
The reading below is therefore blind to the sources and to the numbers, not to the outline of the edit.

## Languages the page ships

One. The Pages package `index.html` is English only (`<html lang="en">`; no language switch; `D.ui` strings English). The only `lang="it"` strings are the
`<html lang="it">` wrappers inside the JavaScript templates of the standalone card downloads (`x-dl`, brief download): a downloaded standalone card
declares Italian although its text is English (side observation, outside this card). The new passage is present in the English section only.
It is absent, by construction, from the embedded exploration data (`<script id="data">` JSON): no string of that JSON contains Grik, GluK, Neto/NETO,
13.8, 40.6, 143-fold or 3.6-fold apart from unrelated kainate-SE and AMPA/kainate-block rows. The local tracked views (`view/index*.html`,
`index_shareable*.html`) do not contain the compound-analyses section at all (`grep analysis-perampanel` over tracked `*.html`: no hit), so there is no
second-language copy of the card to check. No raw data enum and no untranslated passage in the card (the card text is English; the identifiers
Grik1/Grik5, GRIK1 to GRIK5, NETO1, NETO2, PPxY, PPHY, P17, P47T, TPM/CPM are gene symbols, motifs, ages or units).

## The card text as a visitor sees it (card HTML extracted verbatim to `perampanel_card_text.txt` in this folder)

Role line: "Comparator for AMPA and kainate effects". Block "What is still uncertain", the new part (sentences after the Breton intercept sentences):

> Subunit transcripts, mRNA only: in bulk mouse cortex and hippocampus at P17 (four series, 2 to 4 animals per arm) and adult P47T forebrain (5 against 5 animals), Grik5 mRNA is about 14 to 41 times Grik1 mRNA, which is also the baseline of the control arms; the human organoid (143-fold on a few dozen reads) and P47T cerebellum (3.6-fold) lie outside that band. Units (TPM or CPM) and ages differ across series, the three P47T regions are the same animals, and the single-nucleus data are one pool per arm. In adult wild-type mouse hippocampus and cerebellum protein, GluK2 and GluK3 are the major subunits, GluK5 additional, GluK4 very low and GluK1 undetectable, so an mRNA hierarchy is not a receptor hierarchy; GluK4 and GluK5 each need a GluK1 to GluK3 partner. A link between WWOX and Neto is a hypothesis only: no PPxY motif in GRIK1 to GRIK5, a PPHY motif in NETO1 and NETO2, no WWOX–NETO record, and the motif argument excludes only the canonical route.

Preceding new-looking sentence: "A juvenile mouse RNA signal for one kainate-receptor isoform is model-specific. Its sign does not establish a functional drug effect."

## (a) What a visitor learns from this text alone

1. Kainate subunits: a mouse brain transcript ratio exists (Grik5 mRNA about 14 to 41 times Grik1 mRNA) in two preparations (juvenile bulk cortex and hippocampus, four series; adult forebrain), and the same ratio is the control-arm baseline; a human organoid and an adult cerebellum fall outside the band. The ratio is mRNA only and the card says the mRNA hierarchy is not a receptor hierarchy.
2. GluK5 band: the card never uses the word "band" for GluK5; "that band" refers to the 14-to-41 range. A visitor learns GluK5 is "additional" at protein level in adult wild-type mouse hippocampus and cerebellum, GluK4 very low, GluK1 undetectable.
3. Neto: a WWOX–Neto link is only a hypothesis; there is no PPxY in the GRIK genes, a PPHY in NETO1/NETO2, no WWOX–NETO record.
4. Not learnable from the text: what Neto is (nothing says it is a kainate-receptor auxiliary subunit); what PPxY means (nothing says it is a WW-domain target motif); which study, which organism or which dataset each number comes from (no citation inside the passage); what "baseline of the control arms" refers to (control of which experiment); what "143-fold on a few dozen reads" counts (reads of which transcript).

## (b) Sentences readable as an assembly, availability, efficacy or recommendation claim

- Receptor-assembly claim: YES, one sentence. "GluK4 and GluK5 each need a GluK1 to GluK3 partner." It is a flat general statement of assembly with no species, preparation or source in the card. The preceding protein-composition sentence ("GluK2 and GluK3 are the major subunits, GluK5 additional...") is also a composition claim but it is bounded by "adult wild-type mouse hippocampus and cerebellum protein".
- Therapeutic-availability claim: none found. "Comparator for AMPA and kainate effects" is a role, not an availability statement. "Perampanel action at kainate receptors depends on subunit and preparation, and engagement in Wwox cortex is not shown" is a limit.
- Efficacy claim: none found. "Its sign does not establish a functional drug effect" and "engagement in Wwox cortex is not shown" deny it.
- Recommendation: none that is a treatment guidance. "What would move it forward" is an experimental design ("Compare presynaptic release and postsynaptic currents ... use an AMPA reference"); the details block opens "Highest priority for testing two potentially opposing hippocampal effects", an experimental priority, pre-existing (not part of the delta).
- Reader risk: "which is also the baseline of the control arms" is ambiguous (which is the antecedent: the ratio, or Grik5?); the sentence can be read as "the ratio is the baseline", which is what is meant.

## (c) Numbers on the card (what is printed, before the check)

Printed in the new passage: 14 to 41 (a rounding of two ranges merged into one band, so the P17 and the P47T ranges cannot be told apart), four series, 2 to 4 animals per arm, 5 against 5 animals, 143-fold, "a few dozen reads", 3.6-fold, three P47T regions, one pool per arm, GRIK1 to GRIK5, NETO1 and NETO2. Printed earlier (pre-existing): Breton intercepts +6, −31, −36 mV; "17.0 percentage points". Contrast signs: the card prints NO per-contrast sign (it prints "its sign does not establish a functional drug effect" only); the four P17 contrasts and three P47T regions are counted, not signed.
Open questions to put to the sources: (i) is "adult P47T forebrain" one of "the three P47T regions" or a pooled forebrain, and which is the third region besides forebrain and cerebellum? As printed, "three P47T regions" plus "forebrain" plus "cerebellum" do not obviously add up; (ii) is "14 to 41" = 13.8 to 40.6 in the P17 series and does the P47T forebrain range sit inside it; (iii) are 143 and 3.6 ratios of the same quantity as the band; (iv) does the protein sentence cover cerebellum for all four subunits.

## (d) The 360-character clip

The compound-analyses section is generated from the register and printed whole: the "What is still uncertain" paragraph of this card is 1,429 characters long (the other two blocks 134 and 236) and is not clipped in the HTML (the whole passage above is present). The 360-character clip belongs to the exploration cards (identity, mechanism, novelty, next in `repurposing_view.py`, `PHARM_CLIP_SHAREABLE = 360`). The new passage is not in those cards (see "Languages"), so no number of the passage can appear there without its limit. The one clip-related risk is the reverse: the exploration card of perampanel (candidate F01) and the investigation rows carry no kainate-subunit number at all, so a visitor who reads the card view and not the analysis section sees none of the new facts and none of their limits.

## Items noted while reading the full rendered page (outside this card; reported, not repaired)

1. Rendered mg/kg figures exist on the public package: one in the compound-analyses card `ov329` (two places, summary and details) and one in the embedded exploration data (two places). Their numerals are deliberately not copied here.
2. Concentration-type potency figures (micromolar, nanomolar) appear on the page widely (counts: micromolar 72, µM 55, nanomolar 43), including one in the perampanel exploration candidate F01 (a potency range quoted from a source paper).
3. README of the package says both "The page is in Italian for the physician" and "Open index.html for the English dashboard"; the shipped page is English.
