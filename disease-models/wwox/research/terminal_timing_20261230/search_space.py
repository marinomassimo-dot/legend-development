"""Exploratory donor search space. Fixed technical pairs and all stratum-preserving assignments."""
from pathlib import Path
from collections import defaultdict
from itertools import product,combinations
import numpy as np
import sys,hashlib
from links import read,save
from choices import omissions
def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()
def compare(a,b,d):
    prof=read(d/'qc.tsv')
    meta={x['gsm']:(x['label'],x['sex'])for x in prof}
    keys=sorted(meta)
    assert len(keys)==10
    counts={}
    for x in prof:
        j=int(x['run_order'])-1
        p=(a,b)[j]/(x['srr']+'.counts')
        assert digest(p)==x['hash_counts']
        counts[x['gsm'],j]={t:(int(n),int(h)) for t,n,h,o in map(str.split,p.read_text().splitlines()) if t.count(':')==4 and not t.startswith('Wwox:')}
    common=sorted(set.intersection(*(set(z)for z in counts.values())))
    donors=defaultdict(list)
    for t in common:
        g,ch,x,y,s=t.split(':')
        donors[g,ch,x if s=='+'else y].append(t)
    focus=('Gabrg2','Snap25')
    rows=[];dist=[]
    for qi,q in enumerate(('n','high')):
        sites=[]
        for (g,ch,pos),tags in sorted(donors.items()):
            if len(tags)<2 or g in focus:continue
            u=np.array([[[counts[k,j][t][qi] for t in tags]for k in keys]for j in range(2)])
            total=u.sum(2)
            if total.min()<20:continue
            used=np.flatnonzero(u.sum((0,1)))
            for i in used[:1] if len(used)==2 else used:
                f=u[:,:,i].sum()/total.sum()
                if min(f,1-f)>=.01:
                    sites.append((g,100*u[:,:,i]/total))
        names=[z[0]for z in sites]
        base=sorted(set(names))
        tab={(t['gene'],int(t['order'])-1,t['gsm']):100*int(t['includes'])/(int(t['includes'])+int(t['other'])) for t in read(d/'adult_by_label.tsv') if t['order']!='sum' and t['quality']==q}
        data=np.asarray([z[1]for z in sites]+[[[tab[g,j,k] for k in keys]for j in range(2)]for g in focus])
        for mark,removed in omissions(keys).items():
            valid=[i for i,k in enumerate(keys)if k!=removed]
            groups=[[i for i in valid if meta[keys[i]][1]==z]for z in ('M','F')]
            actual={i for i in valid if meta[keys[i]][0]=='P47T'}
            options=list(product(*(combinations(z,len(actual.intersection(z)))for z in groups)))
            w=np.zeros((len(options),len(keys)))
            loc=None
            for n,pick in enumerate(options):
                if set(pick[0]+pick[1])==actual:loc=n
                for pop,group in zip(groups,pick):
                    for i in pop:w[n,i]=.5/len(group) if i in group else -.5/(len(pop)-len(group))
            assert loc is not None and np.max(np.abs(w.sum(1)))<1e-8
            y=data@w.T
            scale=np.sqrt(np.mean(y*y,axis=2,keepdims=True))
            z=np.divide(abs(y),scale,out=np.zeros_like(y),where=scale>1e-10)
            score=np.where(y[:,0]*y[:,1]>0,z.min(1),0)
            goal=score[-2:,loc].min()
            ix=next(x for x in read(d/'choice_pair.tsv') if x['quality']==q and x['labels']==mark)
            assert abs(float(ix['pair_score'])-goal)<1e-6
            alt=np.array([score[[i for i,t in enumerate(names)if t==g]].max(0) for g in base])
            for universe,agg in [('others',alt),('incl_pair',np.vstack((alt,score[-2:])))]:
                n=(agg>=goal-1e-10).sum(0)
                rows.append([q,mark,universe,len(sites)+(2 if universe=='incl_pair'else 0),len(agg),len(n),goal,int(n[loc]),int((n>=2).sum()),float(np.median(n))])
                for i in sorted(set(n)):dist.append([q,mark,universe,i,int(sum(n==i))])
    save(d/'search.tsv','quality labels universe branches genes assignments threshold observed_genes allocations_two_or_more median_genes',rows)
    save(d/'search_dist.tsv','quality labels universe gene_count assignments',dist)
if __name__=='__main__':compare(*map(Path,sys.argv[1:]))
