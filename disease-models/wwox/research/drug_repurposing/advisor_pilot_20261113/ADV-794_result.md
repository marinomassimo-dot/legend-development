# ADV-794 — what urea-midpoint difference can a Trp-fluorescence assay on a ~75-residue two-domain construct resolve?

**Date:** 2026-12-21 · **Actor:** Science seat · **Class:** non-canonical result note; no current file touched.
**Read depth:** abstract depth (PubMed metadata) for every source except one: the Rotem-Bamberger 2022 body
(PMC9293652) was read as served full text, text only, figures not opened. No PDF requested. Nothing here is medical advice.

## Answer

**No published resolution exists for this construct class in what I could reach.** I did not find a source that states
a smallest resolvable urea-midpoint (or ΔG) difference for a two-domain, ~75-residue construct read by tryptophan
fluorescence. I give no estimate. Of the three numbers, only the first exists, and only for a different protein class.

| # | Quantity | Published number found | Construct and method it was measured on | Source |
|---|---|---|---|---|
| 1 | Instrument precision, replicates of the SAME protein | **SD ±0.040 kcal/mol** (repeat measurements, one prep); **±0.051 kcal/mol** (multiple preps). The abstract also says error "commonly reported" for chemical denaturation spans **0.1–0.6 kcal/mol** | Eglin c, a single-domain protein, fluorescence-monitored chemical denaturation, robot-prepared solutions, semi-automated titrating fluorometer. Abstract names no denaturant and gives no residue count (MeSH lists guanidine, so likely GdnHCl, not urea; eglin c is about 70 residues from my own knowledge, not from the abstract). Units are ΔG(H2O), **not Cm in molar urea** | Edgell et al. 2003, *Biochemistry* 42(24):7587–93, PMID 12809515, [DOI](https://doi.org/10.1021/bi034063g) |
| 2 | Smallest difference between TWO proteins that a study treated as real | **Not found.** | — | see below |
| 3 | Smallest difference called biologically meaningful | **Not found.** | — | — |

Number 1 is a best case (robotics, a single-domain protein, ΔG not Cm). It is a floor on noise for a plate-reader
tandem assay, not a stand-in for it. Edgell's own wider range, 0.1–0.6 kcal/mol, is the more honest bound for
ordinary benches. I did not convert it to molar urea, because that needs the m-value of this construct and none exists.

**Number 2, what I looked at and why it is empty.**
- Potapov, Cohen, Schreiber 2009, *Protein Eng Des Sel* 22(9):553–60, PMID 19561092, [DOI](https://doi.org/10.1093/protein/gzp030):
  experimental ΔΔG from different measurements correlates at **r = 0.86** over a set of 2156 single mutations. That is
  agreement between literature values, not a minimum resolvable difference, and it states no kcal/mol cutoff in the abstract.
- Nisthal et al. 2019, *PNAS* 116(33):16367–77, PMID 31371509, [DOI](https://doi.org/10.1073/pnas.1903888116): near-complete
  single-mutant ΔG set for a 56-residue single domain (protein G, Gβ1). Says "most single mutants have a neutral effect",
  gives no threshold in the abstract. PMC served no full text, so the replicate error and the neutrality cut-off are unread.
  Closest candidate for a real number 2, but on a single domain.
- WW-domain urea papers in the index: Koepf 1999 (PMID 10211830, [DOI](https://doi.org/10.1110/ps.8.4.841)) and Cobos 2009
  (PMID 19670909, [DOI](https://doi.org/10.1021/bi9007758)). Single WW domains; abstracts state no resolution or error.
- No tandem-WW or two-domain urea paper surfaced. Several longer queries returned zero, but PubMed expands every term and
  ANDs them, so those zeros are weak (same caution as census §3). The search was thin, and I say so.

## Rotem-Bamberger 2022 (PMID 35716775, PMC9293652): the brief's premise needs a correction

**The paper has no urea midpoint. It ran no urea titration.** From the served Methods ("Protein fluorescence"), verbatim:
*"About 5 μM protein in protein buffer was incubated with or without 6 M urea. Protein tryptophans were excited at 295 nm,
and emission was measured at 325 to 400 nm in 96-well plates with Cytation3 imaging reader (BioTek)."*
Fig. 2A legend: *"tryptophan fluorescence assay for protein in native conditions (full) and in 6 M urea (empty)."*
It is **two conditions per construct: native buffer and 6 M urea.** No denaturant series, no transition, no Cm, no ΔG, no m-value.

Replicates, error bars, fitting uncertainty:
- **Fluorescence: none stated.** No replicate count, no error bar, no fit, in the text or in the Fig. 2 legend as served.
  The figure image was not opened, so a bar on the plot itself is not excluded; the text states none.
- The only replicate statements in the paper are for ITC (*"average value and the standard deviations of at least three
  independent experiments"*; tables *"n = 3 independent experiments"*; one footnote *"average of two"*). NMR and CD carry none for stability.

What that means for the assay:
1. The published tandem result **cannot serve as a wild-type comparator for a midpoint.** There is no wild-type tandem
   midpoint in the literature I could reach. A P47T experiment must run its own wild-type tandem titration, same plate or same day.
2. The paper's claim ("WW1 structured only within the tandem") rests on the size of a native-versus-6 M-urea fluorescence
   change, with isolated WW1 showing "little change". It is a two-point, qualitative contrast.
3. Whether the tandem unfolds as a single cooperative transition, or whether WW1 can be read separately from WW2, is unmeasured here.
   A midpoint on the tandem would be a new measurement, not a replication.

## What this does to the decision rule (RP-015 / the P47T assay)

The "shift implies a folding component" half stands as a design intent. The "no shift implies not a folding effect" half has
no published sensitivity to lean on and cannot get one from the literature; it can get one only from the assay's own
replicates. So the rule can be written honestly only as: *no shift larger than X, where X is the minimum detectable
difference computed from this assay's own independent wild-type replicates (independent preps, not repeated reads), at the
power stated in advance*. Until those replicates exist, a null is not interpretable. This is the same ruling the laboratory
already made for the Western blot (`q230p_three_designs_one_experiment_20260922.md` §2), one assay over. Edgell's ±0.04 to
0.05 and 0.1–0.6 kcal/mol give context for what plausible noise looks like, not a number to plan with.

## For ADV to apply (I did not edit any file but this one)

1. **Correction line for the census §3.4**, which says "urea denaturation monitored by tryptophan fluorescence": the paper's urea experiment is a **two-point (native vs 6 M urea) fluorescence comparison at ~5 µM,
   with no titration, no midpoint and no stated replicate count**. A reader of §3.4 or of the P47T brief can take it to hold a transition curve; it does not.
2. **RP-015 paste line** (CURRENT field):
   `CURRENT 2026-12-21 (ADV-794, abstract depth): no published urea-midpoint or ΔG resolution exists for a two-domain ~75-residue Trp-fluorescence construct; nearest is same-protein precision for a single domain (Edgell 2003, PMID 12809515: SD 0.040–0.051 kcal/mol, field range 0.1–0.6). Rotem-Bamberger 2022 (PMID 35716775) ran no urea titration (native vs 6 M urea at 5 µM, no midpoint, no replicate count stated for fluorescence), so no wild-type tandem midpoint is published. P47T tandem assay: no-shift half of the rule is void until its own independent wild-type replicates set a minimum detectable shift; premise unchanged.`

## Safeguard stops, search limits

No provider stop or classifier refusal occurred. PubMed rate-limit errors (retry after 2 s) hit three times and cleared on retry; no step was reworded to evade a block.
Method-invisibility applies: replicate SDs live in Methods and legends, which `[All Fields]` under-indexes, so the absence of number 2 here is a statement about what I could reach at abstract depth, not proof that no study states one.

**Dated correction, 2026-12-21 (ADV-797).** The table above says number 2 and the molar-urea unit have no published figure. Aucamp 2005 (PMID 15672379) states a microplate Trp-fluorescence titration screen resolving midpoint differences of 0.15 M denaturant, C(1/2) ±0.05 M, on cytochrome c and BSA (not a point mutant, not a two-domain construct). The conclusion for this construct class is unchanged; the figure was missed. See `ADV-797_result.md`.
