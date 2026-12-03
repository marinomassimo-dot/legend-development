# Blind recompute result (counts only)

All proportions: k/n = value [exact two-sided Clopper-Pearson 95%].

## 1 Totals
- Rows 19; counted Y = 12, L = 7. Primary cells 12; primary papers 10 (A-J).
- Species, primary: mouse 11, rat 1. All rows: mouse 18, rat 1.
- Tier L added: 19 cells, 15 papers (A-J plus K, M, N, O, P).

## 2 Primary shares (12 cells)
Outcome counts are deficit/none/opposite/mixed/altered-other. D = direction denominator.

| Group | cells | outcomes | D | direction lower | direction upper | any-difference |
|---|---|---|---|---|---|---|
| all | 12 | 4/4/0/1/3 | 9 | 4/9 = 0.444 [0.137, 0.788] | 5/9 = 0.556 [0.212, 0.863] | 7/12 = 0.583 [0.277, 0.848] |
| class neuronal | 6 | 3/1/0/1/1 | 5 | 3/5 = 0.600 [0.147, 0.947] | 4/5 = 0.800 [0.284, 0.995] | 4/6 = 0.667 [0.223, 0.957] |
| class interneuron | 1 | 1/0/0/0/0 | 1 | 1/1 = 1.000 [0.025, 1.000] | 1/1 = 1.000 [0.025, 1.000] | 1/1 = 1.000 [0.025, 1.000] |
| class oligo | 2 | 0/2/0/0/0 | 2 | 0/2 = 0.000 [0.000, 0.842] | 0/2 = 0.000 [0.000, 0.842] | 0/2 = 0.000 [0.000, 0.842] |
| class astro | 2 | 0/1/0/0/1 | 1 | 0/1 = 0.000 [0.000, 0.975] | 0/1 = 0.000 [0.000, 0.975] | 1/2 = 0.500 [0.013, 0.987] |
| class metabolic | 0 | none | 0 | n/a | n/a | n/a |
| class signalling | 1 | 0/0/0/0/1 | 0 | n/a | n/a | 1/1 = 1.000 [0.025, 1.000] |
| stratum N | 2 | 1/0/0/0/1 | 1 | 1/1 = 1.000 [0.025, 1.000] | 1/1 = 1.000 [0.025, 1.000] | 2/2 = 1.000 [0.158, 1.000] |
| stratum G | 10 | 3/4/0/1/2 | 8 | 3/8 = 0.375 [0.085, 0.755] | 4/8 = 0.500 [0.157, 0.843] | 5/10 = 0.500 [0.187, 0.813] |
| depth abstract | 7 | 3/2/0/0/2 | 5 | 3/5 = 0.600 [0.147, 0.947] | 3/5 = 0.600 [0.147, 0.947] | 5/7 = 0.714 [0.290, 0.963] |
| depth body | 5 | 1/2/0/1/1 | 4 | 1/4 = 0.250 [0.006, 0.806] | 2/4 = 0.500 [0.068, 0.932] | 2/5 = 0.400 [0.053, 0.853] |
| autonomy A | 5 | 3/1/0/0/1 | 4 | 3/4 = 0.750 [0.194, 0.994] | 3/4 = 0.750 [0.194, 0.994] | 4/5 = 0.800 [0.284, 0.995] |
| autonomy X | 5 | 1/3/0/1/0 | 5 | 1/5 = 0.200 [0.005, 0.716] | 2/5 = 0.400 [0.053, 0.853] | 1/5 = 0.200 [0.005, 0.716] |
| autonomy U | 2 | 0/0/0/0/2 | 0 | n/a | n/a | 2/2 = 1.000 [0.158, 1.000] |
| tier P1 | 2 | 1/0/0/0/1 | 1 | 1/1 = 1.000 [0.025, 1.000] | 1/1 = 1.000 [0.025, 1.000] | 2/2 = 1.000 [0.158, 1.000] |
| tier P2 | 10 | 3/4/0/1/2 | 8 | 3/8 = 0.375 [0.085, 0.755] | 4/8 = 0.500 [0.157, 0.843] | 5/10 = 0.500 [0.187, 0.813] |

## 3 PUP
- PUP-int primary: 1 cell (deficit 1); direction lower 1/1 = 1.000 [0.025, 1.000]; upper 1/1 = 1.000 [0.025, 1.000]; any-difference 1/1 = 1.000 [0.025, 1.000].
- PUP-int with tier L added: 3 cells (deficit 3); direction lower 3/3 = 1.000 [0.292, 1.000]; upper 3/3 = 1.000 [0.292, 1.000]; any-difference 3/3 = 1.000 [0.292, 1.000].
- Primary cells with other labels: PUP-oligo 0, PUP-sig 0, PUP-sterol 0.

## 4 Sensitivities
| Set | cells | outcomes D/N/O/M/A | D | direction lower | direction upper | any-difference |
|---|---|---|---|---|---|---|
| primary + tier L | 19 | 7/5/0/1/6 | 13 | 7/13 = 0.538 [0.251, 0.808] | 8/13 = 0.615 [0.316, 0.861] | 13/19 = 0.684 [0.434, 0.874] |
| primary, flagged = Y removed | 5 | 2/1/0/0/2 | 3 | 2/3 = 0.667 [0.094, 0.992] | 2/3 = 0.667 [0.094, 0.992] | 4/5 = 0.800 [0.284, 0.995] |
| primary tier P1 only | 2 | 1/0/0/0/1 | 1 | 1/1 = 1.000 [0.025, 1.000] | 1/1 = 1.000 [0.025, 1.000] | 2/2 = 1.000 [0.158, 1.000] |
| tier-L rows alone | 7 | 3/1/0/0/3 | 4 | 3/4 = 0.750 [0.194, 0.994] | 3/4 = 0.750 [0.194, 0.994] | 6/7 = 0.857 [0.421, 0.996] |

## 5 Paper-level check (primary cells, 11 (paper, class) cells)
Only pair with more than one cell: (F, oligo) = none, none -> none. No ties arose. All others are single cells.
- Outcomes: deficit 4, none 3, opposite 0, mixed 1, altered-other 3.
- D = 8; direction lower 4/8 = 0.500 [0.157, 0.843]; upper 5/8 = 0.625 [0.245, 0.915]; any-difference 7/11 = 0.636 [0.308, 0.891].

## 6 Reporting (primary cells)
- unit_stated = Y: 3; blind_stated = Y: 3; both: 3; tier P2: 10.
- Numeric gap_days among primary cells: [2, 7]; number at most 3: 1.

## 7 Mapping check
- s for q = 0.30, 0.35, 0.25, 0.25: 0.588, 0.691, 0.485, 0.485 (0.5876, 0.6907, 0.4845, 0.4845).
- Any-of-four by independence: 1 - 0.70 x 0.65 x 0.75 x 0.75 = 0.744 (0.74406).
- 0.50 / 0.74406 = 0.672.

## Method and flags
- Computed by script (blind_calc.py in this folder, Python standard library only; Clopper-Pearson by bisection on the exact binomial tail): everything in sections 1 to 7 above. Nothing by hand except reading the table.
- Table observations, no interpretation: the Clopper-Pearson interval for k = n or k = 0 is the one-sided exact limit at 0.025 per tail, as is standard. Rows R07 and R08 share paper F with different species (rat, mouse), so they were pooled in one (paper, class) cell as the brief states. The brief says 19 rows and the table has 19. gap_days of the L rows were not used for primary reporting. No row seemed ambiguous otherwise.
