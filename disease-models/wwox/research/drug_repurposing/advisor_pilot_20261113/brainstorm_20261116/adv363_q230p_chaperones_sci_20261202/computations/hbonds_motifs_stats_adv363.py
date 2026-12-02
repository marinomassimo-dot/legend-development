#!/usr/bin/env python3
"""ADV-363: (1) Kabsch-Sander backbone hydrogen-bond energies around Gln230 and the helix 220-250 on the held AlphaFold model;
(2) side-chain polar contacts of Gln230; (3) KFERQ-type pentapeptide scan under the strict canonical rule;
(4) exact Mann-Whitney check of the report's U = 48 with n = 8 and 6; (5) fold arithmetic of the report's insult-score table.
Usage: python3 -I hbonds_motifs_stats_adv363.py <WWOX AlphaFold pdb> <out.json>
"""
import itertools
import json
import math
import sys

import numpy as np

atoms = {}
for line in open(sys.argv[1]):
    if line.startswith('ATOM'):
        r = int(line[22:26])
        atoms.setdefault(r, {})[line[12:16].strip()] = np.array([float(line[30:38]), float(line[38:46]), float(line[46:54])])
        atoms[r]['_name'] = line[17:20]
three = {'ALA': 'A', 'ARG': 'R', 'ASN': 'N', 'ASP': 'D', 'CYS': 'C', 'GLN': 'Q', 'GLU': 'E', 'GLY': 'G', 'HIS': 'H', 'ILE': 'I',
         'LEU': 'L', 'LYS': 'K', 'MET': 'M', 'PHE': 'F', 'PRO': 'P', 'SER': 'S', 'THR': 'T', 'TRP': 'W', 'TYR': 'Y', 'VAL': 'V'}
seq = ''.join(three[atoms[r]['_name']] for r in sorted(atoms))
res = sorted(atoms)
out = {}


def hpos(i):
    """amide H from the previous residue's C=O direction (DSSP convention); None for Pro and residue 1."""
    if i - 1 not in atoms or atoms[i]['_name'] == 'PRO':
        return None
    v = atoms[i - 1]['C'] - atoms[i - 1]['O']
    return atoms[i]['N'] + v / np.linalg.norm(v)


def ks(i, j):
    """energy (kcal/mol) of N-H(i) -> O=C(j)"""
    H = hpos(i)
    if H is None or abs(i - j) < 2:
        return None
    N, C, O = atoms[i]['N'], atoms[j]['C'], atoms[j]['O']
    rON, rCH, rOH, rCN = (np.linalg.norm(O - N), np.linalg.norm(C - H), np.linalg.norm(O - H), np.linalg.norm(C - N))
    return float(0.084 * 332 * (1 / rON + 1 / rCH - 1 / rOH - 1 / rCN))


# (1) Gln230 backbone
out['NH230_to_CO'] = {j: round(ks(230, j), 2) for j in range(222, 228)}
out['CO230_from_NH'] = {i: round(ks(i, 230), 2) for i in range(232, 238)}
# helix map: i -> i+4 bonds below -0.5 kcal/mol in 215-255 (acceptor j = i-4 for donor i)
helix = {}
for i in range(215, 256):
    e4 = ks(i, i - 4)
    e5 = ks(i, i - 5)
    e3 = ks(i, i - 3)
    helix[i] = {'i-3': None if e3 is None else round(e3, 2), 'i-4': None if e4 is None else round(e4, 2), 'i-5': None if e5 is None else round(e5, 2)}
out['donor_i_to_acceptor_i-3/4/5_215_255'] = helix
runs = []
cur = []
for i in range(215, 256):
    e4 = helix[i]['i-4']
    if e4 is not None and e4 < -0.5:
        cur.append(i)
    elif cur:
        runs.append((cur[0] - 4, cur[-1])); cur = []
if cur:
    runs.append((cur[0] - 4, cur[-1]))
out['alpha_helical_i-i+4_runs_(first_acceptor,last_donor)'] = runs
out['residues_226_to_240'] = seq[225:240]

# (2) Gln230 side chain polar neighbours
q = atoms[230]
rows = []
for atom in ('NE2', 'OE1'):
    for r in res:
        if abs(r - 230) < 1:
            continue
        for name, xyz in atoms[r].items():
            if name.startswith('_') or name[0] not in 'NO':
                continue
            d = float(np.linalg.norm(xyz - q[atom]))
            if d < 3.7:
                rows.append((atom, r, atoms[r]['_name'], name, round(d, 2)))
out['gln230_sidechain_polar_neighbours_under_3.7'] = sorted(rows, key=lambda x: x[4])

# (3) KFERQ-type scan, strict canonical rule: Q at an end; the other four = 1 acidic (D/E) + (1 basic K/R and 2 hydrophobic FILV) or (2 basic and 1 hydrophobic)
hits = []
for s in range(len(seq) - 4):
    w = seq[s:s + 5]
    if not (w[0] == 'Q' or w[4] == 'Q'):
        continue
    inner = w[1:] if w[0] == 'Q' else w[:4]
    ac = sum(c in 'DE' for c in inner)
    ba = sum(c in 'KR' for c in inner)
    hy = sum(c in 'FILV' for c in inner)
    if ac == 1 and ((ba == 1 and hy == 2) or (ba == 2 and hy == 1)) and ac + ba + hy == 4:
        hits.append((s + 1, s + 5, w))
out['KFERQ_strict_hits_full_length_1_414'] = hits
out['KFERQ_strict_hits_in_SDR_120_414'] = [h for h in hits if h[0] >= 120]
# relaxed variant: Q may be replaced at the flank by N (extended description of CMA motifs); report separately
rel = []
for s in range(len(seq) - 4):
    w = seq[s:s + 5]
    if not (w[0] in 'QN' or w[4] in 'QN'):
        continue
    inner = w[1:] if w[0] in 'QN' else w[:4]
    ac = sum(c in 'DE' for c in inner)
    ba = sum(c in 'KR' for c in inner)
    hy = sum(c in 'FILV' for c in inner)
    if ac == 1 and ((ba == 1 and hy == 2) or (ba == 2 and hy == 1)) and ac + ba + hy == 4:
        rel.append((s + 1, s + 5, w))
out['KFERQ_relaxed_Q_or_N_flank_hits'] = rel
out['sequence_187_191'] = seq[186:191]
# shuffle control: how often does a random permutation of this sequence give at least as many strict hits
import random
random.seed(363)
cnt = []
L = list(seq)
for _ in range(2000):
    random.shuffle(L)
    s2 = ''.join(L)
    n = 0
    for s in range(len(s2) - 4):
        w = s2[s:s + 5]
        if not (w[0] == 'Q' or w[4] == 'Q'):
            continue
        inner = w[1:] if w[0] == 'Q' else w[:4]
        ac = sum(c in 'DE' for c in inner); ba = sum(c in 'KR' for c in inner); hy = sum(c in 'FILV' for c in inner)
        if ac == 1 and ((ba == 1 and hy == 2) or (ba == 2 and hy == 1)) and ac + ba + hy == 4:
            n += 1
    cnt.append(n)
out['shuffle_2000_strict_hit_count_distribution'] = {str(k): cnt.count(k) for k in sorted(set(cnt))}
out['shuffle_mean_hits'] = float(np.mean(cnt))

# (4) Mann-Whitney: complete separation
n1, n2 = 8, 6
U = n1 * n2
p_exact_two_sided = 2 / math.comb(n1 + n2, n1)
out['mann_whitney_complete_separation_n8_n6'] = {'U': U, 'exact_two_sided_p': p_exact_two_sided, 'exact_one_sided_p': 1 / math.comb(14, 8)}
# normal approximation without continuity correction (what a default asymptotic call returns)
mu = n1 * n2 / 2
sd = math.sqrt(n1 * n2 * (n1 + n2 + 1) / 12)
z = (U - mu) / sd
out['mann_whitney_normal_approx'] = {'z': round(z, 3), 'two_sided_p_no_continuity': math.erfc(abs(z) / math.sqrt(2)),
                                    'two_sided_p_with_continuity': math.erfc((abs(U - mu) - 0.5) / sd / math.sqrt(2))}

# (5) fold arithmetic
ins = {'A300S': .01, 'P47T': .04, 'V388M': .30, 'R158Q': .32, 'R252W': .53, 'P281L': .63, 'Y414C': .75, 'A309V': 1.15, 'G137E': 2.59, 'Q230P': 3.87}
resp = [ins[k] for k in ('A300S', 'V388M', 'Y414C', 'A309V')]
sev = [ins[k] for k in ('R158Q', 'R252W', 'P281L')]
out['fold_arithmetic'] = {'Q230P/max_PAH': round(3.87 / 1.15, 2), 'Q230P/median_responsive': round(3.87 / float(np.median(resp)), 2),
                           'median_responsive': float(np.median(resp)), 'median_severe': float(np.median(sev)),
                           'Q230P/P47T': round(3.87 / .04, 1), 'G137E/P47T': round(2.59 / .04, 1)}
# if R158Q is moved to the responsive class (it is reported BH4-responsive in some cohorts; to be checked against delegate D1)
resp2 = resp + [ins['R158Q']]
sev2 = [ins['R252W'], ins['P281L']]
out['fold_arithmetic_if_R158Q_responsive'] = {'median_responsive': float(np.median(resp2)), 'median_severe': float(np.median(sev2)), 'n': [len(resp2), len(sev2)]}
# exact permutation test of the PAH class label for the 7 variants, difference of medians (responsive minus severe)
vals = [ins[k] for k in ('A300S', 'V388M', 'Y414C', 'A309V', 'R158Q', 'R252W', 'P281L')]
obs = float(np.median(vals[:4]) - np.median(vals[4:]))
diffs = []
for comb in itertools.combinations(range(7), 4):
    a = [vals[i] for i in comb]; b = [vals[i] for i in range(7) if i not in comb]
    diffs.append(float(np.median(a) - np.median(b)))
out['PAH_class_permutation'] = {'observed_median_diff': obs, 'n_labelings': len(diffs), 'two_sided_p': sum(abs(d) >= abs(obs) - 1e-12 for d in diffs) / len(diffs)}

json.dump(out, open(sys.argv[2], 'w'), indent=1, default=str)
for k, v in out.items():
    s = json.dumps(v, default=str)
    print(k, ':', s if len(s) < 700 else s[:700] + '...')
