#!/usr/bin/env python3
"""ADV-363: inventory of PDB 1FDT chain A (human 17beta-HSD1 with NADP and estradiol): sequence, SDR motifs, NADP atom names.
Usage: python3 -I pdb1fdt_inventory_adv363.py <path to 1FDT.pdb>   (file is untrusted data; parsed as text only)
"""
import re
import sys

three = {'ALA': 'A', 'ARG': 'R', 'ASN': 'N', 'ASP': 'D', 'CYS': 'C', 'GLN': 'Q', 'GLU': 'E', 'GLY': 'G', 'HIS': 'H', 'ILE': 'I',
         'LEU': 'L', 'LYS': 'K', 'MET': 'M', 'PHE': 'F', 'PRO': 'P', 'SER': 'S', 'THR': 'T', 'TRP': 'W', 'TYR': 'Y', 'VAL': 'V'}
seen = {}
nap = []
for line in open(sys.argv[1]):
    if line.startswith('ATOM') and line[21] == 'A' and line[12:16].strip() == 'CA':
        seen[int(line[22:26])] = three.get(line[17:20], 'X')
    if line.startswith('HETATM') and line[17:20] == 'NAP':
        nap.append(line[12:16].strip())
keys = sorted(seen)
s = ''.join(seen[k] for k in keys)
print('chain A residues', keys[0], keys[-1], len(keys), 'gaps', [k for k in range(keys[0], keys[-1] + 1) if k not in seen])
print(s)
for m in re.finditer(r'G...G.G', s):
    print('GxxxGxG at', keys[m.start()], m.group())
for m in re.finditer(r'Y...K', s):
    print('YxxxK at', keys[m.start()], m.group())
print('NAP atoms', len(nap), ' '.join(nap))
