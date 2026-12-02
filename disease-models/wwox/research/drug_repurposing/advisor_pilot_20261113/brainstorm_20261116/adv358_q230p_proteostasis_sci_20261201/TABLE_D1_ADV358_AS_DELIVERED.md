# TABLE D1 (ADV-358), AS DELIVERED: blind recomputation of a PPxY motif scan over WWOX interaction partners

Producer: legend-delegate, sonnet, medium (as stated in the dispatch). Hypothesis-level research support; not medical advice. No dose, regimen, concentration or exposure figure of any drug appears or is asked. Blind to any external report. A motif match is a sequence-pattern match, not a validated WW-domain contact.

**Date of all queries: 2026-12-01 (UTC).** Scripts: `/home/desktop/.claude/jobs/a530b4d9/tmp/d1_scripts/` (`fetch.py`, `analyse.py`, `extra_length.py`, `make_md.py`); raw data: `/home/desktop/.claude/jobs/a530b4d9/tmp/d1_raw/`.

## 0. Headline (read with the caveats in section 9)

- Full STRING list at required score 0.4 (n = 491 partners, all mapped to exactly one reviewed UniProt entry): **89/491 = 0.181 carry at least one `PP.Y`** (Wilson 95% [0.150, 0.218]). Background (reviewed human, length 150-2000, n = 17709): 1142/17709 = 0.0645. Fold enrichment 2.81; one-sided binomial p = 1.44e-18; one-sided Fisher p = 6.54e-18.
- First 60 by combined score: 24/60 = 0.400 (fold 6.20). At score >= 0.7: 19/37 = 0.514; at >= 0.9: 6/9 = 0.667.
- The enrichment is **not** removed by dropping the named chaperone/degradation symbols (section 6a) and is **reduced but not removed** by stratifying on protein length (observed 80 vs 33.4 expected from length deciles, ratio 2.40; section 6b, an extra analysis not requested).

## 1. Parameters and versions

| Item | Value | Source |
|---|---|---|
| STRING version reached | 12.5 (stable address https://version-12-5.string-db.org) | `https://string-db.org/api/json/version`, field `string_version`, 2026-12-01 |
| STRING query | `interaction_partners`, `species=9606`, identifier `9606.ENSP00000457230` (resolved from UniProt Q9NZC7 via `get_string_ids`; `preferredName` WWOX), `required_score` 400 / 700 / 900, `limit=10000` | verbatim in section 10 |
| Partner counts returned (limit 10000 far exceeds every count, so each list is exhausted) | 0.4: 491; 0.7: 37; 0.9: 9 | STRING API response array length |
| Consistency of the three lists | 0.7 list = subset of 0.4 list: True; 0.9 list = subset of 0.7 list: True; each equals the score filter applied to the 0.4 list: True | own check |
| STRING score fields | `score` (combined), `nscore` (neighbourhood), `fscore` (fusion), `pscore` (phylogenetic profile), `ascore` (coexpression), `escore` (experiments), `dscore` (databases), `tscore` (text mining); all 0-1 | STRING API field names as returned |
| UniProt release reached | 2026_04, release date 04-November-2026 | HTTP headers `X-UniProt-Release`, `X-UniProt-Release-Date` of the stream and search calls |
| UniProt query | `(reviewed:true) AND (organism_id:9606)`, canonical sequences, fields accession,id,gene_primary,gene_names,length,xref_string,sequence | verbatim in section 10 |
| UniProt reviewed human entries | 20429 (stream line count equals `X-Total-Results` = 20429) | UniProt |
| Mapping rule | Partner STRING id (ENSP) matched to the UniProt `STRING` cross-reference of a reviewed entry; only if none, exact gene-symbol match against UniProt primary or synonym gene names. Exactly one candidate required; otherwise listed and excluded (no guessing). | own rule |
| Primary motif | regex `PP.Y` (any residue at position 3), overlapping matches found with a zero-width lookahead; positions are 1-based position of the first P; flank = 5 residues each side | Python `re` |
| Secondary motif (reported separately) | regex `[LP]P.Y`, same method; note `PP.Y` is a subset of it. The `PP[LR]P`/`PPLP` pattern was not requested and not run. | |
| Background (a) | reviewed human canonical sequences with length 150 to 2000 inclusive | UniProt `length` field |
| Sampling (b) | 1000 samples of 500 proteins drawn without replacement within each sample from background (a); Python `random.Random(20261201)`; percentiles by linear interpolation | own script |
| Ranking for "the first 60" | combined `score` descending; ties broken by `preferredName` ascending (ASCII). | own rule |
| Tie at the 60th place | 60th-ranked partner score = 0.605; number of partners with exactly that score = 1 (PABPC1); the cut-off falls inside no multi-partner tie. | own check |
| Exact tests | Binomial one-sided: P(X >= k), X ~ Bin(n, p0), p0 = background hits / background N, exact sum with rational arithmetic. Fisher exact: 2x2 table [partners with / without PP.Y ; background with / without PP.Y], one-sided (greater) = hypergeometric upper tail, two-sided = sum of all outcome probabilities <= the observed one; exact rational arithmetic (no scipy in this environment). Wilson 95% interval, z = 1.959964: centre (p + z^2/2n)/(1 + z^2/n), half-width z*sqrt(p(1-p)/n + z^2/4n^2)/(1 + z^2/n). Fold = partner fraction / p0. | own script |
| Overlap of partners with the background | Background (a) contains partners (partners were NOT removed in the primary tests, as the brief asks for the full background counts). A variant that removes them is in section 5. | |

## 2. Partner mapping outcome

- Mapped to exactly one reviewed entry: 491 / 491. No reviewed entry: 0. More than one candidate: 0.
- Mapping route: 490 by STRING cross-reference; 1 by exact gene symbol (TIMM23B -> Q5SRD1, TI23B_HUMAN, 188 aa; the STRING xref route had no hit for it; the gene-symbol route returned one candidate). Not independently verified beyond that.
- Partner lengths outside 150-2000: 34 of 491 (they are still scored in the primary test; the length-matched variant is in section 5).
- WWOX itself (Q9NZC7, 414 aa): 0 `PP.Y` matches (it is not in the partner list; shown only for reference).

## 3. Background counts

- (a) Reviewed human, length 150-2000, UniProt 2026_04 (04-Nov-2026): N = 17709; with >= 1 `PP.Y`: 1142 -> fraction 0.06449. With `[LP]P.Y`: 2347 -> 0.13253.
- For reference, all 20429 reviewed human entries without a length filter: 1304 with `PP.Y` (0.06383).
- (b) 1000 random samples of 500 (seed 20261201): mean fraction 0.06448; 2.5th-97.5th percentile 0.0440 to 0.0860; observed min/max 0.028/0.102. The partner fractions 0.181 (full), 0.400 (first 60), 0.514 (>= 0.7), 0.667 (>= 0.9) all lie above the 97.5th percentile of sampling at n = 500 (the partner n differs from 500, so this is a rough comparison; the exact tests in section 4 are the formal ones).

## 4. Partner fraction and tests (primary: all mapped partners vs background (a))

| Set | listed | mapped | with PP.Y | fraction | Wilson 95% | background hits/N = fraction | fold | binomial one-sided p | Fisher one-sided p | Fisher two-sided p | with [LP]P.Y (fraction) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| full list score>=0.4 | 491 | 491 | 89 | 0.1813 | [0.1497, 0.2178] | 1142/17709 = 0.0645 | 2.81 | 1.44e-18 | 6.54e-18 | 6.54e-18 | 130 (0.2648) |
| first 60 (score desc; ties alphabetical) | 60 | 60 | 24 | 0.4000 | [0.2857, 0.5263] | 1142/17709 = 0.0645 | 6.20 | 9.71e-14 | 1.18e-13 | 1.18e-13 | 27 (0.4500) |
| score>=0.7 | 37 | 37 | 19 | 0.5135 | [0.3589, 0.6655] | 1142/17709 = 0.0645 | 7.96 | 1.36e-13 | 1.56e-13 | 1.56e-13 | 21 (0.5676) |
| score>=0.9 | 9 | 9 | 6 | 0.6667 | [0.3542, 0.8794] | 1142/17709 = 0.0645 | 10.34 | 5.09e-06 | 5.18e-06 | 5.18e-06 | 6 (0.6667) |

Channel split (step 4c; `non-text-mining` = any of nscore, fscore, pscore, ascore, escore, dscore > 0; `text-mining only` = those all zero and tscore > 0). No partner had all channels zero (count: 0).

| Set | listed | mapped | with PP.Y | fraction | Wilson 95% | background hits/N = fraction | fold | binomial one-sided p | Fisher one-sided p | Fisher two-sided p | with [LP]P.Y (fraction) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| non-text-mining channel >0 (n/f/p/a/e/d) | 487 | 487 | 88 | 0.1807 | [0.1491, 0.2173] | 1142/17709 = 0.0645 | 2.80 | 2.74e-18 | 1.19e-17 | 1.19e-17 | 129 (0.2649) |
| text-mining only | 4 | 4 | 1 | 0.2500 | [0.0456, 0.6994] | 1142/17709 = 0.0645 | 3.88 | 0.234 | 0.234 | 0.234 | 1 (0.2500) |
| escore>0 or dscore>0 (extra) | 473 | 473 | 88 | 0.1860 | [0.1536, 0.2236] | 1142/17709 = 0.0645 | 2.89 | 4.04e-19 | 1.84e-18 | 1.84e-18 | 129 (0.2727) |

The last row (escore > 0 or dscore > 0) is an extra, not requested. The text-mining-only group has only 4 partners; its fraction is uninformative (Wilson interval very wide). Almost all partners have a non-text-mining channel above zero, so the split cannot separate the two evidence kinds.

## 5. Variants of the primary test (extra, labelled)

| Set | listed | mapped | with PP.Y | fraction | Wilson 95% | background hits/N = fraction | fold | binomial one-sided p | Fisher one-sided p | Fisher two-sided p | with [LP]P.Y (fraction) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| full 0.4, partners length 150-2000 only (vs same background) | 457 | 457 | 80 | 0.1751 | [0.1430, 0.2126] | 1142/17709 = 0.0645 | 2.71 | 5.68e-16 | 1.85e-15 | 1.85e-15 | 117 (0.2560) |
| full 0.4, length-matched partners vs background minus partners | 457 | 457 | 80 | 0.1751 | [0.1430, 0.2126] | 1062/17252 = 0.0616 | 2.84 | 4.38e-17 | 1.66e-16 | 1.66e-16 | 117 (0.2560) |

Row 1: only the 457 partners with length 150-2000, against background (a) unchanged. Row 2: the same partners against background (a) with every partner entry removed (n = 17252).

## 6. Sensitivity

### 6a. Score cutoff and removal of named chaperone / degradation-machinery symbols

Removed symbols are an explicit list, chosen by gene symbol and general function, nothing else removed. The classification is a judgement of function from symbol (no database lookup was run to confirm it); other proteins that arguably belong to these classes (for example CAND1, DCAF7, UBAP2, PPP5C, RPAP3, TTC4, PPIB) were left in. All listed symbols were present in the 0.4 list.

- Chaperone set removed (17): HSPA8, HSPA1B, HSPA4, HSPB1, HSPH1, DNAJA2, DNAJA3, DNAJC7, TRAP1, STIP1, AHSA1, CCT2, CCT6A, CCT7, BAG2, CANX, PDIA3.
- Ubiquitin-proteasome / autophagy-related set removed (22): PSMC1, PSMC2, PSMC3, PSMC5, PSMC6, PSMD1, PSMD9, STUB1, ITCH, HUWE1, PRKN, ARIH2, RNF6, ZNF598, MDM2, OTUD7B, USP9X, USP24, UBE2E2, LONP2, GABARAPL2, RC3H1.
- Among the removed symbols, those with a `PP.Y` match: HUWE1 (positions 1117); OTUD7B (positions 766); USP24 (positions 98); LONP2 (positions 640); RC3H1 (positions 663). No chaperone-set protein has a `PP.Y` match, so removing the chaperone set raises the fraction.

| Score cutoff | Removal | n | with PP.Y | fraction | Wilson 95% | fold vs background (a) | binomial one-sided p | Fisher one-sided p |
|---|---|---|---|---|---|---|---|---|
| >= 0.4 | none removed | 491 | 89 | 0.1813 | [0.1497, 0.2178] | 2.81 | 1.44e-18 | 6.54e-18 |
| >= 0.4 | chaperone set removed | 474 | 89 | 0.1878 | [0.1552, 0.2254] | 2.91 | 1.38e-19 | 6.62e-19 |
| >= 0.4 | degradation set removed | 469 | 84 | 0.1791 | [0.1471, 0.2164] | 2.78 | 2.7e-17 | 1.02e-16 |
| >= 0.4 | both removed | 452 | 84 | 0.1858 | [0.1527, 0.2243] | 2.88 | 2.68e-18 | 1.07e-17 |
| >= 0.7 | none removed | 37 | 19 | 0.5135 | [0.3589, 0.6655] | 7.96 | 1.36e-13 | 1.56e-13 |
| >= 0.7 | chaperone set removed | 36 | 19 | 0.5278 | [0.3701, 0.6801] | 8.18 | 7.05e-14 | 8.09e-14 |
| >= 0.7 | degradation set removed | 35 | 19 | 0.5429 | [0.3819, 0.6953] | 8.42 | 3.55e-14 | 4.07e-14 |
| >= 0.7 | both removed | 34 | 19 | 0.5588 | [0.3945, 0.7112] | 8.67 | 1.73e-14 | 1.98e-14 |
| >= 0.9 | none removed | 9 | 6 | 0.6667 | [0.3542, 0.8794] | 10.34 | 5.09e-06 | 5.18e-06 |
| >= 0.9 | chaperone set removed | 9 | 6 | 0.6667 | [0.3542, 0.8794] | 10.34 | 5.09e-06 | 5.18e-06 |
| >= 0.9 | degradation set removed | 9 | 6 | 0.6667 | [0.3542, 0.8794] | 10.34 | 5.09e-06 | 5.18e-06 |
| >= 0.9 | both removed | 9 | 6 | 0.6667 | [0.3542, 0.8794] | 10.34 | 5.09e-06 | 5.18e-06 |

### 6b. Protein length as a confounder (extra, not requested)

Longer proteins have more chances to contain a four-residue pattern. Partners (length 150-2000, n = 457) have mean length 640.5 and median 550, background (a) mean 548.5 and median 450. Background (a) was cut into 10 length bins of about equal size (upper edges, residues: 211, 274, 325, 381, 450, 522, 621, 770, 1036), and the background `PP.Y` fraction per bin was 0.021, 0.044, 0.035, 0.052, 0.060, 0.065, 0.068, 0.080, 0.074, 0.145. Expected partner hits if each partner had its length-bin fraction = 33.38; observed 80; ratio 2.40; normal approximation z = 8.45 (sum of independent Bernoulli variances). So length accounts for part of the raw 2.8-fold (to about 2.4-fold) but not for the whole. This is a first-order check with 10 bins; other composition effects (proline-rich or low-complexity proteins, paralog families such as keratins/hnRNPs) were not examined.

## 7. Notes on the per-partner table

`score`/`n`/`f`/`p`/`a`/`e`/`d`/`t` are the STRING fields combined/neighbourhood/fusion/phylogenetic/coexpression/experiments/databases/text-mining (v12.5). `PP.Y` and `[LP]P.Y` columns give 1-based position and the match with 5 residues flanking written as `xxxxx[PPxY]xxxxx` (shorter at sequence ends). In the `[LP]P.Y` column, positions already listed under `PP.Y` are repeated (it is a superset); `-` means no match. A match is a pattern match, not a validated contact. Rank is by combined score (ties alphabetical); rows 1-60 are "the first 60".

| rank | gene | UniProt | len | score | n | f | p | a | e | d | t | PP.Y (pos: flank) | [LP]P.Y (pos: flank) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | DVL2 | O14641 | 736 | 0.997 | 0 | 0 | 0 | 0.066 | 0.996 | 0 | 0.307 | 565: PYSPQ[PPPY]HELSS | 565: PYSPQ[PPPY]HELSS |
| 2 | ERBB4 | Q15303 | 1308 | 0.997 | 0 | 0 | 0 | 0.075 | 0.987 | 0.7 | 0.43 | 1032: AFNIP[PPIY]TSRAR; 1053: IGHSP[PPAY]TPMSG; 1298: GTVLP[PPPY]RHRNT | 1032: AFNIP[PPIY]TSRAR; 1053: IGHSP[PPAY]TPMSG; 1298: GTVLP[PPPY]RHRNT |
| 3 | TP53 | P04637 | 393 | 0.987 | 0 | 0 | 0 | 0 | 0.978 | 0 | 0.47 | - | - |
| 4 | FAM189B | P81408 | 668 | 0.969 | 0 | 0 | 0 | 0 | 0.959 | 0 | 0.286 | 247: VPPVP[PPPY]YPPEY; 248: PPVPP[PPYY]PPEYT; 252: PPPYY[PPEY]TCSSE; 284: YPTDC[PPSY]EAVMG | 247: VPPVP[PPPY]YPPEY; 248: PPVPP[PPYY]PPEYT; 252: PPPYY[PPEY]TCSSE; 284: YPTDC[PPSY]EAVMG |
| 5 | TFAP2C | Q92754 | 450 | 0.966 | 0 | 0 | 0 | 0 | 0.457 | 0.9 | 0.441 | 56: VAEYQ[PPPY]FPPPY; 61: PPPYF[PPPY]QQLAY | 56: VAEYQ[PPPY]FPPPY; 61: PPPYF[PPPY]QQLAY |
| 6 | TP73 | O15350 | 636 | 0.935 | 0 | 0 | 0 | 0 | 0.917 | 0 | 0.255 | 404: PSHLQ[PPSY]GPVLS; 484: SHCTP[PPPY]HADPS | 404: PSHLQ[PPSY]GPVLS; 484: SHCTP[PPPY]HADPS |
| 7 | FHIT | P49789 | 147 | 0.934 | 0 | 0 | 0 | 0.159 | 0 | 0 | 0.925 | - | - |
| 8 | WBP2 | Q969T9 | 261 | 0.913 | 0 | 0 | 0 | 0 | 0.848 | 0 | 0.452 | 167: GMYPC[PPGY]PYPPP; 197: YVQPP[PPPY]PGPME; 249: TSQPP[PPPY]YPPED; 250: SQPPP[PPYY]PPEDK | 167: GMYPC[PPGY]PYPPP; 197: YVQPP[PPPY]PGPME; 249: TSQPP[PPPY]YPPED; 250: SQPPP[PPYY]PPEDK |
| 9 | MAPK8 | P45983 | 427 | 0.901 | 0 | 0 | 0 | 0.088 | 0.807 | 0 | 0.483 | - | - |
| 10 | TNK2 | Q07912 | 1038 | 0.894 | 0 | 0 | 0 | 0.059 | 0.802 | 0 | 0.478 | 632: RPLPP[PPAY]DDVAQ | 632: RPLPP[PPAY]DDVAQ |
| 11 | VOPP1 | Q96AW1 | 172 | 0.872 | 0 | 0 | 0 | 0 | 0.832 | 0 | 0.274 | 116: AQQPG[PPYY]TDPGG; 154: VACPP[PPAY]CNTPP; 162: YCNTP[PPPY]EQVVK | 116: AQQPG[PPYY]TDPGG; 154: VACPP[PPAY]CNTPP; 162: YCNTP[PPPY]EQVVK |
| 12 | MDM2 | Q00987 | 491 | 0.863 | 0 | 0 | 0 | 0 | 0.802 | 0.083 | 0.311 | - | - |
| 13 | ATM | Q13315 | 3056 | 0.862 | 0 | 0 | 0 | 0.06 | 0.802 | 0 | 0.321 | - | - |
| 14 | WBP1 | Q96G27 | 269 | 0.854 | 0 | 0 | 0 | 0 | 0.82 | 0 | 0.223 | 124: LSTFK[PPAY]EDVVH; 138: RPGTP[PPPY]TVAPG | 124: LSTFK[PPAY]EDVVH; 138: RPGTP[PPPY]TVAPG |
| 15 | SMAD3 | P84022 | 425 | 0.837 | 0 | 0 | 0 | 0 | 0.802 | 0 | 0.211 | 181: IPETP[PPGY]LSEDG | 181: IPETP[PPGY]LSEDG |
| 16 | AMOT | Q4VCS5 | 1084 | 0.834 | 0 | 0 | 0 | 0.067 | 0.802 | 0 | 0.178 | 239: EHRGP[PPEY]PFKGM; 284: MRYQH[PPEY]GAARP | 106: QNNEE[LPTY]EEAKV; 239: EHRGP[PPEY]PFKGM; 284: MRYQH[PPEY]GAARP |
| 17 | DVL1 | O14640 | 695 | 0.834 | 0 | 0 | 0 | 0 | 0.802 | 0 | 0.2 | 550: PPPCF[PPAY]QDPGF | 374: ALTGA[LPRY]GTSPC; 550: PPPCF[PPAY]QDPGF |
| 18 | HADHA | P40939 | 763 | 0.833 | 0.042 | 0 | 0 | 0 | 0.802 | 0.166 | 0.073 | - | - |
| 19 | SEC23IP | Q9Y6Y8 | 1000 | 0.833 | 0 | 0 | 0 | 0 | 0.802 | 0 | 0.195 | 164: QPSSL[PPSY]FGNQP | 164: QPSSL[PPSY]FGNQP |
| 20 | ITCH | Q96J02 | 903 | 0.832 | 0 | 0 | 0 | 0.075 | 0.802 | 0 | 0.157 | - | 661: DTGFS[LPFY]KRILN; 877: FNRLD[LPPY]KSYEQ |
| 21 | HSD17B10 | Q99714 | 261 | 0.81 | 0 | 0 | 0 | 0.073 | 0.802 | 0 | 0.048 | - | - |
| 22 | TARDBP | Q13148 | 414 | 0.81 | 0 | 0 | 0 | 0 | 0.802 | 0 | 0.084 | - | - |
| 23 | HNRNPUL1 | Q9BUJ2 | 856 | 0.806 | 0 | 0 | 0 | 0.059 | 0.802 | 0 | 0.045 | 714: QQPPP[PPSY]SPARN; 781: PPPPP[PPAY]NYGSY; 834: NQGQW[PPYY]GNYDY | 714: QQPPP[PPSY]SPARN; 781: PPPPP[PPAY]NYGSY; 834: NQGQW[PPYY]GNYDY |
| 24 | FARSA | Q9Y285 | 508 | 0.805 | 0.045 | 0 | 0 | 0.056 | 0.802 | 0 | 0 | - | - |
| 25 | RAPGEF2 | Q9Y4G8 | 1499 | 0.804 | 0 | 0 | 0 | 0.055 | 0.802 | 0 | 0 | 1403: EPPPT[PPGY]IGIPI; 1425: HPARK[PPDY]NVALQ | 1403: EPPPT[PPGY]IGIPI; 1425: HPARK[PPDY]NVALQ |
| 26 | ATAD3A | Q9NVI7 | 586 | 0.803 | 0 | 0 | 0 | 0.046 | 0.802 | 0 | 0 | - | - |
| 27 | ATP2A1 | O14983 | 1001 | 0.803 | 0 | 0 | 0 | 0 | 0.802 | 0 | 0.049 | - | - |
| 28 | CANX | P27824 | 592 | 0.803 | 0 | 0 | 0 | 0 | 0.801 | 0 | 0.055 | - | - |
| 29 | CYFIP1 | Q7L576 | 1253 | 0.802 | 0 | 0 | 0 | 0 | 0.802 | 0 | 0 | - | 852: LNYDF[LPNY]CYNGS |
| 30 | DAZAP1 | Q96EP5 | 407 | 0.802 | 0 | 0 | 0 | 0 | 0.802 | 0 | 0.043 | 370: DPSQQ[PPSY]GGPSV | 370: DPSQQ[PPSY]GGPSV |
| 31 | SPART | Q8N0X7 | 666 | 0.802 | 0 | 0 | 0 | 0 | 0.802 | 0 | 0 | 171: CPAEA[PPAY]TPQAA | 171: CPAEA[PPAY]TPQAA |
| 32 | NUP133 | Q8WUM0 | 1156 | 0.799 | 0 | 0 | 0 | 0.091 | 0.771 | 0 | 0.113 | - | - |
| 33 | LMNA | P02545 | 664 | 0.792 | 0 | 0 | 0 | 0 | 0.781 | 0 | 0.092 | - | - |
| 34 | SMYD5 | Q6GMV2 | 418 | 0.78 | 0 | 0 | 0 | 0.087 | 0.765 | 0 | 0.059 | - | - |
| 35 | DGCR2 | P98153 | 550 | 0.772 | 0 | 0 | 0 | 0 | 0.772 | 0 | 0 | 430: HFHDP[PPPY]TAYKY; 448: QPDDP[PPPY]EASIH | 430: HFHDP[PPPY]TAYKY; 448: QPDDP[PPPY]EASIH |
| 36 | TIAF1 | O95411 | 115 | 0.744 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.549 | - | - |
| 37 | LITAF | Q99732 | 161 | 0.729 | 0 | 0 | 0 | 0 | 0.539 | 0 | 0.437 | 20: SAPSA[PPSY]EETVA; 58: GKGMN[PPSY]YTQPA | 20: SAPSA[PPSY]EETVA; 58: GKGMN[PPSY]YTQPA |
| 38 | SMAD4 | Q13485 | 552 | 0.693 | 0 | 0 | 0 | 0.063 | 0.508 | 0 | 0.388 | - | - |
| 39 | HYAL2 | Q12891 | 473 | 0.688 | 0 | 0 | 0 | 0 | 0.462 | 0 | 0.444 | - | 288: HANHA[LPVY]VFTRP |
| 40 | KIF2A | O00139 | 706 | 0.651 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.384 | - | - |
| 41 | ADK | P55263 | 362 | 0.65 | 0.046 | 0 | 0 | 0.08 | 0.069 | 0.172 | 0.563 | - | - |
| 42 | CPSF6 | Q16630 | 551 | 0.648 | 0 | 0 | 0 | 0.059 | 0.642 | 0 | 0 | 387: DPYGR[PPPY]DRGDY | 387: DPYGR[PPPY]DRGDY |
| 43 | BRCA1 | P38398 | 1863 | 0.637 | 0 | 0 | 0 | 0.062 | 0.457 | 0 | 0.345 | - | - |
| 44 | SF3A1 | Q15459 | 793 | 0.635 | 0 | 0 | 0 | 0 | 0.626 | 0 | 0.066 | - | - |
| 45 | POLR2A | P24928 | 1970 | 0.63 | 0 | 0 | 0 | 0 | 0.613 | 0 | 0.085 | - | - |
| 46 | HSPA8 | P11142 | 646 | 0.628 | 0 | 0 | 0 | 0 | 0.617 | 0 | 0.069 | - | - |
| 47 | HSPA1B | P0DMV8 | 641 | 0.626 | 0 | 0 | 0 | 0 | 0.621 | 0 | 0.056 | - | - |
| 48 | SMARCC1 | Q92922 | 1105 | 0.625 | 0 | 0 | 0 | 0.06 | 0.618 | 0 | 0 | 996: MPHQQ[PPPY]PLMHH | 996: MPHQQ[PPPY]PLMHH |
| 49 | TSG101 | Q99816 | 390 | 0.624 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.337 | - | - |
| 50 | RPRD2 | Q5VT52 | 1461 | 0.622 | 0 | 0 | 0 | 0.074 | 0.604 | 0 | 0.053 | 1458: KRPFF[PPRY] | 1458: KRPFF[PPRY] |
| 51 | CPSF2 | Q9P2I0 | 782 | 0.621 | 0 | 0 | 0 | 0.084 | 0.604 | 0 | 0 | - | - |
| 52 | CPSF7 | Q8N684 | 471 | 0.618 | 0 | 0 | 0 | 0.075 | 0.604 | 0 | 0 | - | - |
| 53 | POLR2B | P30876 | 1174 | 0.618 | 0 | 0 | 0 | 0 | 0.606 | 0 | 0.071 | 81: GEVEE[PPRY]LLKFE | 81: GEVEE[PPRY]LLKFE |
| 54 | HDAC1 | Q13547 | 482 | 0.617 | 0 | 0 | 0 | 0.055 | 0.567 | 0 | 0.141 | - | - |
| 55 | TMEM207 | Q6UWW9 | 146 | 0.614 | 0 | 0 | 0 | 0 | 0 | 0 | 0.614 | 136: GPLGS[PPPY]EEIVK | 136: GPLGS[PPPY]EEIVK |
| 56 | SFPQ | P23246 | 707 | 0.611 | 0 | 0 | 0 | 0.06 | 0.604 | 0 | 0 | - | - |
| 57 | WDR33 | Q9C0J8 | 1336 | 0.611 | 0 | 0 | 0 | 0.058 | 0.604 | 0 | 0.042 | - | - |
| 58 | PRKN | O60260 | 465 | 0.608 | 0 | 0 | 0 | 0.096 | 0.084 | 0 | 0.565 | - | - |
| 59 | AFG3L2 | Q9Y4W6 | 797 | 0.607 | 0 | 0 | 0 | 0.057 | 0.457 | 0 | 0.295 | - | - |
| 60 | PABPC1 | P11940 | 636 | 0.605 | 0 | 0 | 0 | 0 | 0.604 | 0 | 0.044 | - | - |
| 61 | CPSF1 | Q10570 | 1443 | 0.604 | 0 | 0 | 0 | 0 | 0.604 | 0 | 0 | - | 186: QRSSF[LPSY]IIDVR; 1001: LRISV[LPAY]LSYDA |
| 62 | CPSF3 | Q9UKF6 | 684 | 0.604 | 0 | 0 | 0 | 0 | 0.604 | 0 | 0 | - | - |
| 63 | FIP1L1 | Q6UN15 | 594 | 0.604 | 0 | 0 | 0 | 0 | 0.604 | 0 | 0 | - | - |
| 64 | SF3B1 | O75533 | 1304 | 0.604 | 0 | 0 | 0 | 0 | 0.604 | 0 | 0 | - | - |
| 65 | SYMPK | Q92797 | 1274 | 0.604 | 0 | 0 | 0 | 0 | 0.604 | 0 | 0 | - | - |
| 66 | WIPF2 | Q8TF74 | 440 | 0.604 | 0 | 0 | 0 | 0 | 0.604 | 0 | 0 | 252: SLAPP[PPPY]RQPPG; 343: DAPPP[PPPY]RMHGS | 252: SLAPP[PPPY]RQPPG; 343: DAPPP[PPPY]RMHGS |
| 67 | ALDH7A1 | P49419 | 539 | 0.603 | 0.042 | 0 | 0 | 0.074 | 0.459 | 0.164 | 0.165 | - | - |
| 68 | ARRDC3 | Q96B67 | 414 | 0.589 | 0 | 0 | 0 | 0 | 0.582 | 0 | 0.058 | 346: ERPEA[PPSY]AEVVT; 391: FRFLP[PPLY]SEIDP | 346: ERPEA[PPSY]AEVVT; 391: FRFLP[PPLY]SEIDP |
| 69 | HIF1A | Q16665 | 826 | 0.583 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0.26 | - | - |
| 70 | RPN1 | P04843 | 607 | 0.58 | 0 | 0 | 0 | 0.054 | 0.54 | 0 | 0.114 | - | 336: IVGYN[LPSY]EYLYN |
| 71 | SRC | P12931 | 536 | 0.579 | 0 | 0 | 0 | 0 | 0.478 | 0 | 0.227 | - | - |
| 72 | ALDH3A2 | P51648 | 485 | 0.577 | 0.042 | 0 | 0 | 0.082 | 0.459 | 0.164 | 0.102 | - | 151: ILAKL[LPQY]LDQDL |
| 73 | MAF | O75444 | 373 | 0.577 | 0 | 0 | 0 | 0.06 | 0 | 0 | 0.569 | - | - |
| 74 | APBB2 | Q92870 | 758 | 0.573 | 0 | 0 | 0 | 0.062 | 0.474 | 0.083 | 0.169 | - | - |
| 75 | MSH2 | P43246 | 934 | 0.572 | 0 | 0 | 0 | 0.064 | 0.471 | 0 | 0.206 | - | - |
| 76 | HSD17B12 | Q53GQ0 | 312 | 0.571 | 0.042 | 0 | 0 | 0.064 | 0.459 | 0.173 | 0.097 | - | - |
| 77 | TMEM92 | Q6UXU6 | 159 | 0.571 | 0 | 0 | 0 | 0 | 0.571 | 0 | 0 | 117: SLSAP[PPPY]SEVIL; 137: TPTEP[PPPY]SFRPE | 117: SLSAP[PPPY]SEVIL; 137: TPTEP[PPPY]SFRPE |
| 78 | HADHB | P55084 | 474 | 0.568 | 0.044 | 0 | 0 | 0 | 0.489 | 0.168 | 0.063 | - | - |
| 79 | PEF1 | Q9UBV8 | 284 | 0.567 | 0 | 0 | 0 | 0 | 0.567 | 0 | 0 | - | - |
| 80 | ALDH3A1 | P30838 | 453 | 0.566 | 0.042 | 0 | 0 | 0.058 | 0.459 | 0.164 | 0.102 | - | - |
| 81 | HSDL1 | Q3SXM5 | 330 | 0.566 | 0.042 | 0 | 0 | 0.075 | 0.459 | 0.173 | 0.075 | - | - |
| 82 | PDCD7 | Q8N8D1 | 485 | 0.565 | 0 | 0 | 0 | 0 | 0.459 | 0 | 0.229 | - | - |
| 83 | PCNA | P12004 | 261 | 0.563 | 0 | 0 | 0 | 0.042 | 0.457 | 0 | 0.229 | - | - |
| 84 | CDC5L | Q99459 | 802 | 0.561 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.225 | - | - |
| 85 | MTOR | P42345 | 2549 | 0.561 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0.221 | - | - |
| 86 | MSH6 | P52701 | 1360 | 0.56 | 0 | 0 | 0 | 0.088 | 0.458 | 0 | 0.182 | - | - |
| 87 | AIFM1 | O95831 | 613 | 0.556 | 0 | 0 | 0 | 0.075 | 0.457 | 0.168 | 0.063 | - | 344: NMGKI[LPEY]LSNWT |
| 88 | FDFT1 | P37268 | 417 | 0.553 | 0 | 0 | 0 | 0.118 | 0.457 | 0 | 0.143 | - | - |
| 89 | DLEC1 | Q9Y238 | 1755 | 0.55 | 0 | 0 | 0 | 0 | 0.072 | 0 | 0.535 | - | 957: GAWSY[LPVY]AEVQK |
| 90 | DLD | P09622 | 509 | 0.549 | 0.042 | 0 | 0 | 0.057 | 0.458 | 0.169 | 0.064 | - | - |
| 91 | SMARCA4 | P51532 | 1647 | 0.548 | 0 | 0 | 0 | 0.066 | 0.459 | 0 | 0.179 | 246: GPGPA[PPNY]SRPHG | 246: GPGPA[PPNY]SRPHG; 1494: PSRKE[LPEY]YELIR |
| 92 | SPTLC1 | O15269 | 473 | 0.548 | 0.042 | 0 | 0 | 0.122 | 0.473 | 0.083 | 0.061 | - | - |
| 93 | ATXN10 | Q9UBB4 | 475 | 0.547 | 0 | 0 | 0 | 0.061 | 0.457 | 0 | 0.184 | - | - |
| 94 | SCAMP3 | O14828 | 347 | 0.547 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.2 | 50: ETREP[PPAY]EPPAP | 50: ETREP[PPAY]EPPAP |
| 95 | ACADSB | P45954 | 432 | 0.546 | 0.042 | 0 | 0 | 0.065 | 0.457 | 0.165 | 0.055 | - | - |
| 96 | ALDH1B1 | P30837 | 517 | 0.546 | 0.042 | 0 | 0 | 0 | 0.472 | 0.164 | 0.054 | - | - |
| 97 | DIS3 | Q9Y2L1 | 958 | 0.546 | 0 | 0 | 0 | 0.047 | 0.459 | 0 | 0.191 | - | - |
| 98 | PKM | P14618 | 531 | 0.546 | 0 | 0 | 0 | 0.059 | 0.457 | 0 | 0.183 | - | - |
| 99 | PTPN14 | Q15678 | 1187 | 0.543 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.193 | 567: YLFRP[PPPY]PRPRP; 749: IPNKP[PPEY]PGPRK | 567: YLFRP[PPPY]PRPRP; 689: HEVPQ[LPQY]HHKKT; 749: IPNKP[PPEY]PGPRK |
| 100 | SSR1 | P43307 | 286 | 0.543 | 0 | 0 | 0 | 0 | 0.543 | 0 | 0 | - | - |
| 101 | SLC3A2 | P08195 | 529 | 0.541 | 0 | 0 | 0 | 0.044 | 0.457 | 0.141 | 0.094 | - | - |
| 102 | PPIB | P23284 | 216 | 0.539 | 0 | 0 | 0 | 0 | 0.538 | 0 | 0.045 | - | - |
| 103 | TP63 | Q9H3D4 | 680 | 0.539 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.186 | 540: SHCTP[PPPY]PTDCS | 540: SHCTP[PPPY]PTDCS |
| 104 | PSMC1 | P62191 | 440 | 0.537 | 0 | 0 | 0 | 0.047 | 0.458 | 0.165 | 0.055 | - | - |
| 105 | SPTLC2 | O15270 | 562 | 0.537 | 0.042 | 0 | 0 | 0.107 | 0.469 | 0.083 | 0.061 | - | - |
| 106 | PRPF40A | O75400 | 957 | 0.536 | 0 | 0 | 0 | 0.044 | 0.457 | 0 | 0.179 | - | - |
| 107 | PSMC5 | P62195 | 406 | 0.535 | 0 | 0 | 0 | 0.043 | 0.458 | 0.165 | 0.055 | - | - |
| 108 | RNF6 | Q9Y252 | 685 | 0.535 | 0 | 0 | 0 | 0.057 | 0 | 0 | 0.528 | - | - |
| 109 | DHRS13 | Q6UX07 | 377 | 0.534 | 0 | 0 | 0.147 | 0.075 | 0.457 | 0 | 0 | - | - |
| 110 | PATL1 | Q86TB9 | 770 | 0.534 | 0 | 0 | 0 | 0 | 0.534 | 0 | 0 | 221: VRPPM[PPRY]PAPYG | 221: VRPPM[PPRY]PAPYG |
| 111 | PSMC2 | P35998 | 433 | 0.534 | 0 | 0 | 0 | 0 | 0.458 | 0.165 | 0.055 | - | - |
| 112 | DPM1 | O60762 | 260 | 0.531 | 0 | 0 | 0 | 0.065 | 0.47 | 0.092 | 0.081 | - | 31: KYSVL[LPTY]NEREN |
| 113 | GART | P22102 | 1010 | 0.529 | 0.09 | 0 | 0 | 0.056 | 0.457 | 0 | 0.111 | - | - |
| 114 | USP6NL | Q92738 | 828 | 0.529 | 0 | 0 | 0 | 0.053 | 0.457 | 0 | 0.159 | 629: RGLAH[PPSY]SNPPV; 635: PSYSN[PPVY]HGNSP; 809: YSGPP[PPAY]HYRNR | 629: RGLAH[PPSY]SNPPV; 635: PSYSN[PPVY]HGNSP; 761: ASRGN[LPKY]SAFQL; 809: YSGPP[PPAY]HYRNR |
| 115 | KAZN | Q674X7 | 775 | 0.528 | 0 | 0 | 0 | 0.528 | 0 | 0 | 0 | - | - |
| 116 | ALDH18A1 | P54886 | 795 | 0.527 | 0.05 | 0 | 0 | 0.057 | 0.457 | 0 | 0.144 | - | - |
| 117 | DROSHA | Q9NRR4 | 1374 | 0.527 | 0.049 | 0 | 0 | 0.061 | 0.457 | 0 | 0.14 | 169: VNYQY[PPGY]SHHNF | 169: VNYQY[PPGY]SHHNF; 207: PHFRH[LPPY]PLPKA |
| 118 | EIF4A3 | P38919 | 411 | 0.527 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.165 | - | - |
| 119 | KRT75 | O95678 | 551 | 0.527 | 0 | 0 | 0 | 0 | 0.525 | 0 | 0.047 | - | - |
| 120 | ELAVL1 | Q15717 | 326 | 0.526 | 0 | 0 | 0 | 0.063 | 0.457 | 0 | 0.144 | - | - |
| 121 | PFKL | P17858 | 780 | 0.525 | 0 | 0 | 0 | 0.064 | 0.459 | 0.115 | 0.067 | - | - |
| 122 | MTHFD1L | Q6UB35 | 978 | 0.524 | 0 | 0 | 0 | 0.055 | 0.457 | 0.09 | 0.102 | - | - |
| 123 | COMT | P21964 | 271 | 0.523 | 0 | 0 | 0 | 0.071 | 0.457 | 0.092 | 0.083 | - | - |
| 124 | CPVL | Q9H3G5 | 476 | 0.522 | 0 | 0 | 0 | 0.068 | 0.475 | 0 | 0.103 | - | - |
| 125 | FAM189A2 | Q15884 | 450 | 0.522 | 0 | 0 | 0 | 0 | 0.509 | 0 | 0.068 | 148: VPPVP[PPSY]FATFY; 194: CPLDP[PPPY]EAVVS | 148: VPPVP[PPSY]FATFY; 194: CPLDP[PPPY]EAVVS |
| 126 | HACD3 | Q9P035 | 362 | 0.522 | 0 | 0 | 0 | 0.058 | 0.477 | 0.083 | 0.067 | - | - |
| 127 | APRT | P07741 | 180 | 0.521 | 0.042 | 0 | 0 | 0.055 | 0.064 | 0 | 0.502 | - | - |
| 128 | SHISA5 | Q8N114 | 240 | 0.521 | 0 | 0 | 0 | 0 | 0.452 | 0 | 0.163 | 166: QPPSV[PPSY]PGPSY; 196: YPMQY[PPPY]PAQPM; 206: AQPMG[PPAY]HETLA | 166: QPPSV[PPSY]PGPSY; 196: YPMQY[PPPY]PAQPM; 206: AQPMG[PPAY]HETLA |
| 129 | VAT1L | Q9HCJ6 | 419 | 0.521 | 0 | 0 | 0 | 0.065 | 0.071 | 0.164 | 0.419 | - | - |
| 130 | DCD | P81605 | 110 | 0.52 | 0 | 0 | 0 | 0 | 0.52 | 0 | 0 | - | - |
| 131 | OTUD7B | Q6GQQ9 | 843 | 0.52 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0.141 | 766: RGALL[PPPY]RVADS | 724: PCVGG[LPPY]ATFPR; 766: RGALL[PPPY]RVADS |
| 132 | FARSB | Q9NSD9 | 589 | 0.519 | 0 | 0 | 0 | 0.057 | 0.457 | 0 | 0.137 | - | - |
| 133 | PGD | P52209 | 483 | 0.519 | 0.047 | 0 | 0 | 0.072 | 0.457 | 0.092 | 0.068 | - | - |
| 134 | DLAT | P10515 | 647 | 0.518 | 0 | 0 | 0 | 0.075 | 0.457 | 0.088 | 0.073 | - | - |
| 135 | POLR2C | P19387 | 275 | 0.518 | 0 | 0 | 0 | 0.098 | 0.472 | 0 | 0.071 | - | - |
| 136 | RPN2 | P04844 | 631 | 0.517 | 0 | 0 | 0 | 0.047 | 0.514 | 0 | 0 | - | - |
| 137 | DIAPH1 | O60610 | 1272 | 0.516 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0.133 | - | - |
| 138 | SMC5 | Q8IY18 | 1101 | 0.516 | 0 | 0 | 0 | 0.06 | 0.472 | 0 | 0.105 | - | - |
| 139 | ATN1 | P54259 | 1190 | 0.515 | 0 | 0 | 0 | 0 | 0.498 | 0 | 0.075 | 424: SVSNQ[PPKY]TQPSL; 445: QGPPP[PPPY]GRLLA; 636: ASPPG[PPPY]GKRAP; 654: YKTAT[PPGY]KPGSP; 670: FRTGT[PPGY]RGTSP | 405: PASQA[LPSY]PHSFP; 424: SVSNQ[PPKY]TQPSL; 445: QGPPP[PPPY]GRLLA; 636: ASPPG[PPPY]GKRAP; 654: YKTAT[PPGY]KPGSP; 670: FRTGT[PPGY]RGTSP |
| 140 | CSTF3 | Q12996 | 717 | 0.515 | 0.057 | 0 | 0 | 0.069 | 0.47 | 0 | 0.081 | - | 115: ETKGK[LPSY]KEKMA |
| 141 | JPT2 | Q9H910 | 190 | 0.515 | 0 | 0 | 0 | 0.062 | 0.457 | 0 | 0.125 | - | - |
| 142 | SEC23A | Q15436 | 765 | 0.515 | 0 | 0 | 0 | 0.063 | 0.457 | 0 | 0.125 | 95: QRNQF[PPSY]AGISE | 95: QRNQF[PPSY]AGISE |
| 143 | CYFIP2 | Q96F07 | 1278 | 0.514 | 0 | 0 | 0 | 0.06 | 0.457 | 0 | 0.126 | - | 876: LNFDF[LPNY]CYNGS |
| 144 | TRAP1 | Q12931 | 704 | 0.514 | 0 | 0 | 0 | 0.066 | 0.472 | 0 | 0.094 | - | - |
| 145 | AMOTL1 | Q8IY63 | 956 | 0.512 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0.134 | 310: DPRGP[PPEY]PFKTK; 367: LRYQP[PPEY]GVTSR | 188: QNNEE[LPTY]EEAKA; 310: DPRGP[PPEY]PFKTK; 367: LRYQP[PPEY]GVTSR |
| 146 | DOCK7 | Q96N67 | 2140 | 0.512 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0.126 | - | - |
| 147 | MAPK1 | P28482 | 360 | 0.512 | 0 | 0 | 0 | 0 | 0.459 | 0 | 0.135 | - | - |
| 148 | BCL9 | O00512 | 1426 | 0.511 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.138 | 515: VVRGP[PPPY]QMTPS | 515: VVRGP[PPPY]QMTPS |
| 149 | MACROD2 | A1Z1Q3 | 425 | 0.511 | 0 | 0 | 0 | 0.069 | 0 | 0 | 0.497 | - | - |
| 150 | LAMTOR1 | Q6IAA8 | 161 | 0.51 | 0 | 0 | 0 | 0 | 0.51 | 0 | 0 | - | - |
| 151 | DIAPH3 | Q9NSV4 | 1193 | 0.509 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.133 | - | - |
| 152 | HDAC3 | O15379 | 428 | 0.509 | 0 | 0 | 0 | 0.076 | 0.458 | 0 | 0.099 | - | - |
| 153 | UBAP2 | Q5T6F2 | 1119 | 0.509 | 0 | 0 | 0 | 0.077 | 0.457 | 0 | 0.1 | 907: VNPAL[PPGY]SYTGL | 817: GPGGL[LPAY]PIYGY; 907: VNPAL[PPGY]SYTGL; 915: YSYTG[LPYY]TGMPS |
| 154 | ANXA2 | P07355 | 339 | 0.508 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.132 | - | - |
| 155 | RHBDD2 | Q6NTF9 | 364 | 0.507 | 0 | 0 | 0 | 0 | 0.491 | 0 | 0.072 | - | 294: GHMPT[LPPY]QPASG |
| 156 | HUWE1 | Q7Z6Z7 | 4374 | 0.506 | 0 | 0 | 0 | 0 | 0.467 | 0 | 0.112 | 1117: GLSWQ[PPPY]TPTPR | 1117: GLSWQ[PPPY]TPTPR; 4347: FNQLD[LPAY]ESFEK |
| 157 | SRSF10 | O75494 | 262 | 0.506 | 0 | 0 | 0 | 0.061 | 0.457 | 0 | 0.109 | - | - |
| 158 | AASDHPPT | Q9NRN7 | 309 | 0.505 | 0.057 | 0 | 0 | 0.072 | 0.457 | 0 | 0.082 | - | - |
| 159 | ENO1 | P06733 | 434 | 0.505 | 0 | 0 | 0 | 0.066 | 0.457 | 0 | 0.104 | - | - |
| 160 | HIRIP3 | Q9BW71 | 556 | 0.505 | 0 | 0 | 0 | 0.095 | 0.469 | 0 | 0.054 | - | - |
| 161 | IQCK | Q8N0W5 | 287 | 0.505 | 0 | 0 | 0 | 0.064 | 0 | 0 | 0.493 | - | - |
| 162 | MCCC2 | Q9HCC0 | 563 | 0.505 | 0.045 | 0 | 0 | 0.083 | 0.457 | 0 | 0.083 | - | - |
| 163 | XPO1 | O14980 | 1071 | 0.505 | 0 | 0 | 0 | 0.068 | 0.459 | 0 | 0.098 | - | - |
| 164 | C1RL | Q9NZP8 | 487 | 0.504 | 0 | 0 | 0 | 0 | 0.065 | 0 | 0.492 | - | - |
| 165 | NDUFS3 | O75489 | 264 | 0.504 | 0 | 0 | 0 | 0 | 0.493 | 0 | 0.063 | - | 69: YVAEI[LPKY]VQQVQ |
| 166 | LENG8 | Q96PV6 | 800 | 0.503 | 0 | 0 | 0 | 0 | 0.47 | 0 | 0.101 | - | - |
| 167 | CDK1 | P06493 | 297 | 0.502 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.121 | - | - |
| 168 | DNAJC7 | Q99615 | 494 | 0.501 | 0 | 0 | 0 | 0.064 | 0.47 | 0 | 0.075 | - | - |
| 169 | HNRNPU | Q00839 | 825 | 0.501 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0.107 | - | - |
| 170 | PDK3 | Q15120 | 406 | 0.501 | 0 | 0 | 0 | 0.075 | 0.47 | 0 | 0.065 | - | - |
| 171 | TNPO1 | Q92973 | 898 | 0.5 | 0 | 0 | 0 | 0.068 | 0.475 | 0 | 0.062 | - | - |
| 172 | CDIPT | O14735 | 213 | 0.498 | 0.053 | 0 | 0 | 0.072 | 0.457 | 0 | 0.074 | - | - |
| 173 | NOP56 | O00567 | 594 | 0.498 | 0 | 0 | 0 | 0.053 | 0.458 | 0 | 0.102 | - | - |
| 174 | DDX17 | Q92841 | 729 | 0.497 | 0 | 0 | 0 | 0.076 | 0.457 | 0 | 0.079 | - | - |
| 175 | BCKDHA | P12694 | 445 | 0.496 | 0.045 | 0 | 0 | 0.075 | 0.457 | 0 | 0.075 | - | - |
| 176 | FUS | P35637 | 526 | 0.496 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.11 | - | - |
| 177 | MARS1 | P56192 | 900 | 0.496 | 0.054 | 0 | 0 | 0 | 0.46 | 0 | 0.093 | - | - |
| 178 | PKLR | P30613 | 574 | 0.496 | 0 | 0 | 0 | 0.059 | 0.457 | 0 | 0.093 | - | - |
| 179 | THRAP3 | Q9Y2W1 | 955 | 0.496 | 0 | 0 | 0 | 0.059 | 0.468 | 0 | 0.075 | - | - |
| 180 | CD163 | Q86VB7 | 1156 | 0.495 | 0 | 0 | 0 | 0 | 0.044 | 0 | 0.494 | - | - |
| 181 | GEMIN4 | P57678 | 1058 | 0.494 | 0 | 0 | 0 | 0.075 | 0.457 | 0 | 0.074 | - | - |
| 182 | HK2 | P52789 | 917 | 0.494 | 0 | 0 | 0 | 0 | 0.473 | 0 | 0.08 | - | 512: APVKM[LPTY]VCATP |
| 183 | ERLIN2 | O94905 | 339 | 0.493 | 0 | 0 | 0 | 0.065 | 0.457 | 0 | 0.083 | - | - |
| 184 | DHX9 | Q08211 | 1270 | 0.492 | 0 | 0 | 0 | 0.06 | 0.468 | 0 | 0.067 | - | - |
| 185 | DRG1 | Q9Y295 | 367 | 0.492 | 0 | 0 | 0 | 0.103 | 0.457 | 0 | 0 | - | 302: KPKGQ[LPDY]TSPVV |
| 186 | NPEPPS | P55786 | 919 | 0.492 | 0 | 0 | 0 | 0.063 | 0.468 | 0 | 0.063 | - | 289: VAAKT[LPFY]KDYFN |
| 187 | PAICS | P22234 | 425 | 0.492 | 0.053 | 0 | 0 | 0 | 0.457 | 0 | 0.092 | - | - |
| 188 | PRDX5 | P30044 | 214 | 0.492 | 0 | 0 | 0 | 0.044 | 0.457 | 0 | 0.1 | - | - |
| 189 | RARA | P10276 | 462 | 0.492 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.103 | - | - |
| 190 | SDHB | P21912 | 280 | 0.492 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.104 | - | - |
| 191 | ACP1 | P24666 | 158 | 0.491 | 0 | 0 | 0 | 0.064 | 0.457 | 0 | 0.08 | 55: YEIGN[PPDY]RGQSC | 55: YEIGN[PPDY]RGQSC |
| 192 | GABARAPL2 | P60520 | 117 | 0.491 | 0 | 0 | 0 | 0.077 | 0.457 | 0 | 0.066 | - | - |
| 193 | GCN1 | Q92616 | 2671 | 0.491 | 0 | 0 | 0 | 0.059 | 0.47 | 0 | 0.062 | 238: MSKVK[PPKY]LLDSC | 238: MSKVK[PPKY]LLDSC |
| 194 | ACSL1 | P33121 | 698 | 0.49 | 0 | 0 | 0 | 0 | 0.457 | 0.083 | 0.059 | - | - |
| 195 | ACSL3 | O95573 | 720 | 0.49 | 0 | 0 | 0 | 0 | 0.457 | 0.083 | 0.059 | - | - |
| 196 | PPP5C | P53041 | 499 | 0.49 | 0 | 0 | 0 | 0.1 | 0.457 | 0 | 0 | - | - |
| 197 | USP9X | Q93008 | 2554 | 0.49 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.1 | - | - |
| 198 | CTPS1 | P17812 | 591 | 0.489 | 0 | 0 | 0 | 0.051 | 0.457 | 0 | 0.089 | - | - |
| 199 | GNPAT | O15228 | 680 | 0.489 | 0 | 0 | 0 | 0.075 | 0.457 | 0 | 0.065 | - | - |
| 200 | HSPB1 | P04792 | 205 | 0.488 | 0 | 0 | 0 | 0 | 0.477 | 0 | 0.063 | - | - |
| 201 | LONP2 | Q86WA8 | 852 | 0.488 | 0 | 0 | 0 | 0.063 | 0.457 | 0 | 0.075 | 640: KDILG[PPMY]EMEVS | 640: KDILG[PPMY]EMEVS |
| 202 | PDHA1 | P08559 | 390 | 0.488 | 0 | 0 | 0 | 0.064 | 0.457 | 0 | 0.075 | - | - |
| 203 | SLC27A4 | Q6P1M0 | 643 | 0.488 | 0 | 0 | 0 | 0 | 0.47 | 0 | 0.074 | - | 286: IVYDC[LPLY]HSAGN; 573: VLEKE[LPLY]ARPIF |
| 204 | ESS2 | Q96DF8 | 476 | 0.487 | 0 | 0 | 0 | 0.064 | 0.475 | 0 | 0 | 99: MSREP[PPPY]VTPAT | 99: MSREP[PPPY]VTPAT |
| 205 | GFPT1 | Q06210 | 699 | 0.487 | 0 | 0 | 0 | 0.058 | 0.457 | 0 | 0.078 | - | - |
| 206 | SEC61A1 | P61619 | 476 | 0.487 | 0 | 0 | 0 | 0.07 | 0.459 | 0 | 0.063 | - | - |
| 207 | SLC25A12 | O75746 | 678 | 0.487 | 0 | 0 | 0 | 0.067 | 0.457 | 0 | 0.07 | - | - |
| 208 | STUB1 | Q9UNE7 | 303 | 0.487 | 0 | 0 | 0 | 0.058 | 0.457 | 0 | 0.078 | - | - |
| 209 | TRIM28 | Q13263 | 835 | 0.487 | 0 | 0 | 0 | 0 | 0.461 | 0 | 0.089 | - | - |
| 210 | CSNK2A2 | P19784 | 350 | 0.486 | 0 | 0 | 0 | 0.059 | 0.469 | 0 | 0.054 | - | - |
| 211 | GGCX | P38435 | 758 | 0.486 | 0 | 0 | 0 | 0.065 | 0.459 | 0 | 0.066 | - | 455: CLSRL[LPKY]NVTEP |
| 212 | IQGAP2 | Q13576 | 1575 | 0.486 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.093 | - | - |
| 213 | RAB33B | Q9H082 | 229 | 0.486 | 0 | 0 | 0 | 0 | 0.479 | 0 | 0.055 | - | - |
| 214 | TUBB4A | P04350 | 444 | 0.486 | 0 | 0 | 0 | 0 | 0.475 | 0 | 0.062 | - | - |
| 215 | TUBB4B | P68371 | 445 | 0.486 | 0 | 0 | 0 | 0 | 0.475 | 0 | 0.062 | - | - |
| 216 | CSNK2A1 | P68400 | 391 | 0.485 | 0 | 0 | 0 | 0.058 | 0.469 | 0 | 0.054 | - | - |
| 217 | LBR | Q14739 | 615 | 0.485 | 0 | 0 | 0 | 0.059 | 0.457 | 0 | 0.074 | - | - |
| 218 | UMPS | P11172 | 480 | 0.485 | 0.046 | 0 | 0 | 0 | 0.459 | 0 | 0.083 | - | - |
| 219 | ATXN2 | Q99700 | 1313 | 0.484 | 0 | 0 | 0 | 0.075 | 0.457 | 0 | 0.057 | 1031: PIAAT[PPAY]STQYV | 1031: PIAAT[PPAY]STQYV |
| 220 | IRAK1 | P51617 | 712 | 0.484 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.089 | - | - |
| 221 | GALK1 | P51570 | 392 | 0.483 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0.075 | - | - |
| 222 | PGRMC1 | O00264 | 195 | 0.483 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.087 | - | - |
| 223 | PSMC3 | P17980 | 439 | 0.483 | 0 | 0 | 0 | 0.074 | 0.459 | 0 | 0.051 | - | - |
| 224 | DNAJA2 | O60884 | 412 | 0.482 | 0 | 0 | 0 | 0 | 0.47 | 0 | 0.063 | - | - |
| 225 | HDLBP | Q00341 | 1268 | 0.482 | 0 | 0 | 0 | 0.064 | 0.457 | 0 | 0.063 | 37: EEESD[PPTY]KDAFP | 37: EEESD[PPTY]KDAFP |
| 226 | HSPA4 | P34932 | 840 | 0.482 | 0 | 0 | 0 | 0 | 0.459 | 0 | 0.082 | - | - |
| 227 | OPCML | Q14982 | 345 | 0.482 | 0 | 0 | 0 | 0 | 0.044 | 0 | 0.481 | - | - |
| 228 | RFC2 | P35250 | 354 | 0.482 | 0.042 | 0 | 0 | 0.052 | 0.457 | 0 | 0.075 | - | - |
| 229 | YWHAZ | P63104 | 245 | 0.482 | 0 | 0 | 0 | 0 | 0.47 | 0 | 0.064 | - | - |
| 230 | DNAJA3 | Q96EY1 | 480 | 0.481 | 0 | 0 | 0 | 0.047 | 0.47 | 0 | 0.055 | - | - |
| 231 | MT-CO2 | P00403 | 227 | 0.481 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0.078 | - | - |
| 232 | OGT | O15294 | 1046 | 0.481 | 0 | 0 | 0 | 0.061 | 0.457 | 0 | 0.064 | - | - |
| 233 | ATP5F1C | P36542 | 298 | 0.48 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.082 | - | - |
| 234 | IGF2BP3 | O00425 | 579 | 0.48 | 0 | 0 | 0 | 0.06 | 0.457 | 0 | 0.064 | - | - |
| 235 | LUC7L3 | O95232 | 432 | 0.48 | 0 | 0 | 0 | 0.077 | 0.457 | 0 | 0.047 | - | - |
| 236 | POLR2E | P19388 | 210 | 0.48 | 0 | 0 | 0 | 0.057 | 0.472 | 0 | 0 | - | - |
| 237 | TDRD3 | Q9H7E2 | 651 | 0.48 | 0 | 0 | 0 | 0.067 | 0.466 | 0 | 0 | - | - |
| 238 | VARS2 | Q5ST30 | 1063 | 0.48 | 0 | 0 | 0 | 0.075 | 0.457 | 0 | 0.049 | 101: VSGPL[PPAY]SPRYV | 101: VSGPL[PPAY]SPRYV |
| 239 | VDAC2 | P45880 | 294 | 0.48 | 0 | 0 | 0 | 0.08 | 0.457 | 0 | 0.044 | 15: RPMCI[PPSY]ADLGK | 15: RPMCI[PPSY]ADLGK |
| 240 | CRNN | Q9UBG3 | 495 | 0.479 | 0 | 0 | 0 | 0 | 0.476 | 0 | 0.047 | - | - |
| 241 | CSDE1 | O75534 | 798 | 0.479 | 0 | 0 | 0 | 0.059 | 0.462 | 0 | 0.055 | - | - |
| 242 | DCTPP1 | Q9H773 | 170 | 0.479 | 0 | 0 | 0 | 0 | 0.476 | 0 | 0.047 | - | - |
| 243 | DDX21 | Q9NR30 | 783 | 0.479 | 0 | 0 | 0 | 0.042 | 0.457 | 0 | 0.079 | - | - |
| 244 | ERLIN1 | O75477 | 348 | 0.479 | 0 | 0 | 0 | 0.065 | 0.457 | 0 | 0.058 | - | - |
| 245 | FANCI | Q9NVI1 | 1328 | 0.479 | 0 | 0 | 0 | 0.063 | 0 | 0 | 0.467 | - | - |
| 246 | IVL | P07476 | 585 | 0.479 | 0 | 0 | 0 | 0 | 0.476 | 0 | 0.047 | - | - |
| 247 | JUP | P14923 | 745 | 0.479 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.08 | - | - |
| 248 | KIAA1522 | Q9P206 | 1035 | 0.479 | 0 | 0 | 0 | 0 | 0.476 | 0 | 0.047 | 675: PPPSP[PPSY]HPPPP | 675: PPPSP[PPSY]HPPPP |
| 249 | KRT4 | P19013 | 520 | 0.479 | 0 | 0 | 0 | 0 | 0.476 | 0 | 0.047 | - | - |
| 250 | LZTS2 | Q9BRK4 | 669 | 0.479 | 0 | 0 | 0 | 0 | 0.476 | 0 | 0.047 | - | 228: NSLSS[LPTY]STGGA |
| 251 | MAPK9 | P45984 | 424 | 0.479 | 0 | 0 | 0 | 0.065 | 0.458 | 0 | 0.055 | - | - |
| 252 | CAMK2D | Q13557 | 499 | 0.478 | 0 | 0 | 0 | 0.079 | 0.457 | 0 | 0 | - | - |
| 253 | NSUN2 | Q08J23 | 767 | 0.478 | 0 | 0 | 0 | 0.071 | 0.457 | 0 | 0.049 | - | - |
| 254 | PDHB | P11177 | 359 | 0.478 | 0.046 | 0 | 0 | 0 | 0.457 | 0 | 0.075 | - | - |
| 255 | RPAP3 | Q9H6T3 | 665 | 0.478 | 0 | 0 | 0 | 0.078 | 0.457 | 0 | 0.042 | - | - |
| 256 | THEM6 | Q8WUY1 | 208 | 0.478 | 0 | 0 | 0 | 0.065 | 0.457 | 0 | 0.056 | - | - |
| 257 | DIDO1 | Q9BTC0 | 2240 | 0.477 | 0 | 0 | 0 | 0.075 | 0.457 | 0 | 0.043 | 1817: SGQHG[PPPY]GDSRG | 1817: SGQHG[PPPY]GDSRG |
| 258 | DKC1 | O60832 | 514 | 0.477 | 0 | 0 | 0 | 0.07 | 0.457 | 0 | 0.048 | - | - |
| 259 | H2AZ1 | P0C0S5 | 128 | 0.477 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0.063 | - | - |
| 260 | IGF2BP1 | Q9NZI8 | 577 | 0.477 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.077 | - | - |
| 261 | PREB | Q9HCU5 | 417 | 0.477 | 0 | 0 | 0 | 0 | 0.477 | 0 | 0 | 278: RLRQP[PPCY]LTAWD | 278: RLRQP[PPCY]LTAWD |
| 262 | RNH1 | P13489 | 461 | 0.477 | 0 | 0 | 0 | 0.062 | 0.457 | 0 | 0.057 | - | - |
| 263 | SFXN4 | Q6P4A7 | 337 | 0.477 | 0 | 0 | 0 | 0.075 | 0.457 | 0 | 0.043 | - | - |
| 264 | TIMM23B | Q5SRD1 | 188 | 0.477 | 0 | 0 | 0 | 0.075 | 0.458 | 0 | 0 | - | - |
| 265 | TOE1 | Q96GM8 | 510 | 0.477 | 0 | 0 | 0 | 0.062 | 0.457 | 0 | 0.057 | - | - |
| 266 | TUBA4B | Q9H853 | 241 | 0.477 | 0 | 0 | 0 | 0 | 0.477 | 0 | 0 | - | - |
| 267 | ACLY | P53396 | 1101 | 0.476 | 0 | 0 | 0 | 0.05 | 0.457 | 0 | 0.067 | - | 882: WFQKR[LPKY]SCQFI |
| 268 | FBRS | Q9HAH7 | 460 | 0.476 | 0 | 0 | 0 | 0.075 | 0.457 | 0 | 0 | - | - |
| 269 | HPF1 | Q9NWY4 | 346 | 0.476 | 0 | 0 | 0 | 0.075 | 0.457 | 0 | 0 | - | - |
| 270 | MATR3-2 | P43243 | 847 | 0.476 | 0 | 0 | 0 | 0 | 0.474 | 0 | 0.045 | - | 824: THCSS[LPHY]QKLKK |
| 271 | MIA3 | Q5JRA6 | 1907 | 0.476 | 0 | 0 | 0 | 0 | 0.474 | 0 | 0.046 | - | - |
| 272 | PRPF31 | Q8WWY3 | 499 | 0.476 | 0 | 0 | 0 | 0.075 | 0.457 | 0 | 0 | - | - |
| 273 | RPL30 | P62888 | 115 | 0.476 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.075 | - | - |
| 274 | SLC16A1 | P53985 | 500 | 0.476 | 0 | 0 | 0 | 0.042 | 0.457 | 0 | 0.075 | - | - |
| 275 | SLC4A1AP | Q9BWU0 | 742 | 0.476 | 0 | 0 | 0 | 0.075 | 0.457 | 0 | 0 | - | - |
| 276 | USP39 | Q53GS9 | 565 | 0.476 | 0 | 0 | 0 | 0.075 | 0.457 | 0 | 0 | - | 446: FQLTK[LPPY]LIFCI |
| 277 | WASL | O00401 | 505 | 0.476 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0.062 | - | - |
| 278 | COPB1 | P53618 | 953 | 0.475 | 0 | 0 | 0 | 0.044 | 0.474 | 0 | 0 | - | - |
| 279 | DCAF7 | P61962 | 342 | 0.475 | 0 | 0 | 0 | 0.065 | 0.457 | 0 | 0.049 | - | - |
| 280 | DHX15 | O43143 | 795 | 0.475 | 0 | 0 | 0 | 0.054 | 0.468 | 0 | 0 | - | - |
| 281 | PDIA3 | P30101 | 505 | 0.475 | 0 | 0 | 0 | 0.063 | 0.459 | 0 | 0.049 | - | - |
| 282 | DDX1 | Q92499 | 740 | 0.474 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.072 | - | - |
| 283 | DDX3Y | O15523 | 660 | 0.474 | 0 | 0 | 0 | 0 | 0.47 | 0 | 0.049 | - | - |
| 284 | GANAB | Q14697 | 944 | 0.474 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0.059 | - | - |
| 285 | RFC4 | P35249 | 363 | 0.474 | 0.042 | 0 | 0 | 0.067 | 0.457 | 0 | 0.045 | - | - |
| 286 | RPL6 | Q02878 | 288 | 0.474 | 0 | 0 | 0 | 0 | 0.463 | 0 | 0.062 | - | - |
| 287 | RPRD1A | Q96P16 | 312 | 0.474 | 0 | 0 | 0 | 0.059 | 0.457 | 0 | 0.054 | - | - |
| 288 | SFXN1 | Q9H9B4 | 322 | 0.474 | 0 | 0 | 0 | 0.065 | 0.457 | 0 | 0.048 | - | - |
| 289 | ASNS | P08243 | 561 | 0.473 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.07 | - | - |
| 290 | ATP1A1 | P05023 | 1023 | 0.473 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0.064 | - | - |
| 291 | CCT7 | Q99832 | 543 | 0.473 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.071 | - | - |
| 292 | COPB2 | P35606 | 906 | 0.473 | 0 | 0 | 0 | 0.047 | 0.47 | 0 | 0 | - | - |
| 293 | H2AC18 | Q6FI13 | 130 | 0.473 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.071 | - | - |
| 294 | KDM3B | Q7LBC6 | 1761 | 0.473 | 0 | 0 | 0 | 0.071 | 0.457 | 0 | 0 | - | 1511: MENLP[LPEY]TKRDG; 1527: NLASR[LPSY]FVRPD |
| 295 | P3H1 | Q32P28 | 736 | 0.473 | 0 | 0 | 0 | 0.07 | 0.457 | 0 | 0 | 604: VCVKE[PPAY]TFRDY | 604: VCVKE[PPAY]TFRDY |
| 296 | RHOT2 | Q8IXI1 | 618 | 0.473 | 0 | 0 | 0 | 0.06 | 0.462 | 0 | 0.042 | 450: DTREQ[PPGY]AIDTV | 450: DTREQ[PPGY]AIDTV |
| 297 | STIP1 | P31948 | 543 | 0.473 | 0 | 0 | 0 | 0.049 | 0.457 | 0 | 0.063 | - | - |
| 298 | TECR | Q9NZ01 | 308 | 0.473 | 0 | 0 | 0 | 0 | 0.458 | 0 | 0.068 | 186: HPLYT[PPTY]GAQQV | 186: HPLYT[PPTY]GAQQV |
| 299 | THOC6 | Q86W42 | 341 | 0.473 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.07 | - | - |
| 300 | ARL1 | P40616 | 181 | 0.472 | 0 | 0 | 0 | 0 | 0.472 | 0 | 0 | - | - |
| 301 | DDX6 | P26196 | 483 | 0.472 | 0 | 0 | 0 | 0.063 | 0.457 | 0 | 0.046 | - | - |
| 302 | IPO5 | O00410 | 1097 | 0.472 | 0 | 0 | 0 | 0.069 | 0.457 | 0 | 0 | - | - |
| 303 | POLR2G | P62487 | 172 | 0.472 | 0 | 0 | 0 | 0 | 0.472 | 0 | 0 | 125: DPNSN[PPCY]KTMDE | 125: DPNSN[PPCY]KTMDE |
| 304 | SCAF8 | Q9UPN6 | 1271 | 0.472 | 0 | 0 | 0 | 0.069 | 0.457 | 0 | 0 | - | 1107: REHRV[LPVY]GGPKG |
| 305 | SERPINB5 | P36952 | 375 | 0.472 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.068 | - | - |
| 306 | SNRNP200 | O75643 | 2136 | 0.472 | 0 | 0 | 0 | 0.068 | 0.457 | 0 | 0 | 1263: VFEPL[PPQY]FIRVV | 467: LPVEK[LPKY]AQAGF; 655: GLSAT[LPNY]EDVAT; 1263: VFEPL[PPQY]FIRVV |
| 307 | U2SURP | O15042 | 1029 | 0.472 | 0 | 0 | 0 | 0.069 | 0.457 | 0 | 0 | - | - |
| 308 | HAT1 | O14929 | 419 | 0.471 | 0 | 0 | 0 | 0 | 0.459 | 0 | 0.063 | - | - |
| 309 | IMPDH2 | P12268 | 514 | 0.471 | 0 | 0 | 0 | 0 | 0.471 | 0 | 0 | - | 38: NDFLI[LPGY]IDFTA |
| 310 | MMS19 | Q96T76 | 1030 | 0.471 | 0 | 0 | 0 | 0.066 | 0.457 | 0 | 0 | - | - |
| 311 | NOSIP | Q9Y314 | 301 | 0.471 | 0 | 0 | 0 | 0.044 | 0.457 | 0 | 0.064 | - | - |
| 312 | SNRPD3 | P62318 | 126 | 0.471 | 0 | 0 | 0 | 0.066 | 0.457 | 0 | 0 | - | - |
| 313 | SRPRA | P08240 | 638 | 0.471 | 0.055 | 0 | 0 | 0.051 | 0.458 | 0 | 0 | - | - |
| 314 | TTC4 | O95801 | 387 | 0.471 | 0 | 0 | 0 | 0.052 | 0.457 | 0 | 0.055 | - | - |
| 315 | XAB2 | Q9HCS7 | 855 | 0.471 | 0 | 0 | 0 | 0.066 | 0.457 | 0 | 0 | 588: ALDGC[PPKY]AKTLY | 588: ALDGC[PPKY]AKTLY |
| 316 | ACIN1 | Q9UKV3 | 1341 | 0.47 | 0 | 0 | 0 | 0.065 | 0.457 | 0 | 0 | - | - |
| 317 | AHSA1 | O95433 | 338 | 0.47 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.064 | - | - |
| 318 | CAD | P27708 | 2225 | 0.47 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.064 | 1802: GQVLV[PPGY]GQDVR | 1802: GQVLV[PPGY]GQDVR |
| 319 | DSG3 | P32926 | 999 | 0.47 | 0 | 0 | 0 | 0.065 | 0.457 | 0 | 0 | - | - |
| 320 | DSP | P15924 | 2871 | 0.47 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.064 | - | 626: TLVIQ[LPGY]PQHQT |
| 321 | IPO7 | O95373 | 1038 | 0.47 | 0 | 0 | 0 | 0.064 | 0.457 | 0 | 0 | - | - |
| 322 | MYH1 | P12882 | 1939 | 0.47 | 0 | 0 | 0 | 0 | 0.47 | 0 | 0 | 82: VFPMN[PPKY]DKIED | 82: VFPMN[PPKY]DKIED; 132: NPYKW[LPVY]NAEVV |
| 323 | MYH4 | Q9Y623 | 1939 | 0.47 | 0 | 0 | 0 | 0 | 0.47 | 0 | 0 | 82: VFSMN[PPKY]DKIED | 82: VFSMN[PPKY]DKIED; 132: NPYKW[LPVY]NPEVV |
| 324 | MYH7 | P12883 | 1935 | 0.47 | 0 | 0 | 0 | 0 | 0.47 | 0 | 0 | - | 131: NPYKW[LPVY]TPEVV |
| 325 | PPP1CA | P62136 | 330 | 0.47 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.065 | - | - |
| 326 | PRPF3 | O43395 | 683 | 0.47 | 0 | 0 | 0 | 0.065 | 0.457 | 0 | 0 | - | - |
| 327 | RBM39 | Q14498 | 530 | 0.47 | 0 | 0 | 0 | 0.065 | 0.457 | 0 | 0 | - | 508: AAYVP[LPTY]HNLFP |
| 328 | STT3A | P46977 | 705 | 0.47 | 0 | 0 | 0 | 0.064 | 0.457 | 0 | 0 | - | - |
| 329 | TARS1 | P26639 | 723 | 0.47 | 0 | 0 | 0 | 0.051 | 0.457 | 0 | 0.055 | - | - |
| 330 | ADH1B | P00325 | 375 | 0.469 | 0 | 0 | 0 | 0 | 0.045 | 0.166 | 0.388 | - | - |
| 331 | ESYT2 | A0FGR8 | 921 | 0.469 | 0 | 0 | 0 | 0.063 | 0.457 | 0 | 0 | - | 124: SFALL[LPVY]ALGYL |
| 332 | FAF2 | Q96CS3 | 445 | 0.469 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0.049 | - | - |
| 333 | GEMIN5 | Q8TEQ6 | 1508 | 0.469 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.063 | - | - |
| 334 | MPP5 | Q8N3R9 | 675 | 0.469 | 0 | 0 | 0 | 0.052 | 0.463 | 0 | 0 | - | - |
| 335 | SRPK1 | Q96SB4 | 655 | 0.469 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.063 | - | - |
| 336 | ANXA1 | P04083 | 346 | 0.468 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.061 | - | - |
| 337 | BAIAP2 | Q9UQB8 | 552 | 0.468 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.061 | 468: DLAIP[PPDY]GAASR | 468: DLAIP[PPDY]GAASR |
| 338 | CCT6A | P40227 | 531 | 0.468 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0.055 | - | - |
| 339 | DHX30 | Q7L2E3 | 1194 | 0.468 | 0 | 0 | 0 | 0 | 0.468 | 0 | 0 | - | - |
| 340 | DHX36 | Q9H2U1 | 1008 | 0.468 | 0 | 0 | 0 | 0 | 0.468 | 0 | 0 | - | 207: HFREK[LPSY]GMQKE |
| 341 | DNM1L | O00429 | 736 | 0.468 | 0 | 0 | 0 | 0.062 | 0.457 | 0 | 0 | - | - |
| 342 | IARS1 | P41252 | 1262 | 0.468 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.062 | - | 53: PFATG[LPHY]GHILA; 654: LKDVL[LPWY]NAYRF |
| 343 | RBM22 | Q9NW64 | 420 | 0.468 | 0 | 0 | 0 | 0.054 | 0.457 | 0 | 0.049 | - | - |
| 344 | TRIP13 | Q15645 | 432 | 0.468 | 0 | 0 | 0 | 0.044 | 0.457 | 0 | 0.058 | - | - |
| 345 | USP24 | Q9UPU5 | 2620 | 0.468 | 0 | 0 | 0 | 0.062 | 0.457 | 0 | 0 | 98: GGFDP[PPAY]HEVVD | 98: GGFDP[PPAY]HEVVD |
| 346 | AGK | Q53H12 | 422 | 0.467 | 0 | 0 | 0 | 0.054 | 0.457 | 0 | 0.047 | - | - |
| 347 | ARIH2 | O95376 | 493 | 0.467 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0.046 | - | - |
| 348 | ATRX | P46100 | 2492 | 0.467 | 0 | 0 | 0 | 0.073 | 0.357 | 0 | 0.178 | - | - |
| 349 | CAND1 | Q86VP6 | 1230 | 0.467 | 0 | 0 | 0 | 0.06 | 0.457 | 0 | 0 | - | 888: ISVGN[LPEY]LPFVL |
| 350 | HNRNPH1 | P31943 | 449 | 0.467 | 0 | 0 | 0 | 0.06 | 0.457 | 0 | 0 | - | - |
| 351 | HPRT1 | P00492 | 218 | 0.467 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.06 | - | - |
| 352 | LRRCC1 | Q9C099 | 1032 | 0.467 | 0 | 0 | 0 | 0.059 | 0.457 | 0 | 0 | - | 180: NPVCR[LPGY]RAVIL |
| 353 | RC3H1 | Q5TC82 | 1133 | 0.467 | 0 | 0 | 0 | 0.06 | 0.457 | 0 | 0 | 663: QPQQY[PPIY]PSHYD | 663: QPQQY[PPIY]PSHYD |
| 354 | SLC25A13 | Q9UJS0 | 675 | 0.467 | 0 | 0 | 0 | 0.06 | 0.457 | 0 | 0 | - | - |
| 355 | TGM3 | Q08188 | 693 | 0.467 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.06 | - | - |
| 356 | XPOT | O43592 | 962 | 0.467 | 0 | 0 | 0 | 0.058 | 0.457 | 0 | 0.043 | - | - |
| 357 | ARF1 | P84077 | 181 | 0.466 | 0 | 0 | 0 | 0 | 0.462 | 0 | 0.049 | - | - |
| 358 | ARF4 | P18085 | 180 | 0.466 | 0 | 0 | 0 | 0 | 0.462 | 0 | 0.049 | - | - |
| 359 | DDOST | P39656 | 456 | 0.466 | 0 | 0 | 0 | 0.058 | 0.457 | 0 | 0 | - | - |
| 360 | NOLC1 | Q14978 | 699 | 0.466 | 0 | 0 | 0 | 0 | 0.458 | 0 | 0.056 | - | - |
| 361 | PSMD9 | O00233 | 223 | 0.466 | 0.042 | 0 | 0 | 0 | 0.457 | 0 | 0.056 | - | - |
| 362 | YTHDF2 | Q9Y5A9 | 579 | 0.466 | 0 | 0 | 0 | 0.046 | 0.457 | 0 | 0.053 | - | 56: MSDSY[LPSY]YSPSI |
| 363 | BSG | P35613 | 385 | 0.465 | 0 | 0 | 0 | 0 | 0.458 | 0 | 0.055 | - | - |
| 364 | STOML2 | Q9UJZ1 | 356 | 0.465 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.056 | - | - |
| 365 | SURF4 | O15260 | 269 | 0.465 | 0 | 0 | 0 | 0.047 | 0.458 | 0 | 0.049 | - | - |
| 366 | ATP2A2 | P16615 | 1042 | 0.464 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0.049 | - | - |
| 367 | BAG2 | O95816 | 211 | 0.464 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.054 | - | - |
| 368 | CCT2 | P78371 | 535 | 0.464 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.055 | - | - |
| 369 | IMMT | Q16891 | 758 | 0.464 | 0 | 0 | 0 | 0.054 | 0.457 | 0 | 0 | - | - |
| 370 | KHSRP | Q92945 | 711 | 0.464 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.055 | - | - |
| 371 | PRMT5 | O14744 | 637 | 0.464 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0 | - | - |
| 372 | PSMC6 | P62333 | 389 | 0.464 | 0 | 0 | 0 | 0 | 0.459 | 0 | 0.051 | - | - |
| 373 | PSMD1 | Q99460 | 953 | 0.464 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0 | - | - |
| 374 | RARS1 | P54136 | 660 | 0.464 | 0 | 0 | 0 | 0.054 | 0.457 | 0 | 0.042 | - | - |
| 375 | RPRD1B | Q9NQG5 | 326 | 0.464 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.054 | - | - |
| 376 | SLC1A5 | Q15758 | 541 | 0.464 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.055 | - | - |
| 377 | SMN1 | Q16637 | 294 | 0.464 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.055 | - | - |
| 378 | TBC1D15 | Q8TC07 | 691 | 0.464 | 0 | 0 | 0 | 0.055 | 0.457 | 0 | 0 | - | - |
| 379 | TIMM13 | Q9Y5L4 | 95 | 0.464 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.055 | - | - |
| 380 | ZG16B | Q96DA0 | 172 | 0.464 | 0 | 0 | 0 | 0.054 | 0.457 | 0 | 0 | - | - |
| 381 | CKAP4 | Q07065 | 602 | 0.463 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.052 | - | - |
| 382 | EIF3A | Q14152 | 1382 | 0.463 | 0 | 0 | 0 | 0 | 0.459 | 0 | 0.049 | - | - |
| 383 | HSPH1 | Q92598 | 858 | 0.463 | 0 | 0 | 0 | 0 | 0.459 | 0 | 0.049 | - | - |
| 384 | IQSEC1 | Q6DN90 | 963 | 0.463 | 0 | 0 | 0 | 0.052 | 0.457 | 0 | 0 | - | - |
| 385 | PPM1F | P49593 | 454 | 0.463 | 0 | 0 | 0 | 0.052 | 0.457 | 0 | 0 | - | - |
| 386 | TFRC | P02786 | 760 | 0.463 | 0 | 0 | 0 | 0 | 0.463 | 0 | 0 | - | - |
| 387 | TMEM171 | Q8WVE6 | 324 | 0.463 | 0 | 0 | 0 | 0 | 0.463 | 0 | 0.042 | 224: IFPPP[PPPY]FPESS; 251: LPNEN[PPSY]YSIFN; 301: LPSEL[PPRY]EEKEN | 224: IFPPP[PPPY]FPESS; 251: LPNEN[PPSY]YSIFN; 301: LPSEL[PPRY]EEKEN |
| 388 | TXNDC11 | Q6PKC3 | 985 | 0.463 | 0 | 0 | 0 | 0 | 0.459 | 0 | 0.049 | 248: SGSPQ[PPGY]LTFFT | 248: SGSPQ[PPGY]LTFFT |
| 389 | CLEC3A | O75596 | 197 | 0.462 | 0 | 0 | 0 | 0.072 | 0.067 | 0 | 0.429 | - | - |
| 390 | ENAH | Q8N8S7 | 591 | 0.462 | 0 | 0 | 0 | 0.05 | 0.457 | 0 | 0 | - | - |
| 391 | FKBP8 | Q14318 | 412 | 0.461 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.049 | - | - |
| 392 | SF3A3 | Q12874 | 501 | 0.461 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.049 | - | - |
| 393 | TRAPPC6A | O75865 | 159 | 0.461 | 0 | 0 | 0 | 0.071 | 0 | 0 | 0.444 | - | - |
| 394 | ZNF598 | Q86UK7 | 904 | 0.461 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.049 | - | - |
| 395 | CAPZA1 | P52907 | 286 | 0.46 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0 | - | - |
| 396 | CDKN2A | P42771 | 156 | 0.46 | 0 | 0 | 0 | 0.053 | 0.073 | 0.083 | 0.409 | - | - |
| 397 | CSTF2 | P33240 | 577 | 0.46 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0 | - | - |
| 398 | ESYT1 | Q9BSJ8 | 1104 | 0.46 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0 | - | - |
| 399 | IGF2BP2 | Q9Y6M1 | 599 | 0.46 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0 | - | - |
| 400 | NSF | P46459 | 744 | 0.46 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.048 | - | - |
| 401 | PDCD6IP | Q8WUM4 | 868 | 0.46 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.048 | 834: YNMPY[PPVY]HQSPG | 834: YNMPY[PPVY]HQSPG |
| 402 | SERPINB3 | P29508 | 390 | 0.46 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.047 | - | - |
| 403 | SLC25A1 | P53007 | 311 | 0.46 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0 | 61: DERSH[PPRY]RGIGD | 61: DERSH[PPRY]RGIGD |
| 404 | TMF1 | P82094 | 1093 | 0.46 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0 | - | - |
| 405 | UPF1 | Q92900 | 1129 | 0.46 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0 | 1005: MPPMP[PPGY]FGQAN | 1005: MPPMP[PPGY]FGQAN |
| 406 | ZC3HAV1 | Q7Z2W4 | 902 | 0.46 | 0 | 0 | 0 | 0.047 | 0.457 | 0 | 0 | - | - |
| 407 | A2ML1 | A8K2U0 | 1454 | 0.459 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.045 | - | 20: AIAEE[LPNY]LVTLP |
| 408 | DDX39B | Q13838 | 428 | 0.459 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.046 | - | - |
| 409 | SLC25A11 | Q02978 | 314 | 0.459 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.046 | - | - |
| 410 | SRPRB | Q9Y5M8 | 271 | 0.459 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.046 | - | - |
| 411 | YLPM1 | P49750 | 2146 | 0.459 | 0 | 0 | 0 | 0.046 | 0.457 | 0 | 0 | 171: PPPQP[PPSY]YPPTS | 171: PPPQP[PPSY]YPPTS |
| 412 | NTPCR | Q9BSD7 | 190 | 0.458 | 0 | 0 | 0 | 0 | 0.458 | 0 | 0 | - | - |
| 413 | PABPC3 | Q9H361 | 631 | 0.458 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.044 | - | - |
| 414 | PABPC4 | Q13310 | 644 | 0.458 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.044 | 420: QAQGR[PPYY]TPNQL | 420: QAQGR[PPYY]TPNQL |
| 415 | TMEM33 | P57088 | 247 | 0.458 | 0 | 0 | 0 | 0 | 0.458 | 0 | 0 | - | - |
| 416 | ABCE1 | P61221 | 599 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 417 | BABAM1 | Q9NWV8 | 329 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 206: NVQTI[PPPY]VVRTI | 206: NVQTI[PPPY]VVRTI |
| 418 | CACYBP | Q9HB71 | 228 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 419 | CATSPERE | Q5SY80 | 951 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 420 | CBWD1 | Q9BRT8 | 395 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 421 | CNP | P09543 | 421 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | 186: LEKDF[LPLY]FGWFL |
| 422 | COIL | P38432 | 576 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.042 | - | - |
| 423 | DVL3 | Q92997 | 716 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 659: GPPGV[PPLY]GPPML | 659: GPPGV[PPLY]GPPML |
| 424 | EDC4 | Q6P2E9 | 1401 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 425 | EMD | P50402 | 254 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 426 | FHL5 | Q5TD97 | 284 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 427 | GARS1 | P41250 | 739 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 428 | HNRNPA3 | P51991 | 378 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 429 | HNRNPCL1 | O60812 | 293 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 430 | HNRNPF | P52597 | 415 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 431 | HNRNPH3 | P31942 | 346 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 432 | HNRNPL | P14866 | 589 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 337: GYGPP[PPHY]EGRRM; 372: PPPPP[PPEY]GPHAD | 337: GYGPP[PPHY]EGRRM; 372: PPPPP[PPEY]GPHAD |
| 433 | HNRNPR | O43390 | 633 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 461: GGYGY[PPDY]YGYED | 461: GGYGY[PPDY]YGYED |
| 434 | IK | Q13123 | 557 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 435 | INPPL1 | O15357 | 1258 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 658: EEISF[PPTY]RYERG | 658: EEISF[PPTY]RYERG |
| 436 | LACRT | Q9GZZ8 | 138 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 437 | LCN1 | P31025 | 176 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 438 | LSM4 | Q9Y4Z0 | 139 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 439 | LZTS3 | O60299 | 673 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 132: GSDKA[PPQY]REPSH | 132: GSDKA[PPQY]REPSH; 227: NSLTS[LPTY]SSSYS |
| 440 | MAGED1 | Q9Y5V3 | 778 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 627: VPNSN[PPEY]EFLWG | 627: VPNSN[PPEY]EFLWG |
| 441 | MLEC | Q14165 | 292 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 442 | MPDZ | O75970 | 2070 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | 2012: SPHGD[LPIY]VKTVF |
| 443 | MTCH2 | Q9Y6C9 | 303 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 444 | NCLN | Q969V3 | 563 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 445 | NONO | Q15233 | 471 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | 155: LTVRN[LPQY]VSNEL |
| 446 | P4HA1 | P13674 | 534 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 447 | PRPF8 | Q6P2Q9 | 2335 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | 21: GPLAP[LPDY]MSEEK |
| 448 | PRRC2A | P48634 | 2157 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 262: PYLPF[PPPY]GPQGP; 831: PPVPP[PPPY]LASYP | 262: PYLPF[PPPY]GPQGP; 831: PPVPP[PPPY]LASYP |
| 449 | PTPN1 | P18031 | 435 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 450 | RAB13 | P51153 | 203 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.042 | - | - |
| 451 | RADX | Q6NSI4 | 855 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 90: DTVPK[PPLY]CYDVT | 90: DTVPK[PPLY]CYDVT; 769: IDVAF[LPMY]CPEDI |
| 452 | RBMX | P38159 | 391 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 301: PTRGP[PPSY]GGSSR | 301: PTRGP[PPSY]GGSSR |
| 453 | RO60 | P10155 | 538 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 454 | SAMHD1 | Q9Y3Z3 | 626 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 455 | SCAF4 | O95104 | 1147 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 456 | SCGB2A1 | O75556 | 95 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 457 | SEC22B | O75396 | 215 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 458 | SEC24C | P53992 | 1094 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 457: CINDV[PPQY]FQHLD | 457: CINDV[PPQY]FQHLD; 904: ECMKL[LPVY]LNCVL |
| 459 | SF3A2 | Q15428 | 464 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 460 | SF3B2 | Q13435 | 895 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 642: QRYGP[PPSY]PNLKI | 642: QRYGP[PPSY]PNLKI |
| 461 | SF3B6 | Q9Y3B4 | 125 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 462 | SMARCE1 | Q969G3 | 411 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 463 | SNRPD1 | P62314 | 119 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 464 | SNRPD2 | P62316 | 118 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 465 | SRSF3 | P84103 | 164 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 466 | SSR3 | Q9UNL2 | 185 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 467 | SSR4 | P51571 | 173 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 468 | STIL | Q15468 | 1287 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 508: CKVRQ[PPAY]KKGNP | 508: CKVRQ[PPAY]KKGNP; 594: IPTPP[LPSY]CSTNV |
| 469 | TRIP6 | Q15654 | 476 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | 128: YEPPP[PPAY]RTGSL | 128: YEPPP[PPAY]RTGSL |
| 470 | WDR77 | Q9BQA1 | 342 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0.042 | - | - |
| 471 | WDR91 | A4D1P6 | 747 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | 227: LVQHK[LPPY]VSNMD |
| 472 | XRN2 | Q9H0D6 | 950 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 473 | ZMAT5 | Q9UDW3 | 170 | 0.457 | 0 | 0 | 0 | 0 | 0.457 | 0 | 0 | - | - |
| 474 | ALDH2 | P05091 | 517 | 0.447 | 0.042 | 0 | 0 | 0 | 0.068 | 0.164 | 0.347 | - | - |
| 475 | LZTS1 | Q9Y250 | 596 | 0.445 | 0 | 0 | 0 | 0 | 0 | 0 | 0.445 | - | - |
| 476 | CCSER1 | Q9C0I3 | 900 | 0.444 | 0 | 0 | 0 | 0.067 | 0 | 0 | 0.429 | - | - |
| 477 | ANKRD6 | Q9Y2G4 | 727 | 0.442 | 0 | 0 | 0 | 0.077 | 0.394 | 0.083 | 0 | - | - |
| 478 | BCL9L | Q86UU0 | 1499 | 0.436 | 0 | 0 | 0 | 0 | 0.379 | 0 | 0.13 | 561: MVRGP[PPPY]HSKPG | 561: MVRGP[PPPY]HSKPG |
| 479 | IMMP2L | Q96T52 | 175 | 0.436 | 0 | 0 | 0 | 0.098 | 0 | 0 | 0.401 | - | - |
| 480 | RBFOX1 | Q9NWB1 | 397 | 0.434 | 0 | 0 | 0 | 0.072 | 0 | 0 | 0.416 | - | - |
| 481 | S100A14 | Q9HCY8 | 104 | 0.429 | 0 | 0 | 0 | 0 | 0 | 0 | 0.429 | - | - |
| 482 | FDXR | P22570 | 491 | 0.427 | 0 | 0 | 0 | 0.075 | 0 | 0.161 | 0.322 | - | - |
| 483 | CSMD1 | Q96PZ7 | 3564 | 0.422 | 0 | 0 | 0 | 0.063 | 0.067 | 0 | 0.392 | - | 172: IRYSC[LPGY]ILEGH |
| 484 | AFF2 | P51816 | 1311 | 0.415 | 0 | 0 | 0 | 0 | 0.076 | 0 | 0.393 | - | - |
| 485 | UBE2E2 | Q96LR5 | 201 | 0.415 | 0 | 0 | 0 | 0.123 | 0.07 | 0 | 0.341 | - | - |
| 486 | PACRG | Q96M98 | 296 | 0.413 | 0 | 0 | 0 | 0.095 | 0 | 0 | 0.379 | - | - |
| 487 | SLX4 | Q8IY92 | 1834 | 0.409 | 0 | 0 | 0 | 0.064 | 0 | 0 | 0.395 | - | - |
| 488 | C1S | P09871 | 688 | 0.404 | 0 | 0 | 0 | 0 | 0.065 | 0 | 0.389 | 159: YFCSC[PPEY]FLHDD | 159: YFCSC[PPEY]FLHDD |
| 489 | PTEN | P60484 | 403 | 0.402 | 0 | 0 | 0 | 0.091 | 0.068 | 0 | 0.351 | - | - |
| 490 | CDH13 | P55290 | 713 | 0.401 | 0 | 0 | 0 | 0.059 | 0 | 0 | 0.39 | - | - |
| 491 | LCAT | P04180 | 440 | 0.401 | 0 | 0 | 0 | 0 | 0 | 0 | 0.401 | - | - |

## 8. NOT DONE / not reachable

- NOT DONE: no independent confirmation of the chaperone/degradation classification against an external functional database (symbol-and-knowledge judgement only).
- NOT DONE: no check that STRING's evidence for any individual partner is real (STRING combined scores include text mining and database transfer; no primary literature was opened); no check of which partners are WW-domain-mediated binders of WWOX.
- NOT DONE: no domain-aware analysis (motif in disordered versus structured regions, conservation, accessibility); no analysis of partner paralog redundancy; no background matched on composition beyond the 10-bin length check.
- NOT DONE: `PP[LR]P` / `PPLP` group-II patterns (the brief says not needed). No other STRING release or other species queried. The STRING `get_string_ids` result was used only to fix the identifier; STRING `network` and enrichment endpoints were not used.
- NOT DONE: the 1000-sample distribution used n = 500 as specified, not the partner n; no resampling matched to the partner length distribution.
- Not reachable: none. No 403, challenge page, refusal by a safeguard or classifier, or other error occurred in the queries listed in section 10 (all HTTP 200). Nothing was retried.
- Not verified: that the STRING partner list is stable over time (it is release 12.5 as served on 2026-12-01); that the UniProt `STRING` cross-reference is complete for every entry (490/491 mapped by it; the other by exact gene symbol).

## 9. Caveats on interpretation

- A `PP.Y` match is a short pattern (about 6.4% of reviewed human proteins of length 150-2000 contain it). It is necessary-looking for WW-domain group I binding but neither sufficient nor validated as a contact here.
- STRING partners are a mixture of direct binders, complex co-members, co-purified proteins from affinity-purification mass spectrometry, database imports and text-mined associations; enrichment of a motif among them does not say the motif mediates any particular interaction.
- The enrichment is concentrated at the top of the list (fraction rises from 0.18 at >= 0.4 to 0.51 at >= 0.7 and 0.67 at >= 0.9), The 9 partners at >= 0.9 (table ranks 1-9) are DVL2, ERBB4, TP53, FAM189B, TFAP2C, TP73, FHIT, WBP2, MAPK8; six carry PP.Y (DVL2, ERBB4, FAM189B, TFAP2C, TP73, WBP2). Whether any of these are literature-established PPxY/WW contacts was not checked here.
- Several lower-scored partners are members of large families or complexes (heterogeneous nuclear ribonucleoproteins, cleavage/polyadenylation factors, proteasome ATPases, aldehyde dehydrogenases); family structure makes partners non-independent, so the exact-test p-values assume independence that the data do not have and are better read as effect-size indicators.
- Wilson intervals and p-values do not account for the above; the length check in 6b is the only confounder adjustment.

## 10. Queries and errors, verbatim from the fetch log (UTC time | HTTP status | URL | output | selected response headers)

```
2026-12-01T19:05:41Z | 200 | https://string-db.org/api/json/version | -> /home/desktop/.claude/jobs/a530b4d9/tmp/d1_raw/string_version.json (84 bytes) | Content-Type=text/json; charset=utf-8
2026-12-01T19:05:41Z | 200 | https://string-db.org/api/json/get_string_ids?identifiers=Q9NZC7&species=9606&limit=3 | -> /home/desktop/.claude/jobs/a530b4d9/tmp/d1_raw/string_resolve.json (643 bytes) | Content-Type=text/json; charset=utf-8
2026-12-01T19:05:49Z | 200 | https://string-db.org/api/json/interaction_partners?identifiers=9606.ENSP00000457230&species=9606&required_score=400&limit=10000 | -> /home/desktop/.claude/jobs/a530b4d9/tmp/d1_raw/string_partners_400.json (132625 bytes) | Content-Type=text/json; charset=utf-8
2026-12-01T19:05:49Z | 200 | https://string-db.org/api/json/interaction_partners?identifiers=9606.ENSP00000457230&species=9606&required_score=700&limit=10000 | -> /home/desktop/.claude/jobs/a530b4d9/tmp/d1_raw/string_partners_700.json (10000 bytes) | Content-Type=text/json; charset=utf-8
2026-12-01T19:05:50Z | 200 | https://string-db.org/api/json/interaction_partners?identifiers=9606.ENSP00000457230&species=9606&required_score=900&limit=10000 | -> /home/desktop/.claude/jobs/a530b4d9/tmp/d1_raw/string_partners_900.json (2433 bytes) | Content-Type=text/json; charset=utf-8
2026-12-01T19:06:13Z | 200 | https://rest.uniprot.org/uniprotkb/stream?query=%28reviewed%3Atrue%29+AND+%28organism_id%3A9606%29&format=tsv&fields=accession,id,gene_primary,gene_names,length,xref_string,sequence | -> /home/desktop/.claude/jobs/a530b4d9/tmp/d1_raw/uniprot_human_reviewed.tsv (12762002 bytes) | Content-Type=text/plain;format=tsv; X-UniProt-Release=2026_04; X-UniProt-Release-Date=04-November-2026
2026-12-01T19:06:20Z | 200 | https://rest.uniprot.org/uniprotkb/search?query=%28reviewed%3Atrue%29+AND+%28organism_id%3A9606%29&format=json&size=1&fields=accession | -> /home/desktop/.claude/jobs/a530b4d9/tmp/d1_raw/uniprot_count.json (141 bytes) | Content-Type=application/json; X-UniProt-Release=2026_04; Link=<https://rest.uniprot.org/uniprotkb/search?format=json&fields=accession&query=%28reviewed%3Atrue%29%20AND%20%28organism_id%3A9606%29&cursor=verqtw3fkc8gf6qw65oyqvktmhy77gvn061qwvw2vljqd9&size=1>; rel="next"; X-Total-Results=20429; X-UniProt-Release-Date=04-November-2026
```

Errors: none (every request returned HTTP 200). No request was repeated. User-Agent for all requests: `research-script/1.0`. No e-mail address, personal name or other identifying text was sent.
