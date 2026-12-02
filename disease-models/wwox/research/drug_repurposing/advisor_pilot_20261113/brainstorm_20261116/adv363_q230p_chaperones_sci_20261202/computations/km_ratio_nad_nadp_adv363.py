#!/usr/bin/env python3
"""ADV-363: arithmetic on the apparent Km values of PMID 21476439, Table II, as read cell-wise in the held dossier
(disease-models/wwox/research/fulltext_dossiers/PMID21476439.md, section 3). Preparation: soluble fraction of an unfractionated
E. coli extract expressing a NusA-WWOX fusion; Km values are the difference of NUS-WWOX and NUS alone (the table's own footnote);
activity was lost on every purification attempt (the authors' statement). So: apparent values, one laboratory, no purified enzyme.
Question asked of it: is there an NADP+ over NAD+ preference, as the report's Arg156 argument predicts?
Usage: python3 -I km_ratio_nad_nadp_adv363.py
"""
km = {  # substrate: (Km NAD+, Km NADP+) in 1e-5 M, as printed
    '5a-androstanedione': (5.864, 2.620),
    '4-androstenedione': (3.632, 3.703),
    '17b-estradiol': (3.123, 3.359),
    'estrone': (1.523, 1.998),
    '5a-DHP-allo': (3.985, 4.702),
    'progesterone': (4.219, 3.021),
    'testosterone': (4.161, 14.551),
}
within = 0
for s, (a, b) in km.items():
    r = a / b
    ok = 0.4 <= r <= 2.5
    within += ok
    print(s, 'Km(NAD+)/Km(NADP+) =', round(r, 2), 'lower Km with', 'NADP+' if r > 1 else 'NAD+', 'within 2.5-fold' if ok else 'OUTSIDE 2.5-fold')
print('within 2.5-fold:', within, 'of', len(km))
print('substrates with lower Km for NADP+:', sum(a / b > 1 for a, b in km.values()), 'of', len(km))
