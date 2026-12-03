# ADV-382 blind recompute

## Table A (Mg=1.3)

| V mV | B | fold over B(-73.62) | fold over B(-79.25) |
|---|---|---|---|
| -79.25 | 0.01978 | 0.7112 | 1.0000 |
| -75.51 | 0.02481 | 0.8922 | 1.2545 |
| -73.62 | 0.02781 | 1.0000 | 1.4061 |
| -60 | 0.06240 | 2.2439 | 3.1552 |
| -50 | 0.11009 | 3.9591 | 5.5669 |
| -40 | 0.18697 | 6.7238 | 9.4544 |
| -30 | 0.29948 | 10.7695 | 15.1432 |

| Mg | B(-73.62)/B(-79.25) | B(-50)/B(-73.62) | B(-40)/B(-73.62) |
|---|---|---|---|
| 1.0 | 1.4028 | 3.8644 | 6.4198 |
| 2.0 | 1.4101 | 4.0776 | 7.1246 |

## Table B (SD = 8.7207)

| h | n exact t | t at n | n normal |
|---|---|---|---|
| 3 | 35 | 2.0322 | 33 |
| 5 | 15 | 2.1448 | 12 |
| 10 | 6 | 2.5706 | 3 |

## Table C main (reject E1): smallest n; rows q1, cols q2

| q1\q2 | 0.00 | 0.10 | 0.20 |
|---|---|---|---|
| 0.6 | 21 | 21 | 21 |
| 0.7 | 9 | 9 | 9 |
| 0.8 | 6 | 6 | 6 |

## Table C mirror (reject E2): smallest n; rows q1, cols q2

| q1\q2 | 0.00 | 0.10 | 0.20 |
|---|---|---|---|
| 0.6 | 6 | 6 | 13 |
| 0.7 | 4 | 5 | 13 |
| 0.8 | 1 | 5 | 13 |

## Table D

| nb | slices/arm | arms | total slices | animals (1.75/animal) | animals (1 slice per arm per animal) |
|---|---|---|---|---|---|
| 9 | 11 | 3 | 33 | 19 | 11 |
| 9 | 11 | 4 | 44 | 26 | 11 |
| 9 | 11 | 5 | 55 | 32 | 11 |
| 9 | 11 | 7 | 77 | 44 | 11 |
| 9 | 11 | 9 | 99 | 57 | 11 |
| 13 | 16 | 3 | 48 | 28 | 16 |
| 13 | 16 | 4 | 64 | 37 | 16 |
| 13 | 16 | 5 | 80 | 46 | 16 |
| 13 | 16 | 7 | 112 | 64 | 16 |
| 13 | 16 | 9 | 144 | 83 | 16 |

## Assumptions
- Table B: SD=3.9*sqrt(5); t quantile via regularized incomplete beta + bisection (checked t(0.975,4)=2.7764); n starts at 2.
- Table C: floor(0.40 n) computed in integers as (4n)//10; n searched 1..400 (+9 window); None = not found. q2=0 gives P(k<=f)=1.
- Table D: exact fractions for ceilings.

I did not read the repository.
