# ADV-427 predictions, fixed 2026-12-04 before any new PubMed or ZFIN query (SCI)

Basis at fixing time: only the held-file grep of this window (zebrafish x wwox, 180 line hits). Held so far: one zebrafish wwox knockdown paper (PMID 25649963, morpholino and siRNA, embryos, oedema and Ca2+; dossier, audit), a 2026-11-06 query-log line (`wwox[tiab] AND (zebrafish OR Danio)` = 2 records, PMID 30370248 review and 25649963), an Alliance genetic-interaction zero for zebrafish, and zebrafish papers of OTHER genes (scn1lab, stxbp1) held as "not WWOX evidence".

Two explanations for what a fresh search will find, each with a predicted observable and a counterexample:
- E_A "the wwox fish literature is the single 2015 knockdown paper plus reviews": predicts at most 1 further wwox loss-of-function fish study from a broad PubMed and Europe PMC search; counterexample: two or more germline wwox mutants with a reported brain, behaviour or survival phenotype.
- E_B "germline wwox fish mutants exist and were missed because earlier queries were title-and-abstract pairs": predicts at least 1 CRISPR or TALEN wwox allele paper after 2016, possibly with a non-brain phenotype; counterexample: none found with full-text-aware queries.

Predictions (each scored after the search; outcome written beside it in the result file):
- P1. At least one wwox germline mutant fish study exists beyond PMID 25649963 (favours E_B). About 55 percent.
- P2. No wwox fish study (any allele type) reports a seizure-like, sleep, circadian or oligodendrocyte-lineage readout. About 90 percent.
- P3. No wwox fish study reports genetic compensation or transcriptional adaptation after a nonsense allele (about 85 percent); zebrafish has a single wwox ortholog (ZFIN ZDB-GENE-040426-858, per the held Alliance line), so a paralogue route is unlikely, but adaptation by other family genes is not excluded.
- P4. Established larval assays exist for seizure-like activity (chemoconvulsant locomotion, field recording), sleep (infrared locomotor sleep assay) and oligodendrocyte-lineage live imaging; for AMPAR-dependent network activity there is a whole-brain calcium-imaging route but no WWOX-relevant validation. At least one published null or failure of a drug in a fish epilepsy model will be found. About 80 percent.
- P5. At least one zebrafish study applies an AMPAR antagonist to a seizure or network phenotype. About 60 percent.
- P6. In the pairing table at least 3 of the 6 programme questions are marked "fish readout cannot stand for the mouse readout" in whole or in part (neonatal slice bursting at P13-P17 and P8 cell counts have no direct larval counterpart).
- P7. (Rule, not prediction.) No dose, concentration or amount of any drug enters any file.
- Blind reader: at least 3 statements will be returned CANNOT because a source line is missing.
