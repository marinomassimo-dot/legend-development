"""Cross-preparation composition-only feasibility check, never estimated cell fractions.
From root run feasible314.py OUT. Inputs from profiles177.py, variant178.py and tissue176.py.
"""
from path313 import G,counts,labels,REGIONS,np,Path,sys,HERE,baseline,coverage,csv,dump
from profiles177 import reference,CELL
from tissue176 import readtissue
from scipy.optimize import linprog

# Select two fitting and two challenge markers per reference population.
FAMILIES=[
'ALDH1L1 AQP4 SLC1A3 GJA1','SYT1 SNAP25 SYP RBFOX3','PDGFRA CSPG4 OLIG1 VCAN',
'ENPP6 BCAS1 BMP4 TCF7L2','MOG MBP MAG OPALIN','ITGAM TREM2 CX3CR1 AIF1',
'CLDN5 PECAM1 ESAM KDR']
base=' '.join(s for s in FAMILIES).split()
train=[z for s in FAMILIES for z in s.split()[:2]]
test=[z for s in FAMILIES for z in s.split()[2:]]
genes=base+list(G)
def foldsets():
    seq,tab=counts()
    for r in REGIONS:
        take=np.array([i.startswith(r+'_')for i in seq]);m,extra,w,j=labels(np.array(seq)[take])
        yield 'GSE215425',r,~m,w[j],np.stack([tab[g][take]for g in genes])
    for name,method,data,c,mat in readtissue(genes):
        if name in ['GSE158682','GSE158681'] and method in ['coding','all']:
            yield name,method,c,(~c).astype(float)/sum(~c)-c.astype(float)/sum(c),np.stack([data[g]for g in genes])

def tolerance(x,y):
    # Find the smallest simultaneous multiplicative discrepancy allowing two nonnegative
    # cell-type mixtures. Free scale for case accommodates overall library scaling.
    assert min(y)>0
    x=x/x.mean(1)[:,None]
    n=x.shape[1];r=x*y[:,None];total=np.r_[np.ones(n),np.zeros(n)]
    def testfit(f):
        M=np.block([[-f*r,x],[r/f,-x]])
        # Always feasible minimax slack formulation, including the boundary.
        for method in ('highs-ds','highs-ipm'):
            res=linprog(np.r_[np.zeros(2*n),1.],A_ub=np.c_[M,-np.ones(len(M))],
                 b_ub=np.zeros(len(M)),A_eq=np.r_[total,0.][None,:],b_eq=[1],
                 bounds=[(.0001,None)]*(2*n)+[(None,None)],method=method,
                 options={'primal_feasibility_tolerance':1e-9,'dual_feasibility_tolerance':1e-9})
            if res.success:break
        assert res.success,res.message
        ctl,mut=np.split(res.x[:-1],2)
        predicted=(x @ mut)/(x @ ctl)
        return bool(np.all(np.maximum(predicted/y,y/predicted)<=f+1e-7))
    l,h=1.,max(2.,float(max(y)/min(y)))
    assert testfit(h)
    for _ in range(16):
        mid=np.sqrt(l*h)
        if testfit(mid):h=mid
        else:l=mid
    return h

def run(out):
    reference_genes,a=reference()
    x=a[[reference_genes.index(g)for g in genes]]
    assert list(CELL)==['Astrocyte','Neuron','OPC','NFO','MO','Microglia','Endothelial']
    refs={(r['study'],r['method']):r for r in csv.DictReader(open(HERE/'transfer312.tsv'),delimiter='\t')
      if r['target']=='NPTN'and r['denominator']=='BSG' and r['study'] in ['GSE158681','GSE158682','GSE215425']}
    sets=list(foldsets());seen=[]
    for study,condition,c,w,t in sets:
        assert np.all(t>0),(study,condition,np.array(genes)[(t<=0).any(1)])
        k=study,condition;z=refs[k]
        baseline('NPTN/BSG',np.exp(np.log(t[-2]/t[-1]) @ w),float(z['relative']),
          axes=[('control',sum(c)),('loss',sum(~c))],reference_axes=[('control',int(z['control'])),('loss',int(z['loss']))],
          settings=k,reference_settings=(z['study'],z['method']),atol=6e-8)
        seen.append(k)
    assert coverage('transfer312',refs,seen,required=['relative'],available=next(iter(refs.values())))['status']=='complete'
    checks=[];obs=[]
    for study,condition,c,w,t in sets:
        y=np.exp(np.log(t) @ w)
        for g,v,row in zip(genes,y,x.mean(-1)):obs.append([study,condition,g,v,*row])
        for r,z in [('mean',x.mean(-1)),('first',x[:,:,0]),('second',x[:,:,1])]:
            for designation,fit,hold in [('forward',train,test),('reverse',test,train)]:
                if r!='mean' and designation=='reverse':continue
                for title,more in [('fit',[]),('plusN',['NPTN']),('plusB',['BSG']),('plusBoth',list(G)),
                         ('plusHoldout',hold),('all',hold+list(G))]+([(g,[g])for g in hold]if r=='mean' else []):
                    cols=[genes.index(g)for g in fit+more]
                    checks.append([study,condition,r,designation,title,len(cols),tolerance(z[cols],y[cols])])
    dump(out/'residual314.tsv','study preparation profile split genes n factor',checks)
    dump(out/'reference314.tsv','study preparation gene unscaled '+' '.join(CELL),obs)
if __name__=='__main__':run(Path(sys.argv[1]))
