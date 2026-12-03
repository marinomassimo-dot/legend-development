# Blind recompute result (ADV-377)

Source: only the brief. Script: compute.py (stdlib, `python3 -I`). No amounts appear.

## Part A
A1 block/baseline: stim 40 = 0.4862; 50 = 0.4498; 100 = 0.4085. Washout/baseline: 40 = 1.5575; 50 = 1.3484; 100 = 1.3008.

A2 B=(1-r)/(1-R_c); grid R_c = 0.306, 0.336, 0.406, 0.476, 0.506.
| R_c | r=0.3 | r=0.5 | r=0.7 |
|---|---|---|---|
| 0.306 | 1.0086 (>1) | 0.7205 | 0.4323 |
| 0.336 | 1.0542 (>1) | 0.7530 | 0.4518 |
| 0.406 | 1.1785 (>1) | 0.8418 | 0.5051 |
| 0.476 | 1.3359 (>1) | 0.9542 | 0.5725 |
| 0.506 | 1.4170 (>1) | 1.0121 (>1) | 0.6073 |

A3 r=1-B(1-R_c):
| R_c | B=0.25 | 0.5 | 0.75 | 1.0 |
|---|---|---|---|---|
| 0.306 | 0.8265 | 0.6530 | 0.4795 | 0.3060 |
| 0.336 | 0.8340 | 0.6680 | 0.5020 | 0.3360 |
| 0.406 | 0.8515 | 0.7030 | 0.5545 | 0.4060 |
| 0.476 | 0.8690 | 0.7380 | 0.6070 | 0.4760 |
| 0.506 | 0.8765 | 0.7530 | 0.6295 | 0.5060 |

A4 f = 0.114/0.458 = 0.2489. r_fc: r=0.3 -> 0.0680; 0.5 -> 0.3343; 0.7 -> 0.6006; 0.406 -> 0.2092.

## Part B
Yield/animal = 1.75; burst fraction = 0.8571. KO slices per arm-level = ceil(n/0.8571).

B1 (22 arm-levels):
| n | KO slices/arm-level | KO slices, 22 levels | animals | slices per animal if every animal ran every level | multiple of yield |
|---|---|---|---|---|---|
| 11 | 13 | 286 | 164 | 22 | 12.57 |
| 22 | 26 | 572 | 327 | 22 | 12.57 |
| 4 | 5 | 110 | 63 | 22 | 12.57 |

B2 staged (KO slices / animals; stages of 5, 6, 4 arm-levels):
- n=11: 65/38, 78/45, 52/30; total 195 slices, 112 animals (from total; summing stage animals gives 113).
- n=22: 130/75, 156/90, 104/60; total 390 slices, 223 animals (sum of stages 225).
- n=4: 25/15, 30/18, 20/12 (no total asked; 75 slices, 43 animals from total).

B3 stage 1 variant (middle level at n, other four at 4 -> 13 or 26 plus 4x5=20): n=11: 33 KO slices, 19 animals; n=22: 46 KO slices, 27 animals.

B4: 5 windows x 22 to 61 min = 110 to 305 minutes.

B5: per compound own-SD 57 slices; largest-SD 99 slices. Two compounds: own-SD 114 slices, 66 animals; largest-SD 198 slices, 114 animals. At 2 to 3 cells per type per animal, 3 types, 2 compounds: 12 to 18 slice-exposures per animal = 6.86 to 10.29 times the yield per animal.

## Ambiguities and readings
1. B1 "slices each animal would have to supply": I read it as one slice per arm-level per animal, so animals = KO slices per arm-level (13/26/5) and each supplies 22 slices (12.57 x yield). The alternative (total slices / animals from the yield-based count) is 1.74 to 1.75 (about 1.0 x yield), printed in compute.py.
2. Animals in B1/B2 computed as ceil(slices/1.75) from the slice totals; stage-animal sums differ from the total-based animals by 1 to 2 (ceiling effects). Both given.
3. B3 "other four arm-levels at 4": read as 4 bursting slices each (5 KO slices each after ceiling), not 4 KO slices.
4. R_c grid +/- values applied as additive offsets, as printed; bar type unstated.
5. B5 "one within-cell measurement per slice": cells needed = slices needed.
