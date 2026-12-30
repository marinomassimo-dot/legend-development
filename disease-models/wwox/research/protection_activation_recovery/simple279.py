"""One-origin swap as a sensitivity check of marker directions, never as WWOX deconvolution.
Only the expected sign under a fixed-profile model is compared across platforms.
Run python3 simple279.py REF_CACHE OUT
"""
from human279 import load_ref,Path,sys,dump,np
from tissue176 import readtissue
import itertools
cal='GAD1 GAD2 SLC32A1'.split()
spare='GRIN2D NPY SST POU3F4 DLX1 DLX2 LHX6 ARX ERBB4 NMNAT2'.split()
def compare(out):
    panel='SYN1 SNAP25 SYT1 MAP2'.split()
    genes=cal+spare+panel
    rows=[];obs={}
    study,kind,t,ctrl,_=next(s for s in readtissue(genes)if s[0]=='GSE156243')
    for nam,markers in [('joint',panel),('gaba',cal)]+[(s,[s])for s in panel]:
        mat=np.stack([t[s]for s in markers]);assert mat.min()>0
        den=np.log2(mat).mean(0)
        for g in cal+spare:
            assert t[g].min()>=0
            positive=t[g].min()>0
            ratio=t[g]/(2**den)
            ds=[];alt=[]
            for j in [-1]+list(range(len(ratio))):
                keep=np.arange(len(ratio))!=j
                z=ratio[keep&~ctrl];r=ratio[keep&ctrl]
                alt.append(np.log2(z.mean()/r.mean()))
                ds.append(np.log2(z).mean()-np.log2(r).mean() if positive else np.nan)
            use=ds if positive else alt
            low,high=min(use),max(use)
            rows.append([nam,g,'geo' if positive else 'mean',2**use[0],2**low,2**high, int(np.sign(use[0])) if low*high>0 else 0,2**alt[0],2**min(alt),2**max(alt)])
            obs[nam,g]=ds+alt if positive else alt
    dump(out/'directions279.tsv','reference marker statistic fold min_omit max_omit stable_sign arithmetic min_mean max_mean',rows)
    return obs
def swap(cache,out,obs):
    dct,y=load_ref(cache)
    a=dct['celltype_reannot']
    group,unit=np.unique(dct['organoid'],return_inverse=True)
    label,line=np.unique(dct['line'],return_inverse=True)
    line=line.ravel();unit=unit.ravel()
    depth=dct['nUMI']
    syn='SYN1 SNAP25 SYT1 MAP2'.split()
    genes=cal+spare+syn
    A=np.stack([y[g]for g in genes],axis=1).astype(float)
    names=list(np.unique(a))
    rows=[];score=[]
    for b in (1,10):
        for u,v in itertools.permutations(names,2):
            if 'Unknown' in (u,v):continue
            i=a==u;j=a==v
            h=unit*b+np.searchsorted(np.quantile(depth[i|j],np.arange(1,b)/b),depth)
            sizes=np.array([np.bincount(h[q],minlength=len(group)*b) for q in (i,j)])
            share=sizes.min(0);w=share.sum()
            if w<100:continue
            arms=[]
            for q,freq in zip((i,j),sizes):
                z=np.zeros((len(label),A.shape[1]+1))
                np.add.at(z,line[q],np.c_[A[q],np.ones(q.sum())]*(share[h[q]]/freq[h[q]])[:,None])
                arms.append(z)
            idx=np.flatnonzero(arms[0][:,-1])
            if len(idx)<3:continue
            arms=np.stack(arms)[:,idx]
            title=[u.replace(' ','_'),v.replace(' ','_'),b,w,len(idx)]
            for den in syn:
                k=genes.index(den)
                def change(z):
                    m=z.sum(1)
                    # Compare gene/ref in destination vs origin with exact handling of a zero numerator.
                    if min(m[:,k])<=0:return np.full(m.shape[1],np.nan)
                    return m[1]/m[1,k]-m[0]/m[0,k]
                ds=np.array([change(arms)]+[change(np.delete(arms,j,axis=1)) for j in range(len(idx))])
                if not np.all(np.isfinite(ds)):continue
                result=[]
                for l,g in enumerate(cal+spare):
                    p=np.array(obs[den,g])
                    r=np.sign(np.where(np.abs(ds[:,l])<1e-10,0,ds[:,l]))
                    fixed=len(set(r))==1 and r[0]!=0
                    actual=p.min()*p.max()>0
                    s=int(r[0]*np.sign(p[0]))if fixed and actual else 0
                    rows.append(title+[den,g,int(r[0]),int(fixed),int(np.sign(p[0])),int(actual),s])
                    result.append(s)
                score.append(title+[den,result[:3].count(1),result[:3].count(-1),result[3:].count(1),result[3:].count(-1),','.join(g for g,s in zip(spare,result[3:]) if s==-1)or'none'])
    dump(out/'swap279.tsv','source toward bins support lines reference marker predicted fixed_line observed fixed_bulk concordance',rows)
    dump(out/'score279.tsv','source toward bins support lines reference gaba_match gaba_conflict other_match other_conflict opposing',score)
if __name__=='__main__':
    cache,out=map(Path,sys.argv[1:])
    swap(cache,out,compare(out))
