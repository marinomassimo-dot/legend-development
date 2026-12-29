"""Evaluate consistency of glutamate transporter and antioxidant responses.
From repository root, python3 balance237.py OUT.
"""
from repeated216 import *
from profiles177 import reference,CELL
from capacity226 import pan
import junction215 as j
def save(out,k,header,rows):
    write_table(out/(k+Path(__file__).stem[-3:]+'.tsv'),header,[[('NA' if not np.isfinite(t) else round(float(t),7)) if isinstance(t,(float,np.floating)) else t for t in r]for r in rows])
def run(out):
    features='GSR GCLC GCLM GSS GPX1 SLC1A2 SLC1A3 SLC7A11 NQO1 PGD G6PDX IDH1 ME1 GJA1 ATP1A2 KCNJ10 SLC6A11 ALDH7A1 WWOX'.split()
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
            for h in ['scale','AS','SYN','MIT','SLC1A2','SLC1A3','ALDH1L1','AQP4','SOX9','HEPACAM','GSR','GSS','GCLC','GCLM','PGD']:
                if (h!='scale'and h not in obs)or g==h:continue
                y=obs[g]-obs.get(h,0.)
                fold=lambda j:2**(y[j&~c].mean()-y[j&c].mean())
                om=[fold(np.arange(len(c))!=i)for i in range(len(c))]
                summary.append([study,layer,g,h,len(c),fold(c|~c),min(om),max(om),2**(q[k]@y)if q is not None else np.nan, sum(abs(q@y)>=abs(q[k]@y)-1e-10)if q is not None else 0, len(q) if q is not None else 0])
    save(out,'direction','study layer gene ref n ratio low high sexbalanced extreme labels',summary)
    save(out,'base','study layer gene column group raw centered_log2',per)
    save(out,'missing','study layer gene columns positive',missing)
    names,x=reference()
    save(out,'origin','gene '+' '.join(CELL),[[g,*x[names.index(g)].mean(1)]for g in features if g in names])
if __name__=='__main__':run(Path(sys.argv[1]))
