#!/usr/bin/env python3
"""ADV-598: hand classification (judgement from each file's headline) + table writer. Stdlib only.
Run after census.py with CENSUS_JSON set: CENSUS_JSON=/path/census.json python3 -I classify.py <outdir>
Classes: POS positive finding, NEG negative finding, COR correction (own or held premise, or an external report's central
element), MET method/tool/verification/document, NOA no answer. Subjects: D = about the disease or a compound's evidence,
DP = disease-directed preparation (collaborator briefs, plans, cold reads, maps; no new datum), P = our own pages, cards,
tools, gates, privacy scan, translation."""
import json, os, sys, collections
rows = json.load(open(os.environ['CENSUS_JSON']))
C = {}
def put(cls, subj, nums):
    for n in nums: C[n] = (cls, subj)
put('POS','D',[1,2,3,16,18,27,33,40,41,43,58,62,66,68,70,76,81,85,99,123,127,131,144,145,149,153,154,155,159,160,162,167,173,174,178,181,183,203,206,208,209,238])
put('NEG','D',[4,5,6,7,8,9,10,13,17,21,26,36,46,52,63,69,90,97,110,125,130,151])
put('COR','D',[11,82,86,89,100,120,147,148,158,168,172])
put('NOA','D',[31,32,35,60,152])
put('COR','DP',[24,28,55,75])
put('MET','DP',[12,14,19,22,29,37,39,44,45,47,49,50,51,53,56,57,64,65,67,71,72,73,74,78,79,80,83,84,87,88,91,92,93,94,95,96,98,101,102,103,104,105,106,107,108,109]+list(range(111,120))+[121,122])
put('MET','D',[136,161])
put('POS','P',[124]); put('COR','P',[126,142,166]); put('NOA','P',[143]); put('NEG','P',[220,246])
put('MET','P',[128,129,132,133,134,135,137,138,139,140,141,146,150,156,157,163,164,165,169,170,171,175,176,177,179,180,182]+list(range(184,203))+[204,205,207]+list(range(210,220))+list(range(221,238))+list(range(239,246)))
PARENT = {15:14,20:19,23:22,25:24,30:29,34:33,38:37,42:41,48:47,54:53,59:58,61:60,77:76}
for c,p in PARENT.items(): C[c] = ('MET', C[p][1])
missing = [r['n'] for r in rows if r['n'] not in C]
assert not missing, missing

def actor(r):
    t = (r['title'] + ' ' + r['path'] + ' ' + r['subj']).lower()
    if '(he,' in t or '_he_' in t or 'prototype_he' in t: return 'HE'
    if 'written by adv' in t or 'adv host' in t or 'atlas_eval' in t or '(adv,' in t: return 'ADV'
    if '(it' in t or '_it_' in t or '/it_' in t or '_it5' in t or 'it5' in t.split('/')[-2] or 'it_adv' in t: return 'IT'
    return 'SCI'
for r in rows:
    r['cls'], r['subj_class'] = C[r['n']]
    r['actor'] = actor(r)
out = sys.argv[1]
with open(out + '/CENSUS_TABLE.tsv', 'w') as f:
    f.write('n\tset\tdate\tactor\tfile\tchild_artefact\tclass\tsubject\tquestion_title\tresult_sentence_verbatim\tconsumed\tconsumer_tiers\texample_consumer\n')
    for r in sorted(rows, key=lambda r: r['n']):
        ex = next((v[0] for k in ('portfolio','registry','card','later','assign') for v in [r['cons_ex'].get(k, [])] if v), '')
        f.write('\t'.join([str(r['n']), r['set'], r['date'], r['actor'], r['path'].replace('disease-models/wwox/research/drug_repurposing/', ''),
                           'yes' if r['child'] else '', r['cls'], r['subj_class'], r['title'].replace('\t', ' ')[:200],
                           (r['sent'] or '[not auto-picked: see title/file]').replace('\t', ' ')[:300], r['consumed'],
                           ','.join('%s:%d' % kv for kv in sorted(r['cons'].items())), ex]) + '\n')
def tab(rs, key):
    return collections.Counter(key(r) for r in rs)
for name, sub in (('ALL', rows), ('A (RESULT*)', [r for r in rows if r['set']=='A']), ('B (ADV-NNN_result, atlas)', [r for r in rows if r['set']=='B']),
                  ('non-child', [r for r in rows if not r['child']])):
    print(name, len(sub)); print(' class', dict(tab(sub, lambda r: r['cls']))); print(' subject', dict(tab(sub, lambda r: r['subj_class'])))
    print(' actor', dict(tab(sub, lambda r: r['actor']))); print(' consumed', dict(tab(sub, lambda r: r['consumed'])))
    print(' by date', dict(sorted(tab(sub, lambda r: r['date']).items())))
nc = [r for r in rows if not r['child']]
print('class x subject (non-child)', dict(tab(nc, lambda r: (r['cls'], r['subj_class']))))
print('no sentence auto-picked:', sum(1 for r in rows if not r['sent']))
print('consumed NONE/FOLLOW:', [(r['n'], r['tok'], r['consumed']) for r in rows if r['consumed'] != 'STATE'])
