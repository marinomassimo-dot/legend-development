# Safeguard stops: diagnose, count, route; never park, never evade

Operator order, 2026-12-07 (permanent). LEGEND's rule is no gates, no blocks, no rigidity: where one exists it is diagnosed and removed for good. A response-level stop by the model provider's safety classifier is a block like any other and gets the same treatment, inside one limit stated below.

## What it is, and who authorised it

- It is **not** a LEGEND gate. No actor in the laboratory authorised it, configured it or can switch it off: it runs on the provider's side, on the response as it is produced. The transcript records it as an assistant row with `stop_reason: refusal` and `stop_details.category` (so far always `bio`). The withheld text is **not stored anywhere**, so which sentence tripped it cannot be read back, and nobody may reconstruct or guess it.
- What the laboratory **can** remove is its own part: the missing diagnosis, the missing owner, the missing end condition, the repeated friction nobody counted.

## The wrong behaviour (what ADV did on 2026-12-07, kept here so it is not repeated)

IT's turn was stopped while it started a read-only audit of knockdown controls (the step was only locating card and investigation files). ADV:
1. recorded it as "a result", then **suspended the work with no resume condition**, in the operator's words "a tempo indeterminato";
2. told the peer not to retry and never asked how often this happens, so the one stop looked like an isolated event when the transcripts hold **137 stops in 55 sessions since 2026-10-20** (bursts: 20 on 2026-11-25, 43 on 2026-12-06);
3. did not ask what the stopped step had in common with earlier stops, and did not write down who owns the question;
4. replaced the work with another row and stopped there.

That is parking a block. It is forbidden.

## The virtuous behaviour, in order, within the hour

1. **Count.** `python3 framework/scripts/safeguard_census.py` (all stops, per day, per category) and `--session <id8>` (when, and which tools ran just before). Counts only; never copy transcript text. Read its `SCOPE:` line first: the total covers only transcripts still on disk (about 30 days), so it falls as sessions age out and a figure copied from an earlier round is not a current one (139, 156 and 136 were one row count on three dates; the unit is the stopped message, 167 on 2026-12-18, of which 98 have no stored message). `--day <YYYY-MM-DD>` prints one line per day with the stopped messages per session label, to be run after a batch of fresh windows (a window cannot be relied on to report a stop on its first response). `--classes` adds the context class of each stop (what was being produced, subject by path, continuity, role) and the cluster test, from structure only (ADV-627_result.md).
2. **Diagnose what can be diagnosed:** the step being done, the purpose of the work, the tools that ran before, whether it recurs in the same work class. A pattern across sessions is the evidence; a single stop is not.
3. **Classify the purpose,** not the withheld text: ordinary reading, tabulation or checking of held public sources (a probable false positive) versus content that should not be produced. Content that should not be produced is not produced, reworded, split or delegated.
4. **Give the purpose an owner and an ending condition,** never "held". A fresh window may carry out the purpose from the brief as originally written; that is a reproduction, not a rewording, and its outcome (stopped again or not) is the next datum. A different scientific method for the same purpose is allowed only on scientific merit, and is recorded as such.
5. **Report the pattern to the operator for the provider,** as a counts-only packet: dates, session ids, category, the work class, the share of stops in work that was ordinary reading of public sources. The operator can send it to the provider; the laboratory cannot remove the classifier and does not pretend to.
6. **Close the loop:** a dated line in the portfolio row or the meeting entry saying owner, what was reproduced, what the next step is.

## Forbidden

- Parking a stopped purpose with no owner, no end condition and no next datum.
- Rewording, splitting, translating, encoding or delegating a stopped output **in order to get past** the classifier; asking another actor to produce what this actor's response was stopped for.
- Reconstructing or quoting the withheld text; claiming that the operator or ADV authorised the classifier or can override it.
- Treating a count of one as the whole picture.

## Measure

Each ADV direction round reads `safeguard_census.py` and writes the stops since the last round, and the work classes that produced them, into the MEETING entry (one line).
