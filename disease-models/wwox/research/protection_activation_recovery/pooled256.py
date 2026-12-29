"""Public GSE158684. Metadata, depth-overlap summaries, coding transcript span sensitivity.
python3 pooled256.py OUT from root with pinned research inputs. Python 3, NumPy.
Never save per-profile outputs or unpublished features.
"""
from pathlib import Path
import numpy as np
import gzip,sys,re,importlib.util
import mix179
from interaction249 import dump
from collections import Counter
import itertools

def inputs():
    spec=importlib.util.spec_from_file_location('public_reader',mix179.READER)
    r=importlib.util.module_from_spec(spec);spec.loader.exec_module(r)
    return r.check_inputs()
class Counts:
    def __init__(self):
        self.paths=inputs()
        tags=[];mats=[]
        for group in ('ctrl','ko'):
            def source(suffix):
                return gzip.open(next(p for p in self.paths if f'_{group}_filtered_{suffix}' in p.name),'rt')
            with source('features')as f:
                features=[tuple(b.split()[:2])for b in f]
            tags.append(features)
            with source('matrix')as f:
                g,n,k=map(int,next(row for row in f if not row.startswith('%')).split())
                u,c,y=np.fromstring(f.read(),dtype=np.int32,sep=' ').reshape(-1,3).T
            assert len(y)==k and len(features)==g and min(y)>0
            x=np.zeros((n,g),dtype=np.uint16)
            x[c-1,u-1]=y
            assert x.sum()==y.sum()
            mats.append(x)
        assert tags[0]==tags[1]
        self.ids,self.names=zip(*features)
        self.id={v.upper():i for i,v in enumerate(self.names)}
        self.unique=Counter(j.upper()for j in self.names)
        self.arm=np.repeat([0,1],[len(v)for v in mats])
        self.x=np.vstack(mats);self.depth=self.x.sum(1)
        assert (self.depth>0).all() and len(set(self.ids))==g
        self.genes=len(self.names)
        self.broad={k:self.calls(v) for k,v in mix179.PANELS.items()}
    def loc(self,genes):
        names=genes.upper().split()
        assert all(self.unique[g]==1 for g in names),[g for g in names if self.unique[g]!=1]
        return [self.id[g] for g in names]
    def get(self,g):return self.x[:,self.loc(g)]
    def calls(self,g):return (self.get(g)>0).sum(1)
    def select(self):
        broad=self.broad
        legit=lambda g:(broad[g]>=2)&(np.stack([n<2 for k,n in broad.items()if k!=g]).all(0))
        out={g:legit(g) for g in ['Exc','Inh','Astro','Oligo','Endo','Myeloid']}
        neuron=self.calls('RBFOX3 CAMK2A SLC17A7 SATB2 GAD1 GAD2 SLC32A1 SYN1 SNAP25 SYT1 MAP2')
        alt=self.calls('ALDH1L1 SOX9 GLUL HEPACAM')>=2
        out['A_alt']=alt&np.stack([v<2 for k,v in broad.items()if k!='Astro']).all(0)
        out['A_quiet']=out['A_alt']&(neuron==0)
        committed=self.calls('MYRF OPALIN CLDN11')>=2
        prog=self.calls('PDGFRA CSPG4 VCAN')
        out['OL_late']=committed&(prog==0)&(neuron<=1)&(broad['Astro']<=1)
        out['OL_clean']=out['OL_late']&(neuron==0)&(broad['Oligo']>=1)
        out['OL_early']=out['Oligo']&(prog>0)&(~committed)
        out['E_quiet']=out['Exc']&(self.calls('ALDH1L1 SOX9 SLC1A3 HEPACAM AQP4 ALDOC GJA1 ATP1A2')==0)
        dg=self.calls('PROX1 C1QL2')>0
        early=self.calls('DCX SOX11')>0
        out['E_DG']=out['Exc']&dg
        out['E_other']=out['Exc']&~dg
        out['E_DG_early']=out['E_DG']&early
        out['E_DG_rest']=out['E_DG']&~early
        out['E_nonDG_Wfs1']=out['E_other']&(self.calls('WFS1')>0)
        out['E_nonDG_other']=out['E_other']&(self.calls('WFS1')==0)
        return out
    def weight(self,mask,bins,patterns=None):
        d,a=self.depth,self.arm
        vals=[np.searchsorted(np.quantile(d[mask],np.arange(1,bins)/bins),d)]
        if patterns is not None:vals.extend(patterns)
        _,strata=np.unique(np.stack(vals).T,axis=0,return_inverse=True)
        counts=np.array([np.bincount(strata[mask&(a==k)],minlength=strata.max()+1)for k in range(2)])
        mins=counts.min(0)
        w=np.zeros(len(d))
        w[mask]=mins[strata[mask]]/counts[a[mask],strata[mask]]
        assert np.allclose([w[a==k].sum()for k in range(2)],mins.sum())
        return int(mins.sum()),w
    def layer(self,w,indices=None):
        # Weighted mean profile CPM, aggregate counts and detection on retained support.
        e=[]
        for k in (0,1):
            keep=(w>0)&(self.arm==k)
            v=self.x[keep] if indices is None else self.x[np.ix_(keep,indices)]
            z=w[keep]
            p=(z/self.depth[keep])@v*1e6/z.sum()
            e.append([p,v.sum(0),z@(v>0)/z.sum(),keep.sum()])
        return e
    def span(self):
        ann={};bad=set()
        with gzip.open(next(p for p in self.paths if p.name.endswith('.fa.gz')),'rt')as f:
            for line in f:
                if not line.startswith('>')or 'transcript_biotype:protein_coding 'not in line:continue
                k=re.search(r'chromosome:GRCm38:([^:]+):(\d+):(\d+):[+-]?1 gene:(ENSMUSG\d+)',line)
                if not k:continue
                chrom,left,right,g=k.groups();left,right=int(left),int(right)
                if g not in ann:ann[g]=chrom,left,right
                c,l,r=ann[g]
                if c!=chrom:bad.add(g)
                ann[g]=c,min(l,left),max(r,right)
        return np.array([ann[g][2]-ann[g][1]+1 if g in ann and g not in bad else 0 for g in self.ids])
def run(o):
    d=Counts();span=d.span()
    rows=[];support=[];ranks=[]
    names='WWOX SLC4A4 SLC9A1 GCLC GSR SLC1A2 ATP1A2 ADRA1A GJA1 GJB6 HCN2 ITPR2'
    j=d.loc(names)
    for name,mask in d.select().items():
        for bins in [1,5,10]:
            wt,w=d.weight(mask,bins)
            if wt==0:continue
            u,v=d.layer(w)
            support.append([name,bins,wt,*[sum(mask&(d.arm==a))for a in (0,1)],u[3],v[3]])
            ratio=np.divide(v[0],u[0],out=np.full(d.genes,np.nan),where=u[0]>0)
            for i in j:
                rows.append([name,bins,wt,d.names[i],d.ids[i],span[i],u[1][i],v[1][i],u[0][i],v[0][i],u[2][i],v[2][i],ratio[i]])
            if bins!=5:continue
            for i in j:
                if not np.isfinite(ratio[i])or not span[i]:continue
                for what,ref in [('mean',(u[0]+v[0])/2),('control',u[0])]:
                    for scale in [1.5,2.,4.]:
                        where=(ref>=ref[i]/scale)&(ref<=ref[i]*scale)&(span>=span[i]/scale)&(span<=span[i]*scale)
                        where&=np.isfinite(ratio)&((u[1]+v[1])>=10)
                        where[i]=False
                        q=ratio[where]
                        ranks.append([name,d.names[i],span[i],ratio[i],what,scale,len(q),sum(q<=ratio[i]),sum(q>=ratio[i]),np.median(q) if len(q)else np.nan])
    dump(o/'profile256.tsv','group bins overlap gene id coding_span ctrl_UMI loss_UMI ctrl_CPM loss_CPM ctrl_detection loss_detection fold',rows)
    dump(o/'source256.tsv','group bins overlap initial_C initial_K retained_C retained_K',support)
    dump(o/'span256.tsv','group gene bp fold signal matching_factor others no_higher no_lower median_other',ranks)
if __name__=='__main__':run(Path(sys.argv[1]))
