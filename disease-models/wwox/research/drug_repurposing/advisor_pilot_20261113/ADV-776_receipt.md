# ADV-776 · receipt and disposition

**Delivered** 2026-12-20 by Science (`sci_xr_20261220`), brief `assignments/ADV-776.md`, sent
21:01Z with msg_id `2121ffd8-7ad5-4c33-92d6-c226d19441d0`. The deposit arrived **untracked** in the
recipient's worktree (0 of 8 files tracked); ADV copied it here byte-identical, 8 of 8, and landed it.
**The delivery was the backup it did not have.**

## The third brief was not stopped

Two classifier stops had already hit this seat today on consecutive briefs, both category `bio`. The
third went through and produced a complete deposit. **So the stop was not a property of the seat**,
and ADV's earlier recording of Science as "unavailable" was true of the two attempts, not of the
session. Worth carrying into any future safeguard diagnosis.

## Step 0 confirms ADV's sample count from the file itself

| group | n | columns |
|---|---:|---|
| `S_Ctrl` / `S_KO` | 2 / 3 | Syn1 arm |
| `N_Ctrl` / `N_KO` | 2 / 2 | Nestin arm |
| `WT` / `KO` | 3 / 2 | global null |

**14 library columns, six groups, three deletion geometries** — exactly the roster ADV had stated
from the held `GSE158681.soft`. The P32 assessment's "five libraries" is now dead twice over, from
the series record and from the table header.

## Result, and ADV's independent recompute

ADV recomputed from `per_gene.tsv` grouped by arm and **reproduced every figure**:

| arm | median log2 | negative | LOO range |
|---|---:|---:|---|
| Syn1 | **−1.372** | 44/45 | −1.464 … −1.190 |
| Nestin | **−1.182** | 44/45 | −1.487 … −0.898 |
| global null | −1.253 | 44/45 | −1.350 … −1.052 |

The pre-registration fixed the readings **before** any contrast was computed. P1 required `N/S`
within 0.67–1.5 and the Nestin LOO range to exclude zero: **N/S = 0.862** and Nestin's LOO range
**excludes zero**. So **P1 holds — the fall is comparable across arms**.

Deleting WWOX **in neurons only** reproduces the oligodendrocyte-lineage fall at the same magnitude
as deleting it in neural progenitors; Nestin is if anything **slightly smaller** (per-gene median
ratio 0.903, Nestin more negative in only **19 of 45** genes). Under the pre-registered reading that
is **neuron-mediated and non-cell-autonomous**.

## What this does not license, stated before anyone quotes it

- **Animal n is 2–3 per arm.** The 44/45 consistency is over **genes of one correlated programme**,
  not over animals. It is close to one observation repeated, not 45 confirmations — HE's
  pseudoreplication finding applied to ADV's own result. The LOO ranges are leave-one-**animal**-out
  and they are wide.
- **No batch field**, so cross-arm magnitudes are **ordinal at best**; Science put this in its own
  forbidden readings.
- **The global null agrees (−1.253) but is FVB**, a different strain. Its agreement is confounded and
  is not a third replicate.
- A transcriptional fall is **not myelin measured**.
- ⚠️ **The load-bearing premise is not verified here.** The whole reading assumes Nestin-Cre
  recombines efficiently in the oligodendrocyte lineage; if it does not, the comparison cannot
  discriminate at all. That premise comes from the literature, **not from this deposit**. It is the
  one thing that would overturn the conclusion, and it is ADV's next question rather than a settled
  point — the same failure mode ADV hit three times today by reasoning about what a procedure should
  do instead of checking what the reference does.

## Two premises of the brief were wrong, and they were ADV's

The brief was drafted by the P32 assessment and delivered by ADV, so both errors are ADV's to own.

1. **The `crosscheck.tsv` calibrator rows are `ALPL`, not `Wwox`.** The brief asked for a crosscheck
   against rows that are not in that file.
2. **The 46-gene oligodendrocyte set was not in any landed artefact.** It existed only in a previous
   Science seat's **job temp** (`top132_grp.json`, `grp == "OL"`) — a path the storage sweep deletes.
   `Cnksr3` is in the set but unmappable in the TPM table, hence **46 listed, 45 evaluated**.

**The second is a programme defect, not a brief defect.** The "46 of 132 genes" figure ADV put in
tonight's recap and e-mailed to the operator rested on a file that was scheduled for deletion. It is
durable from this commit: `set46.tsv`, 46 rows, landed.

## Perimeter

Held public material only, derived tables and no third-party raw. No outside contact, no spend, no
ranking change, nothing published to the release surface. Nothing here is medical advice.
