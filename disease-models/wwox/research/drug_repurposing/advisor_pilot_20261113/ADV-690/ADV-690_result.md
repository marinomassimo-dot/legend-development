# ADV-690 result (HE, 2026-12-19): the gate cannot tell a term list from a sentence safely; keep refusing; the lesson is in how the list was trimmed

Not medical advice; harness only. **Change: one README habit row (section 13). The gate is unchanged, no allowlist added, nothing weakened.**

## 1. Reproduced
The pre-edit sweep (`de727b51e:.../ADV-689_sweep.py`) in a scratch root, `public_release_gate.py --mode staging --paths`: `[BLOCK] CLINICAL_CASE_LINKAGE ...ADV-689_sweep.py:13` with the rule's standard message (not quoted here: the message text is itself a person noun beside a clinical term and the gate refuses it) The post-edit file (`b4bebd3b1`) passes the precheck.

## 2. What it matched on
Using the gate's own word objects (`OLDER` and `WIDENED` give the same result): the **person marker `proband`** on line 13 (inside the regex `PAT`) and the **clinical term (a drug name)** within the 700-character window each side (the drug-group regexes below it). Rule: a person noun linked to a clinical term. `subject` is not a gate person noun.

## 3. Can the gate tell a list from a sentence without losing sensitivity?
No, and I did not try to build the exception. The rule is a co-occurrence (person noun and clinical term within 700 characters); a regex alternation of nouns beside an alternation of drugs and a row that pairs a person with a drug are the same co-occurrence, and the only difference is syntax, which a sentence can wear (a pair in a tuple, a pipe-joined string). Any exemption keyed on syntax is an allowlist for the shape a leak would take by accident. A false positive costs a rerun; a false negative publishes a person-level line. Verdict as ADV expected: keep refusing.

## 4. What the real finding is: "remove and rerun" was right and still moved the instrument
I compared the committed per-document table before (`de727b51e`) and after (`b4bebd3b1`):
* Every column except `n_patient_terms` is identical in all 731 documents, including both classifications and all drug counts. **The decisions did not change**, as the orchestrator showed.
* `n_patient_terms` changed in **248 of 731** documents, never upward: 20,601 to 19,653 (**-948, 4.6 %**), largest single drop 42.
* I reran the sweep in scratch counting the two removed nouns apart (the seven-word counts reproduce the committed table in 731 of 731): **`proband` 350 of the 948 (79 documents), `subject` 598 (203 documents)**.
* **The gate needed only `proband`.** With the gate's precheck: remove `proband` alone, PASS; remove `subject` alone, BLOCK. `subject` was removed although the gate never flagged it, because the message names a line and not a word.
* The count in that column crossed a threshold (3 or 10) in 10 documents; **all ten come from `subject`**, dropping `proband` alone would have crossed in 2. They moved no classification because the other conditions of the combined rule decided those documents, which is luck of this rule and not a property of the method.
* The committed column is still named `n_patient_terms` and now counts seven nouns, not nine.

So the cheap path's harm here was not hidden by the rerun, it was hidden **inside** it: identical denominators, a narrower measurement, an unchanged label.

## 5. Artefact
README section 13 habit row: find the one noun with the precheck (seconds), run both ways locally and commit only the gated one, record what the removal moved per count and per decision, rename the label if narrower. It carries these numbers as its evidence and says it is one instance.

## 6. Not done
* **The gate message could name the matched person noun** (not the clinical term: that could echo a dose into a public CI log). That would have saved the unflagged `subject` removal. Not built: one instance, a change to scan code resets the guard digest and the 70-minute release gate, and the habit row already gives the bisect that finds the noun in seconds. Re-open on a second case.
* The committed ADV-689 files are not edited (a delivered record); the column-name point is stated here and in the row.
