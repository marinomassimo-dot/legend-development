# ADV-407: predictions fixed before the brief text exists and before any delegate exists (SCI, 2026-12-03)

Hypotheses; not medical advice; no dose, regimen or exposure figure of any compound anywhere; WWOX-DEE reference genotype class, no individual-level detail. Written after reading ADV-407, RP-023, the pilot case A result (RS-R6, 2026-12-01 and its ADV-366 dated line), the IT41 fly feasibility README and resources table, the held dossier of PMID 42909904 (= PMC13684411, Lucas-Clarke 2026, Brain Communications) and its Supplementary Table 1A/1B genotype rows (held derived text), and the form of the ADV-405 brief and its predictions. No catalogue page has been opened and no arithmetic of the new brief has been run. Rough hand estimates below are labelled as such.

## Two explanations of the one existing hit (what the brief must discriminate), observable, counterexample

- **A, Wwox-conditional suppression.** Ldh lowering helps because Wwox is lowered (a genotype-by-perturbation interaction). Observable: in the 2 x 2 (Wwox knockdown x Ldh RNAi) the Ldh effect is larger in Wwox-knockdown flies than in Wwox-intact flies on the pre-declared scale. Counterexample: an equal Ldh benefit in Wwox-intact flies.
- **B, additive or non-specific.** Ldh lowering changes the readout in every genotype (or acts through the amyloid transgene, a GAL4-sharing artefact or the second hairpin). Observable: a main effect of Ldh RNAi with no interaction; in the amyloid block, a change in Abeta42 expression in the double-hairpin arm. Counterexample: Ldh RNAi alone has no effect while the double arm does.
- **C, amyloid-conditional axis.** Without amyloid the lactate rise (Fig 5C) does not occur, so Ldh lowering does nothing for Wwox loss alone. Observable: no Ldh effect in the amyloid-free Wwox-knockdown lifespan. Counterexample: restoration of the shortened lifespan without amyloid.
- Not exclusive; the amyloid-free 2 x 2 separates C from A and B; the amyloid block with the Ldh-alone arm separates A from B. My prior (labelled, not data): B 45 percent, C 35 percent, A 20 percent.

## Two explanations of the writing task, observable, counterexample

- **E1, the template carries over.** Four earlier briefs fixed the gap classes (terms, one arm table, budget from stated inputs, a pilot rule, a laboratory-only list). Observable: text-repair share at most 50 percent and at most 4 design-gap clusters. Counterexample: an arithmetic conflict inside the sample-size section.
- **E2, this brief has problems the mammalian ones did not have:** (a) the Ldh hairpin and the Wwox hairpin sit at the same landing site (attP2, third chromosome), so they can meet only in trans, and every added UAS element can dilute the shared driver (a rival "rescue" through lower Abeta42 or lower Wwox hairpin dose); (b) the source knockdown is partial (mRNA about 0.55), not a null, and the Wwox level in the double genotype is unreported; (c) lifespan is the primary readout and the interaction has to be defined on a scale; (d) the stock catalogues may refuse automated reading (the BDSC returned 403 on 2026-11-10). Observable: at least 4 design-gap clusters, and (a) and (c) among them. Counterexample: the reader raises neither as a design gap.
- Both can hold: E1 for terms and arithmetic, E2 for design.

## Predictions

| Id | Prediction |
|---|---|
| P-1 | Delegate lists 40 to 70 items (QUESTIONS, TERMS, CONFLICTS, NEEDS); CLINICAL 0. |
| P-2 | Text-repair share 35 to 55 percent; laboratory-only 25 to 40 percent; design gaps 3 to 8 items in 3 to 5 clusters. |
| P-3 | Design-gap clusters will include (each above 50 percent unless stated): (a) the interaction scale for lifespan (hazard ratio of a Cox model or median days; additive or multiplicative) and who decides; (b) the neutral UAS control and GAL4 dilution; (c) verification that the hairpins lowered their targets in every arm, including Wwox in the double arm; (d) the number of flies per vial as the unit and the variance assumption (the vial effect is not in any held source); (e, under 40 percent) the transfer statement. |
| P-4 | Catalogue pages: BDSC returns a 403 or a challenge page again (60 percent); if so the route stops and the BDSC fields are recorded as "from the source paper's Supplementary Table 1A, not re-read at the catalogue". VDRC and FlyBase partly readable (50 percent each). |
| P-5 | Rough hand estimate of the effect printed for neuronal Wwox knockdown lifespan without amyloid: median 57 to 42 days; log-rank chi-square 30.76 with N 91 to 105 per arm implies a hazard ratio of about 2 (between 1.8 and 2.4) if all flies die (an assumption). The 2 x 2 interaction needs, for full suppression, about 50 flies per arm and, for half suppression, about 200 flies per arm before any vial effect; with the vial as unit the numbers rise by the design effect. To be recomputed exactly in the receipts. |
| P-6 | Arithmetic of the brief reproduces when the delegate recomputes it (counts of arms, flies, vials, crosses). |
| P-7 | Safety search of the brief by topic (individual-level detail, drug amounts, clinical-advice phrasing): 0 hits of each kind; numerals with units are temperatures, ages, times, lengths or fractions. |
| P-8 | Laboratory-only items: driver choice beyond the one named, incubator and food recipe, vial density, the climbing apparatus, qPCR design, software for survival analysis. |
| P-9 | At least one item points to a file the laboratory does not have (the source paper's Supplementary Table, the programme, the sleep reconciliation). Class: text repair. |
