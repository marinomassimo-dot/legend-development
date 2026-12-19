#!/usr/bin/env python3
"""ADV-689: aggregate the per-file counts of ADV-689_sweep.py into distinct papers and the denominators.  Usage: python3 -I ADV-689_aggregate.py ADV-689_docs.tsv
A paper = the PMID (or PMC id) named in the path; copies of one paper under other names are mapped by the ALIAS table (checked by hand, three cases).  Silent = no term of CORE, OTHER_NA or CLASS in the text; it is a count of terms, not of discussion."""
import csv, re, sys, collections, json
ALIAS = {'PMC11537890': 'PMID39507621', 'PMC11479972': 'PMID39416860'}
def norm(path, doc):
    m = re.search(r'PMID(\d{6,9})', path) or re.search(r'/(\d{8})\.(?:txt|html|xml|pdf)$', path)
    if m: return 'PMID' + m.group(1)
    if 'feng.txt' in path: return 'PMID39416860'
    if 'oliver.txt' in path: return 'PMID36779245'
    m = re.search(r'PMC(\d{5,9})', path)
    if m: return ALIAS.get('PMC' + m.group(1), 'PMC' + m.group(1))
    return doc
P = collections.defaultdict(collections.Counter)
for r in csv.DictReader(open(sys.argv[1]), delimiter='\t'):
    k = norm(r['path'], r['doc'])
    for f in ('K_strict', 'K_loose', 'CORE', 'OTHER_NA', 'MIXED', 'CLASS', 'n_wwox'): P[k][f] = max(P[k][f], int(r[f]))
hit = lambda v: bool(v['CORE'] or v['OTHER_NA'] or v['CLASS'])
S = [k for k, v in P.items() if v['K_strict']]; L = [k for k, v in P.items() if v['K_loose']]; F = [k for k in S if P[k]['n_wwox'] >= 20]
out = {'distinct_papers_mentioning_wwox': len(P),
       'K_loose': {'papers': len(L), 'mention_any': sum(hit(P[k]) for k in L), 'silent': sum(not hit(P[k]) for k in L)},
       'K_strict': {'papers': len(S), 'mention_any': sum(hit(P[k]) for k in S), 'silent': sum(not hit(P[k]) for k in S)},
       'K_strict_and_wwox_terms_ge_20': {'papers': len(F), 'mention_any': sum(hit(P[k]) for k in F), 'silent': sum(not hit(P[k]) for k in F),
                                         'CORE': sum(bool(P[k]['CORE']) for k in F), 'OTHER_NA': sum(bool(P[k]['OTHER_NA']) for k in F), 'CLASS': sum(bool(P[k]['CLASS']) for k in F)},
       'strict_papers_with_a_mention': sorted(k for k in S if hit(P[k]))}
print(json.dumps(out, indent=1))
