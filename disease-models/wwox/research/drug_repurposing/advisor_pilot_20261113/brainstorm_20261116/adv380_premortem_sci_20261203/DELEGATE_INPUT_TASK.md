# Task: an independent pre-mortem of three planned measurements

You see only the files in this folder: MEASUREMENTS.md (what each measurement is), BRIEF_1_RNA.md, BRIEF_2_SLICE.md, BRIEF_3_PUP_CURRENT.md (the design documents). Read nothing else in the repository and do not look for related files; if you think a fact outside this folder would change an item, say so as a question, do not fetch it from the repository. You may use the PubMed and web tools only for Part C below (cheaper or earlier measurements), and then state the query, the date and the corpus for every negative.

## Part A: pre-mortem
For each of the three measurements, assume it was done as described and the result was uninformative or misleading. List the most probable reasons. Consider at least these families, and add others you find: the assay cannot see the product; wrong cell type, tissue or age; confounded genotype or incomplete deletion or recombination; underpowered given the variances printed in the briefs; the readout does not map to the premise it is meant to settle; compensation or adaptation; batch, litter, sex, time-of-day or handling effects; a control that cannot fail; a decision rule that cannot be applied to the outcome that actually occurs. Give each reason as a short title, a mechanism in one or two sentences, and an ordinal likelihood (high, medium, low) with a reason. Do not pad: a reason with no mechanism is not a reason.

## Part B: guarded or not
For each reason, state whether the supplied brief already guards it: GUARDED (quote the sentence or give the section heading and line number from the file), PARTLY (say what is covered and what is not), or NOT GUARDED. For every NOT GUARDED or PARTLY reason give the cheapest additional control or design change that would remove or measure it (a control, a read-out, a sample-size change, an ordering change), and say what it costs in kind (a well, an animal, a day, a reagent), never an amount of any drug.

## Part C: a cheaper or earlier discriminator
For each measurement ask whether a cheaper or earlier measurement (a computation, public data, the published literature) could discriminate the same premise before the laboratory work. Name it, say what outcome of it would change the decision on the laboratory work, and whether you tried it; if you searched and found nothing write "not found after: query, corpus, date".

## Part D: your top three
For each measurement, name your three most probable failure reasons in rank order.

## Rules
- Do not write any dose, regimen, mg/kg, concentration or exposure figure of any drug. Name pharmacological arms by class only.
- Do not write any individual-level detail about any person.
- Nothing you write is medical advice.
- Do not write lists of search terms for sensitive topics.
- Label every number you carry from a brief by file and section; state the replicate unit and species beside it.
- If a file contradicts itself or you cannot follow a number, say so; do not repair it silently.

## Output
Write one Markdown file to /home/desktop/.claude/jobs/dda5adbb/tmp/adv380_out/PREMORTEM_DELEGATE.md with Parts A to D (one section per measurement inside each part is fine; a table per measurement for A and B together is preferred). Then reply with a three-line summary: the number of reasons listed per measurement, how many NOT GUARDED, and the top reason of each measurement.
