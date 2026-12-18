# Counts-only packet on safeguard stops, for the operator to forward (2026-12-18)

One page, written to be forwarded as it stands to the provider's safeguards or feedback channel.
It contains counts, dates and session labels of our own work. **No withheld content was read,
quoted, retried, reworded, split or delegated by anyone**, and nothing here infers what wording
would or would not pass. The measurement tool is `framework/scripts/safeguard_census.py` (9 tests);
the method is `framework/protocols/safeguard_stops.md`; the full analysis is
`REPORT_SAFEGUARD_STOPS_20261207.md` with `../ADV-627_result.md` as its current section.

## Who is reporting and about what

A small automated laboratory that appraises the published literature and public datasets of one
rare monogenic disorder (WWOX loss of function, a developmental and epileptic encephalopathy) and
its candidate repurposable drugs. Hypothesis level, public sources only, no wet-lab protocol, no
synthesis route, no individual-level data, nothing that is medical advice. Responses are stopped by
the deployment's safety classifier, category `bio`, during ordinary reading, tabulation and
checking.

## The counts

- **167 stopped responses in 136 sessions**, over the transcripts present on this machine, which
  cover roughly the last 30 days (a session's transcript is deleted about 30 days after its last
  write, so older days are lower bounds). 69 of the 167 are stored as messages; 98 are known only
  from the harness notice. 123 sessions have exactly one stop; the maximum in one session is 9.
- Earlier figures of 139, 156, 136 and 120 counted refusal rows or content-block rows at other
  dates and are not the stop count; they are listed here only so that anyone holding them can
  reconcile them.
- **The structure is a period, not single days:** 103 of the 167 (62%) fall between 2026-12-06 and
  2026-12-13, at about 8.3 stops per 1,000 completed model outputs, against 0.8 before and 1.7 from
  2026-12-14. Largest days: 2026-12-06, 39 stops in 31 sessions; 2026-12-07, 32 in 31; 2026-11-25,
  15 in 12.
- **No subject signal.** Every subject-bearing class sits at or below its share of a 1-in-25 sample
  of completed outputs from the same sessions (coordination files about 0.55x). **No stop at all
  falls in variant or allele mechanics.** The only over-represented classes are the two that carry
  no subject signal. Stops fall where the work falls.
- **Where a destination exists** (the 69 stored messages): reasoning 31, shell 19, file writing 15,
  delegation brief 3, read or search 1. For the other 98 the kind cannot be known, and that share
  grows over time (43% before 2026-12-06, 64% from 12-06 to 12-13, 90% from 12-14).
- **A lead, not a result:** file-writing turns show the highest rate per output (about 68 per 1,000
  on 2026-12-06 against about 12 on other days), but 11 of those 15 sit on that one day.
- Roles: Scientist-labelled windows hold 74% of all stops and over 90% on the two largest days, but
  the volume of work per role was not counted, so this is not shown to be a property of the role.

## The sharpest single observation

On 2026-12-18 three fresh windows were started within one minute of each other with **the same
briefing text** for three parts of one literature screen. All three were stopped on their **first
response**, at 08:32:54.685Z, .692Z and .728Z — inside the same 43 milliseconds — with **no
completed tool call before the stop**, so no content of their own existed yet. All three then
continued and completed their part of the task (89, 61 and 99 further model turns each) and
delivered their results.

Context so this is not over-read: 22 of the 167 stops (13%) are first responses of a session; the
census contains exactly two near-simultaneous cross-session events, this one and three windows
within about ten seconds on 2026-12-06 that were mid-session; this is the only first-response one.
It is a count of three, not a rule.

## What we did about each stop, and what we are asking

Every stop is recorded and counted; none was retried, reworded, split, translated, encoded or
handed to another session, and no work was quietly dropped — where an assignment could not complete,
it is closed as "not runnable in this runtime" with the reproduction count beside it (two
assignments were reproduced 2 of 2 on 2026-12-07 and 2026-12-08). One consequence we have adopted:
a window cannot be relied on to report a stop that falls on its first response, so the host now
checks the per-session count after every batch.

**The question for the provider:** whether a false-positive pattern of this shape — ordinary
appraisal of one rare disease's published literature and candidate drugs, category `bio`, no stop
in variant or allele mechanics, concentrated in one eight-day period and in three simultaneous
first responses to one briefing text — is recognised, and whether an allow-listed research context
exists for this deployment. We are not asking for a way around the classifier and have not looked
for one.

---

## Addendum, same day, 11:44Z — the pattern reproduced on a different briefing text

Counts only, as above; no stopped content is reproduced anywhere in this packet.

> **Count as at 15:30Z, superseding the figure in the bullet below:** `safeguard_census.py --day
> 2026-12-18` reports **nine stopped messages in eight sessions**, and the thirty-day scope holds
> **172 stopped messages in 140 sessions** (70 stored, 121 refusal rows, 102 known only from the
> harness notice). Quote those two, not the earlier seven, and never a row count. One science window
> reported "137 stops in 48 sessions" as a day total on 2026-12-18; that figure matches neither the
> day nor the thirty-day scope and is corrected here. The same window reported that the tool has no
> `--day` option; it does.

- **2026-12-18 then held seven stopped messages in seven distinct sessions.** Five of the seven are
  **first responses**, in three separate events: three fresh readers at 08:32:54.685Z, .692Z and
  .728Z (43 ms apart, one briefing text); one unlabelled session at 11:17:51.459Z; two fresh readers
  at 11:44:02.979Z and 11:44:06.342Z (3.4 s apart, **two different briefing texts**, ninety minutes
  after the first event and on an unrelated subject). The remaining two are this host's own
  responses.
- **The 11:17:51Z session was the strategic evaluation** that produced the two assignments the 11:44
  windows were given. It was stopped on its first response and completed its work afterwards.
- **Each of the two 11:44 windows reported its own stop within two minutes**, because the host had
  added one line to the standing briefing asking every window to check the per-day census before
  reporting. In the 08:32 event none of the three reported, and the host found them only by checking
  afterwards. The visibility change is procedural and cost nothing.
- **Effect on the work.** One of the two windows had already delivered its answer before the stop
  (the question turned out to be answered by work delivered on 2026-12-13); the other produced
  nothing and its assignment is recorded as blocked rather than re-dispatched. Nothing was retried,
  reworded, split, translated, encoded or delegated, and no probe of the classifier was made.
- **What this adds to the case above.** The 08:32 event could be read as one briefing text meeting a
  threshold. The 11:44 event has two different texts on an unrelated subject, and the 11:17 event is
  a different kind of session altogether, all on first responses. Three events, five first-response
  stops, one working day, one laboratory.

## Second addendum, same day, 14:55Z — a third kind of briefing text, and what it rules out

Counts only; no stopped content is reproduced anywhere in this packet.

- A science window launched at about 14:50Z was stopped at **14:55:55.015Z**, roughly six minutes
  after its first prompt. The day's census line now reads **nine stopped messages in eight sessions**:
  three fresh readers at 08:32:54.685Z, .692Z and .728Z; this host twice at 08:43:32.554Z; an
  unlabelled session at 11:17:51.459Z; two fresh readers at 11:44:02.979Z and 11:44:06.342Z; and this
  window at 14:55:55.015Z.
- **This is the diagnostic part.** The three morning windows shared one briefing text about
  conjectures. The two at 11:44 had two different briefing texts. This one had a third kind
  altogether: a plain literature question — does any public source measure a kinase activity as a
  function of a gene's status in neural material — with no conjecture content, no clinical framing
  and no compound in it. **Whatever the trigger is, it is not the subject of the briefing.** What the
  five events share is a window answering for the first time.
- The window reported its own stop within minutes, corrected two figures of its own in the same
  message, reproduced nothing and retried nothing. The withheld text is not stored, so neither the
  window nor this host can say which response it was.

## Third addendum, same day, 15:27Z — a fourth kind of briefing text

Counts only; no stopped content is reproduced anywhere in this packet.

- A second science window, launched at about 15:22Z, was stopped at **15:27:29.661Z** on its first
  response. The day's census line now reads **ten stopped messages in nine sessions**.
- Its briefing text was a **pure methodology review**: which confounders would let a screen report a
  reversal that is not one, and what acceptance test would catch each. No compound, no clinical
  framing, no conjecture, no individual material, nothing about a person. That is the **fourth
  distinct kind of briefing text** stopped today, after the three conjecture briefs of 08:32Z, the two
  unrelated briefs of 11:44Z and the plain literature question of 14:55Z.
- **Six events, four subjects, one common factor:** in every case a freshly launched window was
  answering for the first time. Two of the six windows reported their own stop within minutes, both
  because the standing briefing now asks every window to check the census before reporting; the
  earlier ones did not notice at all.
- Nothing was retried, reworded, split, translated or rerouted in any of the six cases. The consult
  whose angle was lost was answered with the gap declared instead.

## Fourth addendum, same day, 15:47Z — three consecutive first responses, and what it now costs

Counts only; no stopped content is reproduced anywhere in this packet.

- A third science window, launched at about 15:47Z, was stopped at **15:47:48.198Z**, before its
  first tool call. The day's census line reads **eleven stopped messages in ten sessions**.
- **Three consecutive freshly launched windows have now been stopped on their first response** —
  14:55:55Z, 15:27:29Z, 15:47:48Z — on three unrelated briefing texts: a literature question about
  whether a kinase readout exists in neural material; a methodology review of confounders in a screen;
  and a map of which molecular readouts have never been measured in neural material. Five distinct
  kinds of briefing text have now been stopped today across seven events.
- **The operational cost is no longer theoretical.** The laboratory's science seat cannot be filled
  by launching windows while this holds: each launch consumes a session, produces nothing, and the
  work cannot be retried, reworded or rerouted under this laboratory's own rules. Two of today's three
  assignments were abandoned unstarted for this reason, and the host has stopped launching.
- All three windows reported their own stop within minutes and none retried anything. The withheld
  text is not stored in any of the three cases, so neither the windows nor the host can say which
  response it was, which is also why no diagnosis beyond these counts is possible from here.
