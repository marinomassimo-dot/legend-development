# ADV-815 result — what the Abudiab 2025 preprint measured, and what the review's Table 1 does with it

Seat: science (successor of sci_dsc_20261222), 2026-12-22. Branch `task/sci-adv815-abudiab-preprint`.
Deliverable path: this file (the brief's `deliver_to` said `ADV-814_result.md`; ADV-814 is the
Orchestrator's item, so this file is named for ADV-815).

> 🔴 **PREPRINT, NOT PEER REVIEWED** (bioRxiv 10.1101/2025.11.22.689900 v1, posted 2025-11-24).
> Research layer only. Nothing below raises the status of any claim.

## 0 · Verdict in five lines

1. **The premise was false: the preprint had already been read three times** (PAPER 157 / PPR1124524, dossier
   `research/fulltext_dossiers/PPR1124524.md`, receipts `FTR-20261003-PPR1124524-01`, `FTR-20261023-PPR1124524-02`,
   `FTR-20261124-PPR1124524-01`; ADV-216 result). The brief's duplicate check (`Abudiab` under `drug_repurposing/`
   only) could not see them. Searched: `grep -rIl 2025.11.22.689900` over the worktree; ledger lines 332, 860, 2712.
2. **The PDF is held.** `files/fulltext/PPR1124524_Abudiab2025_bioRxiv.pdf` (root checkout), SHA-256
   `3f2030acf225da73a4bbe338fa6417597bcaa09f70b04bdd7549928105e409a6` = the receipts' fingerprint; text layer
   `…bioRxiv.txt` SHA-256 `89b88d6a…725b` = the dossier's. A worktree has no `files/`; that is why it looked absent.
3. **The text/bar mismatch is resolved to the extent the preprint allows it** (§2): the bars are right and the
   text's TEM numbers are wrong; the figure supports a *larger* TEM effect than the text states, so the mismatch
   does not weaken the finding. The preprint itself never reconciles it.
4. **The remyelination readout is quantified, not qualitative** (§1). The "marker-only" condition is **not** met in
   the form ADV stated. What shrinks the claim is different: N = 2 to 3 mice, tests on sections, one time point, no
   blinding statement, an undefined control genotype (§3).
5. **Table 1 fidelity: verifiable for two cells only** (the review's text is not held, §4). Both are faithful in
   direction; the baseline cell overstates "no defect" and the "compensation" gloss is the review's, not the preprint's.

## 1 · What was measured (read from the held text and the rendered figure; source sections named)

Design (Fig 3a, Methods): Olig2-Cre; Wwox flx/flx (O-KO) vs O-CTR; cuprizone 0.2 % from **6-8 weeks** for 5 weeks,
then **2 weeks** recovery (collected at 11-13 and 13-15 weeks). Baseline (no cuprizone) comparisons at 2-3 months and
18 months. Sex is stated only for the snRNA-seq ("balanced"); not for any histology arm.

| Endpoint | Baseline | After cuprizone (demyelination) | After 2 weeks recovery |
|---|---|---|---|
| MBP intensity, Fig 3c (bars, 300 dpi) | O-CTR ~60, **no O-KO bar** (N = 3); Suppl 3d: n.s. at 2 mo, **N = 2** | ~34 vs ~31, n.s. (N = 2 each) | ~59 vs ~36, \*\*\* (N = 3 each); text says 60 vs 40 |
| Myelinated axons / FOV, TEM, Fig 3d (bars) | ~117 vs ~125, n.s. (text 117.6 ± 12.5 vs 125.1 ± 9, P = 0.22) | ~53 vs ~56, n.s. | **~106 vs ~58, \*\*\*** (text says 59.1 vs 36.1) |
| g-ratio on axon diameter | lines cross at 2-3 mo ("baseline \*\*\*", per ADV-216); ~overlap at 18 mo | not shown | O-KO higher (thinner myelin): "baseline \*\*\*, effect ns"; O-CTR n = 303, O-KO n = 299 axons, N = 3 |
| CC1⁺ / PDGFRα⁺ per FOV, Fig 3f | n.s. (Suppl 3c) | not shown | CC1⁺ 220 vs 140; PDGFRα⁺ 78 vs 111; both \*\*\*; N = 3 |
| SOX10⁺ nuclei (Fig 6c, Suppl 6a) | n.s. | n.s. | 1550 ± 200 vs 937.8 ± 168, p < 0.05, N = 3, test on sections |
| 18-month baseline | myelinated axons 130.1 ± 28.6 vs 102.3 ± 31.8, P = 0.0044 | | |

Demyelination itself was comparable between genotypes (MBP, Luxol fast blue; Suppl 4, qualitative images).
snRNA-seq (cortex, 40,906 nuclei): "no major alterations under baseline conditions" (Fig 5d); differences appear
during remyelination (OPC S-phase fraction, TGFβ and WNT/Ca²⁺ genes); N = 2, 2, 3 pooled replicates.

## 2 · The 59.1 / 36.1 discrepancy

- **What the figure shows.** Fig 3d, right panel, y-axis "Number of myelinated axons", bars read at 300 dpi
  (about ±3): remyelination O-CTR ~106, O-KO ~58, \*\*\*. Fig 3c, MBP intensity, remyelination: O-CTR ~59, O-KO ~36.
- **The text values 59.1 and 36.1 match the MBP bars of Fig 3c (59 and 36), not the TEM bars.** The most economical
  reading is a transposition of the MBP values into the TEM sentence. **That is an inference; the preprint does not
  say so, and no source data are deposited, so it is not proven.** The text's MBP value for O-KO (40) also differs from the
  bar (~36), so the text is loose in two places.
- **What follows.** Bars give O-KO/O-CTR ≈ 0.55 on TEM axon counts; the text implies 0.61. Direction and significance are
  the same. In the bars the O-KO count after recovery (~58) is about the demyelination level (~53-56), while O-CTR
  returns to ~106 against ~117 at baseline. If the bars are the data, the TEM effect is *larger* than reported.
- **Closed answer:** the preprint does not resolve it itself; the bars are the better-supported reading; the discrepancy
  weakens the preprint's reliability (an uncorrected numerical error in the Results) but not the direction of the finding.
- Also: the TEM "per FOV" unit is not defined in Methods (ADV-216), so ~117 at baseline versus ~106 after recovery is
  comparable only if the unit is constant across panels, which the preprint does not state.

## 3 · What the preprint does not establish (the part ADV asked to be careful about)

- **Remyelination is quantified but thinly.** Three readouts agree (MBP, TEM axon count, g-ratio) plus lineage counts, all
  at **N = 2 or 3 animals per cell**, with the t-test run on sections (n = 3 sections per animal, per the legends and
  ADV-216), not animals. Suppl Fig 4 (LFB, anti-MBP images) is the qualitative part; ADV's "the readout is qualitative"
  describes only that supplement.
- **One recovery time point (2 weeks).** A delay and a failure cannot be told apart; no later time point exists.
- **No functional endpoint** (no conduction, behaviour, or axon integrity measure).
- **Control genotype undefined.** The Methods define O-KO (Wwox flx/flx; Olig2 cre/+) and never define O-CTR (the snRNA-seq
  Methods call it "O-WT"); whether controls carry the Olig2-Cre knock-in is not stated. The Olig2-Cre line used
  (B6.129-Olig2tm1.1(cre)Wdr/J, Jackson 025567) is a knock-in at the Olig2 locus, so a Cre-negative control confounds
  genotype with Olig2 dosage. (Knock-in property is from general knowledge of that line, not from the preprint: UNVERIFIED here.)
  Mixed C57BL/6J;129sv background.
- **No blinding or randomisation statement**; significance threshold printed as p < 0.005 while stars are defined at 0.05.
- **"Cell-autonomous" is established for the Olig2 lineage, not for OPCs in adulthood** (constitutive deletion from
  development; the in vitro arm used the constitutive null; no rescue or transplant arm).
- **SOX10 link: measured in part, asserted in part.** Measured: SOX10⁺ count falls only during remyelination (N = 3),
  *Sox10* mRNA reduced in culture, regulon under-representation in snRNA-seq, HA-WWOX/SOX10 co-IP from cortical lysate
  (not oligodendroglia-specific, unquantified), GST pull-down with WW1 mutant, faster SOX10 decay by cycloheximide in one
  CRISPR Oli-neu line. Asserted: "directly binds" (lysate co-IP plus AlphaFold), "stabilizes" in vivo (no in vivo half-life),
  ubiquitination ("modest", similar smear by eye, unquantified, per ADV-216). The SOX10 count also falls *because* fewer
  mature cells exist, so it cannot show causation.
- **Baseline is not null in the preprint's own words**: "subtle" myelin-thickness reduction; cerebellar MBP lower; fewer
  myelinated axons at 18 months. The authors write "under baseline conditions, these defects are subtle, but when the
  system is challenged … they become pronounced", which is a graded statement, not "dispensable".
- **Not WWOX-DEE-shaped**: cuprizone is adult toxic demyelination from 6-8 weeks; the DEE problem is developmental
  hypomyelination. The preprint also says neuronal deletion causes hypomyelination non-cell-autonomously and calls its own
  phenotype "distinct", so it is a complementary requirement, not a rival.

## 4 · Table 1 fidelity (partial: two of four rows testable)

**Route and path searched for the review text.** Review = PMID 42128308 (Obeid … Aqeilan 2026, Neurobiol Dis).
`files/fulltext/PMID42128308_Aqeilan2026.pdf` and `…_fitz.txt` are ABSENT at the root checkout (`evidence_presence.py
--root <root> --pmid 42128308`: 1 of 7 declared artefacts present; the one present is the Obeid PMC XML of PMID 42422765,
a different paper). SHA-256 search under the root `files/` (`--search`) did not recover them. Europe PMC REST for PMID 42128308:
`isOpenAccess: N`, `inEPMC: N`. No open route; abstract depth for the review; not asked of the operator. What is
held of Table 1 is the two cells in `deepdive_manifests/PMID42128308.json` `verbatim_locators.entries[8]` and
`fulltext_dossiers/PMID42128308_partial_locators.md` lines 176-180.

| Review cell | Preprint | Verdict |
|---|---|---|
| Olig2-Cre baseline: "No major defects; under normal conditions, WWOX from other cell types compensates for the loss in oligodendroglia" | Lineage counts, MBP (cortex, callosum), TEM axon count n.s. at 2-3 months; but thinner myelin (crossing g-ratio lines), lower cerebellar MBP, fewer myelinated axons at 18 months. **No experiment tests compensation; the words "compensat" and "redundan" do not occur in the preprint.** | **Partly faithful.** "No major defects" fits the counts, overstates the absence; the compensation mechanism is the review's gloss. |
| Olig2-Cre under cuprizone: "Defective oligodendrocyte differentiation and impaired remyelination after toxic demyelination" | CC1⁺ down, PDGFRα⁺ up, MBP down, TEM axons down, g-ratio higher, at N = 3, one time point | **Faithful in direction**; omits N, section-level tests, the TEM text/bar error, and the "cell-autonomous" caveats in §3. |
| OPC culture row; MS-lesion snRNA-seq row | not tested (cells not held) | **Not verifiable here.** |

"Cited seven times and never as a preprint" rests on the manifest's own count (entries[23], held review not re-opened);
not re-measured. The classification stands regardless: **a bioRxiv preprint, not refereed; the review cites it as if refereed.**

## 5 · What this decides

- **The baseline-versus-challenge split enters the record as PRIMARY EVIDENCE AT STATED STRENGTH, labelled preprint:** one
  laboratory, N = 2-3 mice, section-level tests, one 2-week recovery time point, one numerical error in the Results, undefined
  control genotype, same senior author as PMID 33914858 (per the dossier). That is **IPOTESI-with-primary-source**, not DATO. It is stronger than
  "review-reported" (the numbers exist and the figure supports them) and weaker than a refereed result.
- **A challenge or injury arm on the myelin axis is a design requirement for any claim of the form "oligodendroglial WWOX is
  dispensable"**, because the one source that separates the conditions shows a graded, not null, baseline and a clear
  challenge phenotype. It is a design *option* for the developmental-hypomyelination question itself, where cuprizone is a
  different injury from the disease and the preprint says the neuronal arm drives hypomyelination.
- The neonatal clemastine counterevidence already on F02 is untouched by anything here.

## 6 · Corrections to premises in the brief and in ADV's follow-up (checked, not inherited)

1. "Nobody has opened it" / "no file names the DOI as read": **false**; three partial receipts, dossier, ADV-216 (§0).
2. Manifest indices: the Table 1 contrast is `verbatim_locators.entries[8]` and the preprint correction `entries[23]`;
   `entries[4]`, `[21]`, `[22]` are a gene-therapy schematic, a timeline figure and a biodistribution note. A reader following
   the brief's indices lands on the wrong text.
3. "The PDF bytes are not in this checkout": true of the worktree only; they are in the root `files/fulltext/` (SHA matches).
4. "The cuprizone readout is qualitative (Suppl Fig 4), so the finding shrinks": Suppl Fig 4 is qualitative; **Fig 3c, d, f
   quantify remyelination** (§1). The finding shrinks for the reasons in §3, not for that one.
5. `deliver_to` named ADV-814_result.md, which belongs to the Orchestrator's item.
6. ADV's gap to name: the brief did not ask for a census/ledger search by DOI; it asked for one and its own `duplicate_check`
   searched the wrong directory.

## 7 · Coverage, receipt, and what was not done

- **Depth: partial, no receipt recorded.** This pass opened: Results (all subsections), Discussion paragraphs 1-3, Methods for
  mouse lines, cuprizone, EM, g-ratio, snRNA-seq replicates and statistics, Fig 3 rendered at 150 and 300 dpi. Not opened:
  Introduction. Coverage added to the three existing partial receipts is small (Methods and Discussion now read for this question);
  a receipt would cost a ranking and ten-view regeneration for no new reading depth on the figure/supplement surfaces. If the
  integrator wants the Methods and Discussion rows upgraded in the ledger, that is a separate `fulltext_receipts.py record`.
- No current file, card, registry, manifest, portfolio row or ledger edited. No external contact, no spend.
- Scratch renders: job tmp only (`fig3-13.png`, `crop3-13.png`); not kept.
