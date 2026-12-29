"""Assignment sensitivity only. Hypothetical uniform fragments, no read-level inference."""
from collections import defaultdict
import csv,gzip,re,sys
from pathlib import Path
import numpy as np
from products import e,P
pairs=[('Mmaa','Mut'),('Slc13a5','Slc13a3'),('Glul','Phgdh'),('Slc38a3','Glul'),
       ('Mpc1','Mpc2'),('Mmaa','Mcee'),('Gpt2','Glul'),('Pcca','Pccb')]
def paths(gtf,ann):
    blocks=defaultdict(list)
    with gzip.open(gtf,'rt') as f:
        for l in f:
            if '\texon\t' not in l:continue
            t=re.search(r'transcript_id "([^"]+)"',l)
            if not t or t[1] not in ids:continue
            k=t[1]+'.'+re.search(r'transcript_version "([^"]+)"',l)[1]
            c,_,_,a,b,_,s,*_=l.split('\t')
            blocks[k].append((c,s,int(a),int(b)))
    out={}
    for t,r in ann.items():
        v=sorted(blocks[t])
        c,s=v[0][:2]
        assert all(i[:2]==(c,s) for i in v)
        p=np.concatenate([np.arange(a,b+1,dtype=np.int32) for _,_,a,b in v])
        assert len(p)==len(set(p))==int(r['nt'])
        out[t]=(c,s,p if s=='+' else p[::-1])
    return out

def alternatives(paths,ref,L):
    # For each possible fragment the abundance credit is 1/effective length
    # if assigned to a reference-compatible molecule, else zero.
    seen={}
    src={}
    assert len(set((v[0],v[1]) for v in paths.values()))==1
    for t,(_,_,p) in paths.items():
        starts=len(p)-L+1
        assert starts>0
        src[t]=[a.tobytes() for a in np.lib.stride_tricks.sliding_window_view(p,L)]
        v=int(t in ref)/starts
        for a in src[t]:
            mi,ma=seen.get(a,(v,v))
            seen[a]=(min(v,mi),max(v,ma))
    for t,fr in src.items():
        low,high=np.asarray([seen[a] for a in fr]).T
        yield t, len(fr), int(((low==0)&(high>0)).sum()),low.sum(),high.sum()

def report(m,L,n,d,u,v,wt,ko):
    a,b,c=u
    x,y,z=v
    def gm(t):return np.exp(np.log(t).mean())
    if min(b[wt+ko])<=0 or min(y[wt+ko])<=0:return
    base=gm(b[ko]/y[ko])/gm(b[wt]/y[wt])
    def worst(frac,high):
        top=(c if high else a)
        bot=(x if high else z)
        den=(a if high else c)
        num=(z if high else x)
        p,q,r,s=[(1-frac)*l+frac*h for l,h in [(b,top),(y,bot),(b,den),(y,num)]]
        if min(q[ko])<=0 or min(r[wt])<=0:return np.inf
        if min(p[ko])<=0 or min(s[wt])<=0:return 0.
        return gm(p[ko]/q[ko])*gm(s[wt]/r[wt])
    lo,hi=worst(1.,False),worst(1.,True)
    frac='NA'
    if lo<=1<=hi:
        left,right=0.,1.
        for _ in range(32):
            mid=(left+right)/2
            if (worst(mid,base<1)-1)*(base-1)<=0:right=mid
            else:left=mid
        frac=round(right,6)
    return [m,L,n,d,*[round(x,6) for x in [base,lo,hi,worst(.1,False),worst(.1,True)]],frac]

if __name__=='__main__':
    F=Path(sys.argv[1])
    ann={a['transcript']:a for a in csv.DictReader(open(P/'annotation.tsv'),delimiter='\t')}
    ids={t.split('.')[0] for t in ann}
    ex=paths(F/'coordination/GC_220_ISOFORMS_20261217/source/r92.gtf.gz',ann)
    genes=sorted({a['gene'] for a in ann.values() if int(a['exact'])})
    regions=[]
    for acc,m,c,k in [('GSE158681','Syn_H','S_Ctrl_','S_KO_'),('GSE158682','Syn_C','CRTX_S_Ctrl_','CRTX_S_KO_')]:
        with gzip.open(next((F/'geo'/acc).glob('*TPM_Table.txt.gz')),'rt') as f:
            rd=csv.reader(f,delimiter='\t')
            lab=next(rd)[3:]
            val={a[0]:np.array(a[3:],float) for a in rd if a[0] in ann}
        regions.append((m,val,[i for i,t in enumerate(lab) if t.startswith(c)],[i for i,t in enumerate(lab) if t.startswith(k)]))
    rows=[];stats=[]
    for L in (50,75,100,150):
        coef={}
        for g in genes:
            ts={t:ex[t] for t in ann if ann[t]['gene']==g}
            ref={t for t in ts if int(ann[t]['exact'])}
            for t,nt,shared,a,b in alternatives(ts,ref,L):
                coef[t]=np.array([a,int(t in ref),b])
                assert a<=coef[t][1]+1e-8 and b+1e-8>=coef[t][1]
                rows.append([L,g,t,int(t in ref),nt,shared,round(shared/nt,6),round(a,6),round(b,6)])
        for m,val,wt,ko in regions:
            q={g:sum(coef[t][:,None]*val[t] for t in coef if ann[t]['gene']==g) for g in genes}
            # Fixed arbitrary scale for single genes. Ratios cancel any common TPM rescaling.
            q['fixed']=np.ones_like(next(iter(q.values())))
            for n,d in pairs+[(g,'fixed') for g in genes]:
                if n in q and d in q:
                    res=report(m,L,n,d,q[n],q[d],wt,ko)
                    if res:stats.append(res)
    e.save('sharing','length gene transcript exact starts ambiguous fraction credit_min credit_max',rows)
    e.save('fragility','model length numerator denominator original minimum maximum tenth_min tenth_max first_fraction_erasing',stats)
