# ADV-359 predictions, fixed before any verification value was computed (SCI, 2026-12-02)

Hypothesis level; not medical advice; variant-class level only; no individual-level detail; no dose, regimen, concentration or exposure figure of any drug appears in this package.
Written after (a) one reading of the whole report MDT_19 (sha256 9766aebf..., recomputed, matches the assignment), (b) reading the ADV-356 and ADV-358 results in full, and (c) reading what LEGEND already holds on the three partners: CLAIM 035, DL-MECH-019, DL-MECH-064, DL-MECH-067, the partner adjudication of 2026-09-22, DL-BIO-006. BEFORE: any computation on the held AlphaFold file, any Ensembl or UniProt request, any PubMed query, any delegate dispatch.

## Central question

Do two buried-core SDR alleles (Q230P, G137E) remove the partner-binding functions of WWOX by geometry, by absence of protein, or not at all, partner by partner (GSK-3beta, Tau, DVL2) - and which measurement would say?

## Two plausible explanations

* **E1, the report's reading: fold loss takes the SDR partners together.** No interface is hit (small coupled surface); GSK-3beta and Tau sit on the SDR and are lost with the fold; DVL2 rides the WW module and is spared in principle but lost in practice because Gln230 protein is absent; the first measurement is steady-state protein. Predicted observable: coupled exposed surface of both residues is small AND contains no part of the mapped GSK-3beta binding segment; the SDR partners come out as one class in the literature.
* **E2, partner-by-partner premises are unmeasured.** (i) The GSK-3beta binding segment is a linear docking motif in the C-terminal part of the SDR (held: aa 388-407, L404 required; motif-carrying stretches 296-320 and 388-412; Wang 2012, held complete read), not the L234-Q248 stretch the report scans; a linear motif near a terminus may or may not need the core fold (held adjudication, premise never measured). (ii) Tau binding to the SDR is held as INDETERMINATE (two-hybrid affirmative, Wang 2012 text negative, no Tau blot in its supplement), so "both are lost with the fold" is an assumption for Tau. (iii) G137E (c.410G>A, first base of exon 5) has a splice question the report never raises (ADV-356). (iv) "SDR-dependent partner" in the report's table means "no [LP]PxY", not "mapped to the SDR". Predicted observable: the segment 388-407 is not part of the surface coupled to Gln230 or Gly137 in the held model, or is only partly; at least two of the eight "SDR-dependent" partners have a published WW-domain mapping.

## Strong counterexample to E1 (named before analysis)

The held census (`wwox_missense_stability_census_20260922.md`): across six WWOX missense with any protein measurement a structure-derived stability score was inverted against measured abundance; Johannsen 2018 sampled a soluble lysate only. A burial-derived "the protein is gone, so everything is gone" label has a prior record of failing in this repository. Counterexample to E2: if residues 388-407 lie within 8 angstrom of Gln230 (a plausible local mechanical coupling), then "lost with the fold" is a reasonable geometric reading for GSK-3beta.

## Predicted verification outcomes (stated before any value)

| # | Item | Prediction |
|---|---|---|
| 1 | The report scans for an Axin-like motif, finds no exact match and takes L234-Q248 as "best candidate" (4 of 7) | NOT the mapped segment. The held mapping is 388-407 / L404 (and 388-412, 296-320 for the motif). 4 of 7 at five positions is chance level for a degenerate 7-position scan; I expect a shuffled-sequence control to give similar best scores. The whole "coupled surface does not overlap the candidate element" argument therefore tests the wrong element. |
| 2 | Re-test with the right element: exposed surface coupled to Gln230 and Gly137 against 388-407 and 296-320 on the held model | Gly137 (cofactor loop) 12 angstrom or more from 388-407; Gln230 8-15 angstrom from it, no direct overlap. L404 side chain exposed (relative accessibility above 0.25) if it is a docking-helix residue. So no direct interface hit, but this does NOT show the motif is presented without the fold (premise stays open). |
| 3 | Exon location of 388-407 | Inside exon 9 (c.1057 onward): the exon-9 acceptor allele class loses it. Not mentioned by the report. |
| 4 | Report text on splicing | Zero mentions of splice, exon or c.410G>A (the report treats G137E as a folded-protein missense). |
| 5 | Tau as an SDR-bound partner "lost with the fold" | Stated as established; held status INDETERMINATE (CLAIM 035 and the adjudication). The causal chain GSK3B disinhibited -> Tau pS396/pS404 up in the brain is held as unmeasured in any Wwox-deficient brain (ADV-325). |
| 6 | "SDR-dependent (8)": GSK3B, MAPT, MAPK8, TP53, HIF1A, NFKB1, CDKN2A, TRAF2 | Mapping exists for only GSK3B (388-407) and, with the caveat above, Tau; HIF1A is WW1-dependent in its source (held DL-BIO-006); TP53 and JNK1 have WW-domain literature. The 60 per cent "ceiling" is a PPxY-presence figure over a 20-name literature list, not a domain-mapped one. |
| 7 | "A targeted search for GSK-3beta inhibition acting on oligodendrocyte myelination returned no on-topic study" | WRONG as a negative: two off-topic retrievals mean a poor query, not an empty literature. At least three on-topic primary studies expected. |
| 8 | "Q230 is the single most buried residue of the SDR, 0th percentile" | Tie artefact (29 of 315 residues at 0.000, ADV-358 S1): same generator error as MDT_NEW. |
| 9 | G137 relative accessibility 0.011; virtual Cbeta clash 2.39 angstrom; rank 2 of 25 glycines | Accessibility REPRODUCED within 0.02 (held 0.0105); clash and rank depend on an unstated construction: expected DIFFERENT NUMBER or NOT TESTABLE, direction REPRODUCED. Glycine count to be checked. |
| 10 | "WWOX itself contains zero [LP]PxY" | REPRODUCED on the sequence; whether a PY-type motif exists in the SDR region around Tyr287 (Ack1 target) is to be checked. |
| 11 | "A missense at Gln230 produces absent protein; the 1.60 angstrom clash is the structural cause of that degradation" | Observation REPRODUCED (Johannsen, soluble lysate only); causal sentence UNVALIDATED HYPOTHESIS (no measurement links the clash to degradation; stability scores were inverted in the held census). |
| 12 | Proteasome inhibitors as the first route test (E2 of the report) | Same textbook default as MDT_15: route-blind; the held WWOX P252A turnover is lysosome-dependent and proteasome-independent (ADV-356 E3). |

## Predicted cross-record findings (ADV-341 to ADV-358 taken as one record)

* MDT_15 (ADV-356) and MDT_19 disagree on G137E (folded and cofactor-dead versus fold failure), both on the same AlphaFold model, and both omit the splice question: the disagreement is real, the held discriminator is the RNA outcome first.
* The pattern repeats from MDT_NEW (ADV-358): burial percentile tie, "no study found" from a thin corpus, composite scores as a ranking, a causal sentence from a structure.
* MDT_19 is right on a point MDT_15 and MDT_NEW got wrong: it cites Johannsen 2018. Its residual-scaffold ceiling (60 per cent) and the earlier 40 per cent are two numbers for two different lists.

## What would change my mind

E2 weakens if the right segment (388-407) is within 6 angstrom of Gln230 and L404 is buried against the Gln230 helix; E1 weakens if any held or found primary source shows GSK-3beta binding surviving a core-destabilising SDR missense, or Tau binding mapped by a second, independent method.
