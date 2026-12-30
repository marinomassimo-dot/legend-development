"""Public P47T expression by region. Run regional292.py OUT at project root, pinned file per variant178.py."""
from variant178 import counts,labels,REGIONS,np,Path,sys
from interaction249 import dump
def run(out):
    ids,dd=counts()
    rows=[]
    for reg in REGIONS:
        take=np.array([i.startswith(reg+'_')for i in ids])
        names=np.array(ids)[take]
        mut,male,w,q=labels(names)
        x=np.stack([v[take]for v in dd.values()])
        x=x[(x>0).all(1)]
        logs=np.log2(x);scale=np.median(logs-logs.mean(1,keepdims=True),axis=0)
        refs={'median':scale}
        for key,genes in [('neuronal','SYN1 SNAP25 SYT1 MAP2'),('pv','PVALB GAD1 LHX6'),('presyn','SYP STX1A SYT1'),('channel','SCN1A SCN2A'),('fgf14','FGF14')]:
            z=np.stack([dd[g][take]for g in genes.split()])
            assert (z>0).all()
            refs[key]=np.log2(z).mean(0)
        for g in 'WWOX FGF14 SCN8A SCN1A SCN2A HCN1 HCN2 SV2A VPS35 SYT2 SYT1 PVALB GAD1 LHX6'.split():
            y=dd[g][take]
            if min(y)<=0:continue
            for key,den in refs.items():
                a=np.log2(y)-den
                vals=w@a
                sex=[np.exp2(a[p&mut].mean()-a[p&~mut].mean())for p in (male,~male)]
                omit=[]
                for mask in ~np.eye(len(y),dtype=bool):
                    b=[a[p&mask&mut].mean()-a[p&mask&~mut].mean()for p in (male,~male) if np.any(p&mask&mut) and np.any(p&mask&~mut)]
                    if len(b)==2:omit.append(float(np.exp2(np.mean(b))))
                rows.append([reg,g,key,sum(~mut),sum(mut),len(vals),int(np.sum(abs(vals)>=abs(vals[q])-1e-10)),np.exp2(vals[q]),*sex,len(omit),min(omit),max(omit)])
    dump(out/'regional292.tsv','region gene scale control variant assignments as_extreme ratio male female admissible_omissions low high',rows)
if __name__=='__main__':run(Path(sys.argv[1]))
