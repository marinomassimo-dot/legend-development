# COMMIT CANDIDATE — CC-20261207-ORCHESTRATOR-LEDGER-CORRECTIONS-01

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-07 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (four dated corrections of a statement against its own source; no status, grade, belief or WM block changed). Hypothesis level; nothing here is medical advice.
**Origin:** the blind check of translation wave 3 (`BATCH_20261206_008`) read the English lines against their sources and found four statements of the Italian originals that the sources do not support; ADV decision of 2026-12-07: correct them as a separate dated batch, original wording kept in the line, plus a search for consumers of the same conclusion.

## Edits (record-scoped `replace-within`, each keeps the original sentence and appends a dated correction)

1. **`DL-BIO-095`** (discovery ledger; PMID 18674750, Lee 2008, Figure 2): the ledger said the two traces are **parallel**. The paper's Table 2 gives effect sizes by year of −0.18, −0.10, −0.15, −0.12 (SEM 0.06 each) for 1980, 1983, 1986 and 2001; the second read `FTR-20260909-18674750-01` (`CC-20260909-18674750-01` section 3.1) had measured the GG−TX separations at 0.186/0.107/0.147/0.123 and already found "parallel" false (GG falls about 0.07 over 21 years, TX flat, the traces converge) while keeping the conclusion "persistence, not progression"; the ledger had not been updated. Correction appended; the conclusion is kept.
2. **`DL-META-088`** (discovery ledger; PMID 36779245, Oliver 2023): the ledger said the intron 4 deletion "causes skipping of exon 5" and the intron 3 one "is benign". The paper (Results, patients 7 and 8): "RT-PCR suggested that the intron 3 deletion was a benign variant, whereas the intron 4 variant resulted in exon 5 skipping (Supplementary Material)". Correction appended: the coding as null is the authors' inference from that RT-PCR.
3. **`DL-METH-084`** (discovery ledger; PMID 35409089, Park 2022): "a direct measurement in the mouse" for the SMART assay: Figure 4A is in cultured WT and KO mouse embryonic fibroblasts. Correction appended.
4. **`PAPER 061`** (paper registry; PMID 30755385, AbuRemaileh 2019): the note placed the 6-month age in "Methods 4.4"; in the XML the section that states the 6-month ITT is **4.3** ("Glucose and insulin tolerance tests (GTT and ITT)"), 4.4 is "Histology of skeletal muscles". Correction appended; the discrepancy with the 10 months of the Figure 2 legend stands.

## Consumers searched

The conclusion "persistence, not progression" and the claim that the traces are parallel appear in the discovery ledger only (`DL-BIO-095`), in the 2026-08-11 receipt of the first read (history, append-only, not touched) and in the dossier and `CC-20260909-18674750-01`, which already carry the corrected geometry. The other documents that name `rs2548861` (two analysis notes, four commit candidates, one held-wave file, three dossiers, the queue, the paper registry) contain neither statement. Nothing else to correct.

## BATCH DISPOSITION — `BATCH_20261206_009` (2026-12-07, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only
**Status:** PROPAGATED (discovery ledger 3 and paper registry 1 record-scoped operations, exact-once). MINOR. No PAPER record added, so no growth-anchor delta.

```yaml
batch_20261206_009_scope: "No version bump, WM_v7.29 preserved, MANUAL trigger, ACTOR_ID orchestrator, mandate IT59 (IT successor 47, ADV decision 2026-12-07). Four dated corrections found by the blind check of translation wave 3, each keeping the original sentence: DL-BIO-095 (Lee 2008 Figure 2, the two traces are not parallel; conclusion persistence, not progression, kept), DL-META-088 (Oliver 2023, exon 5 skipping and the benign intron 3 deletion are RT-PCR suggestions), DL-METH-084 (Park 2022, the SMART assay is in cultured MEFs, not in the mouse), PAPER 061 (AbuRemaileh 2019, the 6-month ITT is in Methods 4.3, not 4.4). Consumers searched, none other found. MINOR, no status or grade changed; no PAPER record added."
batch_20261206_009_candidates: "CC-20261207-ORCHESTRATOR-LEDGER-CORRECTIONS-01 (propagated)"
```
