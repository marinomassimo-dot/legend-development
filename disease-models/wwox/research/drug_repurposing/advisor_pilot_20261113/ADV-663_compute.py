#!/usr/bin/env python3
"""ADV-663: step 1 of PREREG_burial_discriminator_20261218 -- classify the six WWOX missense variants that carry
any protein-level measurement (plus P47R as the named phenotype comparator), with the classifier fixed in
ADV-663_classifier_definition.md.  Held inputs only; NumPy only; no network.
Run:  python3 -I ADV-663_compute.py     (writes nothing; prints the six-row table and the two falsifier verdicts)"""
import json, os, subprocess, sys, tempfile, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
AN = os.path.normpath(os.path.join(HERE, '../../../analysis'))
PDB = os.path.join(AN, 'data/WWOX_Q9NZC7_AlphaFold.pdb')
NEAR_A, BURIED, PARTIAL = 10.0, 0.10, 0.30             # fixed in the definition file before any value was computed
# variant, residue, measured protein-level result (census section 6.1) or the comparator's label
ROWS = [('P47T', 47, 'normal abundance, two matrices (Mallaret 2014; Hussain 2023)'),
        ('A141T', 141, 'reduced abundance, blood lysate (Ongen 2026)'),
        ('P282A', 282, 'no stability defect, transgene, positive control (Zhang 2025)'),
        ('G372R', 372, 'barely any signal, organoid (Steinberg 2021)'),
        ('Q230P', 230, 'not detected, patient fibroblasts (Johannsen 2018)'),
        ('P252A', 252, 'accelerated degradation, lysosome-rescued, transgene (Zhang 2025)'),
        ('P47R', 47, 'COMPARATOR ONLY: not one of the six; severe phenotype, never tested at protein level')]
def classify(rel, dist):
    if dist <= NEAR_A: return 'ACTIVE_NEAR'
    if rel < BURIED: return 'BURIED'
    if rel < PARTIAL: return 'PARTIAL'
    return 'EXPOSED_FAR'
out = os.path.join(tempfile.mkdtemp(), 'ctx.json')
subprocess.run([sys.executable, '-I', os.path.join(AN, 'scripts/residue_context.py'), '--pdb', PDB,
                '--resnums', ','.join(sorted({str(r[1]) for r in ROWS})), '--output', out], check=True, stdout=subprocess.DEVNULL)
ctx = {r['resnum']: r for r in json.load(open(out))}
print("structure sha256 prefix:", hashlib.sha256(open(PDB, 'rb').read()).hexdigest()[:12])
print(f"{'variant':7s} {'res':>4s} {'relSASA':>8s} {'dist_triad_A':>13s} {'class':12s} measured / label")
cls = {}
for v, n, m in ROWS:
    c = ctx[n]; cls[v] = classify(c['relSASA'], c['min_dist_catalytic_triad_A'])
    print(f"{v:7s} {n:>4d} {c['relSASA']:>8.3f} {c['min_dist_catalytic_triad_A']:>13.1f} {cls[v]:12s} {m}")
f1 = cls['P47T'] != cls['P47R']; f2 = cls['P47T'] != cls['Q230P']
print("\nfalsifier 1 (P47T and P47R in different classes):", "PASSES" if f1 else "TRIPS -- same residue, same class by construction")
print("falsifier 2 (P47T and Q230P in different classes):", "PASSES" if f2 else "TRIPS")
print("pre-registered verdict:", "NOT FALSIFIED: step 2 may run" if (f1 and f2) else "FALSIFIED: report the six rows and stop; no family count is derived")
# robustness of falsifier 2 to the two fixed cut-offs (no new classifier; a check only)
for d in (5.0, 8.0, 10.0, 12.0):
    for b in (0.10, 0.20):
        a = lambda rel, dist: ('ACTIVE_NEAR' if dist <= d else 'BURIED' if rel < b else 'PARTIAL' if rel < PARTIAL else 'EXPOSED_FAR')
        print(f"  cut-offs dist<={d:>4.1f}, burial<{b}: P47T {a(ctx[47]['relSASA'], ctx[47]['min_dist_catalytic_triad_A'])} vs Q230P {a(ctx[230]['relSASA'], ctx[230]['min_dist_catalytic_triad_A'])}")
