# Rufinamide: source-reviewed additions of 2026-12-05

Research use only. Not medical advice. No dose, regimen, concentration or exposure figure of any drug is written here, and nothing here guides any individual. Tested levels are not named.

**Basis and frozen text.** The claims below were reviewed against their primary records by an independent source-level check (ADV-525, `advisor_pilot_20261113/ADV-525_result.md`: 5 rufinamide claims; 1 reproduced in full, 1 at abstract depth only, 3 not checkable because they are figure panels of a closed-access paper; 0 failed) and each entered sentence was re-read against its primary source in the integration window (ADV-527, 2026-12-05). This is a dated addition: the [transfer note](transfer.md), the [channel note](channels.md) and the tables are not edited. Depth is stated per row. The note adds facts and limits; it does not change the card's disposition (park for WWOX-specific trial prioritization), its reopening condition or its next step, which stay ADV's decision.

## 1 · Identifiers resolved on 2026-12-05 (PubMed identifier converter and metadata)

| Short name | PMID | DOI | PMC |
|---|---|---|---|
| Metcalf et al., antiseizure drugs in the rat lamotrigine-resistant amygdala kindling model | 31440726 | 10.1002/epi4.12354 | PMC6698678 |
| Lin et al., rufinamide and phenytoin, binding kinetics and spike-wave models | 33745195 | 10.1002/ana.26068 | none (subscription) |
| Abbas et al., rufinamide in pentylenetetrazole-kindled mice | 40959935 | 10.1111/1440-1681.70075 | none |

Absence statement: the PMIDs, DOIs and PMC ids above and first author with subject words (Metcalf with resistant kindling, Lin with phenytoin, Abbas with BDNF or TrkB) were searched on 2026-12-05 in `disease-models/`, `framework/`, `analysis/` and `governance/` at landed `main` 3b51e11a4. Result: no tracked file states any claim below; the surname hits are other papers or other authors (Abbas 2025 appears as an unrelated PMID 39871710 record in the registry). Not found after: these strings, those four trees, 2026-12-05.

## 2 · Entered facts

| # | Fact | Source, locator, depth | Replicate unit and species | Limit and what it does not change |
|---|---|---|---|---|
| R4 | In lamotrigine-resistant fully kindled rats, rufinamide at the one level tested (eight animals) protected none (all eight kept convulsive scores of 4 or 5) and all eight showed behavioural impairment; the valproate comparator at its top level protected all eight without impairment. The authors group rufinamide with the sodium-channel blockers that were not efficacious, or only at poorly tolerated levels, in this model, and report that rufinamide's tolerability in kindled rats was much worse than in naive rats. | Metcalf, abstract, Results (sodium channel blockers) and Discussion, Table 1, open full text | rat (male Sprague-Dawley), animal, groups of 6 to 8; rats reused for up to 10 tests | **One tested level, no randomisation**, experimenters blinded to the compound but not to the treatment level; reuse of animals. A negative in a model of resistance to lamotrigine, not a test of Lennox-Gastaut-type seizures. |
| R-A | At abstract depth: rufinamide binds the inactivated sodium channel much faster than phenytoin and is "distinctively effective" if seizure discharges consist of short bursts separated by hyperpolarized intervals, exemplified by spike-and-wave discharges; where the intervals are not so hyperpolarized phenytoin could be better because of its higher affinity; rufinamide, but not phenytoin, suppressed spike-and-wave-associated seizures in two mouse models (acute pentylenetetrazole and chronic AY-9944). | Lin, abstract only (PubMed) | mouse native neurons and two mouse models | **Abstract depth only.** No figure value of this paper enters (see section 4). The abstract supports the direction of the card's instruction to compare short and long interburst intervals; it does not give the numbers. |
| R5 | At abstract depth: in male BALB/c mice kindled with pentylenetetrazole, rufinamide given during kindling acquisition at three levels reduced the progression of seizures at the highest, and suppressed the pentylenetetrazole-induced rise of BDNF and TrkB signalling (mRNA by real-time PCR) and of inflammatory markers. | Abbas, abstract only (PubMed) | mouse, animal | **Abstract depth, mRNA level**; no body text was obtainable. A trophic-signalling readout after a seizure insult, not a WWOX experiment; direction of an RNA change is not a protein or function result. |

## 3 · What these facts do not change, and what could matter later

- **Verdict, comparison and next step.** Unchanged. Two items would matter if ADV accepts them later, stated as plain facts and not applied: (i) R4 bounds how far the card's sodium-channel hypothesis generalises: in an established convulsive-seizure model resistant to another sodium-channel blocker, rufinamide at the one level tested protected no animal and impaired all of them; (ii) R-A is the source of the card's instruction to compare short and long interburst intervals and can be cited at abstract depth only; the figure values need a route with a body.
- **R5** does not bear on the sodium-channel question; it is context for a possible trophic-signalling readout.

## 4 · Open, not entered

| Claim | Missing access |
|---|---|
| Lin et al., five-pulse train counts of rufinamide against phenytoin at two holding voltages (round's Fig. 6B reading) | Closed access. The publisher route (the DOI) returned an HTTP 403 browser-challenge page and Europe PMC lists the paper as subscription-only with no PMC record; **that route is stopped**, and a closed full text is not requested from anyone. |
| Lin et al., acute pentylenetetrazole sequences and isolated spikes with animal counts (round's Fig. 7D-H reading) | Same. |
| Lin et al., AY-9944 chronic spike-wave seconds and the arithmetic derived from digitised values (round's Fig. 8D reading) | Same; digitised values are not source rows. |
| Abbas, the body text, replicate counts and the exact levels | No body available; abstract only. |
| Adjacent rows noticed (rufinamide and tiagabine rows of the rat slice paper that is held for another purpose) | Each needs its own claim check; none entered. |

The extractions and the interpretation are original notes. The underlying papers remain with their providers.

## 5 · Dated correction after the first blind reading (2026-12-05, ADV-531; the text above is unchanged)

A blind reader of the public card (ADV-529) found wording on the card that disagreed with the sources; each item was re-opened in its primary record and the card text was changed (register checkpoint cell of `continuous_compounds/README.md`).

- **Lin (PMID 33745195), species.** The abstract text names no species ("native neurons and mammalian models"); the PubMed record carries the indexing terms Mice and Mice, Inbred C57BL, which is the indexers' assignment, not the authors' sentence. The card no longer says "mouse" for this paper.
- **Lin, the opposite condition.** The abstract also says that where the intervals between bursts are not so hyperpolarized phenytoin could be better because of its higher affinity; the card now carries that.
- **Metcalf (PMID 31440726).** "Protected" means a Racine score of 0 to 2; the valproate comparator protected all eight at one of its several tested levels (not at every level); rufinamide was tested at one level only. The authors group rufinamide with the sodium-channel blockers that were not efficacious, or only at poorly tolerated levels, in this model. The card now says this is a negative in one rat model at one tested level and not a test of Lennox-Gastaut-type seizures.
- **Abbas (PMID 40959935), abstract only.** The study is in male BALB/c mice; the rise suppressed is that of BDNF and TrkB mRNA; the abstract also reports reduced seizure progression and an anxiolytic action, which the card does not carry (see the result file of ADV-531, open item).
- **Access wording.** The card now says only that the Lin figure panels were not read because no full text was available to us; the HTTP 403 detail stays in this note (table above).
- The card states that none of this is a WWOX experiment (parity with the tiagabine card).

## 6 · Dated correction after the second blind reading (2026-12-05, ADV-533; sections 1 to 5 above are unchanged)

A second blind reader of the repaired card (ADV-532, `advisor_pilot_20261113/ADV-532/PART_A_blind_reading.md` section 4) found two wording faults. Each clause added or reworded was re-opened in its primary record before it was written (source locators in `advisor_pilot_20261113/ADV-533_result.md`). Facts moved out of the card by ADV decision stay in this note: the pentylenetetrazole-mouse clause is row R5 above and the Abbas paragraph of section 5; nothing here is deleted.

- **F-R1 (opening sentences).** The two unreferenced sentences are replaced by sourced ones. Elamin et al. 2023, PMID 37329181 (open full text): one Dup15q patient-derived line against its CRISPR-corrected isogenic line; the Results state that the Dup15q neurons had higher firing frequency and higher action potential amplitude (Fig. 3A and 3B; corrected n = 27, Dup15q n = 15 cells), and that the drug lowered both (Fig. 4F and 4G, 22 weeks). Breton et al. 2021, PMID 34634460 (open full text): Table 1, layer II/III pyramidal cells, first action potential at rheobase: amplitude lower and input resistance higher in the knockout than in wild type (both marked p < 0.05); the Dup15q direction for spike amplitude is the opposite.
- **F-R2 (BDNF clause).** The pentylenetetrazole-mouse clause leaves the card (length decision), so the "mRNA" wording problem and the abstract's seizure result no longer sit on the card. In this note: the abstract (PMID 40959935) says the drug suppressed the progression of full-bloom seizures and the PTZ-induced upregulation of BDNF/TrkB signalling; the mRNA is the assay.
- **Depth bracket.** With that clause gone the card says "one paper in open full text, one at abstract depth".
