# ADV-477 result: ganaxolone, tideglusib and lithium cards read blind as rendered, then checked against their sources

SCI window, 2026-12-04. Research use only. Not medical advice. No dose, concentration or exposure figure of any drug is written here
(the sources contain some; they are described by kind and location only). No card, register row or ADV-466 file was edited.
Built from landed main `73464405b` (before any ADV-475/ADV-476 repair landed; both are named in the perimeter and neither was on main).
Part A (the blind read, frozen before any source was opened): [`ADV-477/PART_A_blind_read_20261204.md`](ADV-477/PART_A_blind_read_20261204.md).
Rendered cards as extracted: `ADV-477/rendered/`.
Cost at time of writing (`session_model_census.py --json`): 54 turns, one window, sonnet-5-5, effort high, peak context 153,960, output 36,126 tokens, cache read 4.21 M, no delegate.

## Headline

No number on the three cards is wrong, and nothing on them reads as a dosing figure. Each card nevertheless carries qualifier gaps: **3 of 3
cards have at least one REPAIR**, and two items are plain errors of wording (not missing qualifiers): the tideglusib card says Tau
phosphorylation changes with WWOX "in SH-SY5Y cells only" when the cited paper also shows it in a cell-free recombinant assay, and the
lithium card points to "the tideglusib entry above" when tideglusib is below it. Count: 17 REPAIR items (ganaxolone 5, tideglusib 6,
lithium 6), 2 of them hard errors, 3 of them rank first for a visitor (R-G1, R-T1, R-L1). Decision: **repair assignment first for the
two hard errors and the three first-rank items; the rest can follow by dated line. The cards do not need to be withdrawn.**

## What this window saw before writing Part A (stated exactly)

The assignment, the roadmap Standing-method bullets, the locally built page and the three extracted cards, the page preamble, the code of
`ADV-464/section_check.py` and the file names of the ADV-464 folder. Not seen until Part A was frozen: ADV-474, any ADV-466 file, any
`reviewed_delta` note, any register row, any primary paper. The extraction printed the cards before the predictions were written, so the
predictions are after sight of the text and before any source.

## Predictions against outcome

| Prediction (Part A) | Outcome |
|---|---|
| Cards with at least one missing-qualifier REPAIR: 3 of 3 | **3 of 3.** H-gap supported on every card; H-clean refuted for every card. |
| At least one number fails, probability about one half | **No number fails.** The four numeric claims reproduce. Two need labels (precision of the tideglusib ratios, provenance of the model's −60 mV). Candidate order guessed was right (tideglusib ratios, then the resting potential) but the failure I expected (a denominator mismatch) was not there: the printed denominator is β-actin and cancels. |
| No dosing figure next to a drug name | **Confirmed** (regex over the rendered text, then by reading). |
| Part A blind guess that the card's "to total GSK3B" and the figure's "to actin" conflict | **Wrong.** Fig. 7c prints pSer9 and total GSK3B each over β-actin; the card's ratio of the two is derived and says so. |

## Numbers: each carried with figure/table, panel, row, replicate unit and species

| Card | Number | Where it rests | Result | Label status |
|---|---|---|---|---|
| Ganaxolone | −73.62 mV, "observed knockout resting potential" | Bretón 2021 (PMID 34634460, PMC8609180, DOI 10.1016/j.nbd.2021.105529), Table 1, row "Resting membrane potential", column "PY – S-KO" (pyramidal neurons, superficial neocortical layers, mouse brain slices): −73.62 ± 1.36, N = 40 cells / 15 animals; asterisk marks p < 0.05 against wild type | **REPRODUCED.** Wild type in the same row: −79.25 ± 1.99, 13 cells / 5 animals. The table does not name the error type beside the value | cell type, species, n, source absent from the card sentence |
| Ganaxolone | −60 mV, "the model's leak reversal" | an external exploratory model (report MDT_32, private); stated as the model's choice in the ADV-466 note; no model file in the repo | **NOT TESTABLE by a visitor and not a measurement.** The ADV-466 note itself says leak reversal and effective resting potential can differ | "the model" has no antecedent; the model is not the paper's and not published here |
| Tideglusib | 0.44 cerebellum, 0.49 hippocampus, 0.54 cortex; knockout over wild type, pSer9 over total GSK3B | Cheng 2020 (PMID 32000863, PMC6990504, DOI 10.1186/s40478-020-0883-3) Fig. 7c, read by me in the held publisher PNG (`files/fulltext/PMID32000863_Cheng2020_assets/40478_2020_883_Fig7_HTML.png`), mouse brain, one lane per genotype and region, legend postnatal day 20 (Methods: day 14). Printed, KO / wild type, printed to one decimal: pSer9 1.3/2.7 cerebellum, 2.0/3.6 hippocampus, 2.5/3.9 cortex; total GSK3B 2.4/2.2, 2.6/2.3, 2.6/2.2 (all over β-actin, per legend) | **REPRODUCED**: recomputed from all rows, (1.3/2.4)/(2.7/2.2) = 0.4414, (2.0/2.6)/(3.6/2.3) = 0.4915, (2.5/2.6)/(3.9/2.2) = 0.5424, each equal to the card to two decimals. **Precision not supported**: with each printed value ± 0.05 the ranges are 0.40 to 0.49, 0.45 to 0.53, 0.50 to 0.58, so the order of the regions is not resolved; "lower in all three" is robust | no age, no rounding statement on the card face; "one lane" vs the legend's "representative of four independent experiments" is explained only in the collapsed text |
| Tideglusib | 121 tabular files in 37 studies (collapsed) | internal held-table search of 2026-11-24 | **NOT RE-RUN.** Dated and counted; not within this window's perimeter | corpus is named in the sentence |
| Lithium | "lowers the stage in +/+ and +/− mice", Cheng 2020 Fig. 7d | Fig. 7d, three panels, PTZ vs PTZ + lithium, group means ± SEM, minute-by-minute stage, groups of 12 v 8 (+/+), 12 v 12 (+/−), 6 v 7 (−/−), **** on each panel | **REPRODUCED by eye on the held PNG** (blue below red in all three panels, group sizes as printed); the held vector extraction (`fig7_quant_ethosuximide_lithium_sci_20261115`) gives whole-hour means for the three genotypes, which I did not recompute | "stage" is the modified Racine severity score, stage 6 = death (Cheng, Methods); age at challenge is not stated in the paper; none of this is on the card |
| Lithium | pSer396 overlap, Wang 2012 Fig. 1d (SH-SY5Y) and Fig. 4b (recombinant) | Wang 2012 (PMID 22193544, PMC3354054, DOI 10.1038/cdd.2011.188): Fig. 1d, WWOX RNAi in SH-SY5Y raises pTau S396; Fig. 4b, GSK3β phosphorylation of Tau at S396 and S404 falls dose-dependently with GST-WWOX in an in vitro kinase assay | **REPRODUCED**; "at least pSer396" is conservative (both sites move in Fig. 4b) | no PMID on the card |

Identifier resolution (check 1): all four PMIDs resolve to the DOI and PMC id shown above or, for 42717869, to DOI 10.1021/acschembio.6c00582
(ACS Chemical Biology 2026, tideglusib and NatA). Negatives in this note carry their date, query and corpus where they occur
(2026-12-04, the rendered `index.html` of the local Pages build, English only).

## Limit sentences against what the source says

| Card sentence | Source | Verdict |
|---|---|---|
| Ganaxolone: recordings "use a high-chloride pipette solution, which does not measure the native gradient" | Bretón 2021 Methods: the solution for spontaneous inhibitory currents is a high-chloride one, chosen to enhance the chemical gradient of chloride | **Holds.** (Two papers in the repo share the property, Bretón and the γ2-R43Q tonic-current paper; the card does not say which it means) |
| Ganaxolone: "a shunt control that lets the GABA reversal follow the membrane potential is zero by construction" | identity: current = conductance × (V − E_GABA) is 0 when E follows V | **Holds** (no source needed) |
| Tideglusib: "derived rather than printed and carries no between-animal variability or catalytic readout" | Fig. 7c legend: one representative blot, no statistics; Ser9 is an inhibitory site | **Holds** |
| Tideglusib: "the primary tideglusib study also characterises NatA as a target" | PMID 42717869 abstract: allosteric, CoA-dependent inhibition; IC50 profiling against yeast and human NatA, cellular validation in yeast | **Holds in direction; mislabelled and unqualified** (it is not "the primary" GSK3 study; yeast enzyme and cells, human enzyme in vitro). Abstract level only, no full text read |
| Tideglusib (collapsed): "Tau S396/S404 phosphorylation changing with WWOX in SH-SY5Y cells only" | Wang 2012 Fig. 4b, a cell-free recombinant assay with both sites reduced | **Contradicted** (R-T2) |
| Tideglusib (collapsed): "age: legend P20 against P14 in Methods" | Cheng 2020 Fig. 7c legend v. Western blotting Methods | **Holds** |
| Tideglusib (collapsed): "adult mouse study found no acute EEG improvement and more delayed injury after local exposure" | Engel et al., through the held note only (provoked status, local delivery, n = 10 per group, 24 h counts read from a graph) | **Consistent with the note; the primary paper was not opened here.** Uncited and unqualified on the card |
| Lithium: "the effect is not shown to be WWOX-specific" | Fig. 7d: lower scores in all three genotypes | **Holds** |
| Lithium: "a causal link to GSK3B in the loss arm, a signal in WWOX-null cortical neurons and correction by lithium are not shown" | Wang 2012 is SH-SY5Y and recombinant; Cheng Fig. 7c is brain lysate, not cortical neurons | **Holds** |
| Lithium: "keep lithium a postmitotic probe ... improves the late response in already active connections without changing the first response" | ADV-466 note: a prediction taken from Zhong 2026 (PMID 41691604, tauopathy-model mice); primary not opened here | **A transferred prediction presented without its origin** (R-L3) |

## REPAIR items (exact sentence, exact fix; none applied)

Hard errors first (**E**), then qualifier gaps by rank. Fix text carries no dose, concentration or exposure figure.

**Ganaxolone**
- **R-G1 (first rank, qualifier).** Sentence: "…the model's leak reversal (−60 mV) differs from the observed knockout resting potential (−73.62 mV)." Fix: "…an external exploratory model's leak reversal (−60 mV; the model is not published here) differs from the mean resting potential of knockout layer II/III pyramidal neurons in mouse neocortical slices (−73.62 mV, 40 cells from 15 mice; wild type −79.25 mV; Bretón 2021, Table 1). A leak reversal and a resting potential are different quantities." Why: the visitor cannot learn what the model is, what was observed, in which species or how many cells.
- **R-G2 (qualifier, efficacy reading).** Collapsed sentence: "Retain as a symptomatic antiseizure research comparator." Fix: "Studied here as a research comparator. The term 'antiseizure' names its drug class; no seizure effect of ganaxolone is shown in any WWOX system." Why: it is the internal Decision line copied verbatim; "Retain" reads as an instruction and "antiseizure" as a result.
- **R-G3 (qualifier, ranking language).** "…before ranking ganaxolone against a Kv3 probe." Fix: "…before comparing which of the two changes the outcome more in the simulation". Why: "ranking" reads as a preference list.
- **R-G4 (glossary).** "C19 substrate-to-product substitution", "Kv3 probe", "shunt control", "tonic current" have no gloss. Fix: one short clause each, e.g. "Kv3 (a potassium-channel family in fast-firing inhibitory neurons)".
- **R-G5 (which paper).** "The published inhibitory-current recordings…" Fix: name the paper (Bretón 2021, mouse neocortical slices).

**Tideglusib**
- **R-T2 (E, factual).** Collapsed sentence: "Wang 2012 (PMID 22193544) shows WWOX binding GSK3B in cells and mouse brain extract and Tau S396/S404 phosphorylation changing with WWOX in SH-SY5Y cells only". Fix: "…and Tau S396/S404 phosphorylation changing with WWOX in SH-SY5Y cells and in a cell-free recombinant kinase assay (Fig. 4b), not in animals". Source: Wang 2012 Fig. 4b; the lithium card already says so.
- **R-T1 (first rank, qualifier).** Sentence: "…the derived pSer9 to total GSK3B ratio, knockout over wild type, is 0.44 in cerebellum, 0.49 in hippocampus and 0.54 in cortex". Fix: "…is about 0.44, 0.49 and 0.54 (each from values printed to one decimal; rounding alone allows roughly 0.40 to 0.49, 0.45 to 0.53 and 0.50 to 0.58, so the order of the regions is not resolved). The legend dates the tissue postnatal day 20 and the Methods day 14."
- **R-T3 (qualifier, internal language, recommendation reading).** Collapsed: "defer pediatric WWOX trial priority", "Clinical position unchanged", "Research slot above the GABA, energy and lipid follow-ups and below the two leaders", "(ADV-322)", "IT44 source check", "DisMech". Fix: replace by "No clinical use or trial is proposed here." and move the slot and code language to the internal note; where kept, gloss the codes.
- **R-T4 (qualifier).** Collapsed: "An adult mouse study found no acute EEG improvement and more delayed injury after local exposure." Fix: "In adult mice with provoked status epilepticus, with the compound delivered locally into the brain, one study found no decrease in acute EEG power and higher neuron-injury counts at 24 h than vehicle (Engel et al.; counts read from a graph; free brain exposure not measured)." Check the primary paper before this wording lands (not opened here).
- **R-T5 (qualifier, which paper).** "The primary tideglusib study also characterises NatA as a target" Fix: "A 2026 biochemical study (Deng et al., PMID 42717869) reports tideglusib inhibiting NatA, in yeast enzyme and cells and in the human enzyme in vitro".
- **R-T6 (clarity).** "one lane per genotype and region" with, only in the collapsed text, "four independent experiments". Fix: "one lane per genotype and region; the legend calls the blot representative of four experiments, and only this blot is quantified".

**Lithium**
- **R-L2 (E, factual).** "…the conditional GSK3 comparison with tideglusib is recorded in the tideglusib entry above." Fix: "below" (lithium is card 76 and tideglusib card 138 of 241 in the same alphabetical group of the built page) or, better, a link to `#analysis-tideglusib`.
- **R-L1 (first rank, qualifier).** "Lithium also lowers the stage in +/+ and +/- mice in the same figure (Cheng 2020 Fig 7d)". Fix: "Lithium also lowers the seizure-severity score (modified Racine scale, 0 to 6) after a chemical challenge in +/+ and +/− mice as well as in Wwox−/− mice (Cheng 2020, PMID 32000863, Fig. 7d; groups of 6 to 12 mice; age at challenge not stated). This is a mouse result and no human WWOX data are held."
- **R-L3 (qualifier, origin and imperative).** "Keep lithium a postmitotic probe: test whether it improves the late response in already active connections without changing the first response…" Fix: "The proposed role is a postmitotic probe. The prediction that it improves the late response without changing the first response comes from tauopathy-model mice (Zhong 2026, PMID 41691604), not from WWOX data."
- **R-L4 (depth).** The collapsed evidence panel holds two links and no text. Fix: one or two sentences of evidence (the mouse result, the cell and cell-free Tau result) or no collapsed panel.
- **R-L5 (identifiers).** "Cheng 2020" and "Wang 2012" carry no PMID on this card. Fix: add PMID 32000863 and PMID 22193544.
- **R-L6 (typography).** "with Ethosuximide" is capitalised mid-sentence; set lower case.

## Checks the assignment asked for, one line each

- Numbers against primary records: done for every numeral on the three cards (table above); the only two not reproduced from a primary are the model's −60 mV (private external model) and the internal 121 files / 37 studies count.
- Limit sentences: table above.
- Raw data enum or untranslated passage: none in the three cards (Pages publication is English only; the section note says "Not medical advice").
- Clip of a limit sentence: none. The three visible fields (why it matters, still uncertain, move forward) equal their register-row text in full (563, 428 and 649 characters for the uncertainty field), so the 360-character clip did not touch them.
- Numeral next to a drug name that is a dosing figure: none on any card. Kinds present in the *sources* that did not reach the cards: drug amounts per body weight in Cheng 2020 (Methods and Fig. 7 legend), a chloride concentration in Bretón 2021 (Methods). The cards say "high-chloride" and "measured free exposure" without figures.
- Efficacy, availability, recommendation reading: efficacy readings at R-G2 and R-L1, recommendation readings at R-G2, R-G3, R-T3, R-L3. No availability and no dosing claim.

## What was not done

Engel et al. (tideglusib adult mouse), Zhong 2026 and the γ2-R43Q tonic-current paper were not opened; their sentences are marked above as consistent with a held note only. The Fig. 7d vector extraction was not recomputed. No complete read of any paper was made and no read receipt was issued: Bretón 2021 (Table 1, Methods), Cheng 2020 (Fig. 7 legend, Methods, Fig. 7 image) and Wang 2012 (text and legends) were read for the cited rows only. A Europe PMC request for the Fig. 7 image returned 403 on 2026-12-04 and was not retried; the held publisher PNG was used instead. The baricitinib, creatine and radiprodil cards were not read.

## Validation rule

- **Decision named:** whether the three cards deploy as built or need a repair assignment first, and whether the other three cards get the same check.
- **Minimum useful result:** a per-card verdict with exact sentences and fixes (above), and a statement that no number fails.
- **GO (deploy these three as built):** not recommended, because R-T2 and R-L2 are errors that a visitor can see.
- **GO (repair assignment first):** one ADV-466-line assignment applying R-T2, R-L2 and the first-rank items R-G1, R-T1, R-L1 (plus R-G2 and R-T3 for the recommendation reading), the rest by dated line; then redeploy. Cheap: all fixes are sentence edits with sources named here.
- **NO-GO consequence:** deploying as built publishes one false "only" and one wrong "above" and leaves numbers without species, replicate unit or origin.
- **Inconclusive use:** none of the above is inconclusive except R-T4 (Engel primary unopened) and the model's −60 mV (unpublished); both are marked in the fix text.
- **Next check:** the same rendered blind check on baricitinib, creatine and radiprodil is worth running: 3 of 3 cards here (and perampanel in ADV-474) carried qualifier gaps, and the check found two hard errors that the producer-side checks (section hash, gate, card count) could not.
