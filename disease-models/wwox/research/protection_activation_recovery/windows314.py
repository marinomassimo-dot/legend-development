"""Sensitivity of ideal 75-mer equivalence classes to allocation. Run windows314.py OUT from root.
All annotated transcripts per gene in the pinned release 92 FASTA. No measured reads or noise model.
"""
from path313 import G,pinned,design,Path,sys,gzip,csv,defaultdict,np,HERE,baseline,coverage,dump
from collections import Counter
from scipy.optimize import linprog
import re

P={'NPTN':'Nptn-212','BSG':'Bsg-205'}
S=['GSE158681','GSE158682']
def fasta(paths):
    genes={g:{}for g in G}
    with gzip.open(next(p for p in paths if p.name.endswith('.fa.gz')),'rt')as f:
        for line in f:
            if line.startswith('>'):
                m=re.search(r'gene_symbol:(\S+)',line)
                key=m[1].upper() if m else None
                tid=line[1:].split('.')[0]
                if key in genes:genes[key][tid]=''
            elif key in genes:genes[key][tid]+=line.strip().upper()
    return genes

def matrix(tids,seq):
    # Collapse identical membership vectors, preserving their multiplicities.
    counts=defaultdict(Counter)
    for i,tid in enumerate(tids):
        z=seq[tid]
        for j in range(len(z)-74):counts[z[j:j+75]][i]+=1
    freq=Counter(tuple(c[i] for i in range(len(tids)))for c in counts.values())
    x=np.array([np.array(k)*v for k,v in sorted(freq.items())])
    assert (x.sum(0)==np.array([len(seq[t])-74 for t in tids])).all()
    return x

def envelope(mass,n,classes,eps,base):
    # mass = original TPM * number of windows, one gene at a time
    p=mass/mass.sum()
    q=classes @ p
    h,w=classes.shape
    M=np.block([[classes,-np.eye(h)],[-classes,-np.eye(h)],[np.zeros((1,w)),np.ones((1,h))]])
    obj=np.eye(h+w)[n];scale=mass.sum()/base
    def extreme(sign):
        r=linprog(sign*obj,A_ub=M,b_ub=np.r_[q,-q,2*eps],A_eq=[np.r_[np.ones(w),np.zeros(h)]],
                  b_eq=[1],bounds=(0,None),method='highs')
        assert r.success and abs(classes @ r.x[:w]-q).sum()/2<=eps+1e-7
        return r.x[n]*scale
    return extreme(1),extreme(-1)

def logratio(x,y):
    if (y<=1e-8).any():return float('inf')
    if (x<=1e-8).any():return 0.
    return np.exp(np.log(x).mean()-np.log(y).mean())

def run(out):
    _,paths=pinned()
    table=fasta(paths)
    names={r['transcript']:r['name']for r in csv.DictReader(open(HERE/'map313.tsv'),delimiter='\t')}
    refs={r['transcript']:r for r in csv.DictReader(open(HERE/'ig1_windows.tsv'),delimiter='\t')if r['gene']=='Nptn'}
    old={(r['study'],r['gene']):r for r in csv.DictReader(open(HERE/'map313.tsv'),delimiter='\t')if r['study']in S and r['name']==P[r['gene']]}
    seen=[];windows=[];cal=[];mat={}
    for g,seq in table.items():
        tids=sorted(seq);m=matrix(tids,seq);k=m.sum(0);ind=(m>0).sum(1)==1
        for tid,z,u in zip(tids,k,m[ind].sum(0)):
            if tid in refs:
                v=refs[tid]
                baseline('unique',int(u),int(v['unique_windows']),axes=[('windows',z)],reference_axes=[('windows',int(v['windows']))],
                         settings=tid,reference_settings=v['transcript'],atol=0);cal.append(tid)
            windows.append([g,tid,names[tid],len(tids),np.linalg.matrix_rank(m),len(m),z,u,u/z])
        mat[g]=tids,k,m/k,[names[t]for t in tids].index(P[g])
    assert coverage('ig1_windows',refs,cal,required=['unique_windows'],available=next(iter(refs.values())))['status']=='complete'
    dump(out/'windows314.tsv','gene transcript name forms rank classes windows unique fraction',windows)
    rows=[]
    for study,c,data in design(paths,G):
        if study not in S:continue
        samples={}
        for g,(tids,k,x,j) in mat.items():
            z=np.array([data[t][3]for t in tids])
            base=logratio(z[j,~c],z[j,c]);key=study,g
            baseline('relative',base,float(old[key]['relative']),axes=[('libraries',len(c))],
                     reference_axes=[('libraries',5 if study==S[0]else 7)],settings=key,reference_settings=key,atol=6e-8)
            seen.append(key);samples[g]=z
        def calc(e):
            vals=[]
            for g,(tids,k,x,j) in mat.items():
                vectors=np.array([envelope(k*z,j,x,e,k[j])for z in samples[g].T])
                a,b=vectors.T
                vals.extend([logratio(a[~c],b[c]),logratio(b[~c],a[c])])
            l,u,L,U=vals
            vals.extend([l/U if U>0 else np.inf,u/L if L>0 else np.inf])
            return vals
        for e in [0,.0001,.001,.005,.01,.025,.05,.1]:
            v=calc(e);rows.append([study,e,*v])
        lo,hi=0.,.20
        def overlap(a):return a[-2]<=1<=a[-1]
        assert overlap(calc(hi))
        for _ in range(13):
            mid=(lo+hi)/2
            if overlap(calc(mid)):hi=mid
            else:lo=mid
        for e in [lo,hi]:rows.append([study,e,*calc(e)])
    assert coverage('map313',old,seen,required=['relative'],available=next(iter(old.values())))['status']=='complete'
    dump(out/'envelope314.tsv','study TV nptn_low nptn_high bsg_low bsg_high ratio_low ratio_high',
         [['unbounded'if isinstance(v,float)and np.isinf(v)else v for v in row]for row in rows])
if __name__=='__main__':run(Path(sys.argv[1]))
