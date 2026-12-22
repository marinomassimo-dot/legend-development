# ADV-802 — does PMID 35716775 (PMC9293652) report SEC-MALS?

**Date:** 2026-12-22 · **Actor:** Science seat · **Class:** non-canonical result note; no current file touched.
**Read depth:** served full text (JATS XML, held copy), text only. Figures and the supplement were not opened:
the held XML carries no supplement (`Supplemental Figures S1–S6` is a pointer only). No PDF requested.
No new receipt: the body already carries receipts `FTR-20260726-35716775-02/-03`, and I read a held copy
(`files/fulltext/b_ww1_ppxy_20261119/Rotem-Bamberger2022_PMC9293652.xml`, sha256 `a3187706…ec33cc`).

## Answer

**Yes. The paper reports one SEC-MALS measurement, on the WW1WW2 tandem.** ADV's RP-015 wording is right on that
point. It is a single mass readout from one elution peak, with its data in Fig. S4, which is not held.

Verbatim, Results, "A significant increase in binding affinity is observed for double binding motifs":
> "Moreover, a size-exclusion chromatography–multiangle light scattering (SEC–MALS) WW1WW2 elution peak had a calculated molecular weight of ca. 10 kDa (Fig. S4), ruling out the possibility that it behaves as a dimer (as occurs, e.g., in the SAV1 protein (29))."

Verbatim, Experimental procedures, "SEC-MALS" (the whole subsection):
> "SEC–MALS experiments were performed with a pre-equilibrated analytical SEC column (Superdex 200 10/300 GL; GE Healthcare Life Sciences) with protein buffer, as described in the study by Mashahreh et al. (49)."

## Why the Orchestrator could not find it

The paper writes the term with an **en dash (U+2013)**: 4 occurrences of `SEC–MALS`, **0** of ASCII `SEC-MALS`.
A plain `grep "SEC-MALS"` on the held XML returns nothing. The deepdive manifest has no hit for "MALS" either, so
no seat that read the body carried it forward. Same trap as the `ascii-hyphen-hides-the-term` lesson, with U+2013
instead of U+2010. It is not in the abstract, which is why the PubMed search in `q230p_structural_mechanism_20260922.md:554`
(`WWOX AND (... "SEC-MALS" ...)`, 2 records, both TIAF1 and Zfra) could not return it either.

## What the paper does not report (so ADV does not over-read it)

- **No monomer fraction.** One calculated molecular weight for one peak. No fraction, no percentage, no concentration series.
- **No expected monomer mass is stated in the body**, so I cannot say what "ca. 10 kDa" is compared with. The inference
  "not a dimer" is the authors' own and I did not check it against the construct's sequence mass.
- **Replicates, buffer, protein concentration, injection amount, MALS detector: none stated** beyond the column and "protein buffer".
  Those would sit in Mashahreh et al. (ref 49) or Fig. S4, neither held.
- **Constructs:** WW1WW2 only. No SEC-MALS (or any oligomeric-state readout) on isolated WW1, isolated WW2,
  the SDR domain, or full-length WWOX. Other oligomer wording: in the body text `dimer` appears only for SAV1; two reference
  titles (a dimeric WW domain structure, UBA5 homodimerization) are about other proteins; `Superdex 75` is only a preparative step.

## The other statement: which sentences now need narrowing

I searched `disease-models/` for the phrasing ADV described. I do not know which three files ADV means; these are the hits.

| File | Line | Sentence (shortened) | Status |
|---|---|---|---|
| `wwox_sdr_function_per_molecule_census_20260921.md` | 237 (also 239 in the same step) | "report the three numbers **nobody currently reports for any WWOX construct**: ... monomer fraction (SEC-MALS)" | **Wrong as written.** A SEC-MALS molecular weight exists for the WW1WW2 construct. True if scoped to the SDR domain or full-length WWOX. |
| `sdr_missense_readout_assessment_20260920.md` | 294 | "three numbers per allele that nobody currently reports: ... monomer fraction (SEC-MALS)" | Stands if read as per SDR allele; "per allele" scopes it. Say so in the sentence. |
| `q230p_therapeutic_mechanism_expansion_20260922.md` | 728 | "No yield, purity, Tm or monomer fraction is reported anywhere" for heterologous WWOX (PMID 21476439) | Stands: scoped to that SDR/full-length expression report. |

Related, not wrong: `CC-20260922-SDR-HOMODIMER-PREMISE-01.md:67` proposes a `REVIVAL_TRIGGER` on "any published SEC-MALS ...
evidence of WWOX self-association". This measurement does **not** fire it for the SDR-homodimer premise: it is a WW fragment
and reports no self-association (it reports the opposite for WW1WW2).

## Paste line for RP-015

`ADV-802 (Science, 2026-12-22): PMID 35716775 DOES report SEC-MALS, but one readout only: a WW1WW2 elution peak of "ca. 10 kDa (Fig. S4)", read by the authors as not a dimer; no monomer fraction, no replicates or concentration stated, no SEC-MALS on WW1 alone, WW2 alone, SDR or full-length WWOX; Fig. S4 not held. The Orchestrator's search missed it because the paper spells the term with an en dash (U+2013). The census claim "nobody reports monomer fraction (SEC-MALS) for any WWOX construct" (wwox_sdr_function_per_molecule_census_20260921.md:237) needs scoping to SDR/full-length.`

## Limits

Text only: Fig. S4 and the Fig. 1 table of constructs were not inspected, and Mashahreh et al. was not read.
Dash variants were checked for the three terms above only; other spellings of "oligomer" or "monomer" are covered by the
case-insensitive search and found nothing beyond what is listed.
