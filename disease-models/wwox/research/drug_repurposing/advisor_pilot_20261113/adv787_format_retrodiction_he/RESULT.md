# ADV-787 (HE): would the seven-field record format have caught the four errors?

Seat: Harness. 2026-12-21. Repository inspection only; no schema change, no portfolio or ranking edit. Sources read: the four rows as they stand (RP-016, RP-049, RP-064, RP-015), ADV-753 RESULT and PREREGISTRATION, ADV-786 RESULT, my own `adv785_denominator_audit_he/audited_figures.tsv`.

The seven fields (ADV-785): numerator, denominator, kind of denominator (printed / arithmetic / programme count / assumed), n belongs to label or cohort, definition tier, source depth, stratum.

## Answer first

1. **The format catches 2 of the 4 errors, and those 2 are the two it was fitted to.** Label-versus-cohort exposes error 1 (7 of 28); stratum exposes error 2 (33/33, WOREE). Both are the findings my own audit produced (P1, P3), so that half of the test is circular: the fields were induced from those errors. The only out-of-sample half is errors 3 and 4, which Science found under the same schema. **Out-of-sample: 0 of 2.** Error 3 (set A left at 42 after ADV-619 enlarged it to 56) and error 4 (6 of 11 counts variants, 4/9 counts sites) are exposed by no field of the seven.
2. **Two fields missing from the seven would have caught them:** a *unit counted* field (variant / site / family / lineage / patient / animal) and a *set identity with superseding increment* field. The first also exposes four more qualifier drops in ADV-786 (below); the second only works if the writer knows the later increment exists, which is the very thing that failed.
3. **Four of the seven fields caught none of the four errors**, and two of those would have been filled in confidently and correctly while the figure was still wrong (see per-field verdicts). They look rigorous and stamp the error.
4. **The real defect is not in the row format.** In errors 1, 2 and 4 the qualifier existed in a source one hop from the writer and was dropped when the figure was pasted into a sentence: ADV-753's own table says "the abstract gives no denominator for the label (7 of 28 = 0.25, 7 of 24 = 0.29)"; ADV-413's table prints SCAR12 0/4 and 1/4 beside the 33/33; ADV-381 prints site-as-unit 4/9 beside 6/11. In error 3 the writer of ADV-659 *chose* 42 and did not say that it left A at 42. So the failure is the paste step: a figure travels into a row sentence without its qualifiers in front of the writer. Seven fields in a side record do not stop that unless the sentence cannot be written without them.

## Error by field (Y = field would have exposed it when filled honestly; p = partial)

| | numerator | denominator | kind | label/cohort | tier | depth | stratum |
|---|---|---|---|---|---|---|---|
| 1. RP-016 0.25 = 7/28, four without seizures | n | n (28 is printed, for the cohort) | n | **Y** | n | p (abstract + percent is a risk flag) | n |
| 2. RP-049 33/33, WOREE only | n | n (33 printed) | n | n | n | n | **Y** (only if sibling strata of the same table are listed) |
| 3. RP-064 set A stays 42, ADV-619 made it 56 | n | n | n | n | n | n | n |
| 4. RP-015 6/11 counts variants from 9 sites | n | n | n | n | n | n | n |

## Per field

| field | caught of 4 | verdict | filled wrongly? |
|---|---|---|---|
| numerator | 0 | **drop**: it is the figure; every numerator in the four was right | no, but nothing to catch |
| denominator | 0 | **drop as a bare field**; keep only inside "unit + set identity" | **yes, high**: 28, 33, 42 and 11 would be entered as printed, correctly, beside a wrong or stale figure; a filled box reads as verified |
| kind of denominator | 0 of the four (it earned its place only on ADV-785's four NEITHER cases: in-sample, abstract percentages with no printed n) | **merge into one flag, "n printed for the thing counted: yes / no / unknown"** | **yes**: all four would be filled "printed" or "programme count", correctly, and the field would stamp the error. "Derived" already mixed arithmetic from printed numbers with programme constructs in my own table |
| n belongs to label or cohort | 1 (error 1) | **keep**, default = unknown, restricted to rates read from abstracts | **yes, at abstract depth**: "7 labelled of 28 children" reads as label; a writer without the default will confidently write "label". The unknown default is what makes it safe |
| definition tier | 0 | **keep only for clinical-label rates in rules that cite a literature baseline (RP-016 type)**; it belongs to that stop, not to the row format | moderate: "T3" is easy to enter; meaningless on splice classes and sets |
| source depth | 0 directly | **keep, cheap**; the repository already labels depth in prose; it was the reason error 1's denominator was missing | "second-hand abstract" versus "abstract" was a distinction I needed in my own audit and a writer will round up to "full text" |
| stratum | 1 (error 2) | **keep, and strengthen**: stratum *plus the sibling strata the same table prints, with their values*. "WOREE" alone would not have exposed 0/4 | low if the sibling strata are required; if only the column header is copied, a writer will enter the stratum of the column they copied and the field will be correct and silent |

## Fields the test shows are missing

| candidate | would have caught | outside the four, found by ADV-786 (post hoc, in-sample for the candidate) |
|---|---|---|
| **unit counted** (and the independent unit, if different) | error 4 (variants vs sites) | RP-015 "4 of 10" = 10 substitutions, not sites; RP-064 set B 30 families = 23 lineages (window class 5-8/23); and my RP-049 n = 2/7/4 versus printed percentages |
| **set identity, date, and later increments that enlarge it** | error 3 only if the writer knows | RP-015 matrix 69/88, 95/110, 88/110 (kept dated in the row, so it was not an error) |
| **numerator membership rule** (exact class, prefix, rule extension) | none of the four | ADV's first instrument failure (prefix match folded `SPL_nc` and `SPL_deep` into canonical splice) and RP-064's 11/72 "prediction-weighted, rule-extended" |

The unit field has the best record (error 4 plus three more), but it can also be filled wrongly: "controls" is not a unit, and the site-unit figure was *printed* in the same ADV-381 table. Its enumeration must be closed (variant, site, family, lineage, patient, animal, slice, cell).

## The two instrument failures

- **Counting a class by prefix match:** the seven fields do not touch it. Only a numerator-membership field (above) does, and only if the writer states the rule they actually ran, which is not what they ran if they did not notice the prefix.
- **Searching one field of a row and describing the row:** not a format defect. The one thing a structured figure table adds is a single search surface: RP-064 carries 21 n/N figures over fourteen denominators spread over five text fields. That benefit is real but is not retrodictable from these four.

Where this points: both ADV failures and error 3 are the same shape, "what the session checked before writing". A cheap candidate for that check, not a schema change: before writing a rate into a row, (a) open the source table and copy every unit and stratum it prints beside the figure; (b) grep the tracked tree for later increments that name the same set or file. For error 3 that grep on the set's file name returns ADV-619. I have not run it as a proposal against the whole portfolio.

## Is the test circular?

Half. Errors 1 and 2 are the training set of the fields (my paste lines P1 and P3 produced them), so catching them is not evidence. Errors 3 and 4 are the test set, and they went uncaught. A fair test is prospective: give a delegate the sources and the unfilled fields for the 21 load-bearing rows of `audited_figures.tsv`, with no access to the corrections, and compare its entries with the audited ones. That would also measure the wrong-fill rate directly, which this note can only reason about. I have not run it (budget and perimeter: a delegate is a spend decision that is ADV's).

## What ADV can paste for the rows that keep a field

- **Keep:** "qualifier line on any rate that feeds a rule: stratum with sibling strata and their values; unit counted (closed list); n belongs to label / cohort / unknown (default unknown); n printed for the counted thing yes / no / unknown; depth (abstract / second-hand abstract / full text)."
- **Drop:** numerator and denominator as separate fields; kind-of-denominator as a four-way enumeration; definition tier except in rows whose rule cites a clinical-label baseline.
- **Add:** "set identity and date; before writing, grep the tracked tree for later increments that name it."
- **Do not claim:** that the seven fields were tested and passed; they were fitted to two of the four errors and missed the other two.

## Limits

Retrodiction by one reader who knew the answers. "Would have exposed" assumes an honest writer with the source in hand; for errors 3 and 4 I judged what such a writer would have entered from the rows and ADV-786, not from ADV-659 or ADV-381 themselves, which I did not open. Matrix verdicts for fields on error 3 rest on SCI's account that ADV-659 "treats ADV-619 only as a survivor-check source".
