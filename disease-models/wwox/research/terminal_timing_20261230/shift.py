"""Diagnostic-only common shift. Direct exon PSI vs annotated reference and choice of scaling."""
import math,sys
from itertools import product
from pathlib import Path
from statistics import mean
from links import read,save
def logit(p):return math.log(p/(1-p))
def identity(p):return p
d=Path(sys.argv[1])
normal={(r['gene'],r['area'],r['age']):r for r in read(d/'normal.tsv') if r['type']=='ExciteNeuron'}
p17=read(d/'postnatal.tsv')
def learned(model,g,f,skip):
 a={a:mean(float(r['share']) for r in p17 if r['gene']==g and r['model']==model and r['arm']==a and r['library']!=skip)for a in ('control','loss')}
 return f(a['loss'])-f(a['control'])
out=[]
for model in sorted({r['model']for r in p17}):
    region='Hippocampus' if model.endswith('_H')else 'VisCortex'
    for ref,f in product(['exon','share'],[identity,logit]):
        for g in ['Nptn','Gabrg2','Snap25']:
            a,b=[float(normal[g,region,day][ref]) for day in ['P14','P21']]
            values=['NA']*3
            if a!=b and (f==identity or 0<a<1 and 0<b<1):
                def shift(k):return 7*learned(model,g,f,k)/(f(b)-f(a))
                omit=[shift(k) for k in sorted({r['library']for r in p17 if r['model']==model})]
                values=[shift(None),min(omit),max(omit)]
            out.append([model,g,ref,f.__name__,a,b,*values])
save(d/'shifts.tsv','model gene ref scale early late equivalent min max',out)
