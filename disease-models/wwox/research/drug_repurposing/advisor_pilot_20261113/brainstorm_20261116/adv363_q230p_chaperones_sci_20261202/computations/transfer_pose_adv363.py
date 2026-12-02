#!/usr/bin/env python3
"""ADV-363: my own transfer of the NADP of PDB 1FDT chain A onto the held WWOX AlphaFold model, under three anchor sets,
then distances from each cofactor moiety to Gln230, to the GSK-3beta docking helix 388-407, to the platform residues
(Phe229, Leu234, Phe237) and to the catalytic Tyr293/Lys297. A SECOND CONSTRUCTION: it tests how sensitive the report's
numbers are to the anchor choice; it does not establish that the transferred pose is true.

Usage: python3 -I transfer_pose_adv363.py <WWOX AlphaFold pdb> <1FDT.pdb> <out.json>
Held AlphaFold file: disease-models/wwox/analysis/data/WWOX_Q9NZC7_AlphaFold.pdb. 1FDT is untrusted data, parsed as text.
Anchors (1FDT -> WWOX): Gly-rich motif G9..G15 -> G131..G137 is offset +122 (GxxxGxG: G9 C S S G13 I G15 -> G131 A N S G135 I G137);
YxxxK Y155..K159 -> Y293..K297 (offset +138); S142 -> S281; N114 -> N210 (the report's tetrad Asn210/Ser281/Tyr293/Lys297).
"""
import json
import sys

import numpy as np

af_path, pdb_path, out_path = sys.argv[1:4]


def parse(path, chain=None, het=False):
    atoms = []
    for line in open(path):
        rec = line[:6].strip()
        if rec == 'ATOM' or (het and rec == 'HETATM'):
            if chain and line[21] != chain:
                continue
            atoms.append((rec, line[12:16].strip(), line[17:20].strip(), int(line[22:26]),
                          np.array([float(line[30:38]), float(line[38:46]), float(line[46:54])]), line[76:78].strip()))
    return atoms


af = parse(af_path)
hsd = parse(pdb_path, 'A')
nadp = [a for a in parse(pdb_path, 'A', het=True) if a[0] == 'HETATM' and a[2] == 'NAP']
est = [a for a in parse(pdb_path, 'A', het=True) if a[0] == 'HETATM' and a[2] == 'EST']


def ca(atoms):
    return {a[3]: a[4] for a in atoms if a[1] == 'CA' and a[0] == 'ATOM'}


ca_af, ca_hsd = ca(af), ca(hsd)


def kabsch(P, Q):
    """rotation R and translation t minimising |R P + t - Q| for matched rows."""
    Pc, Qc = P.mean(0), Q.mean(0)
    H = (P - Pc).T @ (Q - Qc)
    U, S, Vt = np.linalg.svd(H)
    d = np.sign(np.linalg.det(Vt.T @ U.T))
    D = np.diag([1, 1, d])
    R = Vt.T @ D @ U.T
    t = Qc - R @ Pc
    return R, t


def rmsd(P, Q):
    return float(np.sqrt(((P - Q) ** 2).sum(1).mean()))


motif = [(8 + i, 130 + i) for i in range(8)]  # 1FDT 8..15 -> WWOX 130..137
yk = [(155 + i, 293 + i) for i in range(5)]
tetrad = [(114, 210), (142, 281)]
anchor_sets = {
    'A_motif_only': motif,
    'B_motif_plus_tetrad': motif + yk + tetrad,
}

# Set C: B followed by 12 rounds of iterative closest CA (mutual nearest within 4.0 angstrom) on the SDR domain 120-414.
res_af = sorted(r for r in ca_af if r >= 120)
res_hsd = sorted(ca_hsd)
poses = {}


def apply(R, t, X):
    return (R @ X.T).T + t


for name, pairs in anchor_sets.items():
    P = np.array([ca_hsd[i] for i, j in pairs])
    Q = np.array([ca_af[j] for i, j in pairs])
    R, t = kabsch(P, Q)
    poses[name] = (R, t, rmsd(apply(R, t, P), Q), len(pairs))

R, t, _, _ = poses['B_motif_plus_tetrad']
npairs = 0
for it in range(12):
    A = apply(R, t, np.array([ca_hsd[i] for i in res_hsd]))
    B = np.array([ca_af[j] for j in res_af])
    d = np.linalg.norm(A[:, None, :] - B[None, :, :], axis=2)
    nn_a = d.argmin(1)
    nn_b = d.argmin(0)
    pairs = [(i, a) for i, a in enumerate(nn_a) if nn_b[a] == i and d[i, a] < 4.0]
    P = np.array([ca_hsd[res_hsd[i]] for i, a in pairs])
    Q = np.array([ca_af[res_af[a]] for i, a in pairs])
    # pairs are in the current pose frame; refit from the original coordinates
    R, t = kabsch(P, Q)
    npairs = len(pairs)
poses['C_motif_tetrad_plus_12_ICP'] = (R, t, rmsd(apply(R, t, P), Q), npairs)

# residue coordinates in the WWOX model
side = {}
allatoms = {}
for a in af:
    allatoms.setdefault(a[3], []).append(a)
bb = {'N', 'CA', 'C', 'O'}


def res_xyz(r, sc=False):
    xs = [a[4] for a in allatoms[r] if (not sc or a[1] not in bb)]
    return np.array(xs)


moieties = {
    'adenine_ring': {'N9A', 'C8A', 'N7A', 'C5A', 'C6A', 'N6A', 'N1A', 'C2A', 'N3A', 'C4A'},
    'adenosine_ribose': {'C5B', 'C4B', 'O4B', 'C3B', 'O3B', 'C2B', 'O2B', 'C1B'},
    'phosphate_2prime': {'P2B', 'O1X', 'O2X', 'O3X'},
    'pyrophosphate': {'PA', 'O1A', 'O2A', 'O5B', 'PN', 'O1N', 'O2N', 'O3', 'O5D'},
    'nicotinamide_ribose': {'C5D', 'C4D', 'O4D', 'C3D', 'O3D', 'C2D', 'O2D', 'C1D'},
    'nicotinamide_ring': {'N1N', 'C2N', 'C3N', 'C7N', 'O7N', 'N7N', 'C4N', 'C5N', 'C6N'},
}
targets = {
    'Gln230_sidechain_min': ('res', 230, True),
    'Gln230_CA': ('ca', 230, False),
    'Gln230_all_atoms_min': ('res', 230, False),
    'docking_helix_388_407_min': ('range', (388, 407), False),
    'Phe229_min': ('res', 229, False),
    'Leu234_min': ('res', 234, False),
    'Phe237_min': ('res', 237, False),
    'Tyr293_min': ('res', 293, False),
    'Lys297_min': ('res', 297, False),
    'ERLIQ_402_406_min': ('range', (402, 406), False),
    'Gly137_min': ('res', 137, False),
    'motif_187_191_min': ('range', (187, 191), False),
    'loop_182_186_min': ('range', (182, 186), False),
}


def target_xyz(spec):
    kind, v, sc = spec
    if kind == 'res':
        return res_xyz(v, sc)
    if kind == 'ca':
        return np.array([a[4] for a in allatoms[v] if a[1] == 'CA'])
    return np.vstack([res_xyz(r) for r in range(v[0], v[1] + 1)])


out = {}
for name, (R, t, rms, n) in poses.items():
    X = {a[1]: apply(R, t, a[4][None, :])[0] for a in nadp}
    E = np.array([apply(R, t, a[4][None, :])[0] for a in est])
    row = {'anchor_pairs': n, 'rmsd_on_anchor_pairs': round(rms, 2), 'moiety_to_target_min_distance': {}}
    for mname, names in moieties.items():
        M = np.array([X[k] for k in names if k in X])
        row['moiety_to_target_min_distance'][mname] = {}
        for tname, spec in targets.items():
            T = target_xyz(spec)
            row['moiety_to_target_min_distance'][mname][tname] = round(float(np.linalg.norm(M[:, None, :] - T[None, :, :], axis=2).min()), 2)
        # also centroid-to-CA(230) for comparison with a report that may have used a centroid
        row['moiety_to_target_min_distance'][mname]['centroid_to_CA230'] = round(float(np.linalg.norm(M.mean(0) - ca_af[230])), 2)
        row['moiety_to_target_min_distance'][mname]['centroid_to_Gln230_sidechain_centroid'] = round(float(np.linalg.norm(M.mean(0) - res_xyz(230, True).mean(0))), 2)
    T = target_xyz(targets['Gln230_all_atoms_min'])
    row['steroid_to_Gln230_min'] = round(float(np.linalg.norm(E[:, None, :] - T[None, :, :], axis=2).min()), 2)
    row['steroid_to_docking_helix_min'] = round(float(np.linalg.norm(E[:, None, :] - target_xyz(targets['docking_helix_388_407_min'])[None, :, :], axis=2).min()), 2)
    # NADP atoms within 4.5 angstrom of WWOX residues (contact list), for comparison with the report's list
    allxyz = np.array([a[4] for a in af])
    allres = np.array([a[3] for a in af])
    Xall = np.array(list(X.values()))
    dd = np.linalg.norm(Xall[:, None, :] - allxyz[None, :, :], axis=2).min(0)
    row['residues_within_4p5_of_NADP'] = sorted(set(int(r) for r in allres[dd < 4.5]))
    row['clashes_under_2p0_NADP_vs_WWOX_atoms'] = int((dd < 2.0).sum())
    # heteroatoms of the transferred NADP within 4.5 angstrom of the polar partners that Gln230 uses (WWOX model atoms)
    partners = {'Leu184_O': (184, 'O'), 'Ala185_O': (185, 'O'), 'Leu186_N': (186, 'N'), 'Thr221_OG1': (221, 'OG1'), 'Asp223_OD2': (223, 'OD2')}
    pc = {}
    for pname, (rr, an) in partners.items():
        pxyz = allatoms[rr]
        pxyz = [a[4] for a in pxyz if a[1] == an][0]
        near = []
        for k, v in X.items():
            if k[0] in 'NO':
                dist = float(np.linalg.norm(v - pxyz))
                if dist < 4.5:
                    near.append((k, round(dist, 2)))
        pc[pname] = sorted(near, key=lambda x: x[1])
    row['nadp_heteroatoms_within_4p5_of_gln230_partner_atoms'] = pc
    out[name] = row

json.dump(out, open(out_path, 'w'), indent=1)
for name, row in out.items():
    print(name, 'anchors', row['anchor_pairs'], 'rmsd', row['rmsd_on_anchor_pairs'], 'clashes<2A', row['clashes_under_2p0_NADP_vs_WWOX_atoms'])
    for m, v in row['moiety_to_target_min_distance'].items():
        print('  ', m, 'Q230 sc', v['Gln230_sidechain_min'], 'Q230 any', v['Gln230_all_atoms_min'], 'cent-CA230', v['centroid_to_CA230'], 'dock388-407', v['docking_helix_388_407_min'],
              'F229', v['Phe229_min'], 'L234', v['Leu234_min'], 'F237', v['Phe237_min'], 'Y293', v['Tyr293_min'], 'ERLIQ', v['ERLIQ_402_406_min'])
    print('   steroid-Q230', row['steroid_to_Gln230_min'], 'steroid-dock', row['steroid_to_docking_helix_min'])
    print('   contacts<4.5', row['residues_within_4p5_of_NADP'])
