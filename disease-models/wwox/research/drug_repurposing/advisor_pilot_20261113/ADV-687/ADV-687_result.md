# ADV-687 result (HE, 2026-12-19): the ADV-685 detector is not promoted; one README row points to it with its limits

Not medical advice; harness only. **Change: one README row (section 13). No tool, no test, no schedule, no gate, no record edited.**

## Verdict
No promotion. A pointer, because the finding is real and findable-by-name is what was missing; a tool, because of what I measured:

1. **Precision does not support a recurring output.** From the ADV-685 note: of 19 living-record candidates read by hand, 10 real (9 stale, 1 false at writing), 3 already routed, 4 false positives, 2 undetermined (4 of 19 is 21 %, your "four in nineteen"). Of 26 sampled from the 209 snapshot candidates, **19 were false positives (73 %)**. A tool printing all 236 candidates puts about 10 real rows among more than 220 mostly wrong ones; restricting it to "living records" needs a definition of living that nobody has written and that a path rule cannot give (cards, manifests, registries, portfolio and ledger sit in different folders).
2. **I re-ran both scripts today** (71 s and 67 s, nothing written but a scratch folder). Reproducible: all 217 distinct (record, id, kind) candidates of the ADV-685 output are present again, none lost. **Eight are new, and every one is the detector reading a correction**: seven rows are the routing candidate `CC-20261219-IT-NOTHELD-MISMATCH-01` that quotes the stale claims in order to correct them, one is my ADV-686 note naming an accession that is not held. A tool run on a schedule re-reports each correction as a mismatch the day it is written and grows with every fix. That is the cry-wolf mechanism, more than the 4 in 19.
3. **Construction.** Pass 2 `exec`s a slice of pass 1's source and both take positional paths; a framework tool needs a rewrite, not a move.

So the cheaper, honest thing is the row: where the two scripts are, the command, the runtime, that they edit nothing, the measured precision, "read living records only, never quote a candidate count" (pass 1 alone gave 846), and the limits ADV-685's section 5 lists (names under `files/` only, English phrase list, one perimeter, 183 snapshot candidates unread). The row is placed beside the existing "not held" habit rows so it is read by the session about to write that sentence, which is where the decay starts.

## Re-open condition (stated in the row)
A curator names where the list lands **and** a correction-record exclusion exists and is tested (a record that quotes a claim in order to correct it must not count as a mismatch). Without both, the output has no reader and a built-in false-positive source.

## What I did not do
No schedule (not after acquisition waves either: the trigger would be me remembering, as now), no widening of the phrase list or perimeter, no test of the old scripts (they are an artefact, not a tool), no edit of any record they name. My own correction-note noise is a fact about the method, not a reason to touch the ADV-685 files.
