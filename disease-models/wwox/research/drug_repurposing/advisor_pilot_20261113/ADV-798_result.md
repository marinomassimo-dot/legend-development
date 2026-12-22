# ADV-798 · is there a thermal route on a construct PMID 22634283 already ran?

IT Orchestrator, 2026-12-21. Read-only; no current file, census or portfolio row edited. Nothing here goes to the codex-strategy channel.

## What was held, and what was not

* **Held:** the nine figure rasters, `files/figures/PMID22634283/nihms377220f1.jpg`–`f9.jpg` in the shared checkout (gitignored, not committed). Figures 6 and 7 re-hashed here: `f6` starts `2d0636a1880bbd12`, `f7` starts `dcca20a562e76354`, both equal to the manifest's SHA-256. I read them as images, Figure 7 also enlarged.
* **Not held:** the article body. The manifest names `files/fulltext/PMID22634283_McDonald2012_PMC.html` (SHA-256 `dd8485ac…`); the path is absent in the shared checkout, and a digest search over the HTML/XML under `files/` and the worktrees found no file with that hash. So **the DSC Methods, the figure legends and the Results text are not held.** I therefore cannot state the replicate number, the definition of the error bars, the scan rate, the concentrations, or how T<sub>m</sub> was defined. That is the "served body is not held" case for those items; I did not fetch it.
* All values below are **read off the plotted axes**, to about ±0.5 °C and ±0.02 kcal·mol⁻¹·K⁻¹. They are not the paper's printed numbers.

## (1) What was measured thermally

| Panel | Constructs | What the panel shows |
|---|---|---|
| Fig 6a | WW1_WT, WW1_R25A, WW1_R25E, WW1_W44Y (isolated WW1 and three point mutants) | Four near-superimposed small peaks, C<sub>p</sub> peak ≲ 0.12 kcal·mol⁻¹·K⁻¹; bar chart of T<sub>m</sub>: about 54.0 (WT, error bar about ±0.8), 54.8, 54.2, 54.9 °C, the mutant bars with error bars under ±0.3 |
| Fig 6b | WW2_WT, WW2_E66R, WW2_Y85W, WW2_RW (isolated WW2 and three variants) | Large peaks, C<sub>p</sub> peak about 0.75; T<sub>m</sub> bars about 61 (WT), 70.5, 57, 66 °C |
| Fig 7b | WW1–WW2 (tandem), WW1, WW2 (all wild type) | Overlaid DSC traces from 20 to 120 °C (below) |

Replicates and error: bars with error bars are drawn on 6a and 6b, but **n and what the bar is (SD, SEM, range) are not readable here**. Fig 7b has no error bars and no T<sub>m</sub> bar for the tandem.

The three WW1 point mutants differ from WT WW1 by under 1 °C. The WW2 variants differ from WT by −4 to +9.5 °C. So in this paper DSC resolves shifts of several degrees on WW2 and finds none on isolated WW1, whose own signal is small (peak about 0.1). This is not shown to be a sensitivity test for a folding mutant of WW1: the manifest records R25A, R25E and W44Y only as point mutants, why they were chosen is in the body (not held), and the isolated WW1 signal is near the floor.

## (2) Does the paper report the tandem by DSC, and one transition or two?

**Yes, the tandem is run by DSC: Fig 7b, black trace.** Read at enlarged size:

* **One dominant, asymmetric peak**, onset about 33 °C, maximum **about 57–58 °C**, C<sub>p,max</sub> about **1.28 kcal·mol⁻¹·K⁻¹**, back to near-baseline by about 75–80 °C, with a post-transition baseline about 0.03 above the pre-transition one.
* **No second resolved peak.** There is a small **step or shoulder on the rising side near 39–40 °C** (C<sub>p</sub> about 0.19) and small kinks on the falling side near 72–76 °C. Whether these are a second transition, a conformer or noise I cannot say from a picture; no deconvolution, fit or T<sub>m</sub> for the tandem appears in the held panels.
* The tandem peak is **taller and narrower than isolated WW2's** (WW2: maximum about 0.75 near 58 °C, broad, with a visible shoulder near 62 °C and a long tail to about 95 °C) and **much larger than WW1's** (about 0.1). If the axis is molar as labelled, 1.28 exceeds the 0.85 that WW1 plus WW2 would give at equal molar amounts, which fits a coupled, more cooperative unfolding. That is a reading of a label, not of Methods I do not hold.
* Fig 6b gives WW2_WT a T<sub>m</sub> of about 61 °C while its Fig 7b peak sits near 58 °C. I cannot reconcile that without the Methods (T<sub>m</sub> by fit versus apparent peak, a different batch, or a different scan).
* Fig 7c is the binding enthalpy of the ligand against temperature (15–35 °C), not a thermal-unfolding panel. The tandem's ΔH is flat near −8.4 to −8.6 kcal·mol⁻¹ and isolated WW1's falls from about −11.2 to −13.7. The slope is the heat-capacity change on binding, which is the source of the manifest's "collapses by an order of magnitude". It says nothing about unfolding.

**So the answer to ADV's question 2: a published DSC trace for the wild-type tandem exists, and it shows one dominant peak with a small low-temperature shoulder, not two resolved peaks.** What it does not give, in what is held, is a printed tandem T<sub>m</sub>, a replicate structure, or any evidence about which domain the peak follows. The tandem peak overlies WW2's range (about 58 versus 58–61 °C), so it does not on its face show that the tandem's transition reports on WW1. That is the composite-transition concern, now with a published trace behind it rather than an analogy.

**Not recorded before this note:** the manifest has locators for Fig 5a, 6a and 7c only. A search of it finds no locator for **Fig 6b or Fig 7b**, so the tandem DSC trace was never entered in the repository. The manifest's receipt says 24 of 24 panels were inspected, so this is a recording gap, not an unread figure.

## (3) A thermal route against a urea titration, on paper only

* The published comparator for the wild-type tandem exists as a trace (7b); the urea comparator does not (ADV-794, census correction). That is the one asymmetry.
* The paper's own isolated-WW1 DSC signal is small (about 0.1), and three WW1 point mutants are indistinguishable from WT in it. A thermal readout on isolated WW1 has no demonstrated room to show a stability shift.
* In the tandem, the single peak lies in WW2's range. A P47T shift in the tandem peak would be the composite of both domains. That does not settle whether the readout can resolve WW1.
* None of this gives a cost, an effort or a recommendation, and none is a plan. A fair paper statement: the thermal route has one published wild-type tandem trace and no published disease-variant comparator, and the urea route has neither; which is cheaper depends on protein amount, scan conditions and the construct, none of which are held here.

## Limits

* Figure depth only. Methods, legends, replicate structure, T<sub>m</sub> definitions and concentrations are not held; none was inferred.
* Values are read off axes (±0.5 °C). Quote the paper only after the body is read.
* I did not establish what the point mutants were designed to test, nor whether P47T lies in the construct this paper used.

## Correction, 2026-12-22 (IT, on ADV-803; the text above is left as written)

"The manifest has locators for Fig 5a, 6a and 7c only" is wrong as a count. I searched the manifest for "7b" and "6b" and read the answer as the whole set. The manifest holds four figure locators: entries 10, 11, 12 and 13, on rasters f3, f2, f7 and f9. Entry 12 (raster f7) describes panels 5a, 6a and 7c inside its text. What was true: no locator named panels 6b, 7a or 7b, and none pointed at rasters f5 or f6. ADV-803 added those (see `ADV-803_result.md`).

## Provenance correction, 2026-12-22 (IT, `BATCH_20261222_003`; the text above is left as written)

This note says the article body of PMID 22634283 is "not held". That was true of the undated filename `files/fulltext/PMID22634283_McDonald2012_PMC.html` only. The body is held as `files/fulltext/PMID22634283_McDonald2012_PMC_20261221.html` (269,318 B) and the efetch XML beside it, saved 2026-12-21 23:49Z. Every value and relation above was read from the figure rasters and stays at that depth; none was re-checked against the body. The Methods questions (error-bar definition, scan conditions, a printed tandem Tm, the authors' reading of the asymmetric peak) remain unanswered and are not answered here.
