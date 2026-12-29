"""Stress-test after blind challenge. Retrospective search freedom in one public experiment.
python3 search250.py CACHE OUT
Never infer a population error rate, disease specificity or causality from these ranks.
"""
from pathlib import Path
import numpy as np
from collections import defaultdict
from interaction249 import dump
from specific250 import fetch,ARM
import sys

def load_all(cache,symbols,sub):
    names,g,s,b,lit,d,x=fetch(cache,symbols,sub)
    c=np.array([names.index(v)for v in ARM[1:]])
    key=np.array([names.index('Wwox')]+sorted(set(range(len(names)))-set(c)-
                     {names.index(v) for v in ['Wwox','Unassigned','Multiple']}))
    return np.array(names)[key],key,g,s,b,lit,d,x,c

def results(raw,bins):
    labels,key,g,s,b,lit,d,x,c=raw
    u=1e6*x/d[:,None]
    ctrl=np.isin(g,c)
    depth=np.searchsorted(np.quantile(d[ctrl],np.arange(1,bins)/bins),d)
    _,stratum=np.unique(np.c_[s,b,depth],axis=0,return_inverse=True)
    st=stratum.ravel()
    parts=defaultdict(lambda:defaultdict(list))
    for i,(tag,h)in enumerate(zip(g,st)):parts[tag][h].append(i)
    shared={}
    for h in set(parts[c[0]])&set(parts[c[1]]):
        ids=[parts[j][h]for j in c]
        shared[h]=(min(map(len,ids)),np.array([u[idc].mean(0)for idc in ids]))
    blocks=np.zeros((len(key),lit.max()+1,3,len(u[0])))
    info=np.zeros((len(key),3),dtype=int)
    n=np.zeros(blocks.shape[:2])
    for i,tag in enumerate(key):
        ids=parts[tag]
        avail=[h for h in ids if h in shared]
        total=defaultdict(int)
        for h in avail:total[s[ids[h][0]]]+=min(shared[h][0],len(ids[h]))
        for h in avail:
            ix=ids[h]
            limit,ref=shared[h]
            m=min(limit,len(ix))
            w=m/total[s[ix[0]]]
            l=lit[ix[0]]
            n[i,l]+=w
            blocks[i,l,0]+=u[ix].mean(0)*w
            blocks[i,l,1:]+=ref*w
            info[i,0]+=len(ix)
        info[i,1]=len(total)
        info[i,2]=(n[i]>0).sum()
    assert np.allclose(n.sum(1),info[:,1])
    with np.errstate(divide='ignore',invalid='ignore'):
        tot=blocks.sum(1)
        full=tot/info[:,1,None,None]
        fold=full[:,0,None]/full[:,1:]-1
        diff=full[:,0,None]-full[:,1:]
        loo=(tot[:,None]-blocks)/(info[:,1,None,None,None]-n[:,:,None,None])
        delta=loo[:,:,0,None]-loo[:,:,1:]
        worst_up=np.minimum(diff,delta.min(1))
        worst_down=np.minimum(-diff,-delta.max(1))
    return info,dict(fold=[fold,-fold],difference=[diff,-diff],robust=[worst_up,worst_down])

def empirical(values):
    # A missing readout and a nonpositive oriented change cannot win.
    # Strictly smaller observations define the percentile. Equal values are never counted.
    out=np.zeros_like(values)
    for k in range(values.shape[1]):
        z=values[:,k]
        ok=np.isfinite(z)
        v=np.sort(z[ok])
        if len(v)<2:continue
        positive=ok&(z>0)
        out[positive,k]=np.searchsorted(v,z[positive],side='left')/(len(v)-1)
    return out

def scoring(symbols,metrics,which):
    up,down=(np.minimum(empirical(v[which,0]),empirical(v[which,1]))for v in metrics)
    mat=np.minimum(up[:,:,None],down[:,None,:])
    for k in range(len(symbols)):mat[:,k,k]=0
    selected=mat[:,symbols.index('Kcnq5'),symbols.index('Gpx1')]
    i,j=np.unravel_index(mat[0].argmax(),mat.shape[1:])
    label=(symbols[i]+'-up_'+symbols[j]+'-down')if mat[0,i,j]>0 else 'none'
    return label,selected,mat.max((1,2))
def score_row(tag,bins,scheme,unit,endpoint,which,lab,pair,best):
    a=pair[0];b=best[0]
    return [tag,bins,scheme,unit,endpoint,which.sum()-1,lab,a,b,(pair[1:]>=a).sum(),
                 (best[1:]>=a).sum(),(best[1:]>=b).sum(),np.median(best[1:]),np.quantile(best[1:],.95)]
def run(cache,out):
    symbols=[line.split()[1][:-4]for line in Path(__file__).with_name('oxidant248.sha256').read_text().splitlines()
             if line.endswith('.bin')and not line.endswith(' Wwox.bin')]
    rows=[]
    common={}
    for sub in ['052 Pvalb Gaba','049 Lamp5 Gaba','053 Sst Gaba']:
        raw=load_all(cache,symbols,sub)
        for bins in ([5,1,10] if sub.startswith('052')else[5]):
            info,metrics=results(raw,bins)
            focal,mice,_=info[0]
            print(sub,bins,'n',info[0],flush=True)
            for scheme,which in [('all',info[:,1]>=2),
                      ('size',(info[:,0]>=.75*focal)&(info[:,0]<=1.25*focal)&(info[:,1]>=.75*mice)),
                      ('tight',(info[:,0]>=.9*focal)&(info[:,0]<=1.1*focal)&(info[:,1]>=.9*mice)&(info[:,1]<=1.1*mice))]:
                assert which[0]
                for unit,crit in metrics.items():
                    lab,pair,best=scoring(symbols,crit,which)
                    name=sub.split()[1]
                    rows.append(score_row(name,bins,scheme,unit,len(symbols),which,lab,pair,best))
                    if bins==5 and scheme=='all':common[name,unit]=(which.copy(),lab,pair,best)
    for unit in metrics:
        parts=[common[k,unit]for k in ('Pvalb','Lamp5','Sst')]
        which=np.logical_and.reduce([k[0]for k in parts])
        pp,bb=[np.array([v[j][which[v[0]]] for v in parts]) for j in (2,3)]
        i=bb[:,0].argmax()
        lab=['PV','Lamp5','Sst'][i]+'_'+parts[i][1]
        rows.append(score_row('across',5,'all',unit,len(symbols),which,lab,pp[0],bb.max(0)))
    dump(out/'search250.tsv','class bins scheme scale readouts others best_G score_pair score_G peers_samepair peers_anypair peers_best median_best q95_best',rows)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
