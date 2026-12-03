"""ADV-403: point cells of the spec T5, computed with the producer simulator (g3_rate_ratio_sim.py) for comparison with the blind recompute.
Run: python3 -I t5_cells_for_comparison.py   (from receipts/; 200,000 draws)"""
import importlib.util
spec = importlib.util.spec_from_file_location("g", "g3_rate_ratio_sim.py"); g = importlib.util.module_from_spec(spec); spec.loader.exec_module(g)
def cell(n, s, r, E, tau, rho, rule):
    K, med = g.simulate(n, s, r, E, tau, rho, 200000, 99)
    return g.claims(n, K, med)[0][rule].mean()
for rho in (0.0, 0.5):
    for s, r in ((0.05, 1.0), (0.05, 0.5), (0.30, 1.0)):
        print(f"(i) R3 n24 E50 tau.25 rho {rho} ({s}, {r}) {cell(24, s, r, 50, .25, rho, 'R3'):.3f}")
for s, r in ((0.05, 0.5), (0.30, 1.0), (0.05, 1.0)):
    print(f"(ii) R2 n24 E50 tau.25 rho 0 ({s}, {r}) {cell(24, s, r, 50, .25, 0.0, 'R2'):.3f}")
for rho in (0.0, 0.5):
    for s, r in ((0.40, 1.0), (0.05, 0.5)):
        print(f"(iii) R1 n30 E20 tau.5 rho {rho} ({s}, {r}) {cell(30, s, r, 20, .5, rho, 'R1'):.3f}")
