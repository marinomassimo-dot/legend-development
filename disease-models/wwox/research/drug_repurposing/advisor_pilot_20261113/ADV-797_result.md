# ADV-797 — what does a two-point native-versus-denaturant fluorescence readout resolve between two variants?

**Date:** 2026-12-21 · **Actor:** Science seat · **Class:** non-canonical result note; no current file touched.
**Read depth:** abstract depth (PubMed metadata). Open-access full text was not available for the one source that mattered
(Nisthal 2019, PMC sent no body). No PDF requested. Nothing here is medical advice. **The search was thin; see the last section.**

## Answer

**I found no published study that uses a two-condition (native versus one denaturant concentration) fluorescence comparison to
call a stability difference between a wild type and a point mutant, and none that states a magnitude for such a comparison.**
Every method paper the search surfaced for fluorescence stability of variants is a **titration** (a series of denaturant
concentrations, a fitted midpoint or ΔG). Within what I could reach, the two-point format appears only as a folded-or-not check,
which is how Rotem-Bamberger 2022 (PMID 35716775) used it. That is an absence in a thin search, not proof of absence.

So the P47T folding assay, as far as this literature shows, means building a titration and its own detection floor.

## What does exist (all titrations, none a two-point comparison)

| Source | What it states | Construct and format | Limit |
|---|---|---|---|
| Aucamp et al. 2005, *Biotechnol Bioeng* 89(5):599–607, PMID 15672379, [DOI](https://doi.org/10.1002/bit.20397) | A microplate **Trp-fluorescence titration** (serial denaturant addition in single wells) as a screen "capable of identifying protein variants with unfolding midpoint differences of **0.15 M denaturant** concentration or larger"; one well per denaturant concentration gave **C(1/2) ± 0.05 M** and ΔG precision "similar to values reported in literature" | Bovine and equine cytochrome c, and BSA stabilised with palmitate (variants here are ligand-loaded or species-different, not point mutants). Full 96-well-plate titration. MeSH lists urea; the abstract says "denaturant" | Not a two-domain ~75-residue construct, not a point mutant, not a two-point read. Sizes are from my own knowledge, not the abstract |
| Chattopadhyay & Varadarajan 2019, *Protein Sci* 28(6):1127–34, PMID 30993730, [DOI](https://doi.org/10.1002/pro.3622) | Isothermal chemical denaturation by nano-DSF, compared against conventional spectrofluorimetry; "rapidly and accurately" measures thermodynamic stability | Denaturant series at constant temperature (a titration) | The abstract gives no resolution number |
| Olson & Roberts 2007, *Protein Sci* 16(3):476–84, PMID 17322532, [DOI](https://doi.org/10.1110/ps.062498407) | Tested "several representative variants" of a fibronectin domain by GdmCl denaturation: "cooperative unfolding transitions similar to wild-type, and two exhibited free energies of unfolding equal to wild-type" | Single FnIII domain, titration | Qualitative equality, no resolution stated |
| Edgell 2003, PMID 12809515 (from ADV-794) | ΔG SD ±0.040 (one prep) / ±0.051 kcal/mol (multiple preps); field range 0.1–0.6 | Eglin c, titration | Single domain, robotics |

## Correction to my ADV-794 note

ADV-794 said no published midpoint resolution existed for this construct class, which stands. But it described the
midpoint/ΔG resolution literature as holding only one number (Edgell, in kcal/mol). **Aucamp 2005 states one in molar
denaturant: screening resolution 0.15 M, C(1/2) ±0.05 M**, on a full titration in a microplate reader, the same plate format the
Rotem-Bamberger assay used. It is on other proteins, so the ADV-794 conclusion is unchanged, but the number is the nearest
published one in the units the original question asked for and was missed. It is context for plausible noise, not a number to plan with.

## What this means for the P47T assay

- The existing two-point format (as published) is a folded-or-not screen; a wild-type-versus-P47T comparison made in that format
  has no published resolution, so it can confirm a large difference at most and exclude nothing.
- A titration in the same plate format is a documented route (Aucamp), and its replicate error can be measured on the day
  from independent wild-type preps. That detection floor still has to be built from the assay's own replicates.
- Whether the tandem (16–91) gives a single analysable transition, or two overlapping ones as seen in the multi-domain
  PAH paper (PMID 34207146, two transitions, partly unfolded intermediates), is unmeasured; a two-domain construct can make a
  single midpoint uninterpretable.

## Search limits, stated once

PubMed expands and ANDs every term, so most targeted phrasings returned zero or were mangled ("single denaturant concentration"
was parsed as "single person"). Fixed-concentration or two-point comparisons would be stated in Methods and figure legends,
which `[All Fields]` under-indexes. Four methods papers were read at abstract depth. This is a thin search; a different route
(full-text search of Methods) could find a two-point comparison I could not.
