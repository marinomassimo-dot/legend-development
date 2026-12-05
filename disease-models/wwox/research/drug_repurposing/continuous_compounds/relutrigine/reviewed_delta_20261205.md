# Relutrigine: source-reviewed additions of 2026-12-05

Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written here, and nothing here guides any individual.

**Basis and frozen text.** The claims below come from a campaign round on sodium-channel state selectivity that was reviewed against its primary records by an independent source-level check (ADV-496, `advisor_pilot_20261113/ADV-496_result.md`: 5 rows reproduced, 0 failed, 1 row not checkable). Each entered sentence was re-read against its primary source or record in the integration window (ADV-500, 2026-12-05). This is a dated addition: the [pretest](pretest_20261127.md), the [dossier](state_selectivity_and_disposition_20261127.md) and the tables are **not edited**. The note adds facts and limits; it does not change the card's verdict (conditional preclinical comparator, pediatric WWOX trial priority deferred), comparison or reopen condition, which stay ADV's decision. The ADV-496 row-level table was never written to disk (classifier refusal), so the rows below are rebuilt from the round's decision file and the sources, by content, not by row number.

## 1 · Identifiers resolved on 2026-12-05 (PubMed identifier converter; trial registry API)

| Short name | PMID / registry | PMC | DOI |
|---|---|---|---|
| Berecki et al. 2024, Brain (SCN2A variants in early-infantile DEE) | 38939966 | PMC11706276 | 10.1093/brain/awae213 |
| Mistry et al. 2014, Neurobiol Dis (sodium current in Scn1a-deficient hippocampal neurons, two backgrounds) | 24434335 | PMC3968814 | 10.1016/j.nbd.2014.01.006 |
| Breton et al. 2021, Neurobiol Dis (neuronal Wwox deletion) | 34634460 | PMC8609180 | 10.1016/j.nbd.2021.105529 |
| Broader-trial record | NCT07010471 (retrieved 2026-12-05) | , | , |
| Pediatric trial record | NCT05818553 (retrieved 2026-12-05) | , | , |

**Absence statement (clause 1).** Not found after: PMID, PMC id and DOI of Berecki and Mistry, the strings "F1651C" and "Berecki" (surname hits are other papers), in `disease-models/`, `framework/`, `analysis/` and `governance/`, 2026-12-05, outside this note and the ADV-500 folder. Breton is already a held, receipted paper; its resting-potential values were re-read here (R3). **Partly present, stopped:** the registry fields status, results flag, age range and enrolment of both trials are already in [`registry_checkpoint.tsv`](registry_checkpoint.tsv) (27 November snapshot) and are not re-entered; only dates and outcomes absent from that file are entered (R4-R5).

## 2 · Entered facts

| # | Fact | Source, locator, depth | Replicate unit and species | Limit and what it does not change |
|---|---|---|---|---|
| R1 | **Independent channel-property table.** In CHO cells expressing the adult human NaV1.2 isoform, the F1651C variant has a persistent current of 4.86 +/- 0.57 % of peak against 1.06 +/- 0.29 % for wild type (about 4.6-fold; 7 and 22 cells), the inactivation midpoint shifted from -51.70 to -38.92 mV (12.8 mV), a faster recovery from inactivation (time constant 0.67 against 1.19 ms), and a peak density at -10 mV that does not differ (461.5 against 458.3 pA/pF); activation midpoint -16.12 against -17.56 mV, not different. | Berecki Table 1, open full text; own arithmetic (`ADV-500/arithmetic_recheck.py`) | human channel in a hamster cell line, cells | Classifies F1651C as a persistent-current-raised gain-of-function variant **independently of the sponsor slide**, with more than one kinetic change. It characterises the channel; it is not a relutrigine experiment. |
| R2 | **Arithmetic, hypothetical inputs.** At a fixed absolute late current, a peak lowered to 0.8 of its value raises the late-to-peak ratio 1.25-fold (0.9 gives 1.11-fold). A positive result for the ratio alone can therefore be a loss of the denominator. | Own arithmetic | none (no experiment) | Not a measurement. It sets what a first measurement must report: the absolute late charge, the peak, the first-spike success and inhibitory output as separate observables. |
| R3 | **Arithmetic, hypothetical inputs.** Take the layer 2/3 pyramidal resting potential of wild-type and neuron-specific Wwox-knockout mouse cortex at postnatal days 13-17 (-79.25 +/- 1.99 and -73.62 +/- 1.36 mV; 13 cells from 5 animals and 40 from 15), a 5.63 mV depolarisation, and the steady-state inactivation fits of wild-type hippocampal pyramidal neurons of one mouse line at P14-15 (midpoint -58.2 mV, slope 6.4 mV) and P21-24 (-65.2 mV, 7.3 mV; 10 neurons each). The availability 1/(1+exp((V-V1/2)/k)) falls by 4.8% (P14-15) and 12.9% (P21-24); with a common illustrative offset of -10 mV the losses are 1.1% and 4.0%. | Breton Table 1 (re-read in PMC8609180); Mistry Table 4 (re-read in PMC3968814); own arithmetic | mouse; cells within animals; the two sources are different preparations | **An illustration only:** no junction potential, no native cortical inactivation curve of the Wwox-knockout cells, no interneuron condition; the sodium-channel isoform mix of the two preparations differs. It shows the size of the effect that a resting-potential shift could have on initial availability, not a WWOX measurement. |
| R4 | **Broader trial, registry state on 2026-12-05 (NCT07010471, phase 3, randomised and quadruple-masked, placebo comparator).** Status active, not recruiting; last update posted 2026-08-04; estimated primary completion 2026-12 and study completion 2027-11; estimated enrolment 160, ages 2 to 65 years; no posted results; the primary outcome is seizure frequency against placebo at 16 weeks. The record text does not name WWOX. | ClinicalTrials.gov API v2 record, retrieved 2026-12-05 | registry record | A registry state is a snapshot and can change. Status and estimated dates say nothing about any result; an aggregate result in a broader group would not be a WWOX result. |
| R5 | **Pediatric trial record (NCT05818553, phase 2/3, randomised and triple-masked).** Status active, not recruiting; last update posted 2026-01-29; primary completion 2025-11-12 (actual), study completion estimated 2027-03-01; the two primary outcomes in the record are safety and tolerability in the randomised part and in the long-term extension; no posted results. | ClinicalTrials.gov API v2 record, retrieved 2026-12-05 | registry record | Same limit as R4; the record's primary outcomes are safety and tolerability, not seizure counts. |

## 3 · What these facts do not change

- **Verdict, comparison and reopen condition.** Unchanged. Two items would matter if ADV accepts them later, stated as plain facts and not as a change: (i) R2 requires that the first measurement be the absolute late charge, not a ratio alone (a ratio-only positive can be a denominator loss); (ii) the sponsor-slide statement that firing is reduced also in a wild-type channel system would bear directly on the card's own condition "confined to gain-of-function systems", but it is a slide row, listed below as open, and carries no weight here.
- **R1** supports the classification of F1651C only; the slide claim about response by variant class stays "sponsor slide, unverified".

## 4 · Open, not entered

| Claim | Missing access |
|---|---|
| Sponsor slides 69-71 (wild-type NaV1.2 hybrid system, variant classes, recovery protocol and a projected availability loss) | **Sponsor slide, unverified.** The SEC filing and the sponsor investor site both returned HTTP 403 to a generic client on 2026-12-05 (the SEC page names an "undeclared automated tool"; the sponsor host says "Access Denied"). The route is stopped; no contact details were sent; nothing was requested. A slide is not a peer-reviewed table. |

The numeric extractions, recomputations and interpretation are original notes. The underlying papers and registry records remain with their providers.
