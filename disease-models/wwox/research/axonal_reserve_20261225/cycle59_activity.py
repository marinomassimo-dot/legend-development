"""Public P47T relative expression sensitivity with exact within-sex reassignments."""
import numpy as np
from pathlib import Path
from itertools import combinations
import hashlib,sys
import transition
from pv_transfer import save
p,out=map(Path,sys.argv[1:3])
for line in Path(__file__).with_name('transition.sha256').read_text().splitlines():
    sha,name=line.split()
    if name.startswith('GSE215425'):assert hashlib.sha256((p/name).read_bytes()).hexdigest()==sha
rows=[]
for region,y,loss,lookup,sex in transition.read(p,'GSE215425',{}):
    for ref in ['Fos Arc Egr1','Syn1 Snap25 Syt1 Map2','Fos','Arc','Egr1']:
        ids=[lookup[g] for g in ['Nptx2']+ref.split()]
        assert y[ids].min()>0
        z=np.log2(y[ids])
        v=z[0]-z[1:].mean(0)
        def effect(a):
            return np.mean([v[a&(sex==s)].mean()-v[~a&(sex==s)].mean() for s in ['M','F']])
        observed=effect(loss)
        sims=[]
        for i in combinations(range(len(v)),sum(loss)):
            a=np.isin(np.arange(len(v)),i)
            if sum(a&(sex=='M'))==sum(loss&(sex=='M')):sims.append(effect(a))
        med=np.median(v[loss])-np.median(v[~loss])
        above=sum(np.greater.outer(v[loss],v[~loss]).ravel())
        rows.append([region,ref,2**observed,2**med,above,sum(loss)*sum(~loss),sum(abs(s)>=abs(observed)-1e-10 for s in sims),len(sims)])
save(out/'cycle59_activity.tsv','region denominator balanced median greater_pairs all_pairs extreme assignments',rows)
