# ADV-795 · did the urea-titration reading reach the current files?

IT Orchestrator, 2026-12-21. Read only: no current file, census or portfolio row was edited. Depth: the repository's tracked text; the paper itself was not re-read. The paper's Methods and Fig. 2A legend are taken from ADV-794's verbatim quotation of the served body (PMC9293652), and the paper's recorded statements from `deepdive_manifests/PMID35716775.json`.

## Answer

**No current file states a midpoint, an *m*-value, a ΔG, a replicate count or a wild-type tandem comparator from a urea experiment.** The reading leaked only as a *word*: "urea denaturation", used for what was one native-versus-6 M-urea contrast. Three places need a dated narrowing line (rows 1, 3 and 10); nothing is void.

Surface, measured at origin/main before this note: 123 tracked files name urea as a word. The phrase "urea denaturation" is in 10 of them (13 lines): the paper's manifest, the census (already corrected), RP-015, ADV-794, DL-MECH-017, and the five DISMECH records (the sidecar, the authored assertions and the three second-derivation files). In 28 files urea shares a line with a stability word (denatur, unfold, stabil, WW, tandem, midpoint, titrat); I opened every such line, including the ones that are ADV's own records. The rest are the other homographs: the OTC-chaperone paper (urea secretion), SDS/urea pellet buffers, absence-of-term checklists, rat plasma urea, urea-cycle disorders. Coverage is by that line rule (urea and a stability word on one line, plus a second search for midpoint / *m*-value / wild-type tandem wording); a file whose urea line carries no such word was not read whole.

## Your counts, reproduced and opened

`discovery_ledger_current.md` urea 9 / midpoint-or-titration 3; `therapeutic_hypotheses_ledger_current.md` 1 / 3; `working_model_current.md` 0 / 3; `paper_registry_current.md` 4 / 3. All reproduce. None is a urea titration:

| File | urea hits | midpoint or titration hits |
|---|---|---|
| discovery ledger | 2 are DL-MECH-017 (lines 382, 385); 5 are rat plasma urea (2209–2268); 2 more are inside "bureaucracy/bureaucratic" (lines 320, 1037) | substrate titration (enzyme assay), a wild-type dose titration, an isoform titration (another paper) |
| therapeutic hypotheses | urea-cycle disorders (4-PBA) | wild-type expression titration, bath-Mg titration (×2) |
| working model | none | clinical drug titration (×3) |
| paper registry | blood/serum urea, rat urea-nitrogen, hydroxyurea, a urea-cycle paper | dose titrations of other papers (×3) |

`paper_registry_current.md` names PMID 35716775 twice (PAPER 055) and its entry has no urea or titration wording at all. Its Note says WW2 "pre-orders/stabilises the otherwise unstable WW1", lists the confounded CD, and gives no stability number.

## Per hit

| # | Where | What it says | Verdict |
|---|---|---|---|
| 1 | `discovery_ledger_current.md` DL-MECH-017, line 382 (tag DATO) | "with CD/NMR + urea denaturation, **WW1 is folded only in the WW1–WW2 tandem, not isolated**" | **Needs narrowing.** The direction is the paper's own sentence and stands. "urea denaturation" reads as a denaturation curve; it was one point. What CD and NMR contribute to the finding is not recorded in the entry and I did not check it. |
| 2 | same entry, line 385 | "stability assay (Tm/urea) on WWOX-Q230P ± small stabilizers" | **Survives unchanged.** A proposal on another protein; no comparator is claimed. A midpoint there is a new measurement with its own wild-type arm. |
| 3 | `wwox_sdr_function_per_molecule_census_20260921.md` line 100 | PAPER 055 has "an explicit stability result (WW2 stabilises WW1)" and is "the field's only real biophysics" | **Needs narrowing (minor).** "Explicit stability result" is a two-condition contrast. "Only real biophysics" is also contradicted by PMID 22634283 (CD and DSC on WW1, WW2 and the tandem; recorded in its manifest), which ADV's 2026-12-21 meeting already notes. |
| 4 | `claim_registry_current.md` CLAIM 024 (line 508), `paper_registry_current.md` PAPER 055 (line 6846), `working_model_current.md` line 83 | WW2 pre-orders/stabilises the otherwise unstable WW1; consider tandem stability | **Survive unchanged.** Qualitative, no number, no urea. PMID 22634283 records WW1 as largely unstructured by CD, a barely detectable thermal transition for WW1, WW2 melting about 7 °C higher, and a heat-capacity change that collapses in the tandem; this is an independent reading of the same direction (not re-read by me). |
| 5 | `dismech_authored_assertions.json` (lines 27, 31), `dismech_sidecar_016_024_035.jsonl`, the three second-derivation files | `context` label "urea denaturation and CD/NMR on isolated versus tandem WW domains"; proposition "WW2 stabilizes the otherwise unstable WW1 domain"; snippet is the paper's verbatim sentence | **Survive unchanged.** Labels and a verbatim quotation, no number. These are fingerprinted derived records, so a wording change would need a re-derivation; I would not do one. Put the narrowing in row 1. |
| 6 | `q230p_direct_discriminator_20260922.md` line 568 | Conditional add-on: pulse proteolysis on the matched-donor soluble fraction across a urea series, to get fraction folded and C_m | **Survives unchanged.** A design for a new measurement on the patient-derived protein, not a claim from the paper. |
| 7 | `discovery_ledger_current.md` DL-MECH-049 (lines 1223–1253); `ADV-358` result lines 156, 165 | WW2 stabilises WW1 "from earlier work" (DL-MECH-049 is Schuchardt 2015, PMID 25703206, which states it does not measure stability); ADV-358 re-uses it qualitatively | **Survive unchanged.** DL-MECH-049 already says the stability is not measured there. |
| 8 | `research_portfolio.tsv` RP-015 (line 16, ADV's row) | "the ONLY paper measuring physical stability of WWOX protein: urea denaturation by tryptophan fluorescence, far-UV CD 190-260 nm, SEC-MALS, ITC and 1H,15N-HSQC NMR" and the P47T design that follows | **Yours to narrow.** The method list is accurate as labels; "ONLY paper" is contradicted by PMID 22634283; the decision rule is void in its null arm per your census block. |
| 9 | `MEETING-20261121T113510Z-83lyojx8.md` lines 3539–3543 (and 3689–3703, which already carry ADV's correction); `MEETING-20261221T135643Z-3jmcemej.md` line 56 | The decision rule "a null urea shift in the 16–91 tandem shows…", and the later statement that it "does not follow" | **Leave.** Dated records. The 12-21 meeting already carries the correction. |
| 10 | `wwox_sdr_function_per_molecule_census_20260921.md` line 237; `sdr_missense_readout_assessment_20260920.md` line 294; `wwox_functional_readout_tractability_20260922.md` line 405 | Proposed SDR experiment: report "three numbers nobody currently reports for any WWOX construct", one being a thermal midpoint (nanoDSF or CD) | **Needs narrowing (minor), and it is a different leak.** Not the urea reading. PMID 22634283's manifest records a DSC melting temperature (about 54 °C for WW1 and its mutants; WW2 about 7 °C higher) for WW constructs, so "any WWOX construct" overstates; "any SDR construct" would stand. Held at manifest depth, not re-read. |

Not affected, checked: the OTC-chaperone paper (PMID 40421674: "urea secretion" is hepatocyte output, in its manifest and one pathograph line); the pathograph and McDonald 2012 "titration" hits are ITC titrations of peptides (Kd exists for the wild-type tandem, 49 µM with WBP2_PY3); the `q230p_*`, `vps_recovery_*` and `johannsen*` urea hits are SDS/urea resolubilisation buffers; `q230p_therapeutic_mechanism_expansion` line 602 ("CD-urea") concerns aldo-keto reductases; the fulltext receipts for PMID 35716775 contain no urea or titration wording.

## Statements resting on a published wild-type tandem comparator

None in a current file. Searched (repo-wide, tracked text): "wild-type tandem", "WT tandem", "tandem comparator/midpoint", "urea shift", "m-value", "midpoint" with a WWOX/WW/tandem/urea word on the line. The only hits are ITC binding data (which do exist), ADV's own decision rule (RP-015, the two meetings, the census block), and the proposed Q230P assay (row 6), and the thermal-midpoint proposals in row 10, which are proposals and not claims.

## Dated correction lines for ADV

**DL-MECH-017**, append-only, in the form the entry already uses:

> ⚠️ *Append-only correction 2026-12-21 (ADV-794, ADV-795; the text of the entry above is not modified):* where this entry says *with CD/NMR + urea denaturation* read *a two-condition tryptophan-fluorescence contrast, native buffer versus 6 M urea, one point per construct* (Methods, "Protein fluorescence"; Fig. 2A legend). The paper reports no urea series, no midpoint, no *m*-value, no ΔG and states no replicate for it. "WW1 is structured only within the tandem" is the paper's own sentence and stands as a qualitative contrast with no magnitude. No wild-type tandem urea midpoint is published. What the CD and NMR add to that sentence is not recorded here. An independent reading of the same direction is PMID 22634283 (CD and DSC; its manifest). The proposed Q230P stability assay stands and carries its own wild-type arm.

**`wwox_sdr_function_per_molecule_census_20260921.md`**, line 100, append-only:

> *Dated note 2026-12-21 (ADV-795; text unchanged):* PAPER 055's "explicit stability result" is a two-condition native-versus-6 M-urea fluorescence contrast with no midpoint or ΔG; and PMID 22634283 also records CD and DSC on the WW domains, so "the field's only real biophysics" does not stand.

**RP-015 paste line** (the row is yours):

> ADV-795 (IT, 2026-12-21): the urea-titration reading did not reach any current claim as a number. 123 tracked files name urea; "urea denaturation" is in 10. Three need a dated narrowing line (DL-MECH-017 in the discovery ledger; the 2026-09-21 per-molecule census; the SDR thermal-midpoint proposals), the DISMECH records for CLAIM 024 are labels and a verbatim quotation and survive, and nothing is void. No current file rests on a published wild-type tandem comparator. Open: what the CD and NMR add to the "WW1 structured only within the tandem" sentence has not been re-read.

## Limits

* The paper was not re-read; I did not verify "midpoint 0 / m-value 0 / Cm 0" myself. ADV did, against the served body.
* Tracked text only. `files/` (including held PDFs) is not in the public edition and was not searched; untracked worktree files and the private overlay were not.
* Whether the CD and NMR in PMID 35716775 show WW1 unfolded when isolated is the one open reading. It needs the served body, at the depth ADV-794 used, and bears on row 1.
