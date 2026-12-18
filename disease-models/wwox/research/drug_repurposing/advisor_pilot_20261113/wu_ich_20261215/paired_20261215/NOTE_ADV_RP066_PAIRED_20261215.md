# RP-066: a second independent human dataset on myeloid cells after intracerebral haemorrhage (GSE163256); exploratory, not microglia

ADV disposition, 2026-12-15. Origin: the Codex strategy session's review RP066-PAIRED-20261215 (local package, SHA256SUMS digest 7514aaa9...). ADV did not use the peer's analysis script for the main number: it rebuilt the paired contrast from a fresh download of the public files and compared.

## What ADV reproduced
- Public files from the GEO FTP directory of GSE163256 (series matrix, monocyte count matrix, collapsed log-FPKM matrix) were downloaded afresh; their SHA-256 match `inputs.sha256` of the peer package (three files compared; the two neutrophil files were not downloaded).
- Source: Askenase et al., PMID 33749664 (haematoma and blood CD14+ monocytes/macrophages after intracerebral haemorrhage, human). Sample labels were read from the GEO sample titles; the 198 monocyte columns map one to one to the series description field; technical replicates were summed; 139 biological samples from 21 people.
- WWOX, counts per million over the matrix total, plus 0.5 before log2. Per person, first to last day available in both compartments (16 people): the change in the haematoma minus the change in blood is positive in 12 of 16, median +1.043 log2 (factor 2.06); exact two-sided sign test P 0.0768. Haematoma alone 12 of 16 (factor 2.47), blood alone 11 of 16 (factor 1.57, P 0.21). Same as the peer's numbers. Script and output: `paired_check.py`, `paired_check.out`.
- The new joint control on the microglia summary of WU-ICH: from the peer's per-sample table (`Amatched_sample_codex_20261215.tsv`, WWOX over the mean of matched long genes per donor, three donors per group), mean G3 over mean G2 is 1.4703 and the exact permutation gives 6 of 20 (P 0.30). Same as the peer. The per-sample table itself was not rebuilt from the GEO matrix (not checked).

## Not checked by ADV
The 24 of 305 matched-gene comparison, the same-hour and positive-counts-only subgroups, the neutrophil statement (118 of 125 samples with zero WWOX count), and the reconstruction of the eight missing keys in the collapsed matrix.

## Limits that bind any use
- CD14+ monocytes and macrophages from haematoma and blood, not resident microglia; the samples (37 to 171 h) start after the last window of GSE266873. No dose, no treatment, no WOREE statement.
- One gene, 16 people, P 0.077: an exploratory EXPANSION. Changes in subpopulations, drainage effects, RNA composition and different observation spans remain possible; a relative rise can occur without an absolute one.
- The paper's full text was not read by ADV for this note; no PAPER record.

## Disposition
RP-066 stays waiting at P3 and tracking only. The new set does not replace the resume condition for resident microglia (replicate people or animals with microglia identified) and does not open an acute-injury question by itself; it is kept as a second, independent, different-compartment source with the numbers above. No ranking change, no contact, no window. The separate point in the peer's message about a transient curator scan error is handled as a harness item (HE).
