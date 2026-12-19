# ADV-703 result (HE, 2026-12-19): the 292 REVIEW findings are one known limit and a small tail; nothing needs changing, ten lines in nine files are the only ones worth a human read

Not medical advice; harness only. **No gate change, no reclassification, nothing silenced.** Counts and classes; no flagged line is quoted. Script `ADV-703_shape.py` (executable, read-only, prints counts and `path:line` pointers) and its output `ADV-703_shape_output.txt`; input is the report of `public_release_gate.py --skip-clean-clone --report-json` run on main at 13:08Z, which reproduces your 292 exactly (0 BLOCK).

## The shape
**292 findings in 215 files** (the gate gives one REVIEW per file and code, at the first allele line, and names the other lines). Files carrying more than one: 53, at most 7.

| code | n | what the gate means by it |
|---|---:|---|
| DESCRIBED_INDIVIDUAL_NEAR_ALLELE | 105 | a described-individual word within 700 characters of a reference allele, **no published study named within those 700 characters** |
| SINGLE_PATIENT_NEAR_ALLELE | 75 | "a/one/the patient" beside a reference allele (a listing rule: "too open to stop a publication") |
| AGE_NEAR_ALLELE | 5 | an age in months or years in a non-English form beside a reference allele |
| DESCRIBED_INDIVIDUAL_ATTRIBUTED | 46 | the same, **with a published study named** within 700 characters |
| PARENT_OF_ORIGIN_ATTRIBUTED | 40 | a parental word beside an allele, study named, no reference allele near |
| CLINICAL_CASE_ATTRIBUTED / GEOGRAPHIC_CASE_ATTRIBUTED | 10 / 2 | a person word beside a clinical or place term, study named |
| CLINICAL_CASE_CELL_SYSTEM | 4 | the person word is a cell-system word ("patient-derived") with no variant or person detail near |
| CONCENTRATION_FIGURE | 4 | the standing dose and concentration figures of the generated pages (the series I count daily) |
| PUBLIC_BIBLIOGRAPHIC_AUTHOR | 1 | a named author of a published paper |

By file class: advisor_pilot results 70, other drug-repurposing 69, other research 61, other disease-model files 47, commit candidates 21, registries and state 19, framework 5. By extension: .md 195, .tsv 29, .json 24, .html 22, .jsonl 14, .txt 6, .py 2. **Not one is in a public-facing page body except the generated pages' data blobs and the four concentration lines**; the rest are research notes, per-paper records, results and logs.

## What the typical member is
The three NEAR_ALLELE codes are the group to look at, because they are the ones where **no study is named nearby** (185 of 292, in 151 files). I read what each flagged line holds, by pattern, and read a seeded sample of 16 by eye. Of the 185:

| the flagged line holds | n |
|---|---:|
| the person word only (a sentence about the genotype class, a limit, a method) | 83 |
| a generated page or data blob (the whole blob is one line; the word sits somewhere in it) | 44 |
| one of: an age or onset, a relation, a treatment word | 41 |
| **an age or onset AND a relation or treatment on the same line** | **10** |
| negated ("not a patient", "of a child, or ...") | 7 |

The sample of 16 had the same make-up: description of a **published** case or pair, a per-paper record that names its paper elsewhere in the file (beyond 700 characters), a limit sentence, a negation, a generated blob. **Your manifest provenance note is the typical member, not an exception**: the gate cannot tell a bibliographic descriptor from a case description (the co-occurrence limit), and the programme's own habit of citing a published pair puts that sentence beside the allele by construction. The 98 ATTRIBUTED findings are the gate's own demotion (a study is named) and are the same thing with the paper in reach.

## Which groups deserve a human read
**One, small, and it is a question for a reader and not for the gate:** the **10 lines in 9 files** where one line holds an age or onset together with a relation or a treatment beside the allele (listed in `ADV-703_shape_output.txt` as `path:line`). In the sample I read they are descriptions of published patients taken from their papers (a per-paper dossier, a per-paper record, an extraction table, three audit and review tables), so the likely answer is "published detail, correctly carried". What a human can answer and the gate cannot: whether each line's detail is the published detail and no more, and whether any of the 9 files needs the paper named on the line. I did not make that call; it is ten lines.

**Nothing else needs a read:** the 83 word-only and 7 negated lines are limits and methods; the 44 blobs are one generated line each, where the finding says only that the word exists somewhere in a page's data; the 98 ATTRIBUTED, 4 CELL_SYSTEM and 4 CONCENTRATION lines are already the gate's own tier.

## Two things the shape says about the gate, not asked and not acted on
* The 44 blob findings (and 22 `.html` findings in all) are a **reporting** weakness: one finding names a line that is a whole page's data. The sensitivity is intact; the pointer is unhelpful. Not changed.
* The set is **stable** (292 before and after a landing by the orchestrator's comparison; 292 again today): a landing that adds one REVIEW changes the count, which is the property the listing was built for.

## Verdict, one line
The set is dominated by one known limit (a published case or pair described beside the reference allele, with or without the paper in reach) plus generated blobs and method sentences; it needs nothing, and ten lines in nine files are the only ones worth a human reading.

## Addendum, 2026-12-19 (after ADV's read of the ten lines): the unattributed share is overstated
Table rows keyed by a **bare PMID** (digits without the string `PMID`) are attributed to a paper by their row key, but neither the gate's study-identifier test nor my line-feature pattern sees them, so such rows count as "no study named nearby" in the 185. The 185 is therefore an upper bound on the unattributed share, and a re-run should expect it. Of the ten lines, ADV read all ten: nine carry their source (four by the file name, two by a citation inside the row, one by an evidence-reference column, one by the bare PMID in the row's first column); one names no source and became a citation-defect candidate. This is a reporting limit, not a sensitivity one: the gate's listing is unchanged and the stated counts stand as counts of what the tests could see.
