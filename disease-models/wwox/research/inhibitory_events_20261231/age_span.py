"""Descriptive control neighborhood with feature-ID concordance, gene span and normal subfield specificity."""
from subfield import load,arrays,assign,code,weights,A,B,external
import numpy as np
from ordinals import save
from pathlib import Path
import sys,gzip,csv,hashlib,re
from collections import Counter
from scipy.stats import spearmanr
def run(src,bulk,hip):
    genes,z,g=load(src);d,x,h=arrays(genes,z)
    L=dict(assign(h))['AB3'];ok=L=='Exc'
    state=code(x['DCX']+x['SOX11'],z[genes.index('CALB1')].toarray().ravel())
    strata,w,m=weights(ok,d,g,5,state)
    assert m==934
    exclude=set((' '.join([*A.values(),*B.values()])+' Dcx Sox11 Calb1 Adora1 Gabbr1 Gabbr2').upper().split())
    f=gzip.open(src/'GSE158684_ctrl_filtered_features.tsv.gz','rt')
    labels=[(r[0],r[1].upper()) for r in csv.reader(f,delimiter='\t')]
    freq=Counter(l for i,l in labels)
    symbol={l:i for i,l in labels if freq[l]==1}
    ages={}
    for l in gzip.open(bulk/'Mus_musculus.GRCm38.92.gtf.gz','rt'):
        if '\tgene\t' not in l:continue
        r=l.split('\t');k=dict(re.findall(r'(\w+) "([^"]+)"',r[8]))
        if k.get('gene_biotype')=='protein_coding':ages[k['gene_id']]=int(r[4])-int(r[3])+1
    lengths=np.array([ages.get(symbol.get(k),0)for k in genes])
    f=hip/'GSE74985_mergedCount.txt.gz'
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='fc092d3ecf4f556b538cf54aeace8fea27e21f186565c3c060cb0689413250db'
    with gzip.open(f,'rt')as file:
        data=csv.reader(file,delimiter='\t');next(data)
        raw={r[0]:list(map(float,r[1:]))for r in data}
    den=np.sum(list(raw.values()),0)
    ref=np.array([raw.get(symbol.get(k),[0.]*24) for k in genes])/den*1e6
    geo=np.log1p(ref.reshape(-1,8,3).mean(2))
    dev=geo-geo.mean(1,keepdims=True)
    pos=z.sign()
    def metrics(arm):
        u=w*(g==arm)
        return np.stack([pos@u/u.sum(),z@(1e6*u/d)/u.sum()],1)
    ctrl=metrics(0);ko=metrics(1)
    valid=np.array([k not in exclude for k in genes])&(lengths>0)&(ctrl[:,0]>=.02)
    fold=ko[:,1]/ctrl[:,1].clip(1e-10)
    effects=[];panel=[]
    for name in ('ADORA1','GABBR1','GABBR2'):
        j=genes.index(name);assert lengths[j]>0 and geo[j].sum()>0
        for kind in ('ctrl','pooled'):
            sel=ctrl if kind=='ctrl' else (ctrl+ko)/2
            for geo_filter in ('none','span','span_profile'):
                eligible=valid.copy()
                if geo_filter!='none':eligible&=(lengths>=.5*lengths[j])&(lengths<=2*lengths[j])
                if geo_filter=='span_profile':eligible&=(geo.mean(1)>0)
                idx=np.where(eligible)[0]
                z0=np.log(sel[idx]/sel[j])
                if geo_filter=='span_profile':z0=np.column_stack([z0,(dev[idx]-dev[j])/np.sqrt(8)])
                dist=np.linalg.norm(z0,axis=1)
                order=np.argsort(dist,kind='stable')
                for n in (25,50,100):
                    chosen=idx[order[:n]]
                    effects.append([name,lengths[j],fold[j],kind,geo_filter,len(idx),len(chosen),dist[order[n-1]],sum(fold[chosen]<=fold[j]),np.median(fold[chosen]),np.median(lengths[chosen])])
    for a,b in [(0,1.1),(0.15,.4),(.05,.15),(.4,.8)]:
        use=valid&(ctrl[:,0]>=a)&(ctrl[:,0]<b)
        bounds=np.quantile(lengths[use],[.25,.75])
        panel.append([a,b,use.sum(),spearmanr(lengths[use],fold[use]).statistic,*bounds,np.median(fold[use&(lengths<=bounds[0])]),np.median(fold[use&(lengths>=bounds[1])])])
    save('age_span.tsv','gene bases fold selection gate eligible n radius as_low median median_bases',effects)
    save('age_size.tsv','start end n rho q25 q75 lower_fold upper_fold',panel)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
