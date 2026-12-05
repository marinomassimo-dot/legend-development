# ADV-545 — predictions fixed BEFORE any source, diff, ADV result or reviewed_delta was opened

Written 2026-12-05 after reading the six cards once as rendered on the live page
(https://marinomassimo-dot.github.io/legend-development/, section `compound-analyses`,
fetched 2026-12-05; section sha256[:12] e0cf51b7c6c3). Reader stance: clinician-scientist outside the field.
Per card: the clause I expect to be wrong, with the reason a cold reader gives. Origin: A = a repair added or
reworded it; B = inherited from the first draft.

| Card (card sha256[:12]) | Clause I expect to be wrong | Why a cold reader suspects it | Expected origin |
|---|---|---|---|
| tiagabine (ba49911c28e2) | "the difference from wild type disappeared when GAT-1 was blocked (both low)" | "both low" has no referent (both what?) | A |
| tiagabine | "weakened paired-pulse inhibition at 3 ms but strengthened it at 160 ms" | sign or interval may be reversed or paraphrased from "facilitation" | B |
| tiagabine | "the highest level tested also impaired every animal" and "opposite in sign to NO-711" | "every animal" is an absolute; "opposite in sign" compares two models and drugs | A |
| tiagabine | "No human GAT-1 occupancy ... found ... (three abstract-level queries)" | a zero-hit negative on abstracts only (retrieval rule) | A |
| carisbamate (6ae1f588a66c) | "both levels lie inside the range tested ... the higher at its top ... fell by about a fifth (abstract only)" | comparing concentration ranges across two systems from an abstract; "at its top" is a precise claim | A |
| carisbamate | "carisbamate reduced spasms at two of three levels ... phenytoin at two levels did not" | counts of levels in a rat spasm model; may be spasms vs another endpoint | A |
| nicotinamide_riboside (bdc062fa81a0) | "NR added to the culture raised NAD in the cell bodies and lowered it in the neurites; removing SARM1 raised neurite NAD instead" | opposite-direction result and an "instead" with no clear comparator | A |
| nicotinamide_riboside | "The separate nicotinamide control used whole wild-type explants" and "Growth did not significantly change" | no referent (which growth, which control) | A |
| nicotinamide_riboside | "3.5- to 4-fold fewer myelinated callosal axons" | fold wording of a count difference | B |
| palmitoylethanolamide (bd0be0beeebd) | "In adult female rats, acute PEA at the highest of three doses tested reduced distance traveled in an open field" | species/sex/schedule detail with no PMID anywhere in the card; none of the three sentences is anchored | A |
| palmitoylethanolamide | "so the rise is not a sign of a quiet cell" | an interpretation added to a reported finding | A |
| riboflavin (ffb768c3665a) | "two of the three rose" | which three genes, rose against what, five against five of which unit | A |
| riboflavin | "closed about one-sixth to one-third of the neurite-length gap (our reading of Fig. 6C)" | an own reading of a figure; two patient lines vs one range | A |
| citicoline (5004c37bc281) | "of five shorter schedules, only the three that covered weeks 4 to 5 of the five weeks" | a count that may not match the paper's schedule list | A |
| citicoline | the sentence beginning "Reopen if ..." inside the findings paragraph | it is a decision rule, not a finding; sits in the wrong field | A |

Overall expectation: at least one factually wrong or unsupported clause in four of the six cards; the faults
concentrate in clauses that carry a count, a direction ("instead", "opposite") or a cross-system comparison.
Counterexample that would refute the expectation: every flagged clause confirmed against the primary text.
