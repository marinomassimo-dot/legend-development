#!/usr/bin/env python3
"""ADV-363: arithmetic only. A burial-weighted volume term, as the report describes its insult score, for G137E (WOREE) against
G372R (SCAR12, an exon-9 / SDR allele the report does not score). Residue volumes: Zamyatnin (the report's 78 cubic angstrom for
Gly->Glu is reproduced by them: 138.4 - 60.1). Gly137 RSA 0.0105 (ADV-359 geometry output, S2); Gly372 RSA 0.163
(ADV-359 g372_adv359_output.json); P47 RSA 0.292 (the report's own value).
This does NOT reproduce the report's score (its other terms are not stated); it tests only the ORDER implied by its stated volume term.
Usage: python3 -I g372_vs_g137_volume_adv363.py
"""
vol = {'G': 60.1, 'E': 138.4, 'R': 173.4, 'P': 112.7, 'T': 116.1, 'Q': 143.8}
rows = [('G137E', 'G', 'E', 0.0105), ('G372R', 'G', 'R', 0.163), ('P47T', 'P', 'T', 0.292), ('Q230P', 'Q', 'P', 0.0)]
for n, a, b, rsa in rows:
    dv = vol[b] - vol[a]
    print(n, 'dV', round(dv, 1), 'RSA', rsa, 'burial-weighted dV (1-RSA)*dV', round((1 - rsa) * dv, 1))
