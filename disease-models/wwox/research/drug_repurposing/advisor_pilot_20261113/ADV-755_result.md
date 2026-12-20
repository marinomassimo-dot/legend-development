# ADV-755 result: a proactive brief no longer carries relative links

Harness, 2026-12-20. Brief: ADV-755 in the assignments folder of this campaign.

## What changed

`framework/scripts/strategic_advisor.py` gained `unlink()`, used by the Stage P builder. It reads
links with the publication gate's own pattern and writes every relative one as plain text:

| Where the text comes from | What the brief now shows |
|---|---|
| Roadmap section, and its control lines quoted under the operating mode | label, then the file named from the repository root, with any fragment |
| Any other part of the brief | label, then the target as written (no single base is known) |
| Anchor-only links and URLs | unchanged |

The roadmap file and the reading of operator control lines are unchanged. The new pointers are not
links and not code spans, so neither the gate nor the fresh-clone reader check resolves them.

## Measured

| Check | Before | After |
|---|---|---|
| Real roadmap, brief built in an attempt folder, gate link scan | 4 errors | 0 errors |
| New fixture test through the same scan | 4 errors | pass |
| `framework/scripts/test_strategic_advisor.py` | not run | 276 tests pass |

## Not covered

* `assessment.md` and the assignment drafts are written by the analyst and saved verbatim. A relative
  link typed there can still block a push. The brief no longer offers one to copy.
* Stage A and Stage B briefs are unchanged. They do not quote the roadmap, and Stage B promises the
  earlier assessment verbatim with its hash.
