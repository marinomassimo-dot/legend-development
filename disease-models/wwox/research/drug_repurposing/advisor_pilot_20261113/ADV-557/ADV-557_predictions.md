# ADV-557 predictions, written 2026-12-05 before the first build and before any scan

Question: do mass-per-volume (ng/mL, ug/mL, mg/L, ng/L ...) and mass-per-mass (per gram of tissue, ng/g, ug/g, mg/g) units appear in the built Compound Analyses section or in the card sources, and is any hit a dosing statement in disguise?

Two explanations for where such units could carry dosing, with predicted observables:

- **E1, measured levels only.** After ADV-550 removed the measured-level figures that were molar, the remaining mass-per-volume and mass-per-mass strings are (a) measured plasma, CSF or tissue levels printed as mass concentration by the source paper, (b) in-vitro bath or medium figures (of an extract or a compound), (c) reagent or assay terms. Predicted observable: zero dosing hits; a small set of measured-level hits (single digits in the section), a similar or smaller set of bath hits; the larger count sits in the card sources and dossiers, not in the section.
- **E2, dose in disguise.** A dose is written as a concentration of drug in diet, drinking water or injection vehicle, or as an amount per gram of body weight. Predicted observable: at least one hit in the section whose neighbouring words include fed, diet, chow, drinking water, injected, vehicle, gavage, or per gram of body weight.
- **Counterexample to E1:** one section hit that carries an administration verb in the same sentence. **Counterexample to E2:** every such hit has a tissue, plasma, serum, CSF, culture, medium, bath or assay word and no administration verb.

Point predictions (scored afterwards):
1. Section hits of any mass-per-volume or mass-per-mass unit: 3 to 15 (E1 favoured, about 70/30 over E2).
2. Dosing hits in the section: 0 (about 70%); 1 to 2 (about 25%); more (about 5%).
3. Measured-level hits without a source identifier inside the same sentence: at least 1.
4. In-vitro bath or medium hits: 1 to 6.
5. Card sources and dossiers (continuous_compounds/ tree, whole) hold many more hits (tens to hundreds) than the section, mostly in dossiers; that count is informational only because the section is what reaches the page.

Classification rules fixed now (before scanning):
- MEASURED = the same sentence names plasma, serum, blood, CSF, cerebrospinal fluid, brain, tissue, liver, urine or a similar sample AND no administration verb that gives the amount to the subject.
- BATH = the same sentence names cells, culture, medium, bath, slice, recombinant, assay, in vitro, lysate or an enzyme preparation.
- DOSING = an amount given, administered, injected, fed, dosed, supplied in diet or drinking water, or a regimen word within the same sentence.
- Anything else = UNCLEAR, listed and read by hand; never collapsed into a class.
