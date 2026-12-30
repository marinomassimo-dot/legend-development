"""Composition-only bounds for cerebellum. Run bound315.py DIRECTORY_WITH_BROAD315_AND_OUTPUT.
Bound the per-class RNA share ratio and vary the global scale independently.
"""
from feasible314 import np,csv,Path,sys,HERE,counts,FAMILIES,dump,labels,baseline,coverage
from scipy.optimize import linprog
from collections import defaultdict

CELL=['Astrocyte','Bergmann-glia','Neurons','Oligos','Immune','Vascular']
MARKERS=[('astro','ALDH1L1 AQP4 SLC1A3 GJA1'),('neuron','SYT1 SNAP25 SYP RBFOX3'),
    ('oligo','MOG MBP MAG OPALIN'),('immune','P2RY12 TREM2 CX3CR1 AIF1'),('vascular','CLDN5 PECAM1 ESAM KDR')]
PAIR=['NPTN','BSG']

def allows(x,y,b,scale,eps):
    # For numerical stability row-normalize. With fixed overall scale the search is linear.
    n=x.shape[1];r=y[:,None]*x;I=np.eye(n)
    H=np.block([[-eps*r,x],[r/eps,-x],[-scale*b*I,I],[scale*I/b,-I]])
    eq=np.zeros((2,2*n));eq[0,:n]=1;eq[1,n:]=1
    v=linprog(np.r_[np.zeros(2*n),1],A_ub=np.c_[H,np.r_[-np.ones(2*len(x)),np.zeros(2*n)]],
            b_ub=np.zeros(len(H)),A_eq=np.c_[eq,[0,0]],b_eq=[1,scale],
            bounds=[(.0001,None)]*(2*n)+[(None,None)],method='highs',
            options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
    if not v.success:raise RuntimeError(v.message)
    c,k=np.split(v.x[:-1],2)
    assert np.all((k/c/scale<=b+1e-5)&(k/c/scale>=1/b-1e-5))
    p=(x @ k)/(x @ c)
    return bool(np.all(np.maximum(p/y,y/p)<=eps+1e-6))

def fit(x,y,b,scale):
    x=x/x.mean(1)[:,None]
    if b==1:return max(max(y/scale),max(scale/y))
    lo,hi=1.,max(max(y/scale),max(scale/y))+1e-5
    for _ in range(13):
        mid=np.sqrt(lo*hi)
        if allows(x,y,b,scale,mid):hi=mid
        else:lo=mid
    return hi

def run(out):
    seq,t=counts()
    cb=np.array([i.startswith('CB_')for i in seq])
    m,s,w,j=labels(np.array(seq)[cb])
    names=sum([a.split()for k,a in MARKERS],[])+PAIR
    y={k:np.exp(np.log(t[k][cb]) @ w[j]) for k in names}
    rows=[z for z in csv.DictReader(open(HERE/'panel313.tsv'),delimiter='\t')
          if z['region']=='CB' and z['omitted_gene']=='-' and z['panel'] in ['astrocyte','oligodendrocyte','endothelial']]
    from path313 import PANELS
    checked=[]
    for z in rows:
        k=z['target'],z['panel'];n,g=k
        den=np.exp(np.mean([np.log(t[a][cb]) @ w[j] for a in PANELS[g].split()]))
        baseline('panel',y[n]/den,float(z['relative']),axes=[('libraries',len(m))],
         reference_axes=[('libraries',7)],settings=k,reference_settings=(z['target'],z['panel']),atol=6e-8)
        checked.append(k)
    assert coverage('panel313',[(r['target'],r['panel'])for r in rows],checked,
                    required=['relative'],available=rows[0])['status']=='complete'
    q=defaultdict(dict)
    for r in csv.DictReader(open(out/'broad315.tsv'),delimiter='\t'):
        q[r['age']][r['group'],r['gene']]=float(r['mean_cpm'])
    assert sorted(q)==['p19','p25']
    scale=np.exp(np.mean([np.log(y[a])for a in names[:-2]]))
    results=[]
    for age in ['both','p19','p25']:
        x=np.mean([[[u[g,a]for g in CELL]for a in names]for z,u in q.items()if z==age or age=='both'],0)
        assert np.all(x.sum(1)>0)
        z=np.array([y[a]for a in names])
        for mult in [1.,.90,1.10] if age=='both' else [1.]:
            for b in [1.,1.25,2.,5.]:
                for omit in ['none']+([g for g,v in MARKERS] if age=='both'and mult==1. else []):
                    ok=[i for i in range(len(names)-2) if MARKERS[i//4][0]!=omit]
                    for add,cols in [('markers',ok),('plusBoth',ok+[-2,-1])]:
                        results.append([age,mult,scale*mult,b,omit,add,len(cols),fit(x[cols],z[cols],b,scale*mult)])
    dump(out/'bound315.tsv','profiles relative_scale scale share_bound dropped included n error_factor',results)
if __name__=='__main__':run(Path(sys.argv[1]))
