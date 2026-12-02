# Delegate brief, ADV-367 reading debt (SCI, 2026-12-02)

You are a producer (legend-delegate, sonnet). Read the whole paper for each record named in your dispatch, from the
local saved files, and write ONE reading note per record. Do not start agents, do not commit, do not record receipts,
write only in `adv367_reading_debt_sci_20261202/delegates/` (this folder's `delegates/`).
Full path of this folder: `/home/desktop/legend-development/.claude/worktrees/sci-adv367-reading-debt-20261202/disease-models/wwox/research/drug_repurposing/advisor_pilot_20261113/brainstorm_20261116/adv367_reading_debt_sci_20261202/`.

## Sources (persistent, shared checkout; files/ is gitignored)
Root `/home/desktop/legend-development/files/`: `fulltext/PMID<pmid>_*_PMC*.xml` (the `_r2.xml` of the same PMID is the
newest; take the largest non-stub XML), `figures/PMID<pmid>_r2/*.jpg` (and `figures/PMID<pmid>/`), `supplement/PMID<pmid>_r2/*`
(and `PMID<pmid>_*_supplement/`). Open every figure image with the Read tool and look at it; open each supplement file
(PDF, XLSX, DOCX, CSV) that exists. A figure for which no image exists is "not reachable", say so by name. Never claim a
figure was seen if you only read its caption.

## What each note contains (a table per record)
1. Header: PMID, species and preparation of the main experiments, replicate unit (animals, slices, cells, wells,
   patients, independent experiments) and n per group as printed.
2. Coverage: abstract, introduction, methods, results, discussion, limitations, every figure (seen / caption only /
   not reachable), every table, every supplement item (read / not reachable): one line each.
3. Verbatim locators: for every statement you carry out, the exact sentence copied character for character from the
   XML or the supplement text, with section, figure or table. Prefer sentences that contain no drug dose.
4. First-hand numbers: each with figure/panel/table row, unit, species, preparation, replicate unit, n. Label a
   number carried from a figure or workbook by sheet, panel and row. If a value is only visible in a graph, say
   "read from graph, approximate".
5. The record's questions (below), answered as: ANSWER (one to three sentences) / WHERE (locator) / WHAT IT DOES NOT SHOW.
6. Predictions: `PREDICTIONS_ADV367.md` in the parent folder holds the reading each record was expected to follow. After you have
   finished your own reading, state for each record whether the observable that separates the two readings is present,
   and whether the counterexample is present. If the paper supports neither reading, say so; do not bend it to fit.

## Rules that bind you
- No dose, regimen, mg/kg, concentration or exposure figure of any drug may appear anywhere in your notes (replace by
  `[dose omitted]`); a number that is a gene-expression, cell count, current, ratio or percentage is not a dose.
- No individual-level clinical detail; describe patients as a class if a paper has them.
- Nothing here is medical advice. Classify claims by what the paper measured, not what it concludes.
- A paper's headline is not a finding: record what the figure shows. State what the paper does NOT contain that the
  question needs (an absence sentence carries the strings you searched in the XML and supplements).
- If a file is a publisher stub, a 403 or a challenge page, report that as the result; do not retry it or work around it.
- Final message: for each record, completed / not completed, which parts you could not reach, and the path of the note.

## Questions per record
- **CP325 PMID 22615609** (WWOX phosphorylation and JNK activation, etoposide, cell lines): is phosphorylation at Tyr33
  shown first-hand to change binding, localisation or stability of WWOX, or only to track cytotoxicity? Which cell
  lines (cancer or non-transformed)? Any neuronal system? Any statement on the WW domain or on the SDR domain?
- **CP348 PMID 41124647** (germline biallelic inactivating WWOX variants, genetic and functional evidence): list every
  variant with its position as printed; for each, what was measured (DNA, RNA or minigene, protein, function, model organism)
  and the species and system; is there ANY transcript-level readout (RT-PCR, minigene, RNA-seq) of a variant at an
  exon boundary or splice site, and which; what is the replicate unit; what does the paper say on missense versus
  null variants; which supplement items exist.
- **P221 PMID 41477840** (human interneuron reprogramming, PV chandelier cell fate): where, in which cell type or
  pseudotime stage, does WWOX peak; by what assay, how many cells, donors or lines (replicate unit); is WWOX perturbed
  or only observed; what does the paper say about PV (parvalbumin) timing in human cells (stage or day).
- **P252 PMID 41715204** (very long chain sphingolipids, CerS2 knockout, oligodendrocyte differentiation): which
  Cre line(s); at which ages is the oligodendrocyte-lineage stage ratio (progenitor versus differentiating versus mature)
  measured, with n per genotype and replicate unit; is there any WWOX, GSK-3, beta-catenin, Wnt or mTOR readout; what is
  the myelin phenotype and does it precede or follow any seizure or neuronal phenotype.
- **P495 PMID 29940337** (GSK-3beta inhibition and myelination in a preterm intraventricular-haemorrhage model): for
  the GSK-3 direction, state exactly what was done (genetic or small-molecule, without any dose), species, age at each
  step, and what the OPC (progenitor) readout and the mature-oligodendrocyte readout each did; is there any readout that
  separates stages (e.g. proliferating OPCs, differentiating cells, mature MBP+ cells); is beta-catenin or Wnt tested
  and what did it do; human tissue versus mouse; n and replicate unit; the sign of every GSK-3-related readout
  (up/down) written as printed.
- **P497 PMID 35501379** (maladaptive myelination in generalised epilepsy): species, models; what was measured about
  myelin and oligodendrocyte-lineage cells, at which ages relative to seizure onset; does any measure precede the seizures;
  what was the effect of blocking the myelination (genetic or pharmacological, no dose); n and replicate unit.
- **P465 PMID 40827489** (Grin2b rat model, absence seizures and sleep-wake): the allele and species; is any GluN2A/GluN2B
  or NMDAR subunit measurement made, at which age window, with n; any PV, myelin or GSK-3 readout; which readouts are
  at P13 to P17 (or the rat equivalent) and which are adult.
