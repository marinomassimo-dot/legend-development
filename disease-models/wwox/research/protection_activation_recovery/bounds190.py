"""Bound the effect of allocating one missing count to the first vs second half."""
from motor189 import *
def bounds(e):
    s=e["SFA"]
    n=e["Max"]-e['Wild']
    lo,hi=s.copy(),s.copy()
    for i in np.flatnonzero(np.isfinite(s)):
        vals=[]
        for d in (0,1):
            a=(n[i]-d)/(1+s[i])
            if abs(a-round(a))>=1e-6:continue
            a=round(a)
            b=n[i]-d-a
            vals.extend([b/(a+d),(b+d)/a])
        assert vals
        lo[i],hi[i]=min(vals),max(vals)
    return lo,hi

def compute(src,out):
    _,fa,y,blocks=read(src)
    lo,hi=bounds(y)
    cn,lib=expression(blocks,'total')
    result=[]
    for f in ('Sst','Pvalb'):
        for gene in ['Cacna1g','Kcnc2','ratio','Ckb','Kcnc1']:
            mask=(fa['RNA family']==f)&np.isfinite(y['SFA'])
            if gene=='ratio':
                mask&=(cn['Ckb']>0)&(cn['Ckmt1']>0)
                x=np.log2(cn['Ckb'][mask]/cn['Ckmt1'][mask])
            else:x=np.log2(1+1e6*cn[gene][mask]/lib[mask])
            U=project(design(fa,lib,mask,'type_mouse_qc'))
            r=x-U@(U.T@x)
            z=r/(r@r)
            a,b=lo[mask],hi[mask];s=y['SFA'][mask]
            lower=z @ np.where(z>0,a,b)
            upper=z @ np.where(z>0,b,a)
            assert lower-1e-6<=z@s<=upper+1e-6
            result.append([f,gene,len(r),*[round(v,7)for v in [np.median(a),np.median(s),np.median(b),
                           lower,z@a,z@s,z@b,upper]]])
    write_table(out/'bounds190.tsv','family predictor cells median_early median_reported median_late lower slope_early slope_published slope_late upper',result)
if __name__=='__main__':compute(*map(Path,sys.argv[1:]))
