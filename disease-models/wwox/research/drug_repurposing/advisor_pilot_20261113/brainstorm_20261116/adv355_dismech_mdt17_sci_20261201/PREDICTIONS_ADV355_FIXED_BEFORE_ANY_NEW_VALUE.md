# ADV-355: predictions and criteria fixed before any new value (SCI, 2026-12-01)

Hypothesis level. Not medical advice. Reference genotype class only; no dose, regimen, occupancy-to-dose or exposure figure of any drug and no individual-level detail anywhere. Not blind to: the external report MDT_17 (outside git, read in full with its 24 dose or exposure pattern lines withheld; its scores, ranks, E/I correction percentages, pathograph coverage, Hill and microcircuit outputs are constructions and are not used as evidence), ADV-348 to ADV-354 (section 0 only), and the held read depths listed below (from `paper_packet.py packet`, commit d5f4e0502, 2026-12-01).

## Read depth held before this window (receipt ledger)

| PMID | held depth | note |
|---|---|---|
| 32106360 | abstract only (FTR-20261118-32106360-01); an earlier receipt is "queried, not read" | radiprodil, infantile spasms |
| 32822519 | none (no receipt) | paediatric PK and occupancy model; resolve by DOI, PMC and title before "not held" |
| 38529699 | abstract only (FTR-20261107-38529699-90) | Grin2a mouse |
| 40994429 | partial full text (FTR-20261108-40994429-61) | triheteromeric receptors; the operator says the full text documents the three combinations |
| 16155008, 30176218, 16300633 | none | GluN2B, PP1, calcineurin, Akt, GSK-3beta |
| 30594698 | abstract and "queried" (FTR-20261130, FTR-20261201) | ADV-354 read the paper for its own question |
| 40931040 | none | GluN2A, PV interneurons |
| 22238099 | none | oligodendroglial NMDAR |
| 24391468 | partial full text (FTR-20261107-24391468-95) | activity-dependent myelination |
| 26482736, 35001412, 19250336 | none | developmental safety; plasma 24S-HC; 25-HC and oligodendrocytes |
| 24878244, 41162707 | "queried" receipts; ADV-354 read them | reuse ADV-354 |

## Two explanations, fixed before analysis (core question: does the GluN2B-NAM class add anything beyond memantine for WWOX?)

- **(i) The class adds information.** WWOX bursting is NMDAR-dependent and onset is early; GluN2B is dominant in early cortex, so a subunit-selective block lowers burst-generating excitation while sparing more of the GluN2A-driven inhibitory side. Separating observable: in Wwox-null juvenile slices a GluN2B NAM reduces bursting at a block level where memantine also reduces PV-cell firing.
- **(ii) The class adds little beyond memantine here.** Native juvenile receptors are largely triheteromeric (GluN1/2A/2B), where GluN2B NAMs are incomplete inhibitors; PV and other interneurons also carry GluN2B early; the GluN2B to GSK-3beta route is a Ser9 phosphorylation readout in cultured neurons, not a shown change of kinase activity in Wwox tissue. Separating observable: partial maximal inhibition of triheteromers and no pyramidal-versus-interneuron window.
- Counterexample to (i): a GluN2B NAM that leaves Wwox-null bursting unchanged at a verified reduction of GluN2B-containing responses. Counterexample to (ii): a clean pyramidal-versus-interneuron difference in the same juvenile preparation.

## Predictions per part (scored after reading; failures first)

**Part 1.** (1) 32106360 is a mixed paper: juvenile rat seizure models plus a very small open-label compassionate series of infants with spasms; the clinical part has no control and is not efficacy evidence; the report's "three infants, one responder" is approximately right, and responder status is clinical judgement. (2) 32822519 is a paediatric pharmacokinetic model with occupancy simulated, not observed in children. (3) 38529699 is a Grin2a gain-of-function mouse where radiprodil lowers seizures; supports "a GluN2A gain-of-function state is treatable by a GluN2B NAM" only as a mouse result. (4) 40994429: radiprodil inhibits GluN1/2B diheteromers more completely than triheteromers; GluN2B/2C and GluN2B/2D combinations differ in potency and efficacy; order to be read from the tables. Counterexample: triheteromers inhibited as fully as diheteromers.

**Part 2.** (1) NCT05818943 (Honeycomb) is a randomised placebo-controlled phase 3 in GRIN-related disorder with gain-of-function variants, primary endpoint the percentage change in countable motor seizures. (2) NCT07224581 (BEELINE) is a newer registration of unknown design; if the page is empty or blocked that is the result. (3) The "86 percent median reduction in seven evaluable patients" is an open-label company communication, not found in a peer-reviewed paper; the AES abstract may not be public before the meeting. (4) Nothing here transfers efficacy to WWOX: the population is selected by a gain-of-function receptor variant, WWOX-DEE is not.

**Part 3.** (1) 16155008: dissociated forebrain neurons from embryonic rat plus adult mouse in vivo NMDA exposure; readout Ser9 phosphorylation and PP1; subunit by ifenprodil or Ro 25-6981. No seizure model. (2) 30176218: immature neurons, GluN2B to calcineurin to Akt to GSK-3beta; readouts phospho-Akt and phospho-GSK-3beta. (3) 16300633: identity not predicted; resolve from PubMed. (4) Sign: ADV-349 and ADV-350 found the GSK-3 sign differs by stage; a GluN2B NAM would raise Ser9-P (inhibitory) only where NMDAR drive lowers it; whether Wwox-null tissue has low Ser9-P in the relevant tissue is held only as a Ser9-only datum (ADV-325). Radiprodil acts on GSK-3beta, if at all, indirectly; that is a hypothesis, and myelin rescue by radiprodil is not shown.

**Part 4.** 30594698: adult mouse dentate granule cells, tonic NMDA current, GluN2B-dependent enhancement by 24S-HC; PV cells showed no 24S-HC effect; no neocortex, no neonate. 40931040: adult prefrontal cortex, GluN2A inhibition lowers PV activity; not neonatal and not a GluN2B-NAM selectivity measurement. "GluN2B selective equals excitatory-cell selective" is therefore not shown by what I expect to read.

**Part 5.** 22238099 deletes GluN1 in the oligodendroglial lineage (neonatal OPCs): it tests oligodendroglial receptors only. 24391468 distinguishes activity-dependent and -independent myelination. Neither tests a drug blocking neuronal receptors. 26482736 and the ketamine papers: neuroapoptosis after NMDAR block in the developing brain is a class concern whose magnitude depends on agent, age and exposure; no exposure statement is derived here. Prediction: no source shows myelin neutrality of a GluN2B NAM in the developing brain.

**Part 6.** 35001412: plasma 24S-HC lowered by 46.8 to 62.7 percent in healthy adults, a plasma figure; the report's "ceiling of 46.8 percent brain depletion" is wrong in compartment and range. Two failed phase 3 trials do not invalidate the target (population, endpoint, exposure differ).

**Part 7.** 19250336: 25-HC toxicity in a 158N oligodendrocyte-lineage cell line at micromolar concentration; neither source states the concentration that antagonises 24S-HC potentiation in the same preparation, so "disqualifying" compares incomparable preparations. Selective antagonists other than 25-HC: none expected in the held papers; EU1622-240 (41162707) is a structure-informed modulator whose efficacy sign must be read.

**Part 8.** The report's 2x2 cannot establish serial versus parallel topology from sub-additivity or additivity: sub-additivity can follow serial gating or a shared saturating threshold; additivity can follow parallel routes or independent readout sites (initiation versus spread).

## Decision criteria

Radiprodil deserves a portfolio place only if (a) a held WWOX datum supports an NMDAR-subunit-specific contribution to bursting, or (b) it adds an arm that memantine and soticlestat cannot test. Otherwise: scientific deepening of the discriminating experiment with radiprodil as one arm, and surveillance of the clinical datum (AES, 4 to 8 December 2026).
Falsifiers of the radiprodil rationale: incomplete triheteromer inhibition at juvenile age; an interneuron effect at pyramidal-effective block; no change of Wwox-null bursting under a GluN2B-selective block with a verified GluN2B-containing response reduction.
