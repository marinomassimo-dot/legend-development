# ADV-689_docs.tsv: what `n_patient_terms` counts (ADV-693, 2026-12-19)

This note sits beside the TSV because `scripts/test_structured_data_integrity.py` refuses comment lines in a TSV (row widths must be equal).

NOTE (2026-12-19, ADV-693): column n_patient_terms counts SEVEN nouns: patient, individual, child, children, case, sibling, infant. The first run counted nine; 'proband' and 'subject' were removed after the publication gate flagged the word-list line in ADV-689_sweep.py.

Measured by the harness seat (ADV-690): 20,601 to 19,653 across 248 of 731 documents; proband 350 of the 948, subject 598. Only 'proband' was the gate's noun; 'subject' went because the block names a line, not a word. Denominators and the 14-paper set are identical, the instrument is narrower. The column name is kept so published copies stay comparable.
