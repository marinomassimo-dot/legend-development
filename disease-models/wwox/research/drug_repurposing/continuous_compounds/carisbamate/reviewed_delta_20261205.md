# Carisbamate: source-reviewed additions of 2026-12-05

Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written here, and nothing here guides any individual. Nominal administered levels are named only by order.

**Basis.** The claims below were reviewed against their primary records by an independent source-level check (ADV-522, `advisor_pilot_20261113/ADV-522_result.md`) and each entered sentence was re-read against its primary source in the integration window (ADV-526, 2026-12-05). Depth is stated per row; two of the three sources are **abstract depth** and nothing from them goes beyond the abstract. This note adds facts and limits. It does not change the disposition, the comparison or the next step of the [pretest](pretest_20261127.md), the [first comparison](first_comparison_20261127.md) and the [disposition note](exposure_and_disposition_20261127.md), which stay ADV's call. The frozen pretest is not edited.

## 1 · Identifiers resolved on 2026-12-05

| Short name | PMID | DOI | PMC |
|---|---|---|---|
| Grabenstatter and Dudek 2008, chronic kainate epilepsy in rats | 18494790 | 10.1111/j.1528-1167.2008.01657.x | PMC2918250 (in PMC but the NCBI efetch record has no body element; the PMC page showed a browser-check page; abstract only) |
| Eastman et al. 2011, post-traumatic epilepsy in rats, blind and randomized | 21123672 | 10.1124/jpet.110.175133 | PMC3061526 (efetch record without a body; abstract only) |
| Hussain et al. 2023, WWOX P47T partial loss of function | 36828035 | 10.1016/j.pneurobio.2023.102425 | PMC10835625 (body present, full text read) |

Absence statement (Three checks, clause 1): PMIDs 18494790 and 21123672 and their PMC ids are not found in any tracked file of `disease-models/`, `framework/` and `governance/` on 2026-12-05 outside the ADV-519 to ADV-525 review files. The Hussain paper (36828035, PMC10835625) is held widely as a WWOX disease-model source; no file of this folder states its spontaneous-seizure result, so it is entered as a pointer with the count. The earlier round's list called the two rat sources "open at PMC full text"; by every open route tried here they are abstract-only.

## 2 · Entered facts

| # | Fact | Source, locator, depth | Replicate unit and species | Limit and what it does not change |
|---|---|---|---|---|
| C1 | Adult Wwox P47T/P47T mice show chronic spontaneous generalized tonic-clonic seizures with an EEG correlate: video-EEG in 3 homozygous mutant and 3 wild-type mice over 21 to 53 hours, wild type with infrequent spikes and no seizures, mutants with 11 to 22 generalized convulsive seizures over 43 to 53 hours of monitoring, all three with more than 4 seizures in a 24-hour recording, bilaterally symmetrical discharges lasting up to about a minute. | Hussain 2023, Results section "WwoxP47T/P47T mice display chronic spontaneous generalized tonic-clonic seizures" (full text read) | mice (both sexes), one mouse = one unit, n = 3 per genotype | Three animals per genotype. It shows that an in vivo spontaneous-seizure endpoint exists for a WWOX mutant beside the card's slice comparison. The paper does not analyse trigger rate against generalization; that readout is a proposal of the round, not a result. It does **not** change the park verdict. |
| C2 | Two adult rat studies of the compound in spontaneous-seizure models report different outcomes, at abstract depth only. In chronic kainate-induced epilepsy (male Sprague-Dawley rats; five one-month trials of 8 to 10 rats, each a repeated-measures vehicle-controlled crossover with a recovery day) the abstract reports a significant, dose-dependent reduction of motor seizure frequency at the two highest of five tested levels, and complete cessation during the 6-hour post-administration epoch in 7 of 8 animals at the top level (the paper's abstract also calls it more effective than topiramate). In a blind, randomized post-traumatic model with electrocorticography the abstract reports no antiepileptogenic effect and an equivocal transient antiepileptic effect, and says the plasma level was comparable with or higher than levels in previous preclinical and clinical studies. | Grabenstatter and Dudek, Abstract; Eastman et al., Abstract (efetch records without a body) | rat, animals; two injury models | **Abstract depth.** Not entered: that the two studies used plasma levels "of the same order" (the first abstract states no plasma level, the second compares only with previous studies), that scoring was masked in the kainate study, that EEG was not measured there, how long the effect lasted relative to drug clearance, and what kinds of events dominated the post-traumatic recordings. A plasma-matched contrast between the two is therefore **not established**. The pair is two models with different injuries and different outcomes. It does **not** change the park verdict and would matter only if a bodied text confirmed matched plasma. |

## 3 · What these facts do not change

- **Disposition.** Exposure-conditional comparator for late recruitment, no pediatric WWOX trial priority: unchanged by C1 and C2.
- **C1 and the comparison.** It names an in vivo event-structure readout beside the slice comparison; the discriminating comparison of the [first comparison](first_comparison_20261127.md) is left as written.
- **C2.** No transfer from either rat model to the WWOX mouse is made.

## 4 · Open, not entered (missing access)

| Claim | Missing access |
|---|---|
| Masked scoring, absence of EEG, duration of effect against clearance (kainate study) | Only the abstract is reachable: the PMC record has no body element and the PMC article page returned a browser-check page; route stopped |
| "Same order of plasma level" between the two rat studies; dominant event type in the post-traumatic recordings | Only the abstract is reachable (efetch record without a body); route stopped |

## Wording corrections of 2026-12-05 (ADV-530, after the blind reading of ADV-528; dated addition, rows above unchanged)

Each correction was re-checked against the primary record first. No number changed.

- **The two rat studies.** The kainate abstract (PMID 18494790) names male Sprague-Dawley rats and gives no age; the head-injury abstract (PMID 21123672) names fluid-percussion injury in the adolescent rat, reports no antiepileptogenic and an equivocal transient antiepileptic effect, and says its findings contrast with earlier preclinical data. The card now says "different outcomes", not "opposite", and no longer says "adult".
- **Scale comparison.** The card sentence on adult plasma now says what the disposition note's adult benchmark supports: measured plasma in healthy adults, with the free level estimated, sits closer to the bath levels of the rat neuron and synaptic assays than to those at which the recombinant CaV3.1 current was reduced. It is a cross-system scale comparison, not an exposure estimate; the synaptic range overlaps the CaV3.1 range in part, so the sentence names no ordering against it.
- **Access.** "Abstract-only by every open route" is replaced by the routes tried on 5 December 2026. On the same date a direct NCBI efetch of both PMC records returned a record without a body (the publisher does not allow full text in that form).

The numeric extractions and interpretation are original notes. The underlying papers remain with their providers.
