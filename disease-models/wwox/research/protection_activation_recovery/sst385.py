"""Mouse data, peer-reviewed source doi 10.1038/s41467-025-61771-5. INPUT_XLSX OUT.
https://pmc-oa-opendata.s3.amazonaws.com/PMC12271493.1/41467_2025_61771_MOESM7_ESM.xlsx
openpyxl read-only. Aggregate comparisons only. No causal inference."""
import openpyxl,sys,hashlib,itertools
from work373 import dump,Path,np
def read(x):
    assert hashlib.sha256(x.read_bytes()).hexdigest()=='a0af9fc99dfd24d3f0502c7f3089f5bbc290bafce4f148ef13def53eca28def4'
    s=openpyxl.load_workbook(x,read_only=True,data_only=True)['Figure 6']
    a=np.asarray(list(s.values),dtype=object)
    for name,i,j,n,k in [('CNO',14,27,5,40),('CYN',48,63,6,78)]:
        def pull(i):
            t=a[4:,i-1].astype(float)
            z=np.stack([a[4:,b:b+n].astype(float)for b in (i,i+n+1)])
            assert all(list(a[3,b:b+n])==['mouse '+str(j+1)for j in range(n)]for b in (i,i+n+1))
            keep=np.isfinite(t)
            assert np.isfinite(z[:,keep,:]).all()
            return np.round(t[keep],5),z[:,keep,:]
        for tag,l in [('HbT',i),('Ca',j)]:
            yield name,tag,*pull(l)
        assert list(a[5:n+5,k-1])==['mouse '+str(j+1)for j in range(n)]
        yield name,'Ca_AUC',np.array([0]),a[5:n+5,k:k+2].astype(float).T[:,None,:]
def report(x,out):
    log=[];effects=[]
    for arm,tag,t,z in read(x):
        n=z.shape[-1]
        def metrics(a):
            signs=a @ np.array(list(itertools.product([-1,1],repeat=n))).T
            p=np.mean(abs(signs)>=abs(sum(a))-1e-8)
            omit=(sum(a)-a)/(n-1)
            return [a.mean(),a.std(ddof=1)/np.sqrt(n),sum(a<0),omit.min(),omit.max(),p]
        def win(lo,hi):return z[:,(t>lo)&(t<=hi)].mean(1)
        if tag=='Ca_AUC':
            v=z[:,0];log.append([arm,tag,n,0,30,0,*v.mean(1),*metrics(v[1]-v[0])]);continue
        assert t.min()<=-10 and t.max()>=40
        for anchor in (0,-.2,.2,1,-1):
            means=[]
            for l in (-10,0,10,20,30):
                v=win(l+anchor,l+10+anchor)
                log.append([arm,tag,n,l,l+10,anchor,*v.mean(1),*metrics(v[1]-v[0])])
                means.append(v)
            for i,j in [(1,3),(0,3),(1,4)]:
                b=means[j]-means[i]
                effects.append([arm,tag,n,i*10-10,j*10-10,anchor,*b.mean(1),*metrics(b[1]-b[0])])
    suffix='shift before after change se negative omit_low omit_high sign_flip_tail'
    dump(out/'sst385.tsv','arm signal mice start end '+suffix,log)
    dump(out/'between385.tsv','arm signal mice first_start second_start '+suffix,effects)
if __name__=='__main__':report(*map(Path,sys.argv[1:]))
