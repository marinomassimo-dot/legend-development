# COMMIT CANDIDATE — CC-20261207-ORCHESTRATOR-PRIVACY-WORDING-02

**Actor:** `orchestrator` (IT) · **Date:** 2026-12-07 · **target_wm_version:** `WM_v7.29` (unchanged) · **Change class:** MINOR (wording only; no status, grade, belief, premise or WM block changed). Hypothesis level; nothing here is medical advice.
**Origin:** ADV assignment of 2026-12-07 (HE's privacy-rule widening is held on one stretch of the discovery ledger; HE's proposed substitute was not accepted without checking the source).

## What changed

One line of `discovery_ledger_current.md`, record `DL-MECH-056` (Lin et al. 2023, PMID 37324196, nominal SNP association), the `the reference genotype` transferability bullet: the qualifier on allele number before "variants" was removed ("do not model the rare variants of the reference genotype class"), and one dated edit note was added to the existing note on that line. Edit made with `record_scoped_edit.py replace-within --id DL-MECH-056`; no other byte changed.

## Why this wording and not the proposed one

The open full text of PMC10266044 (Europe PMC, HTTP 200, read for these terms) contains no term for two-allele or compound status, none for recessive inheritance, and no occurrence of "rare", "epilep" or "encephalop"; its genotype statements are about carriage of at least one allele (the SNP association) versus the homozygous reference genotype. The sentence is therefore the ledger's own transferability judgement, not a source statement. Substituting "loss-of-function" would have added a functional-class claim for the whole reference class (which includes variants not assigned a loss of function) that neither the source nor the ledger makes; removing the qualifier keeps the judgement (a common oncology SNP is not a model of the rare disease-class variants) and adds nothing. Source and claim strength unchanged.

## BATCH DISPOSITION — `BATCH_20261207_002` (2026-12-07, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only

**Status:** PROPAGATED. MINOR. No PAPER record added, so no growth-anchor delta.

```yaml
batch_20261207_002_scope: "No version bump, WM_v7.29 preserved, MANUAL trigger, ACTOR_ID orchestrator, mandate IT59 (IT successor 52). Record-scoped, discovery_ledger_current, DL-MECH-056: one sentence reworded by removing the qualifier on allele number, one dated edit note; the source says nothing on rare variants or allele number. MINOR; no status, grade or belief changed; no PAPER record added."
batch_20261207_002_candidates: "CC-20261207-ORCHESTRATOR-PRIVACY-WORDING-02 (propagated)"
```
