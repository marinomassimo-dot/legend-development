# ADV-716 — what the programme asserts about F237L, whether the folders agree, and the registration decision

Orchestrator, 2026-12-19. Read-only; nothing registered, edited or applied by this assignment. Class level and aggregate counts only: the one reported case is described here as a count, and none of its clinical detail is reproduced (the detail sits in ADV-560's extraction, which pairs it with the allele; this file does not). No PDF request to anyone; no figure or supplement was opened.

## 0 · Step 0, by content (prior art exists, and it is mostly the decision itself)
Searched tracked files by content for `F237L`, `Phe237Leu`, `c.711` and the paper's PMID and PMC id (and, because the search found a neighbour, `Phe237Tyr`, `c.710T`). **Registries (claim, paper, working model, literature log): 0 hits for the allele and 0 for the PMID** (the PMID occurs in the capability-scout log only, as a radar detection). Hits elsewhere, in twelve places that matter:

| Where | Role | Depth it states |
|---|---|---|
| `ADV-560/ADV-560_result.md` | the only read of the paper; placement proposals | **body text read; figures not inspected; supplement not opened; INTAKE NOTE, not a countable PAPER record; no receipt, no registry line** |
| `analysis/wwox_missense_stability_census_20260922.md` (Tier C row; dated update of 2026-12-05) | the variant-level home | never tested on every protein, transcript and structural axis; one clinical report; ClinVar fields filled |
| `analysis/data/WWOX_clinvar_all_variants.csv` (committed 2026-07-26) | the dataset | three records at codon 237 (see section 3) |
| `generation_it59_20261119/f237l_placement_it55_20261207/` (PREDICTION, RESULT) | placement among held homozygous missense cases | UNRESOLVED; "figures and supplement unopened" |
| `.../domain_by_age_it55_20261207/` and `CHECKPOINT_IT_20261207_55.md` | region by age band counts | same limit; "do not sum rows" |
| `allele_interface_adv610_20261209_sci/` | interface comparison | excluded: causality open; figures unopened |
| `ADV-619_families_enlarged.tsv` (row P08), `ADV-666_result_W51...md` | family table and weekly scan | "counted"; "full text OA, passage-level"; "read at full-text depth" |
| `research_portfolio.tsv` RP-008 and RP-061 | portfolio opportunity and placement | body text; figures unopened |
| `week_census_20261208_sci/`, the meetings of 2026-11-21 and 2026-12-19 | indexes and logs | repeat the above; the 2026-12-19 meeting records the source check `F237L-1912-D` |
| the P28 to P30 briefs, `ADV-602.md`, `ADV-560.md` | snapshots and the assignment | copies of the above |

**The decision was already taken, in one cell of a table:** ADV-560 section 3, row "Working-model registry": "None. A VUS-level single-family report does not change a claim; wait for a second report or a functional datum." It is not in any registry and it is not findable from one; that is the debt, not the absence of a claim.

## 1 · What the programme asserts (class level, each with where)
1. One reported homozygous case of the protein change in one first-cousin family; one affected person genotyped as homozygous; no other affected relative (ADV-560; the placement, ADV-610).
2. The authors' label is "likely pathogenic" on four stated criteria; **ADV-560's own recomputation from those criteria does not reach it** (the co-segregation criterion cannot apply with one affected person; the frequency criterion has no stated count); the claim is a single-family VUS-level report with a second locus not excluded (ADV-560 C3).
3. **No protein, transcript, stability, localisation or structural datum exists**; the only mechanistic sentence in the paper is an inference from conservation (ADV-560; census).
4. ClinVar: the c.711C>G record is Uncertain significance with five submitters from five laboratories and no conflict (last update 2025-10-05, before the paper); the c.711C>A record gives the same protein change as a single-submitter Uncertain significance (ADV-560; census; 2026-12-19 source check). No submission is by the authors.
5. Causality is **open by construction** (no homozygosity-region or other-candidate filtering reported): the placement result and ADV-610 repeat it.
6. Placement: in the SDR domain (about residues 121 to 330 on the repository's own convention); not an outlier among held past-childhood homozygous missense reports; **not a milder class**; verdict UNRESOLVED (placement).
7. Model-level numbers (burial, ThermoMPNN) are predictions; the census records that the stability predictor has no demonstrated relation to measured abundance and is inverted on the best-measured alleles; nothing is inferred (ADV-560 C4; placement refuting observation 3).
8. RP-015 gains no premise; the allele matrix has no row to change (ADV-560).

## 2 · Do the folders agree?
**On substance: yes.** I found no two folders that assert contradictory facts about the allele, the case, the classification or the causality. **On labels: they differ in four places, and those are the result:**
1. **Read depth and countability.** ADV-560: body text, figures and supplement unopened, "INTAKE NOTE, not a countable PAPER record", no receipt. ADV-619: the family is `counted` with depth "full text OA (Europe PMC XML, passage-level)". ADV-666 (the weekly scan): "**read at full-text depth**" and "**fully consumed**". In this repository "full-text depth" is a defined state that a complete read requires every figure for; the weekly scan's wording overstates what ADV-560 says it did, and a reader of the scan alone would believe the paper is complete-read and registered. It is neither.
2. **Where the paper stands in the registry.** `partial_fulltext_read` is a defined depth with its own PAPER-record precedent in this registry (a paper recorded "partial full text (figures not inspected)" with a receipt exists), so "figures unopened" did not by itself bar a PAPER record: what bars it is that **the text was read through a tool and no copy of it is held**: I searched `files/` by name and the job directories by the recorded byte sizes of the two source copies (the 127,864-byte article XML and the 29,194-byte ClinVar XML) and found neither. A receipt needs persisted bytes and verbatim locators. Today F237L's whole reading rests on one extraction, **re-checkable only by fetching the open-access text again**.
3. **Mild or not.** ADV-560's phenotype-fit paragraph says the picture sits "at the milder end that the continuum allows and does not discriminate"; the later placement says "not a milder class, UNRESOLVED". They do not contradict (both say it does not discriminate), but the first sentence, quoted alone, reads as a lean the second withdrew.
4. **The census update carries the authors' label and not the recomputation.** It says the authors' classification is likely pathogenic and ClinVar is unchanged; the finding that the stated criteria do not reach that label (ADV-560 C3) is in the result file only. A reader of the census alone sees a likely-pathogenic label without its caveat.

## 3 · A fact in no folder: a third record at the codon
The committed ClinVar table holds **three records at codon 237**, not two: the two above, and a **c.710T>A giving a different residue (Phe237Tyr), Uncertain significance, single submitter, evaluated 2024-08-05**. No folder mentions it (searched). The census Tier C table lists one row for the codon. The 2026-12-19 source check found the two substitutions at the nucleotide and the one protein consequence; the neighbouring residue change is outside its question. **This bears on the unit of any record: the protein change (two nucleotide variants), or the codon (three).**

## 4 · The decision I propose (ADV adopts or not; nothing applied)
**Proposed state: DELIBERATELY NOT REGISTERED AS A CLAIM, for these reasons, with revival triggers.**
1. **A claim here would pair an allele with one person's phenotype.** The public edition holds aggregates; the placement folder keeps the pairing outside git for exactly that reason (the gate refused a parent-linked allele line). A claim with no phenotype is not about the case; a claim with it breaks the edition's design.
2. **Nothing to grade above a report.** One affected person, a first-cousin family, no filtering, a classification the recomputation does not support, no functional datum: a claim would be `IPOTESI` on a `DATO` of one, with no test attached. ADV-560 already named the trigger.
3. **No PAPER anchor exists and none can be made from what is held** (section 2, point 2).
4. **The facts the model uses are already carried where they are consumed:** the variant-level row in the census, RP-008 and RP-061, and class-level reads that include the case as a count.
**Revival triggers (any one):** a second independent report; any protein, transcript or structural measurement; a ClinVar reclassification or a submission by a group that reports cases; a lawful route to the paper's figures; a decision to put the allele into the matched-expression panel.
**If a claim were wanted anyway, its honest form** would be a dataset-level claim with no phenotype ("the protein change is carried by two ClinVar records of Uncertain significance; one has five submitters; no protein-level datum exists"), Type DATO, status in observation, **depth: ClinVar records read at the record level, the paper's body text read once and not persisted, figures and supplement unopened**; it would need first (a) the paper's open-access text fetched again and persisted, (b) a `partial_fulltext_read` receipt with locators and a PAPER record, (c) the codon decision of section 3. I did none of these (propose, not apply), and none needs the figures.

## 5 · Intake needs somewhere to arrive: it already has one, and the premise about the external proposal needs a correction
* **A dataset-only ClinVar finding arrives at the census Tier C row of its variant** (cDNA, accession and version, classification, submitters, last update), with a dated update line as ADV-560 wrote. It is not a paper finding and **must not carry the paper's PMID as its provenance**: the ClinVar aggregate was last updated before the paper and no submitter is the authors, so a PMID attached to it as provenance is false. This is the structural correction the 2026-12-19 source check found.
* **RP-008 is the right place for the paper** (a literature opportunity), not for the ClinVar record. If the external party's entry is dataset-only it belongs in the census row; if it is the paper, in RP-008. They are two entries with two provenances. ADV owns the answer to them; I have no contact.
* **The premise that "F237L material produced two defects from one cause" is only half supported by what I could check.** *Checked:* the ledger key of ADV-701 is "lactate is held, pyruvate is absent, and the caveat says neither", and a content search of every tracked file finds **no F237L or c.711 text in the ranking, the cards or their inputs**; so the ranking sentence is not F237L text *as far as the tracked tree shows* (I did not open the E04 card to identify the sentence; that identification is ADV-701's, not re-derived here). The placement row that attributed a person's age to "the held source" is F237L-folder text, but the person is another paper's case (the Q230P row, Oliver 2023), and a registry record for F237L would not have cited it. *Inferred:* the cause the two defects share (analysis text that names no source) is real, and the cure is the practice already applied (the row now cites its paper), not a registry record for the allele.

## 6 · Corrections proposed, not applied
1. ADV-666's line and ADV-619's note: replace "full-text depth" and "fully consumed" by ADV-560's wording (body text; figures and supplement unopened; not a countable PAPER record).
2. The census update: add one clause that the authors' label is not reproduced by their stated criteria (ADV-560 C3, labelled as a recomputation).
3. The census Tier C row (or a dated line): note the third codon-237 record.
4. One dated line in ADV-560's section 3 row, or RP-008, stating the non-registration decision and its triggers in one findable place.
5. If ADV wants a PAPER record, a re-fetch of the open-access text and a partial-depth receipt come first.

## 7 · What I did not do
No claim, registry, census, portfolio or card edit; no re-read of the paper; no contact; no figure or supplement opened.
