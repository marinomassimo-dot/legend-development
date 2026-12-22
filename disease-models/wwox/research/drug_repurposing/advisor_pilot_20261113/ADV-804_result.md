# ADV-804 · the SEC-MALS narrowing

IT Orchestrator, 2026-12-22. One file edited: `disease-models/wwox/analysis/wwox_sdr_function_per_molecule_census_20260921.md`, a dated blockquote note (2026-12-22) under the ADV-800 note at the top; the original text is untouched. The statement is at line 239 of the file now (ADV's brief said 237), in design step 1: "the three numbers nobody currently reports for any WWOX construct … monomer fraction (SEC-MALS)".

**Checked first, in the held XML** (`files/fulltext/b_ww1_ppxy_20261119/Rotem-Bamberger2022_PMC9293652.xml`, sha256 `a3187706ccdd4e…`): "SEC–MALS" with U+2013 occurs 4 times and ASCII "SEC-MALS" 0 times. One Results sentence ("elution peak had a calculated molecular weight of ca. 10 kDa (Fig. S4), ruling out the possibility that it behaves as a dimer (as occurs, e.g., in the SAV1 protein (29))") and one Methods sentence (Superdex 200 10/300 GL, protein buffer, method deferred to ref. 49). "monomer" occurs 0 times. The only other "kDa" is an NMR line-width remark, so no expected construct mass is stated. Fig. S4 and any supplement are not in the held XML.

**Scope decided:** the clause stands for the SDR domain and full-length WWOX and any disease variant, as far as this file's sources go; it fails for the WW1–WW2 tandem, where an elution-peak MW exists but no monomer fraction. I wrote "an absence in the sources searched, not a proof of absence". The note lists what the paper does not report: monomer fraction, replicate or dispersion, concentration, expected monomer mass, anything beyond the one peak statement; Fig. S4 unread.

**Siblings, not changed** (Science's check reproduced by their wording only; I did not re-open the sources): `sdr_missense_readout_assessment_20260920.md` (monomer fraction listed per allele) and `q230p_therapeutic_mechanism_expansion_20260922.md:728` (scoped to PMID 21476439).

**Not touched:** receipt ledger, manifest, any current file, `research_portfolio.tsv`. No BATCH_COMMIT (reasoning layer).

Paste line for RP-015: "ADV-804 (IT, 2026-12-22): the census statement that nobody reports a SEC-MALS monomer fraction for any WWOX construct is narrowed by a dated note to the SDR domain and full-length WWOX. PMID 35716775 reports one SEC–MALS elution peak on the WW1–WW2 tandem (ca. 10 kDa, 'ruling out … a dimer'), body text only; no monomer fraction, replicate, concentration or expected mass is stated, and Fig. S4 is unread. Found only because the paper writes SEC–MALS with an en dash (U+2013)."
