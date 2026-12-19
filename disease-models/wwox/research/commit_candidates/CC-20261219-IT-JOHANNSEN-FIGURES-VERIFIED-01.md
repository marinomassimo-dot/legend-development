# CC-20261219-IT-JOHANNSEN-FIGURES-VERIFIED-01

- **Class:** MINOR (dated annotations on records that call a figure "secondary-source facts awaiting primary verification"; no figure, status, score or claim wording changes; one record is `CLAIM 019`, a consolidated-baseline claim, annotated only). Applied by the next batch.
- **target_wm_version:** none.
- **Source:** ADV-702 (host decision, 2026-12-19). Primary: Johannsen 2018, PMID 29808465 (PAPER 041; Neurogenetics 19:151-156; received 31 March 2018, accepted 17 May 2018, published online 28 May 2018), held as `files/fulltext/PMID29808465_Johannsen2018.pdf` (SHA-256 prefix 0b2bce6f124e, 1,673,779 bytes) and its text `…Johannsen2018.txt` (37,558 bytes; complete read `FTR-20261004-29808465-03`). Records compared: `deepdive_manifests/PMID33916893.json` (`verbatim_locators.entries[15]` and `[16]`, `multihop.note`) and `CLAIM 019` (line 419 of `claim_registry_current.md`).
- Reference-genotype-class level; the figures compared are the ones the records already carry and are not restated here; no clinical detail is added; not medical advice.

## Duplicate check (ledger, manifests, records)
No existing verification of these figures against the primary. The receipts on this paper (`FTR-20260810-…-01`, `-20260923-…-02`, `-20261004-…-03`, `-20261105-…-21`, `-20261128-…-22`, `-23`) name homozygosity, the allele and the relationship, none the ages; `CC-20261004W12-A-Q230P-01` re-read the figures and pedigree and corrected the relationship only; `CC-20260909-33916893-01` marks the ages as `DATO (secondary)`; the only primary verification on `CLAIM 019` line 419 is for a different source (Piard 2019, the 3 y 3 m endpoint).

## Comparison (held text; two extractions of the same PDF: the stored `.txt` and a fresh `pdftotext -raw` of the PDF, both agree)
| Recorded figure (locator in the record) | In the primary (locator) | Verdict |
|---|---|---|
| Age of the first homozygous donor (`entries[15]`, `[16]`) | Results, "Patient data": an age stated "at the time of this report"; held text line 137 | **MATCH** |
| Age of the second donor (same entries) | Results, "Patient data": an age stated "at the time of this report"; line 152 | **MATCH** |
| Seizure onset age (`entries[15]`) | both paragraphs: "At the age of 2 months" (lines 131 and 150) | **MATCH** for both |
| Both refractory to multiple antiepileptic drugs (`entries[16]`) | both paragraphs state resistance or refractoriness to multiple antiepileptic drugs (lines 133 and 153) | **MATCH** |
| the dietary-therapy attribution of `entries[16]` (one of the two donors only) | one paragraph names the diet (line 154); the other has no diet statement | **MATCH** (the primary spells the term out; the review's abbreviation is the review's) |
| Both donors homozygous (the records) | abstract and Results: homozygosity for the missense variant at Gln230; Sanger confirmation "in homozygous state" (lines 25, 71, 164-167; "in homozygous state" is line 167) | **MATCH** |
| Relationship, "sisters" (`entries[15]`, `multihop.note`) | the primary states the cousin relationship (lines 147 and 168) and has zero occurrences of "sister" (grep count 0) | **MISMATCH of wording**, already corrected in the current records (the 2026-10-04 intake-wave correction named in the duplicate check, and `BATCH_20261218_003`); the manifest still carries the old word |

## Two things the comparison adds, stated apart from the verdicts
1. **Date basis.** In the primary both ages are "at the time of this report" (received 31 March 2018). The review (2021) carries them as "alive at …"; nothing in either source says anything after the 2018 report. "Alive at N y" is true as an age at that report; it is not a status in 2021. Historical working notes that read it as "alive … in 2021" (`analysis/q230p_survival_paradox_20260921.md` and a replication candidate) rest on the review's date, not the primary's; they are dated records and are not edited. Their conclusion (a later donor aged 23 y 11 m cannot be one of these two) is unchanged.
2. **A doubt that closes.** `CLAIM 019` line 419 warns that a homozygous entry at the younger of the two ages could be a zygosity transcription from the Piard 2019 series, to be checked. The primary names both donors homozygous (line 167), so the review's homozygous entry at that age is traceable to this primary and is consistent with not being a transcription of Piard's compound-heterozygous entry. (What the review's authors did is not known from either source; this closes the check the warning asked for, not a claim about their method.)

## Proposals
1. **`deepdive_manifests/PMID33916893.json`, `multihop.note`:** after "The survival ages recorded here are therefore secondary-source facts awaiting primary verification." add a dated note: verified against the primary on 2026-12-19 (the six figures above match; ages are those at the 2018 report; the relationship is cousins, and "sisters" in `entries[15]` and this note is superseded wording). The old clause stays as history. Also append "(relationship: cousins per the primary)" inside the `entries[15]` proposition.
2. **`CLAIM 019` (`claim_registry_current.md`, line 419), record-scoped append after "awaiting primary verification" … "[corrected 2026-10-04 …]":** a dated sentence: "Verified 2026-12-19 for the two Johannsen 2018 donors' ages, onset, refractoriness and zygosity (held complete read; ages are those at the 2018 report); the Piard 2019 four stay as stated." No claim wording, status or number changes.
3. **Not proposed:** no edit to the working documents, dossiers or the delivered result files that say "sisters" or "in 2021" (dated records); no new clinical detail anywhere.

## Checked and not checked
Checked by the Orchestrator reading the held text and a second extraction of the same PDF by a different text mode; **not a blind reader**, and not the printed page images (the text layer was read, the Results being plain text). The review's own table (the origin of the recorded figures) was not re-opened in this pass; earlier blind audits of it are cited in `CC-20260909-33916893-01`.

## BATCH DISPOSITION — `BATCH_20261219_002` (2026-12-19, ACTOR_ID `orchestrator`, MANUAL, mandate IT59, starter: ADV-704 and the 2026-11-25 selection rule), append-only

**Status:** PROPAGATED (MINOR, WM_v7.29 preserved; annotation only on a consolidated-baseline claim)

Dated verification note after the old clause in `PMID33916893.json` `multihop.note` (the clause kept as history), the relationship qualifier in `entries[15]`, and the same dated sentence on `CLAIM 019` (record-scoped, one replace-within). No claim wording, status or number changed. Re-derived blind from copies of the held primary: both ages and the onset age, refractoriness, the dietary-therapy attribution (one of the two), zygosity, the cousin relationship, zero occurrences of the word `sister`, and the report dates (received 31 March 2018) all as in the candidate.
