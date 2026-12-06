# From 67 to 59 — what the two numbers really measure

They must be separated at once, because read one after the other they look like a drop and **they are not**: the registry only
grew. 67 and 59 measure **different things at different moments**.

## 1 · The two definitions

| Metric | Definition |
|---|---|
| **Occurrences** | How many times one of the four strings of `batch_queue.FULL_TEXT_MARKERS` appears in `paper_registry_current.md`: `full text reviewed`, `full text verificato`, `complete_fulltext_read`, `full text read` |
| **Records** | How many `PAPER n` blocks contain **at least one** of those strings |

They do not coincide because **a single record often carries two of them** — typically a prose status and
a receipt depth — and in one case it carries six.

## 2 · The counting command

Reproducible on any revision:

```bash
cat > /tmp/count_markers.py <<'PY'
import re, sys
markers = ("full text reviewed", "full text verificato", "complete_fulltext_read", "full text read")
t = sys.stdin.read().lower()
occ = sum(t.count(m) for m in markers)
heads = [m.start() for m in re.finditer(r"^#{1,4}\s*paper\s+\d+", t, re.M)]
bounds = list(zip(heads, heads[1:] + [len(t)]))
recs = sum(1 for a, b in bounds if any(m in t[a:b] for m in markers))
print(f"occorrenze={occ}  record_PAPER_con_marcatore={recs}  intestazioni_PAPER={len(heads)}")
PY

git show 690b865:disease-models/wwox/registries/paper_registry_current.md | python3 /tmp/count_markers.py
git show 2a35aec:disease-models/wwox/registries/paper_registry_current.md | python3 /tmp/count_markers.py
git show HEAD:disease-models/wwox/registries/paper_registry_current.md      | python3 /tmp/count_markers.py
```

## 3 · The numbers, measured on the commits

| Revision | Occurrences | Records with marker | `PAPER` headings |
|---|---:|---:|---:|
| `690b865` — commit **before** the batch | **67** | **48** | 70 |
| `2a35aec` — `BATCH_20260909_001` | **89** | **59** | 82 |
| `HEAD` — now | 89 | 59 | 82 |

**No decrease.** The registry gained **12 `PAPER` records**, **22 occurrences** and **11
records that declare full text**. The 67 belongs to the *before* and is measured in occurrences; the 59
belongs to the *after* and is measured in records. Setting them side by side is the wrong comparison, and it is exactly
the error that was inside the gate.

## 4 · Changes to the registry

The only write is `BATCH_20260909_001` (`2a35aec`), which propagated 18 candidates out of 33, creating 12
new `PAPER` records (081–092) and updating others. After the batch the registry did not change again:
the two following commits (`6308487`, `ae51990`) regenerated **derived surfaces**, not the
registry. No row was rewritten to make a count come out right.

## 5 · Why the number changed meaning in the middle of the day

The gate `test_coverage_is_not_overstated_against_the_registry` compared **studies** (a per-study count,
from the ledger) against **strings** (a substring tally on the registry). With 67 occurrences
it failed — signalling a real problem. After the batch, with 89 occurrences against 80 studies read, it
**passed**: green precisely on the condition it exists to reject, because the registry side was
inflated by 30 relative to the real number of papers.

The repair (`f9fc8b2`) now counts `PAPER` records, and the honest verdict is red:

> **80 studies read against 59 registry records that declare full text.**

## 6 · The true gap

| Moment | Studies read | Records | Gap |
|---|---:|---:|---:|
| Before the batch | 80 | 48 | **32** |
| After the batch | 80 | 59 | **21** |

The batch did real work — 11 papers registered — and **the gap stays open**. The 21 remaining
are studies with a complete read and no record: they are not closed by another round of integration,
because for those the candidates do not exist and have to be written. `BATCH_20260909_001` had declared the
ratchet closed; its own author withdrew the claim (`596e7dd`) after the repair
of the gate showed that the closure was an artefact of the wrong unit.
