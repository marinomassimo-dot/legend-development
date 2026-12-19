#!/usr/bin/env python3
"""ADV-682: candidate-id table from the saved EBI Search responses (no network). Usage: python3 -I ADV-682_tables.py ADV-682_ebi_results.json > ADV-682_candidates.tsv"""
import json, sys
r = json.load(open(sys.argv[1])); seen = {}
for q, v in r.items():
    if not v or not q.split()[0] in ('Q01', 'Q07', 'Q10'): continue
    for e in v['entries']:
        if e['id'].startswith('MTBLS'): seen.setdefault(e['id'], {'o': str(e.get('organism')), 't': str(e.get('technology_type')), 'q': []})['q'].append(q.split()[0])
print('accession\torganism\ttechnology\tfound_by_query')
for k in sorted(seen, key=lambda x: int(x[5:])): print(f"{k}\t{seen[k]['o']}\t{seen[k]['t']}\t{','.join(seen[k]['q'])}")
