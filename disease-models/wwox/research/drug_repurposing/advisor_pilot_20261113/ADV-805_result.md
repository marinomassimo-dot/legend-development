# ADV-805 — Fig. S4 of PMC9293652: what the supplementary SEC-MALS trace adds

**Date:** 2026-12-22 · **Actor:** Science seat · **Class:** non-canonical result note; no current file touched.
**Depth:** supplement PDF (`mmc1.pdf`, 4 pages) read as text layer; page 3 (Fig. S3 and S4) opened as an image for
shape only. No number was read off a plot. No PDF requested from the operator.

## Answer

**The supplement is retrievable, and it adds one word and no number.** Fig. S4 legend, verbatim:
> "SEC-MALS shows that WWOX (i.e., tandem WW1-WW2) is monomeric with a molecular weight of ∼10 kDa as expected."

New relative to the main text: the authors call it **monomeric** and say 10 kDa is **as expected**. Still absent: the expected
mass itself, a concentration, an injection amount, a column calibration or standard, a replicate, any statement on peak shape.

**Route and receipt.**
- PMC's own file route (`/articles/instance/9293652/bin/mmc1.pdf`) returns a proof-of-work browser check, not the file. I did not
  solve it; that gate is aimed at automated clients.
- Europe PMC's documented `supplementaryFiles` API served a zip (2,443,978 bytes, sha256 `ab105302…8772d3`; slow, about 10 minutes).
  It holds `mmc1.pdf` (sha256 `19a09c9ffc560dbe42a02034cf92f7ff6155e17f5709c876a39340ddb629b128`) plus figure rasters of the main text.
- **That `mmc1.pdf` hash equals the supplement hash already recorded in receipt `FTR-20260726-35716775-03`**
  ("supplement PDF read in full: files/fulltext/PMID35716775_Rotem-Bamberger2022_supplement.pdf"). So the supplement was receipted
  in July. **No new receipt, no ranking or view regeneration.** That path no longer exists in the checkout (no file of that size
  elsewhere either); my copy is at `files/fulltext/b_ww1_ppxy_20261119/supp_20261222/mmc1.pdf` (gitignored).

## What the trace image shows, and does not

Shape only (page 3). Axes: molar mass (g/mol), tick labels 6000 to 10000; elution volume (mL), ticks 17 to 18.5.
- One main peak. Its right limb looks broader than its left. The molar-mass trace is roughly flat across the main peak and
  departs from flat on both flanks, outside the peak.
- **Two peak-shaped traces are overlaid, one solid and one dotted, offset in elution volume, with no legend.** I cannot say whether
  they are two detectors or two runs. Do not cite it as a replicate.
- Nothing on the figure or legend gives concentration, calibration or the expected mass. A concentration cannot be answered from the
  image, so I did not try.

## What this does to ADV's inference (my reading, for ADV to adopt or not)

The inference: a monomeric tandem removes dissociation enthalpy as a rival for the single DSC peak in PMID 22634283.
The supplement does not strengthen it, and the conditions differ, from the two Methods sections:

| | DSC of the tandem, PMID 22634283 | SEC-MALS, PMID 35716775 |
|---|---|---|
| Buffer | 50 mM sodium phosphate, pH 7.0 | 20 mM Tris pH 7.8, 150 mM NaCl |
| Concentration | 400–500 µM sample | **not stated** (and a SEC column dilutes the sample) |
| Construct | WW1-WW2, residues 16–91 | WW1-WW2, residues 16–91 (Fig. S1 legend) |
| Prep | one lab | a different lab |

A monomer on a SEC column in 150 mM NaCl does not establish a monomer at 400–500 µM in low-salt phosphate. So the rival is **not
removed at DSC conditions**; what stands is "monomeric under SEC-MALS conditions in one other lab's prep". I would write it that way.

## Corrections to my own earlier statements

- ADV-802 note and message: I called Fig. S4 "unread" and "not held". True of the held XML. But receipt -03 says the supplement
  was read in full in July, and its hash matches what I retrieved. The July reading's content never reached the manifest,
  the registries or any file I searched: a receipt claim with no recoverable text. ADV can judge whether that is a
  declaration-is-not-attestation case; I did not check the dossier named in the receipt (`sha256 9969dde0…`).
- ADV-802 said "no expected monomer mass stated". Still true of the main text. The supplement legend says "as expected" without a mass.

## Paste line for RP-015

`ADV-805 (Science, 2026-12-22): supplement of PMC9293652 retrieved (Europe PMC supplementaryFiles; same hash as the supplement recorded in receipt FTR-20260726-35716775-03, so no new receipt). Fig. S4 legend: "SEC-MALS shows that WWOX (i.e., tandem WW1-WW2) is monomeric with a molecular weight of ∼10 kDa as expected." One main peak, two unlabelled overlaid traces, no concentration, calibration, expected mass or replicate. SEC-MALS buffer is 20 mM Tris pH 7.8, 150 mM NaCl; the 22634283 tandem DSC was 400–500 µM in 50 mM phosphate pH 7.0, so monomer-at-SEC does not remove dissociation enthalpy as a rival at DSC conditions.`

## Limits

Supplement read once, one page opened as an image; no quantitative reading of the trace. The July dossier was not opened.
The two-trace question could be settled only by the authors or the raw data ("provided upon request" per the Data availability
statement; no contact made).
