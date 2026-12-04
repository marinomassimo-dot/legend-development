#!/usr/bin/env python3
"""ADV-447: methionine positions of WWOX (UniProt Q9NZC7 sequence as held in the AlphaFold PDB file),
to state what a start-loss allele leaves as the first downstream in-frame start, and the residues at the
borders of the in-frame exon deletions. Prediction only; no translation start was measured by anyone here.
Usage: python3 -I met_positions_adv447.py <WWOX_Q9NZC7_AlphaFold.pdb>
"""
import sys
aa3 = {'ALA':'A','ARG':'R','ASN':'N','ASP':'D','CYS':'C','GLN':'Q','GLU':'E','GLY':'G','HIS':'H','ILE':'I','LEU':'L',
       'LYS':'K','MET':'M','PHE':'F','PRO':'P','SER':'S','THR':'T','TRP':'W','TYR':'Y','VAL':'V'}
seq = {}
for line in open(sys.argv[1]):
    if line.startswith('ATOM') and line[12:16].strip() == 'CA':
        seq[int(line[22:26])] = aa3[line[17:20]]
s = ''.join(seq[i] for i in sorted(seq))
print('length', len(s))
print('Met positions (first 8):', [i + 1 for i, c in enumerate(s) if c == 'M'][:8])
for a, b, lab in ((173, 352, 'exons 6-8 deletion (c.517_1056del)'), (203, 264, 'exon 7 deletion (c.606_791del)')):
    print(lab, 'first residue', s[a - 1], a, 'last residue', s[b - 1], b, 'residues removed', b - a + 1, 'of', len(s))
