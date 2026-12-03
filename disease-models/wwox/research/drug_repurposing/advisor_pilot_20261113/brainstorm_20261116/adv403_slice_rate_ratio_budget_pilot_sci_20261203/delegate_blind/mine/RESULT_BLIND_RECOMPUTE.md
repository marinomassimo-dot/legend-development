# Blind recompute results (own code: mine/compute.py; raw output mine/out.txt)
Monte Carlo: 200,000 draws per cell, numpy default_rng seed 20261203 (one stream, sequential cells).

T1a P(K<=floor(0.1n)): q=0.05: n10 0.914, n19 0.755, n20 0.925, n29 0.825, n30 0.939, n100 0.989
 q=0.10: n10 0.736, n19 0.420, n20 0.677, n29 0.435, n30 0.647, n100 0.583
T1b smallest n (>=0.80 for all n..n+59): q=0.05 -> 20; q=0.10 -> none
T1c max over n=10..399 at q=0.10: 0.736 (n=10)
T1d silent share 0.40, K>=ceil(0.3n): 22
T2a v (rows mu; SD 0.04 / 0.087 / 0.12): 0.805: 0.009/0.137/0.214; 0.890: 0.401/0.454/0.467; 0.940: 0.841/0.677/0.631; 0.970: 0.960/0.789/0.720
T2b mu for v=0.80: SD0.04 0.9337; SD0.087 0.9732; SD0.12 1.0010
T3a k=9, s=6; P(>=6|0.30)=0.025; P(>=6|0.75)=0.834; v=0.18 0.002; v=0.45 0.166; v=0.68 0.683
T3b (REACH / NOT / UNDEC / mean slices): v0.18 0.002/0.994/0.003/3.08; v0.45 0.158/0.718/0.124/6.06; v0.68 0.678/0.214/0.108/6.85; v0.75 0.829/0.113/0.058/6.38
T4a n: SD8 -> 6; SD12 -> 12; SD15.4 -> 18
T4b max SD (D=15, 18 cells): rho0 (DE1, neff18) 15.63; rho0.2 (DE1.4, neff12.86) 13.06; rho0.5 (DE2, neff9) 10.73
T5i Rule A n24 E50 tau.25: rho0: (0.05,1.0) 0.884; (0.05,0.5) 0.002; (0.30,1.0) 0.012. rho0.5: 0.852; 0.003; 0.029
T5ii Rule B rho0: (0.05,0.5) 0.884; (0.30,1.0) 0.000; (0.05,1.0) 0.000
T5iii Rule C n30 E20 tau.5: rho0: (0.40,1.0) 0.554; (0.05,0.5) 0.000. rho0.5: 0.498; 0.000
T5iv smallest n on grid: 20 (n=18: 0.774 fails; n=20..40 all pass; P(met|0.05,1.0) at n=10..18 falls 0.914..0.774 then resets at 20)
T6 slices to cut: A1 11, A2 11, A3 43; total 65; animals 38
 rig hours W=22: without extra 47.67, with extra window on A3 63.43; W=61: 132.17 / 175.88
 per arm W=22: A1 8.07, A2 8.07, A3 31.53 (47.30 with extra); W=61: 22.37, 22.37, 87.43 (131.15)
