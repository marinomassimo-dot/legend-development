# CC-20261222-IT-CLAIM046-SEARCH-STRINGS-01 — an absence sentence whose search strings could not match, and one head clause

**Class:** MINOR, text-only. No value, count, locator, relation or evidence depth changes.

**Origin.** SCI-C, `advisor_pilot_20261113/SCI_C_20261222_head_rewrites_result.md`, «Second capped set».

## Edits (two `replace-within`, `batch_commit.py propagate --apply`)

1. `claim_registry_current.md`, **CLAIM 046**, Clinical meaning: the sentence «was searched for `biomarker` and `biomarcatore` … and matched **zero**» keeps its text and gains a dated bracket. **Checked by the Orchestrator at the commit that added CLAIM 046 (`54ba5f587`):** CLAIM 035's Impact line ended «aggiunge un caveat di misura sui biomarcatori» (plural); `biomarcatore` is not a substring of `biomarcatori`, so the stated search could not match it. Today that line is English («adds a measurement caveat on biomarkers»); the only `biomarcator*` hit left in the registry is CLAIM 046's own sentence. «No validated WWOX biomarker» is untouched: the CLAIM 035 line is a measurement caveat. Same family as the dash episode: the search string, not the corpus, was wrong.
2. `claim_registry_current.md`, **CLAIM 023**, Summary: «(in overexpression, by the authors' own words; see Evidence boundary)» after «relocalizes p73 from nucleus to cytoplasm». The body already carries it (qualification (1): *«Overexpression of Wwox caused the redistribution of p73 from the nuclear compartment to the cytosol.»*); the head did not. Status and Title unchanged.

## Denominators of the head-versus-body comparison (SCI-C's correction)

After this set 21 of 47 claims are compared in detail and 26 not read (earlier 13/34 from ADV-823 and 17 from SCI-C were miscounts). Quoted from SCI-C, not recounted here, and no rate is implied.

## Not done, on purpose

CLAIM 026: no defect found by SCI-C; not edited. CLAIM 005: declared design.

---

## BATCH DISPOSITION — `BATCH_20261222_007` (2026-12-22, ACTOR_ID `orchestrator`, MANUAL, mandate IT59), append-only

**Status:** PROPAGATED. Two `replace-within` ops on `claim_registry_current.md` through `batch_commit.py propagate --apply`; manifest `last_batch_commit_id`, `trigger:` and `last_lint_id`, and the `batch_20261222_007_*` lines of `state_history.md`, updated.
