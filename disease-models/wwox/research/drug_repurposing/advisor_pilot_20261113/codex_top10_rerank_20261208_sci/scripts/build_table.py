import re, os, json, sys, glob

R = 'disease-models/wwox/research/drug_repurposing/continuous_compounds'
base = json.load(open(sys.argv[1]))
fix = {16: 'd_bhb', 23: 'r_lipoic_acid', 77: 'tudca', 85: 'gamma_glutamylcysteine', 101: 'sodium_lactate',
       110: 'two_deoxy_d_glucose', 168: 'alpha_gpc', 176: 'fructose_bisphosphate', 179: 'huperzine_a',
       183: 'dimethylglycine', 187: 'aminolevulinic_acid', 206: 'beta_alanine'}
lines = open(f'{R}/README.md', encoding='utf-8').read().split('\n')
paras = [l for l in lines[239:715] if l.strip()]
dirs = set(base['dirs'])
GSE = ['GSE158681', 'GSE158682', 'GSE158684', 'GSE156243', 'GSE215425', 'GSE126075']


def clean(s):
    return re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', s)


rows = []
used = set()
for r in base['rows']:
    c = r['folder_guess']
    f = fix.get(r['order'])
    if not f:
        c = sorted(c, key=lambda d: -len(d))
        f = c[0] if c else ''
    used.add(f)
    ps = [p for p in paras if re.search(r'\(' + re.escape(f) + r'/', p)] if f else []
    para = ps[0] if ps else ''
    txt = ''
    fl = sorted(glob.glob(f'{R}/{f}/*.md')) if f else []
    for x in fl:
        txt += open(x, encoding='utf-8', errors='ignore').read()
    g = [x for x in GSE if x in txt]
    cp = clean(para)
    reopen = ''
    m = re.search(r'(Reopen[^.]*(?:\.[^A-Z\n]{0,3}[^.]*)?\.)', cp)
    if m:
        reopen = m.group(1)
    rows.append(dict(order=r['order'], folder=f, compound=r['compound'].split(',')[0], verdict=cp, reopen=reopen,
                     gse=','.join(g), nfiles=len(fl), reviewed_delta=int(any('reviewed_delta' in x for x in fl)),
                     has_para=int(bool(para)), readme=bool(f and os.path.exists(f'{R}/{f}/README.md'))))
json.dump(rows, open(sys.argv[2], 'w'), indent=0, ensure_ascii=False)
print(len(rows), 'rows; no paragraph:', [(x['order'], x['folder']) for x in rows if not x['has_para']])
print('dirs not in queue:', sorted(dirs - used))
dup = [f for f in used if sum(1 for x in rows if x['folder'] == f) > 1]
print('dup folders', dup)
