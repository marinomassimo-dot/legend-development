"""Exploratory follow-up after buffer275. Public tag and denominator stress checks.
From the root with cycle 176/177/178 pinned files. python3 family275.py OUTPUT
"""
from repeated216 import counts, REGIONS, tagsets, design, test, reference, write_table, profile
from buffer275 import A,B,syn,signed
from pathlib import Path
import numpy as np
import sys,csv,gzip,hashlib
def emit(out,name,head,rows):
    write_table(out/(name+'275.tsv'),head,[[round(float(x),6) if isinstance(x,(float,np.floating)) else x for x in row]for row in rows])
def profile_test(out):
    names,data=counts()
    tags,shared=tagsets(names)
    genes,raw=reference()
    refs=raw.mean(2)
    result=[]
    near=[];pairs=[]
    for group,participants,regions in [('forebrain',tags,REGIONS[:3]),('complete',shared,REGIONS)]:
        k=design(names,participants,regions)
        genes1=[i for i,g in enumerate(genes)if g in data and np.min(data[g][k])>0 and refs[i].sum()>=1]
        syms=[genes[i]for i in genes1]
        v=np.log2(np.stack([data[g][k]for g in syms]))
        synref=np.mean([np.log2(data[g][k])for g in syn],axis=0)
        for contrast,d in [('ratio',v[syms.index(A)]-v[syms.index(B)]),('a8',v[syms.index(A)]-synref),('a10',v[syms.index(B)]-synref)]:
            for r,d1 in zip([*regions,'mean_region'],[*d,d.mean(0)]):
                result.append([group,len(participants),r,contrast,*test(d1,participants)])
        # Match without genotype by unperturbed reference profiles and pooled abundance.
        for rep in [0,1,2]:
            xx=(refs if rep==0 else raw[:,:,rep-1])[genes1]
            prof=np.sqrt(xx/np.maximum(xx.sum(1,keepdims=True),1e-8))
            lev=v.mean((1,2))
            pool=np.flatnonzero((xx.sum(1)>=1)&~np.isin(syms,[A,B]+syn))
            picks=[]
            for g in [A,B]:
                i=syms.index(g)
                d=((prof-prof[i])**2).sum(1)/2+((lev-lev[i])/8)**2
                cut=pool[np.argsort(d[pool],kind='stable')[:100]]
                picks.append(cut)
                near.append([group,rep,g,round(prof[i,1]**2,4),','.join(syms[j]for j in cut)])
            ko=np.array(['P47T/P47T' in t for t in participants])
            dif=v[:,:,ko].mean(2)-v[:,:,~ko].mean(2)
            observed=dif[syms.index(A)]-dif[syms.index(B)]
            for count in (25,50,100):
                left,right=(u[:count] for u in picks)
                val=dif[left,None,:]-dif[None,right,:]
                val=val[left[:,None]!=right[None,:]]
                pairs.append([group,rep,count,len(val),(val<0).all(1).sum(),(val<=observed+1e-10).all(1).sum(),(val.mean(1)<=observed.mean()+1e-10).sum(),2**observed.mean(),2**np.median(val.mean(1))])
    emit(out,'tags','tagset n region contrast fold loo_min loo_max male female equal_sex extreme restricted_labels',result)
    emit(out,'nearest','tagset ref_rep target neuron_fraction matches',near)
    emit(out,'specific','tagset ref_rep neighbours n_pairs below_all as_low_all as_low_mean observed mean_pair_median',pairs)

def human(out):
    f=Path('files/geo/GSE126075/GSE126075_TPMexpression_all_genes_all_samples_merged.txt.gz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='7e51e3cffa7491a7778a23516fd6e8bbe601b62cb5223536885a401219a392c2'
    with gzip.open(f,'rt')as h:
        assert next(h).split()==['Gene','hNSC','Neurons','hNSC_WWOX_del','Neurons_WWOX_del']
        d={k:np.array(r,float) for k,*r in csv.reader(h,delimiter='\t')}
    result=[]
    assert B not in d
    for i,stage in enumerate(['hNSC','neurons']):
        x={k:y[i+2]/y[i]for k,y in d.items()if y[i]>0 and y[i+2]>0}
        r=np.median(list(x.values()))
        available=[g for g in syn if g in x]
        s=np.exp(np.log([x[g]for g in available]).mean())
        result.append([stage,len(x),A,x[A],r,x[A]/r,len(available),x[A]/s])
    emit(out,'h9','stage positive measured raw median scaled syn_available syn_relative',result)
if __name__=='__main__':
    out=Path(sys.argv[1]);profile_test(out);human(out)
