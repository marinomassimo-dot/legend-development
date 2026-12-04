import json, gzip, math, statistics, os
import numpy as np
D='/home/desktop/.claude/jobs/f87bdc25/tmp/delegate_in/'
C='/home/desktop/.claude/jobs/f87bdc25/tmp/dl_geo_campbell/'
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'RESULT_BLIND_ADV424.md')
out=[]; prob=[]
def w(s=''): out.append(s)
def wilson(n,N,z=1.959964):
    if N<=0: return (float('nan'),)*2
    p=n/N; d=1+z*z/N; c=(p+z*z/(2*N))/d; h=z*math.sqrt(p*(1-p)/N+z*z/(4*N*N))/d
    return c-h,c+h
def load(f):
    return json.load(open(D+f)), json.load(open(D+f+'.ids.json'))
def classes(d,tissue):
    L=d['term_id_labels']['cell_types'].get(tissue,{})
    return {k:v['aggregated']['name'] for k,v in L.items()}, L
def table(src,tissue,names,gene='WWOX'):
    d,ids=load(src); g=ids[gene]
    t=d['expression_summary'][g][tissue]
    nm,L=classes(d,tissue)
    w('| source | tissue | class (CL id) | class size | n expr | pc | Wilson 95% |'); w('|---|---|---|---|---|---|---|')
    for name in names:
        cl=[k for k,v in nm.items() if v==name]
        if not cl:
            prob.append(f'{src} {tissue}: no label block with name "{name}"'); w(f'| {src} | {tissue} | {name} | NOT FOUND | | | |'); continue
        for k in cl:
            if k not in t:
                w(f'| {src} | {tissue} | {name} ({k}) | {L[k]["aggregated"]["total_count"]} | no expression entry | | |'); prob.append(f'{src} {tissue} {name} {k}: no WWOX entry'); continue
            a=t[k]['aggregated']; N=L[k]['aggregated']['total_count']; n=a['n']
            lo,hi=wilson(n,N); chk=round(n/a['pc']) if a['pc'] else None
            if chk!=N: prob.append(f'{src} {tissue} {name} {k}: n/pc={chk} vs total_count={N}')
            w(f'| {src} | {tissue} | {name} ({k}) | {N} | {n} | {a["pc"]:.4f} | {lo:.4f}-{hi:.4f} |')
w('# Blind recompute ADV-424 (WMG v2 and Campbell Drop-seq)'); w()
w('## Task 1'); table('pool_mouse.json','UBERON:0000970',['retinal rod cell','retinal ganglion cell','amacrine cell','Mueller cell','microglial cell','retinal bipolar neuron','retinal pigment epithelial cell','retina horizontal cell']); w()
w('## Task 2'); table('pool_mouse.json','UBERON:0000955',['oligodendrocyte','oligodendrocyte precursor cell','astrocyte','microglial cell']); w()
w('## Task 3'); table('ds_mouse_hypomap.json','UBERON:0000955',['oligodendrocyte','oligodendrocyte precursor cell','astrocyte','neuron','tanycyte']); w()
w('## Task 4'); table('ds_human_optic_nerve.json','UBERON:0000970',['oligodendrocyte','oligodendrocyte precursor cell','astrocyte','Mueller cell','microglial cell','Schwann cell','retinal ganglion cell']); w()
w('## Task 5')
for f in ['ds_human_hbca_brainstem_only.json','ds_human_hbca_hypothalamus_only.json']:
    w(f'### {f}'); table(f,'UBERON:0000955',['neuron','oligodendrocyte','oligodendrocyte precursor cell','astrocyte']); w()
w('## Task 6'); d,ids=load('pool_mouse.json'); T='UBERON:0000970'
tp=lambda g: d['expression_summary'][g][T]['tissue_stats']['aggregated']['tpc']
wt=tp(ids['WWOX']); w(f'WWOX tissue-level tpc = {wt:.5f}; band {0.75*wt:.5f} to {1.25*wt:.5f}'); w()
w('| gene | tissue tpc | qualifies |'); w('|---|---|---|')
qual=[]
for s,g in ids.items():
    if s=='WWOX': continue
    if g not in d['expression_summary'] or T not in d['expression_summary'][g]:
        w(f'| {s} | absent | no |'); continue
    x=tp(g); q=abs(x-wt)<=0.25*wt; w(f'| {s} | {x:.5f} | {"yes" if q else "no"} |')
    if q: qual.append(s)
w(); w('Qualifying: '+', '.join(qual)+f' (n={len(qual)})'); w()
nm,L=classes(d,T)
if len(qual)<3: w('UNMATCHED')
else:
    w('| class | WWOX pc | median control pc | ratio | controls with class entry |'); w('|---|---|---|---|---|')
    for name in ['retinal ganglion cell','retinal rod cell']:
        k=[k for k,v in nm.items() if v==name][0]
        vals=[d['expression_summary'][ids[s]][T][k]['aggregated']['pc'] for s in qual if k in d['expression_summary'][ids[s]][T]]
        wp=d['expression_summary'][ids['WWOX']][T][k]['aggregated']['pc']; m=statistics.median(vals)
        w(f'| {name} ({k}) | {wp:.4f} | {m:.4f} | {wp/m:.3f} | {len(vals)} |')
w()
w('## Task 7')
meta={}
with gzip.open(C+'GSE93374_cell_metadata.txt.gz','rt') as f:
    next(f)
    for line in f:
        p=line.rstrip('\n').split('\t'); meta[p[0]]=(p[6],p[9])
with gzip.open(C+'GSE93374_Merged_all_020816_DGE.txt.gz','rt') as f:
    cells=f.readline().rstrip('\n').split('\t')
    tot=None; ww=None; ng=0
    for line in f:
        p=line.rstrip('\n').split('\t'); ng+=1
        v=np.array(p[1:],dtype=np.float64)
        if tot is None: tot=np.zeros(len(v))
        if len(v)!=len(tot): prob.append(f'row {p[0]} length {len(v)} vs {len(tot)}')
        tot+=v
        if p[0]=='Wwox': ww=v
cells=[c.strip('"') for c in cells]
if len(cells)!=len(tot): prob.append(f'header cells {len(cells)} vs data columns {len(tot)}')
missing=[c for c in cells if c not in meta]
if missing: prob.append(f'{len(missing)} cells lack metadata')
no=int((ww>0).sum())
w(f'genes read: {ng}; cells in DGE: {len(cells)}; cells in metadata: {len(meta)}; Wwox detected overall: {no} of {len(ww)} = {(ww>0).mean():.4f}; Wilson {wilson(no,len(ww))[0]:.4f}-{wilson(no,len(ww))[1]:.4f}'); w()
w('| group | column | cells | Wwox>0 | fraction | Wilson 95% | median total count/cell |'); w('|---|---|---|---|---|---|---|')
for code,col,lab in [('a06',0,'NG2/OPC'),('a01',0,'Oligodend'),('a05',0,'Oligodend'),('a02',0,'Oligodend'),('a10',0,'Astrocyte'),('a07',0,'PVMMicro'),('n13',1,'Agrp/Gm8773'),('n12',1,''),('n14',1,'Pomc/Ttr'),('n15',1,'Pomc/Anxa2')]:
    idx=[i for i,c in enumerate(cells) if c in meta and meta[c][col]==code]
    n=int((ww[idx]>0).sum()); N=len(idx); lo,hi=wilson(n,N)
    w(f'| {code} {lab} | {"clust_all" if col==0 else "clust_neurons"} | {N} | {n} | {n/N:.4f} | {lo:.4f}-{hi:.4f} | {statistics.median(tot[idx]):.0f} |')
w(); w('## Problems met')
for p in prob: w('- '+p)
if not prob: w('- none flagged by script checks')
w('- Cluster codes/labels in task 7 were taken from the brief; the metadata name columns (13-15) were not used to verify them.')
open(OUT,'w').write('\n'.join(out)+'\n')
