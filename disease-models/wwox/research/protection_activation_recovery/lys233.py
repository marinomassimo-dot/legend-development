"""Evaluate consistency of upstream and downstream lysine branch.
From repository root, python3 lys233.py OUT.
"""
from repeated216 import *
from profiles177 import reference,CELL
from capacity226 import pan
import junction215 as j
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def run(out):
    features='AASS ALDH7A1 PIPOX AADAT DHTKD1 GCDH SLC25A29 SLC25A21 GAD2 PDXK PDXP ABAT ALDH5A1 SRR PCCA PCCB'.split()
    j.genes=sorted(set(features+' '.join(pan.values()).split()))
    per=[];summary=[];missing=[]
    for study,layer,x,c,allrows,q,k in j.datasets():
        if study=='GSE156243':
            un=counts()[1]
            j.genes=[v for v in j.genes if v in un]
        m=np.log2(allrows[(allrows>0).all(1)])
        scale=np.median(m-m.mean(1,keepdims=True),0)
        obs={g:np.log2(u)-scale for g,u in x.items()if min(u)>0}
        for z,group in pan.items():
            if all(g in obs for g in group.split()):obs[z]=np.mean([obs[g]for g in group.split()],0)
        for g in features:
            if g not in obs:
                missing.append([study,layer,g,len(c),sum(x[g]>0)if g in x else 'absent'])
                continue
            per.extend([[study,layer,g,i,'ctrl'if c[i]else 'mut',x[g][i],val]for i,val in enumerate(obs[g])])
            for h in ['scale','ALDH7A1','AS','SYN','MIT','PDXK','PDXP','ABAT','PCCB']:
                if (h!='scale'and h not in obs)or g==h:continue
                y=obs[g]-obs.get(h,0.)
                fold=lambda j:2**(y[j&~c].mean()-y[j&c].mean())
                om=[fold(np.arange(len(c))!=i)for i in range(len(c))]
                summary.append([study,layer,g,h,len(c),fold(c|~c),min(om),max(om),2**(q[k]@y)if q is not None else np.nan])
    save(out,'direction','study layer gene ref n ratio low high sexbalanced',summary)
    save(out,'base','study layer gene column group raw centered_log2',per)
    save(out,'missing','study layer gene columns positive',missing)
    names,x=reference()
    save(out,'origin','gene '+' '.join(CELL),[[g,*x[names.index(g)].mean(1)]for g in features if g in names])
if __name__=='__main__':run(Path(sys.argv[1]))
