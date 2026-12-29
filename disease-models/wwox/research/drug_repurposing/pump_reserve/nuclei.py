"""Public mouse nuclear RNA using existing gates. Leave FXYD1 out of staging."""
from pathlib import Path
import numpy as np,sys,csv,hashlib
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P.parent/'astro_carbon'))
import feedback as f
from collections import defaultdict
F=Path(sys.argv[1])
genes='Atp1a2 Atp1a1 Atp1a3 Atp1b1 Atp1b2 Atp1b3 Fxyd1 Fxyd6 Slc1a2 Slc1a3 Slc9a1 Ckb Slc6a8 Kcnj10 Gjb6 Gja1'.split()
original=f.st.stages
def held(root):
    return {k:[g for g in v if g not in genes] for k,v in original(root).items()}
f.st.stages=held
assert not set(genes)&set(sum(held(F).values(),[]))
f.st.test=sorted(set(genes+f.st.test))
for row in csv.DictReader(open(P.parent/'astro_carbon/inputs.tsv'),delimiter='\t'):
    if row['file'].startswith('GSE158684'):
        assert hashlib.sha256((F/'geo/GSE158684'/row['file']).read_bytes()).hexdigest()==row['sha256']
def divide(a,b):return a/b if b else np.nan
def data(arms,policy,allow=None):
    sets=[f.gate(*a,'astro',policy) for a in arms]
    n=[int(i.sum()) for i,_ in sets]
    y=np.repeat([0,1],n)
    def get(g):
        return np.concatenate([((d-m['Ttr']) if g=='depth' else m[g] if g in m and g not in ['earlyall','lateall'] else h[g])[i] for (d,m,h),(i,x) in zip(arms,sets)])
    z={g:get(g) for g in genes}
    z['depth']=get('depth')
    stage=get('lateall')-get('earlyall')
    stress=(get('stress')+(get('Gfap')>0))>0
    Q=np.digitize(stage,np.unique(np.quantile(stage,[.33,.67])))
    def match(bw,off,gate,restrict='all'):
        keys=[np.floor(bw*np.log2(z['depth']/500)+off/8),np.minimum(get('line'),5),Q,stress]
        if gate:keys+=[get('Ttr')>0]
        groups=defaultdict(list)
        for i,k in enumerate(zip(*keys)):
            if allow is not None and not allow[i]:continue
            if restrict=='all' or stress[i]==(restrict=='marker'):groups[k].append(i)
        v=np.zeros((2,len(y)))
        for ids in groups.values():
            parts=[np.array([i for i in ids if y[i]==k],int) for k in (0,1)]
            mass=min(map(len,parts))
            if mass:
                for k,ix in enumerate(parts):v[k,ix]=mass/len(ix)
        return v
    weights={'raw':np.stack([y==0,y==1]).astype(float),'overlap':f.overlap(np.concatenate([x[i] for i,x in sets]),y)[0]}
    for r in ('marker','undetected'):weights[r]=match(1,0,False,r)
    for bw in range(1,5):
        for off in range(8):
            for flag in [0,1]:
                weights[f's{bw}.{off}.{flag}']=match(bw,off,flag)
    return z,weights
def run():
    arms=f.st.prepare(F)
    rows=[];co=[]
    for policy in ['full','clean','wide','noTtr']:
        z,ww=data(arms,policy)
        for name,v in ww.items():
            n=v>0
            if not min(n.sum(axis=1)):continue
            w=v/v.sum(axis=1,keepdims=True)
            for tag in genes+'Atp1a2/Atp1b2 Atp1a2/Slc1a2 Atp1a2/Slc1a3 Atp1a1/Atp1a2 Atp1b2/Atp1b1 Fxyd1/Atp1a2 Ckb/Atp1a2'.split():
                g,_,ref=tag.partition('/')
                a=z[g];d=z[ref or 'depth']
                level=(w@a)/(w@d)
                rows.append([policy,name,tag,*n.sum(axis=1),*np.round(1/(w*w).sum(axis=1),2),*(n@a).astype(int),*(n@(a>0).astype(int)),*np.round(level*(1 if ref else 1e6),4),round(divide(*level[::-1]),5)])
            if name in ['raw','overlap','s1.0.0','s2.0.0','marker','undetected']:
                for key in ['Atp1a2 Atp1b2','Atp1a2 Atp1b1','Atp1a2 Fxyd1','Atp1a2 Atp1b2 Fxyd1','Atp1a1 Atp1b2','Atp1a2 Atp1b2 Ckb','Atp1a2 Atp1b2 Slc6a8']:
                    both=np.all([z[g]>0 for g in key.split()],axis=0)
                    rates=w@both
                    co.append([policy,name,key,*n.sum(axis=1),*(n @ both.astype(int)),*np.round(rates,5)])
    def out(file,cols,values):
        with (P/(file+'.tsv')).open('w') as stream:
            writer=csv.writer(stream,delimiter='\t',lineterminator='\n');writer.writerow(cols.split());writer.writerows(values)
    out('support','gate method target ctrl loss essC essL umiC umiL hitC hitL valueC valueL fold',rows)
    out('joint','gate method targets ctrl loss positiveC positiveL fractionC fractionL',co)
if __name__=='__main__':run()
