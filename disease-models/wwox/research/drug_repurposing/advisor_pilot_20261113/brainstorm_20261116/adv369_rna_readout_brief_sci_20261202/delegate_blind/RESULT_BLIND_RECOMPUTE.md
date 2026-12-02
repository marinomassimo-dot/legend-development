# Blind recompute of amplicon sizes and truncation points (ADV-369)

Independent computation by `compute.py` (same folder; `python3 -I`, stdlib only). Input read: only the CDS file named in the brief. No other repository file was read. Hypothesis-level, gene/variant class only; no drug, dose or individual-level data.

## Sequence check
- Length 1,245 nt (file 1,246 bytes = 1,245 nt + newline), 415 codons (414 sense + final stop).
- Starts with ATG; last codon TAA; no internal stop codon (first stop is codon 415). Consistent with the brief.

## Task 1: primer locations (c. numbering, 1-based inclusive)
Rule: forward primers searched as written on the plus strand; reverse primers searched as their reverse complement; also searched the opposite orientation (0 hits for all).

| Primer | Length | c. start | c. end | Exon | Occurrences | Straddles junction |
|---|---|---|---|---|---|---|
| A_F | 24 | 330 | 353 | 4 | 1 | no |
| A_R | 22 | 536 | 557 | 6 | 1 | no |
| B_F | 24 | 175 | 198 | 3 | 1 | no |
| B_R | 22 | 620 | 641 | 7 | 1 | no |
| L_F | 20 | 38 | 57 | 1 | 1 | no |
| L_R | 22 | 1151 | 1172 | 9 | 1 | no |

No primer straddles an exon-exon boundary (each lies wholly inside one exon per the exon table).

## Task 2: amplicon length (nt of spliced cDNA)
Rule: normal length = (rev primer end c. - fwd primer start c. + 1); for a template, subtract the nt of deleted intervals lying between the primers; "no product" if either primer site overlaps a deletion. Cross-check: the primers were re-searched exactly in the edited sequence and the length re-derived; all computed values agree. In every "no product" case the deleted primer site is fully (not partly) deleted.

| Template | A | B | L |
|---|---|---|---|
| (a) normal | 228 | 467 | 1135 |
| (b) exon 5 del (c.410-516) | 121 | 360 | 1028 |
| (c) c.410-411 del | 226 | 465 | 1133 |
| (d) c.410-426 del | 211 | 450 | 1118 |
| (e) c.410-467 del | 170 | 409 | 1077 |
| (f) exon 4 del | no product (A_F in exon 4) | 288 | 956 |
| (g) exon 6 del | no product (A_R in exon 6) | 378 | 1046 |
| (h) exons 4+5 del | no product (A_F) | 181 | 849 |
| (i) exons 5+6 del | no product (A_R) | 271 | 939 |
| (j) exons 4+5+6 del | no product (A_F and A_R) | 92 | 760 |
| (k) exon 7 del | 228 | no product (B_R in exon 7) | 949 |

## Task 3: translation to first stop
Rule: edited CDS read from its first ATG, codons of 3 nt; protein length = residues before the stop (stop codon number - 1); stop last base = 3 x stop codon number (edited c.).

| Template | Deleted nt (mod 3) | First stop codon # | Protein (aa) | Stop triplet | Last base of stop (edited c.) | Edited CDS length | Note |
|---|---|---|---|---|---|---|---|
| (a) | 0 | 415 | 414 | TAA | c.1245 | 1245 | normal terminal stop |
| (b) exon 5 | 107 (2) | 138 | 137 | TAA | c.414 | 1138 | premature; codon 137 = Ala (GCA = c.409 G + first two bases of exon 6, "CA") |
| (c) c.410-411 | 2 (2) | 162 | 161 | TGA | c.486 | 1243 | premature |
| (d) c.410-426 | 17 (2) | 157 | 156 | TGA | c.471 | 1228 | premature |
| (e) c.410-467 | 58 (1) | 150 | 149 | TAG | c.450 | 1187 | premature |
| (f) exon 4 | 179 (2) | 103 | 102 | TGA | c.309 | 1066 | premature |
| (g) exon 6 | 89 (2) | 239 | 238 | TAA | c.717 | 1156 | premature |
| (h) exons 4+5 | 286 (1) | 82 | 81 | TAG | c.246 | 959 | premature |
| (i) exons 5+6 | 196 (1) | 166 | 165 | TGA | c.498 | 1049 | premature |
| (j) exons 4+5+6 | 375 (0) | 290 | 289 | TAA | c.870 | 870 | in frame; the stop is the edited CDS's own terminal stop (no premature stop) |
| (k) exon 7 | 186 (0) | 353 | 352 | TAA | c.1059 | 1059 | in frame; terminal stop (no premature stop) |

## Task 4: distance to the last remaining exon-exon junction (premature stops only)
Rule: the last remaining junction is exon 8|exon 9, located after c.1056 minus the deleted nt upstream of it (all deletions here are upstream of c.1056). Distance = (last base of exon 8 in edited c.) - (last base of stop codon, edited c.); positive means stop lies upstream of the junction. Threshold >=50 nt.

| Template | Junction after edited c. | Stop last base | Distance (nt) | >= 50 nt |
|---|---|---|---|---|
| (b) | 949 | 414 | 535 | yes |
| (c) | 1054 | 486 | 568 | yes |
| (d) | 1039 | 471 | 568 | yes |
| (e) | 998 | 450 | 548 | yes |
| (f) | 877 | 309 | 568 | yes |
| (g) | 967 | 717 | 250 | yes |
| (h) | 770 | 246 | 524 | yes |
| (i) | 860 | 498 | 362 | yes |

(a), (j), (k): no premature stop, so not applicable.

## Task 5: inconsistencies, assumptions, limits
- No inconsistency found between the brief and the file (length, start, stop, exon table, single-occurrence primers).
- Assumptions: c. positions of edited sequences are renumbered contiguously after deletion; the exon table was used as given (not independently checked against any genome annotation, which was not available); distance is measured on the coding sequence only (no 3' UTR considered); the junction of exon 8|9 is the last junction because the CDS ends in exon 9 (no further intron within the CDS).
- The 50-nt rule threshold is applied as stated in the brief; whether NMD actually occurs is not computed here.
- Not done: no wet-lab or genome-level check; no splice-junction cryptic-site analysis; no alternative reading frames/start codons.
