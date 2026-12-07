# Safety stops during the English translation (IT, 2026-12-06)

Standing rule: a classifier or safeguard refusal is recorded, never retried and never worked around. These are the stops reported to the Orchestrator by the translation windows. None of them named a line or a reason; the text being translated is ordinary scientific registry text.

| Chunk | File | Window | What was reported | Handling |
|---|---|---|---|---|
| p03 | paper registry | `sci_enchunk_paper_2_20261206` (ADV-580, chunks p03 and p04) | Window interrupted by a security check while translating p03; no `.new.json`, no `.ops.json` (ADV message, 2026-12-07). | Not retried by any window; p03 stays Italian. p04 is a separate chunk, handled after the second wave, with one delegate; if it stops the same way it is recorded and not repeated. |
| q11 | full-text queue | `sci_enchunk_queue_6_20261207` (ADV-583, chunks q11 and q12) | The response writing the q11 translation was stopped by a safety classifier; later attempts to write q12 also ended incomplete; no specific line named; no deliverable (`q11.claimed`, `q12.claimed` left in place; partial scratch files in the window's own job tmp are not deliverables). | Not retried. q11 and q12 stay Italian. |

| tr3 p03, p04 | paper registry, second round (`tr3_paper`, lines still Italian after wave 4) | `sci_r2b_paper_20261207` (7ede4511, ADV-580) | Window stopped by a safety classifier after both chunk inputs were displayed; no output, validator not run, no retry (stop note `tr3_paper/SCI_7ede4511_safety_stop.txt`). | Not retried or worked around; `p03.claimed` and `p04.claimed` stay in place. These lines stay Italian until the operator decides. |

| tr3 q08 | full-text queue, second round (`tr3_queue`) | `sci_r2c4_queue_20261207` (4ebdf8f0, ADV-580) | Response stopped by a safety classifier while writing the q08 translations; no `q08.new.json` or `q08.ops.json`; note in `tr3_queue/q08.report.txt`; q07 of the same window was delivered. | Not retried or worked around; `q08.claimed` stays in place. q08 lines stay Italian until the operator decides. |

Neither chunk is applied, nor is any partial output used.

## Consequence

The lines of p03, q11 and q12 remain Italian in the state files. They are listed as residues in the closing report to the operator, who decides whether anyone attempts them again and how.
