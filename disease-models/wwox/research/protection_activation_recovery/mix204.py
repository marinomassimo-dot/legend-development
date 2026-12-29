"""Bounds conditional on fixed public profiles, not tissue deconvolution.
From repository root: python3 /path/to/mix204.py LONG_CACHE OUTPUT
"""
from subunit204 import *
from profiles177 import reference,CELL
from extract195 import loadmatrix
from itertools import product
def run(d,out):
    gs,x=reference()
    keys=[g for g in panel if g.upper()in gs]
    fpkm={g:x[gs.index(g.upper())]for g in keys}
    save(out,'sorted','gene type replicate1 replicate2 mean',[[g,c,*v,v.mean()] for g,xg in fpkm.items() for c,v in zip(CELL,xg)])
    ranges=[]
    pairs=[('Pcca','Pccb'),('Mccc1','Mccc2'),('Slc5a6','Hlcs')]
    for a,b in pairs:
        if not set([a,b])<=fpkm.keys():continue
        for i,j in product(['mean',0,1],repeat=2):
            def grab(g,r):
                return fpkm[g].mean(1)if r=='mean'else fpkm[g][:,r]
            aa,bb=grab(a,i),grab(b,j)
            idx=(aa>0)&(bb>0)
            r=aa[idx]/bb[idx];ids=np.array(CELL)[idx]
            ranges.append([a,b,i,j,len(ids),ids[r.argmin()],r.min(),ids[r.argmax()],r.max(),r.min()/r.max()])
    save(out,'hull','numerator denominator rep1 rep2 n low_type low high_type high min_fold',ranges)
    check(d,'long195.sha256')
    with (out/'tx204.tsv').open()as f:
        names={r['stable']:r['gene']for r in csv.DictReader(f,delimiter='\t')}
    m,keys,mat=loadmatrix(d,set(names))
    agg={}
    for i,(g,t)in enumerate(keys):
        if names[g]not in agg:agg[names[g]]=np.zeros(len(m))
        agg[names[g]]+=mat[i]
    co=[];summary=[]
    for reg,c in product(['VisCortex','Hippocampus'],['All','ExciteNeuron','InhibNeuron','Astro','Oligo','Endothelial']):
        r=(m[:,2]==reg)&((m[:,4]==c)if c!='All'else True)
        if not r.any():continue
        for age in ['P14','P21','P28','P56']:
            k=r&(m[:,0]==age)
            allm=sorted(set(m[k,1]))
            for a,b in pairs:
                if not set([a,b])<=agg.keys():continue
                vals=[]
                for l in [*allm,'Total']:
                    u=k&(m[:,1]==l)if l!='Total' else k
                    x1,x2=agg[a][u].sum(),agg[b][u].sum()
                    ratio=x1/x2 if x2>0 else np.nan
                    vals.append((x1,x2,ratio))
                    co.append([reg,c,age,l,a,b,u.sum(),x1,x2,ratio])
                if len(vals)==3:
                    summary.append([reg,c,age,a,b,*vals[-1],*vals[0],*vals[1]])
    save(out,'age','region cell age specimen a b profiles x y ratio',co)
    save(out,'split','region cell age a b total_a total_b total_ratio replicate1_a replicate1_b replicate1_ratio replicate2_a replicate2_b replicate2_ratio',summary)
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
