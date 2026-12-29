"""Cross-check beta partners and the exploratory FXYD rival with neuron normalization and sex sensitivity."""
from pathlib import Path
import numpy as np,csv,sys
P=Path(__file__).parent
here=P/'bulk.py'
context={'__file__':str(here)}
p=here.read_text().split("with (P/'bulk.tsv')")[0]
exec(compile(p.replace('Atp1a1 Atp1a3','Atp1a1 Atp1a3 Rbfox3 Map2 Tubb3 Syn1 Syp Snap25'),str(here),'exec'),context)
ctx=context['ctx']
with (P/'balances.tsv').open('w') as stream:
    w=csv.writer(stream,delimiter='\t',lineterminator='\n')
    w.writerow('series numerator denominator ctrl loss pooled sex_standardized male_only female_only'.split())
    for tag,n in ctx['sizes'].items():
        def g(name):return {l:v for model,l,a,v in ctx['raw'] if model==tag and a==name}
        labels=list(g('Glul'))
        def val(s):
            if s=='unit':return np.ones(len(labels))
            d=g(s)
            if list(d)!=labels:return np.full(len(labels),np.nan)
            return np.array(list(d.values()))
        neuro='Rbfox3 Map2 Tubb3 Syn1 Syp Snap25'.split()
        for a,b in [('Atp1a2','Atp1b2'),('Atp1b2','Atp1b1'),('Fxyd6','Fxyd1'),('Fxyd1','Atp1a2'),('Fxyd6','unit'),('Fxyd6','neuronal'),('Atp1a2','astro'),('Ckb','Atp1a2')]:
            den=val(b) if b!='neuronal' else np.exp(np.mean(np.log(np.stack([val(s) for s in neuro])),axis=0))
            if not np.all(np.isfinite(den)) or np.min(den)<=0:continue
            u=val(a)/den
            fold=u[n:].mean()/u[:n].mean()
            extra=['NA']*3
            if tag.startswith('P47T'):
                male=np.array([i.rsplit('_',1)[1][0]=='M' for i in labels])
                a0=np.arange(len(labels))<n
                means=np.array([[np.mean(u[sex&arm]) for arm in [a0,~a0]] for sex in [male,~male]])
                extra=np.round([means[:,1].mean()/means[:,0].mean(),*(means[:,1]/means[:,0])],5)
            w.writerow([tag,a,b,n,len(labels)-n,round(fold,5),*extra])
