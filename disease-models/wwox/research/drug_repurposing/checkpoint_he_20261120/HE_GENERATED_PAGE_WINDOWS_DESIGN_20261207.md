# Design note: how the privacy scan reads a generated page (HE, 2026-12-07)

Asked by ADV (message of 2026-12-07 after `1dea7004d`). **A note only: no rule changed.** ADV decides after the 2026-12-14 counts. Words and alleles are not quoted here.

## What happens today

- For generated files (`PRIVACY_EXTRA_SUFFIXES`: pages, scripts, patches) a paragraph longer than 1400 characters is cut into fixed 1400-character windows, one every 700.
- Two rules judge one window at a time: a linkage word together with both reference alleles, and the two parental sides together.
- The other linkage rules are centred on the word they found (700, 350 or 2200 characters around it). They do not depend on the cut, and this note proposes nothing for them.

So a link whose parts lie within 700 characters is always seen. One between 701 and 1400 characters wide is seen only when a window happens to hold it: for a width `w` that is `(1400 - w + 1) / 700` of the possible offsets. Beyond 1400 it is never seen, even inside one record.

## How the fragility shows

- The public atlas page is 17.7 million characters, 99% of it one embedded graph: 20,304 nodes and 26,017 edges. Median record 232 characters, 615 records over 1400, longest 66,933.
- It holds **one** stretch of the first kind: 1090 characters wide, across two neighbouring records that have nothing to do with each other (a ledger entry that uses a linkage word, and an entry that names both alleles to say a finding is not connected to them). Such a stretch is caught for 44% of the offsets.
- The build of 2026-12-07 passed. The same tree with one more note dropped from the page, which moves every later offset, failed.
- Therefore **any edit that adds or removes text earlier in the graph, a registry edit included, can flip the atlas build**, in either direction. A pass says nothing about the next build. The landing check added in `1dea7004d` runs only for the gate and `graph_curator`, so a registry push that flips it is learned from the publication run.

The rewording ADV chose (A, with IT_52 on the source) removes today's instance, not the mechanism.

## Option B1: judge the embedded graph record by record

For the two window rules only, each node and each edge is one record, as a `.jsonl` line already is. Text outside the graph keeps the fixed windows.

| | |
|---|---|
| Gains | The verdict depends on the content of a record, not on what precedes it. A link inside a long record is seen at any distance (today lost beyond 1400; 615 records are longer than that). |
| Loses | A link split over two records: today always seen up to 700 characters and sometimes up to 1400. In this graph neighbours are in build order, not related; related nodes are joined by edges, which the scan does not follow today either. |
| Today's page | 0 findings by record (the one stretch is across records; no parental stretch of 1400 or less exists). |
| Cost | Loading and splitting the graph 0.4 s, the two rules over all records 0.3 s. Code: one branch in `record_blocks` that recognises an embedded JSON graph, with a fallback to the fixed windows when it does not parse, plus tests. The privacy result cache is keyed on the script, so it refreshes by itself. |
| Risk | It narrows a guarded control for cross-record adjacency. A page whose data is not in this shape gets no benefit and keeps the fragility. |

## Option B2: keep character windows, make them deterministic

Judge by distance instead of by a fixed cut: report when the parts lie within `N` characters of each other, wherever they are. No page structure is needed, so it covers every generated file.

- `N = 700`: exactly what is guaranteed today. It gives up only the catches that depend on luck. Today's page passes, always.
- `N = 1400`: today's upper bound, always applied. Strictest. Today's page would be refused until the two entries are moved apart or reworded, and the same can happen again with any two neighbours.

## B1 with B2

By record at any distance, plus across records within 700. It gains the long records, keeps every catch that is certain today, and removes the dependence on offsets. It is the one HE would pick if ADV wants a change: the only thing it gives up is the lucky catch between 701 and 1400 characters across two records.

## Not covered

- Other generated files were not measured for stretches that pass by luck; the scan of the tree reports no block on them today.
- The cut applies to paragraphs without blank lines; markdown, JSON and JSONL files are not affected.

## Decision and landing, 2026-12-14

ADV decided **B1+B2**: the embedded graph is judged record by record at any distance, and a long paragraph of any generated
page is judged by a deterministic distance rule of 700 characters. Conditions (tests with the offset flip, real atlas build and
gate on the exact SHA, no other rule narrowed, fallback to the fixed windows, cache keyed on the script) are met as follows.

- **Code** (`scripts/public_release_gate.py`): `graph_records` returns the span of every node and edge of the graph embedded in
  `<script id="graph-data">` and returns nothing when the page has none or it does not parse in the expected shape, so the
  windows are kept; `record_units` yields each record as a unit of its own, a paragraph of 1400 characters or fewer whole (as
  before), and a longer paragraph in the same fixed windows as before but with the distance rule; `within` picks the parts
  that lie inside 700 characters. Only the two rules that pair two parts of one record (linkage word with both alleles, the two
  parental sides) use it. The centred linkage rules, `record_blocks` and `attribution_at` are unchanged. The privacy result
  cache is keyed on the script, so it refreshes by itself; `GUARDS_WRITTEN_FOR` was re-read (no guard or pre-check changed) and
  set to the new digest.
- **Tests** (`scripts/test_public_release_gate.py`, four new): the same graph page with the pair 1090 characters apart gives the
  same verdict at every offset and with 0 to 11 notes added ahead of it (not caught); a pair 300 characters apart is caught at
  every offset; a link inside one record longer than 1400 characters is caught, and the same three parts spread over three
  records are not; a graph that does not parse falls back to the windows; a long paragraph without a graph catches 200 apart at
  every offset and never 1000 apart, while a short paragraph is judged whole. All four fail on the previous gate. Full gate suite
  138 tests OK, `test_pages` 14 OK, `test_tool_routing` OK.
- **Before and after, whole tree** (gate on the same tree, previous and new code): VERDICT PASS both, 0 BLOCK, 290 REVIEW lines
  both, the sorted finding lines identical. **Atlas**: built with both versions from the same commit: the page is byte for byte
  identical, 46,357 graph records (20,317 nodes and 26,040 edges), 735 over 1400 characters, longest 67,243; build 72 s; no
  block.
- **What was given up**: only the catch between 701 and 1400 characters across two unrelated records of a long paragraph, which
  depended on where the page was cut. Any pair within 700 characters is still always caught, and a short paragraph is still
  judged whole.

