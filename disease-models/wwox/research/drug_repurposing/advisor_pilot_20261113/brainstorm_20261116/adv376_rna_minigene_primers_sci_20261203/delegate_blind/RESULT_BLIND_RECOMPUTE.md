# Blind recompute of splice-reporter RT-PCR sizes (ADV-376)

Independent computation from the supplied sequences only (`python3 -I compute.py`, stdlib). Coordinates 1-based. Rule everywhere: amplicon = V + sum of included human exon nt.

## First check
ex4, ex5, ex6, ex8 equal CDS c.231-409, c.410-516, c.517-605, c.792-1056: all four TRUE. Lengths ex4 = 179, ex5 = 107, ex6 = 89, ex8 = 265. cds = 1245 nt, rat cDNA = 446 nt. Rat exons: 1 = nt 1-43, VEC2 = 44-244, VEC3 = 245-446.

## Task 1. Primers
| Primer | Plus-strand span | Exon | Occurrences |
|---|---|---|---|
| V1 fwd (20 nt) | 139-158 | VEC2 | 1 |
| V1 rev (19 nt; rc = CTGCACCAGCATCTGCTCT) | 342-360 | VEC3 | 1 |
| V2 fwd (24 nt) | 192-215 | VEC2 | 1 |
| V2 rev (22 nt; rc = AGGTGACCTTCAGACCTTGGCA) | 279-300 | VEC3 | 1 |

V (VEC2 joined to VEC3, no human exon) = rev end - fwd start + 1 in the cDNA file (no intron lies between VEC2 and VEC3 in the cDNA file):
- V1: 360 - 139 + 1 = **222**
- V2: 300 - 192 + 1 = **109**

## Task 2 (a, b). Exon nt used: ex4 179, ex5 107, ex6 89, ex8 265
| Construct, outcome | Exon nt added | V1 | V2 |
|---|---|---|---|
| M1 exon 5 included (a) | 107 | 329 | 216 |
| M1 exon 5 excluded (b) | 0 | 222 | 109 |
| M2P 4+5+6 (a) | 375 | 597 | 484 |
| M2P exon 4 excluded (5+6) | 196 | 418 | 305 |
| M2P exon 5 excluded (4+6) | 268 | 490 | 377 |
| M2P exon 6 excluded (4+5) | 286 | 508 | 395 |
| M2P exons 4 and 5 excluded (6 only) | 89 | 311 | 198 |
| M2P exons 4 and 6 excluded (5 only) | 107 | 329 | 216 |
| M2P exons 5 and 6 excluded (4 only) | 179 | 401 | 288 |
| M2P all three excluded | 0 | 222 | 109 |
| E8 exon 8 included (a) | 265 | 487 | 374 |
| E8 exon 8 excluded (b) | 0 | 222 | 109 |

## Task 2 (c). Mutant exon 5 (G to A at offset 0; ex5[0] confirmed G)
Mutant exon 5 (107 nt): AGTTCGAAACCGCCAAGTCTTTTGCCCTCCATGGTGCACATGTGATCTTGGCCTGCAGGAACATGGCAAGGGCGAGTGAAGCAGTGTCACGCATTTTAGAAGAATGG
AG at 0-based offsets i: 0, 15, 56, 68, 74, 79, 82, 97, 100 (9 AGs; the mutation itself creates the AG at offset 0, since wild type is GG... at offsets 0-1 and the mutant reads AG).
Rule: exon begins at i+2; nt lost = i+2; remaining = 107-(i+2). M1 = V + remaining; M2P = V + 179 + remaining + 89 (exons 4 and 6 included).

| AG offset | nt lost | remaining | M1 V1 | M1 V2 | M2P V1 | M2P V2 |
|---|---|---|---|---|---|---|
| 0 | 2 | 105 | 327 | 214 | 595 | 482 |
| 15 | 17 | 90 | 312 | 199 | 580 | 467 |
| 56 | 58 | 49 | 271 | 158 | 539 | 426 |
| 68 | 70 | 37 | 259 | 146 | 527 | 414 |
| 74 | 76 | 31 | 253 | 140 | 521 | 408 |
| 79 | 81 | 26 | 248 | 135 | 516 | 403 |
| 82 | 84 | 23 | 245 | 132 | 513 | 400 |
| 97 | 99 | 8 | 230 | 117 | 498 | 385 |
| 100 | 102 | 5 | 227 | 114 | 495 | 382 |

## Task 2 (d). AG in in4_3p250 (0-based offsets)
AG at 21, 53, 60, 63, 103, 148, 166, 182, 248. The one at 248 (last two bases) is excluded as instructed. Rule: nt added = 250-(j+2); M1 = V + 107 + added; M2P = V + 179 + 107 + added + 89.

| AG offset | nt added | M1 V1 | M1 V2 | M2P V1 | M2P V2 |
|---|---|---|---|---|---|
| 21 | 227 | 556 | 443 | 824 | 711 |
| 53 | 195 | 524 | 411 | 792 | 679 |
| 60 | 188 | 517 | 404 | 785 | 672 |
| 63 | 185 | 514 | 401 | 782 | 669 |
| 103 | 145 | 474 | 361 | 742 | 629 |
| 148 | 100 | 429 | 316 | 697 | 584 |
| 166 | 82 | 411 | 298 | 679 | 566 |
| 182 | 66 | 395 | 282 | 663 | 550 |

## Task 3. Smallest difference between distinct outcomes
Distinct outcomes counted as distinct splicing events. For M2P, "exons 4 and 6 excluded" (5 only) and M1 "exon 5 included" are different constructs, so no cross-construct comparison.

| Construct | Pair | Smallest diff, (a)+(b) only | Smallest diff, all outcomes incl. (c),(d) |
|---|---|---|---|
| M1 | V1 | 107 (222 vs 329) | 2 (327 vs 329: mutant AG@0 vs full exon 5) |
| M1 | V2 | 107 (109 vs 216) | 2 (214 vs 216) |
| M2P | V1 | 17 (401 vs 418) | 2 (595 vs 597) |
| M2P | V2 | 17 (288 vs 305) | 2 (482 vs 484) |
| E8 | V1 | 265 | 265 |
| E8 | V2 | 265 | 265 |

Equal lengths between distinct outcomes: in (a)+(b) for M1 and E8, none. For M2P (a)+(b), YES: the sets of exons are distinct but lengths coincide for "exon 5 only" vs "exons 4 and 6 excluded" in the sense below. Precisely: 5-only (exons 4 and 6 excluded) = 329 (V1) / 216 (V2), and that is the only same-length pair with another listed outcome? Check: the list above has 5-only = 107 nt = 329/216; no other outcome has 107 added, and the M2P list has no other duplicate. Hence **no two distinct outcomes share a length** in M2P (a)+(b). Note M2P exon-5-only (329/216) equals M1 exon-5-included (329/216) in length, but those are different constructs. In the full lists with (c) and (d) no duplicates arose either (script reports `dups {}` for all six construct/pair combinations).

(The first draft of this paragraph in my notes was ambiguous; the script output is authoritative: dups = {} everywhere.)

## Task 4. Inconsistencies, assumptions, limits
- No inconsistency found; all primers are unique and in the stated vector exons; the first check passed.
- The V1 reverse primer is 19 nt (as given).
- Assumption: the mutant exon-5 AG at offset 0 (acceptor at the very first AG, losing 2 nt) is included as an AG inside the mutant exon, since the brief says list every AG dinucleotide inside the exon. AG at offset 105-106 does not exist; the last AG is at offset 100.
- Assumption: in (c) and (d) all other M2P exons are fully included (4 and 6 at full length).
- Assumption: V is computed from the cDNA file, where VEC2 and VEC3 are directly joined; no PCR-artefact or vector-flank sequence beyond the cDNA was assumed.
- Not done: no biological assessment of which AG is used, no splice-site strength scoring, no heteroduplex or product-gel resolution assessment.
