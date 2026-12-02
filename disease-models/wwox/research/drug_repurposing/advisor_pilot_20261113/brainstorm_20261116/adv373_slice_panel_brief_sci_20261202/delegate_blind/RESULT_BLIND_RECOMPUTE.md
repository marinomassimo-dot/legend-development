# Blind recompute (ADV-373), produced by compute.py (python3 -I, stdlib only)

## Table A
|r|N|baseline events N/(2-r)|min @2.29/min|min @0.84/min|
|-|-|-|-|-|
|0.25|405|231.4|101.1|275.5|
|0.5|77|51.3|22.4|61.1|
|0.75|23|18.4|8.0|21.9|
|0.9|12|10.9|4.8|13.0|

## Table B (smallest n; rows q0, columns q)
|q0|q=0.40|q=0.50|q=0.60|
|-|-|-|-|
|0.05|22|8|4|
|0.10|22|11|11|

## Table C
SDs: PV = 7.937, SST = 15.432, Mierau = 21.246 (SE of difference 8.673)
|SD|delta 10|delta 15|delta 20|
|-|-|-|-|
|PV|11|6|4|
|SST|39|18|11|
|Mierau|72|33|19|

## Table D (slices per arm)
|SD|delta 0.10|delta 0.15|delta 0.20|
|-|-|-|-|
|0.07*sqrt6 = 0.1715|48|22|13|
|0.10*sqrt6 = 0.2449|96|43|25|
|0.07|9|5|3|
|0.10|17|8|5|

## Assumptions
- z_0.975 = 1.95996, z_0.80 = 0.84162 in C/D; Mierau SE uses 1.96 as printed. Rounded up (ceil).
- A: rejection region is X <= k, k the largest with 2*P(X<=k|N,0.5) <= 0.05 (none if no k qualifies, power 0 then). Power = P(X<=k | N, p). "Smallest N" searched from N=1; the condition is power >= 0.80 for all of N..N+20.
- A: expected baseline events = N/(2-r) as stated; minutes = events / rate.
- B: search from n=1; condition checked for n..n+9; P(X>=c) exact binomial, c = ceil(0.30 n).
- No numerical-precision issues noticed (lgamma-based pmf in A, exact combinatorics in B).

I did not read the repository.

## Ambiguity
Minor: A's "the smallest N from which power >= 0.80 for every N up to N+20" was read as N..N+20 inclusive; B's "n up to n+9" likewise. Table D's SD columns (i) and (ii) are reported as four rows. Otherwise none.
