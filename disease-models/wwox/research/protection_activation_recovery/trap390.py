"""Public PV translatome, Wwox and acquired mouse comparisons. From repo root, TRAP EP GTF OUT."""
from ep389 import *
from variant178 import counts,labels,REGIONS
from processing385 import prepare
from collections import Counter
import itertools,warnings
def weigh(case):
    a=np.stack([np.isin(np.arange(len(case)),ix) for ix in combinations(range(len(case)),sum(case))])
    return a/sum(case)-(~a)/sum(~case),int(np.flatnonzero((a==case).all(1))[0])
def source(q):
    for line in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        h,f=line.split();assert hashlib.sha256((q/f).read_bytes()).hexdigest()==h
    def read(tag):
        with gzip.open(next(q.glob('*'+tag+'.tsv.gz')),'rt')as f:
            a=list(csv.reader(f,delimiter='\t'))
        return a[0],{r[0]:r[1:]for r in a[1:]}
    _,index=read('id_names')
    symbol={x:v[0].upper() for x,v in index.items()}
    ct=Counter(symbol.values())
    result={}
    for tag in ['counts','normalised_TpM']:
        header,raw=read(tag)
        assert header[1:]==[t+'_R'+str(i) for t in ['CN','VEH'] for i in range(1,5)]
        d={symbol[x]:np.asarray(v,float) for x,v in raw.items()if x in symbol and ct[symbol[x]]==1}
        result[tag]=d
    return symbol,result
def common(q,ep,gtf):
    sy,raw=source(q)
    d=raw['counts'];tpm=raw['normalised_TpM']
    genes=sorted(k for k in d if min(d[k])>=10 and k in tpm and min(tpm[k])>0)
    idx={k:i for i,k in enumerate(genes)}
    def pack(a):
        return np.stack([a.get(g,np.zeros(len(next(iter(a.values()))))) for g in genes])
    zz=pack(d);t=pack(tpm)
    pos=np.stack([v for v in d.values()if min(v)>0]);lp=np.log2(pos)
    scale=np.median(lp-lp.mean(1,keepdims=True),0)
    w,o=weigh(np.arange(8)<4)
    corr=(np.log2(zz)-scale)@w.T
    ztp=np.log2(t)@w.T
    target={}
    def add(tag,x,weights,obs):
        y=np.full_like(x,np.nan,dtype=float);valid=np.min(x,1)>0
        y[valid]=np.log2(x[valid]);target[tag]=y@weights.T,obs
    for study,c,data in design(pinned()[1],set(genes)):
        x=np.zeros((len(idx),len(c)))
        for g,b,l,v in data.values():
            if b=='protein_coding':x[idx[g]]+=v
        add(study,x,*weigh(~c))
    names,z=counts()
    for r in REGIONS:
        keep=np.array([i.startswith(r+'_')for i in names])
        _,_,wi,oi=labels(np.array(names)[keep])
        add(r,pack(z)[:,keep],wi,oi)
    assert all(target[k][1]==target['HPC'][1]for k in REGIONS[:3])
    target['P47T_shared']=(np.mean([target[k][0]for k in REGIONS[:3]],0),target['HPC'][1])
    # Stable ID bridge from source to the three public seizure series.
    ids={g:k for k,g in sy.items() if g in idx};assert len(ids)==len(genes)
    mapping=annotation(gtf)
    ids.update({k:v for k,v in mapping.items() if k not in ids})
    for acc,reg,time,case,dt,scale2,med,valid,names in series(ep,ids):
        add(acc+'_'+reg+'_'+time,pack(dt)/med,*weigh(case))
    return genes,idx,zz,t,corr,ztp,o,target
def run(q,ep,gtf,out):
    gs,idx,z,t,v,u,o,data=common(q,ep,gtf)
    panel=['VGF','SCG2','PVALB','GAD1','GAD2','SLC32A1','KCNC1','KCNB1','C3AR1','C3','SST','SYT2','FOS','ARC','WWOX','SYN2','PCSK1','PCSK2','BDNF','MPC2','GABBR1','GABBR2']
    rows=[]
    for g in panel:
        if g not in idx:continue
        i=idx[g]
        rows.append([g,*[a[i,:4].mean()for a in (z,t)],*[a[i,4:].mean()for a in (z,t)],2**v[i,o],2**u[i,o],int((v[i]>=v[i,o]-1e-10).sum()),v.shape[1]])
    dump(out/'pvtag390.tsv','gene count_cno tpm_cno count_vehicle tpm_vehicle count_fold tpm_fold ge allocations',rows)
    rows=[];geneout=[]
    for kind,a in [('counts',v),('tpm',u)]:
        for trim,exclude in [('basic','VGF SCG2'),('no_IEG','VGF SCG2 ARC FOS FOSB FOSL1 FOSL2 JUN JUNB JUND EGR1 EGR2 EGR3 EGR4 NPAS4 NR4A1 DUSP1 HOMER1 BDNF BDNF-AS')]:
            ix=np.array([i for i,g in enumerate(gs) if g not in exclude.split()])
            order=ix[np.argsort(a[ix,:],axis=0,kind='stable')]
            for size in [10,25,50]:
                down=order[:size];up=order[-size:]
                if size==50:
                    for side,group in [('up',up[::-1]),('down',down)]:
                        for rank,i in enumerate(group[:,o],1):geneout.append([kind,trim,side,rank,gs[i],a[i,o]])
                for study,(vt,obs) in data.items():
                    def effect(ids):
                        with warnings.catch_warnings():
                            warnings.filterwarnings('ignore',message='All-NaN slice encountered')
                            return np.nanmedian(vt[ids],axis=0)
                    A=effect(up);B=effect(down);delta=A-B
                    xn=delta[o,obs]
                    rows.append([kind,trim,size,len(gs),study,np.isfinite(vt[up[:,o],obs]).sum(),np.isfinite(vt[down[:,o],obs]).sum(),A[o,obs],B[o,obs],xn,2**xn,np.sum(delta[o,:]>=xn-1e-10),len(delta[o]),np.sum(delta[:,obs]>=xn-1e-10),np.isfinite(delta[:,obs]).sum()])
    dump(out/'program390.tsv','source set each eligible target valid_up valid_down up_log down_log contrast_log contrast target_ge allocations source_ge source_allocations',rows)
    dump(out/'genes390.tsv','source set direction rank symbol log2_fold',geneout)
if __name__=='__main__':run(*map(Path,sys.argv[1:]))
