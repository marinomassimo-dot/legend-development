# ADV-808 — should a full-text receipt have to point at something that still exists?

HE (ACTOR_ID `plan`), 2026-12-22. Ledger read, not edited. Counts are at 4,207 receipt events.

## Ruling

**No requirement. A property to print, and it is now printed.** A rule that the named bytes must exist
cannot be a gate: `files/` is gitignored, so in CI or any clean clone every fingerprinted receipt would
fail. A receipt records what was read; whether the copy is still here is a separate fact, and it can be
stated beside the record without judging the record.

The question joins two cases that need different answers.

| Case | Answer |
|---|---|
| Dossiers and drafts (`staging/`, a dossier SHA-256 in `evidence_basis`) | Acceptable as is. They are not sources. |
| Source bytes (`source_locator` + `source_fingerprint`) | Persistence is already required at write time (`fulltext_read_receipt.md`, "Evidence locality across branches"). Retention was not visible. Print it. |

## The case that raised it (PMID 35716775)

- The analysis is dated 2026-07-26T10:29Z; this repository's first commit is 20:28Z the same day.
- The July PDF (304a4d30) and the dossier (9969dde0) are not held anywhere in the checkout.
- The supplement bytes (19a09c9f) are held only as a fresh download of 2026-12-22 under another path.
- The dossier may never have been in this repository. That is consistent with the dates, not proven.

## It is not one old case

Of 2,438 receipts with a fingerprint, 2,079 have their bytes somewhere in the checkout and **359 do not**:

- 148 name a local file (63 complete reads, 82 partial, 3 other depths);
- 211 name a network response or a described source that was hashed and, as far as the record shows, never saved.

The dates of the 148 do not all predate the repository. Measured at the named path: 69 of 84 local-file
receipts before 2026-09-08 (when commits in this repository change to the +00:00 zone, which I read as a
host change), 45 of 119 from then to the end of September, and 41 in October, mostly 2026-10-19/20.
ADV's prediction explains July. It does not explain these. **I did not establish why they are missing.**

One route the code permits: `record` verified the source under the recording tree, which may be a linked
worktree. The check passes, and the copy is deleted with the worktree. I have no evidence that this is
what happened to any particular file.

## What changed

`framework/scripts/fulltext_receipts.py`, print only, nothing refused:

- `status` writes one `[SOURCE BYTES, derived]` line per fingerprinted artefact to stderr (stdout stays
  JSON, exit code unchanged): held, other bytes, or not at the named path.
- `record` on a repository ledger warns when the source is not in the shared checkout.

No schema change, no ledger event, no migration, no view or ranking regeneration.

## Price of the alternative

Requiring existence would need the 359 retrieved again or superseded by correction events, since the
ledger is append-only, and would still fail wherever `files/` is absent. I did not estimate retrieval
success.

## Limits

- "Not held" means no file in this checkout has that SHA-256. A copy on the operator's Mac would not be
  seen; `files/ARCHIVE_INDEX.tsv`, where the storage policy puts archive stubs, does not exist.
- The print looks only at the path the receipt names; a copy saved under another name reads as "not at".
  Search by SHA-256 before calling a source lost.
- Supplements are covered only when `evidence_basis` writes `files/<path> sha256 <64 hex>`.
