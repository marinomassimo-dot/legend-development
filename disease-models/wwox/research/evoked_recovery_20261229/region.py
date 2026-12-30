"""Reproducible regional sensitivity. Inputs are the GEO processed tables. NumPy only."""
from pathlib import Path
import numpy as np
import csv, gzip, hashlib, sys, collections
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'presynaptic_nad_20261229'))
import nuclei as nu
classes=['dg','ca4','ca3','ca2','ca1']
routes={
    'purines':'Adora1 Adora2a Adk Ada Nt5e Entpd1 Slc29a1 Slc29a2 P2ry1 P2rx7 Panx1',
    'buffer':'Slc4a4 Slc4a7 Slc4a8 Slc4a10 Slc4a3 Slc9a1 Car2 Car7 Car14 Slc12a2 Slc12a5',
    'conductance':'Kcnq2 Kcnq3 Kcnq5 Hcn1 Hcn2 Hcn4 Kcnj3 Kcnj6 Kcnj11 Kcnj10 Abcc8 Atp1a2 Atp1a3',
    'fuel':'Slc16a7 Slc16a1 Slc6a8 Ckb Ckmt1 Gamt Mpc1 Mpc2 Slc2a3 Pdha1 Ldha Ldhb',
    'release':'Syt1 Syn1 Snap25 Stx1b Stxbp1 Syp Vamp2 Cplx1 Cacna1a Cacna1b',
    'check':'Wwox Nptx2 Gabrd Gabra5 Pvalb Reln Lamp5 Sst Prox1 Wfs1 Calb1 Grik4'}
panel=[s.upper() for v in routes.values() for s in v.split()]
def tab(p,head,rows):
    with open(p,'w') as f:
        write=csv.writer(f,delimiter='\t',lineterminator='\n').writerow
        write(head.split())
        for row in rows:
            assert len(row)==len(head.split())
            write(
                  [x if not isinstance(x,(float,np.floating)) else round(float(x),6) if np.isfinite(x) else 'NA' for x in row])
def obtain(geo,ref,cache=None):
    if cache is not None and cache.exists():
        z=np.load(cache)
        genes=z['genes'].tolist()
        idx={s:i for i,s in enumerate(genes)}
        a,ko=z['counts'],z['ko']
    else:
        genes,idx,a,ko,_=nu.read(geo)
    assert a.shape==(31017,6102) and ko.sum()==2920
    assert hashlib.sha256(ref.read_bytes()).hexdigest()=='fc092d3ecf4f556b538cf54aeace8fea27e21f186565c3c060cb0689413250db'
    with gzip.open(next(geo.glob('*_ctrl_filtered_features*.gz')),'rt') as f:
        names={r[0]:r[1].upper() for r in csv.reader(f,delimiter='\t')}
    copies=collections.Counter(names.values())
    with gzip.open(ref,'rt') as f:
        reader=csv.reader(f,delimiter='\t')
        labels=next(reader)[1:]
        data={r[0]:list(map(float,r[1:])) for r in reader}
    obs=np.array(list(data.values()))
    cpm=obs/obs.sum(axis=0)*1e6
    assert len(labels)==24
    tags=[s.rsplit('_',1)[0] for s in labels]
    groups=np.array(list(dict.fromkeys(tags)))
    assert len(groups)==8 and all(tags.count(x)==3 for x in groups)
    means=np.column_stack([cpm[:,np.array(tags)==g].mean(1) for g in groups])
    keep=set(genes)-set(panel)-nu.markers-set('GRIA1 GRIA2 GRIA3 GRIA4 GAD1 GAD2 SLC32A1'.split())
    clean=np.array([names.get(x) in keep and copies[names[x]]==1 for x in data])
    markers={}; info=[]
    ids=list(data)
    for k in classes:
        sel=np.array([x.split('_')[0]==k for x in groups])
        low=means[:,sel].min(1)
        high=means[:,~sel].max(1)
        score=(low+1)/(high+1)
        order=np.argsort(-score,kind='stable')
        hits=[j for j in order if clean[j] and low[j]>=10 and score[j]>1][:50]
        markers[k]=[names[ids[j]] for j in hits]
        info.extend([k,i+1,ids[j],names[ids[j]],low[j],high[j],score[j]] for i,j in enumerate(hits))
    return idx,a,ko,markers,info
def labels(a,idx,m,n):
    return np.array([(a[[idx[g] for g in m[k][:n]]]>0).sum(0) for k in classes])
def weight(ko,pick,key):
    _,code=np.unique(key,return_inverse=True)
    nt=np.array([np.bincount(code[pick&mask],minlength=code.max()+1) for mask in [~ko,ko]])
    return np.minimum(*nt)[code]/np.maximum(1,nt[ko.astype(int),code])*pick
def run(geo,ref,out,cache=None):
    idx,a,ko,m,info=obtain(geo,ref,cache)
    tab(out/'markers.tsv','class rank id symbol min_self_CPM max_other_CPM enrichment',info)
    present=[g for g in panel if g in idx]
    print('panel missing',sorted(set(panel)-set(present)))
    count=lambda tags:(a[[idx[g] for g in tags]]>0).sum(0)
    e,i=count(nu.E),count(nu.I)
    early=count(['DCX','SOX11'])>0
    u=a.sum(0)
    counts=a[[idx[g] for g in present]].astype(float)
    rows=[]; sizes=[]
    for n in [10,20,40]:
        s=labels(a,idx,m,n)
        best=s.max(0)
        gap=best-np.sort(s,axis=0)[-2]
        for mode,exc,margin,extra in [('broad',(e>=2)&(i<2),1,False),('margin',(e>=2)&(i<2),2,False),
                                     ('strict',(e>=3)&(i==0),1,False),('balanced',(e>=2)&(i<2),1,True)]:
            hit=exc&(best>=2)&(gap>=margin)
            depth=np.floor(2*np.log2(u)).astype(int)
            key=depth*2+early
            if extra:key=key*8+np.minimum(best,7)
            for cell,pick in [('all',exc),('unresolved',exc&~hit)]+[(k,hit&(s[j]==best))for j,k in enumerate(classes)]:
                w=weight(ko,pick,key)
                mat=np.column_stack((w*(~ko),w*ko))
                size=mat.sum(0)
                assert abs(size[0]-size[1])<1e-6
                sizes.append([n,mode,cell,*[int(sum(pick&g)) for g in [~ko,ko]],*(mat>0).sum(0),size[0]])
                if size.min()==0:continue
                tot=counts@mat
                positive=(counts>0)@mat
                cpm=1e6*tot/(u@mat)
                raw=counts@(mat>0)
                for j,g in enumerate(present):
                    ratio=cpm[j,1]/cpm[j,0] if cpm[j,0]>0 else np.nan
                    rows.append([n,mode,cell,g,*raw[j].astype(int),*cpm[j],ratio,*(positive[j]/size),*np.divide(tot[j],positive[j],out=np.full(2,np.nan),where=positive[j]>0)])
    tab(out/'support.tsv','panel mode class initial_C initial_K supported_C supported_K weight_each',sizes)
    tab(out/'regional.tsv','panel mode class gene raw_C raw_K CPM_C CPM_K KO_over_C detected_C detected_K per_positive_C per_positive_K',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
