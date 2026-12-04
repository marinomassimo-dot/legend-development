#!/usr/bin/env python3
"""ADV-447: print selected record-level fields (public variant name, classification, review status,
last-evaluated year, condition label) for the OTH-relevant rows of the held gene-level extract.
No submitter, no case. Usage: python3 -I inspect_rows_adv447.py <csv> <mode>
mode: key | cnv
"""
import csv, sys
rows = list(csv.DictReader(open(sys.argv[1])))
mode = sys.argv[2]
PLP = ('Pathogenic', 'Likely pathogenic', 'Pathogenic/Likely pathogenic')
if mode == 'key':
    keys = ('c.1A>C', 'c.2T>C', 'c.517-33804G>A', 'c.1242del', 'c.-366-?_516+?del', 'c.1129AAC[1]')
    for x in rows:
        if any(k in x['title'] for k in keys):
            print(x['title'], '|', x['classification'], '|', x['review_status'], '|', x['last_evaluated'][:4], '|', x['traits'][:90], '| start', x['start'])
    c1 = [x for x in rows if x['title'].endswith('c.1A>C (p.Met1Leu)')]
    print('GRCh38 start of c.1A>C record:', [x['start'] for x in c1])
    print('3UTR last positions (max start among c.* records):', max(int(x['start']) for x in rows if 'c.*' in x['title'] and x['start'].isdigit()))
elif mode == 'cnv':
    for t in ('copy number gain', 'copy number loss'):
        print('==', t)
        for x in rows:
            if x['variant_type'] == t and x['classification'] in PLP:
                print(x['title'][:90], '|', x['classification'], '|', x['review_status'][:30], '|', x['traits'][:70])
