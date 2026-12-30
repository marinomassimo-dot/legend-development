"""Public group RNA context test. Run from repository root with GEO cache, output directory.
See state282.md. No drug arms. No individual outputs.
"""
import csv,gzip,io,hashlib,sys
from pathlib import Path
import numpy as np
from openpyxl import load_workbook
from interaction249 import dump
from tissue176 import readtissue
from variant178 import counts,REGIONS
from nucleus276 import load
IMM='NFKBIZ TNFRSF12A TNFAIP3 CTGF THBS1 KLF5'.split()
EXTRA='GAD1 GAD2 SLC32A1 SLC22A5 SLC25A20 CRAT'.split()
N='SYN1 SNAP25 SYT1 RBFOX3'.split()
NEAR='P2RY12 TMEM119 CX3CR1 HEXB ITGAM AIF1 TYROBP CSF1R CLEC7A APOE LPL CST7'.split()
GENES=IMM+EXTRA+N+NEAR
def normalize(mat):
    z=mat[np.all(mat>0,1)]
    assert len(z)>4000
    return np.median(z/np.exp(np.mean(np.log(z),axis=1,keepdims=True)),axis=0)
def collate(name,mode,t,ctrl,mat,paired=False):
    for ref,scale in [('median',normalize(mat)),('neuron',np.prod([t[k]for k in N],axis=0)**.25)]:
        assert np.all(scale>0)
        for k in GENES:
            x=t[k]/scale
            a,b=x[ctrl],x[~ctrl]
            def fold(x,y):
                return np.mean(y)/np.mean(x)if np.mean(x)>0 else np.nan
            w=fold(a,b)
            if paired:
                omit=[fold(np.delete(a,i),np.delete(b,i))for i in range(len(a))]
                pos=sum(b>a)
            else:
                omit=[fold(np.delete(a,i),b)for i in range(len(a))]+[fold(a,np.delete(b,i))for i in range(len(b))]
                pos=np.nan
            g=np.exp(np.log(b).mean()-np.log(a).mean())if min(x)>0 else np.nan
            yield [name,mode,ref,k,len(a),len(b),sum(a>0),sum(b>0),pos,w,g,np.min(omit),np.max(omit)]
def public(q):
    files={}
    for s in Path(__file__).with_suffix('.sha256').read_text().splitlines():
        sha,name=s.split()
        assert hashlib.file_digest((q/name).open('rb'),'sha256').hexdigest()==sha
        files[name[:9]]=q/name
    def workbook(path):
        inp=io.BytesIO(gzip.open(path).read()) if path.suffix=='.gz' else path
        book=load_workbook(inp,read_only=True,data_only=True)
        vals=book.worksheets[0].values
        ids=[v.split('-')[-1]for v in next(vals)[8:]]
        assert len(set(ids))==len(ids)==24
        z={}
        for r in vals:
            key=r[0].split('.')[0]
            assert key not in z
            z[key]=('CTGF' if r[3]=='CCN2'else r[3], np.array(r[8:],float))
        book.close()
        return ids,z
    n,a=workbook(files['GSE118313'])
    u,b=workbook(files['GSE132689'])
    reorder=[u.index(s)for s in n]
    ok=sorted(set(a)&set(b))
    m={k:np.r_[a[k][1],b[k][1][reorder]]for k in ok if a[k][0]==b[k][0]}
    lookup={g:[k for k in m if a[k][0]==g]for g in GENES}
    for group in ['healthy','all']:
        lines=sorted(set(k[:-1]for k in n if group=='all' or k.startswith('B')))
        assert len(lines)==(4 if group=='healthy'else 8)
        ix=[[i+o for i,v in enumerate(n)if v[:-1]==l]for o in (0,24)for l in lines]
        assert all(len(k)==3 for k in ix)
        pick=np.array(ix).ravel()
        mat=np.stack(list(m.values()))[:,pick]
        t={g:sum([m[k]for k in lookup[g]],np.zeros(48))[pick] for g in GENES}
        x={k:v.reshape(-1,3).mean(1)for k,v in t.items()}
        y=mat.reshape(len(mat),-1,3).mean(2)
        yield from collate('GSE118313_132689',group,x,np.arange(len(y[0]))<len(lines),y,True)
    with gzip.open(files['GSE152438'],'rt')as f:
        rows=csv.reader(f)
        header=next(rows)[1:]
        data={r[0]:np.array(r[1:],float)for r in rows}
    for l,r,kind in [('ND','SD','delayed'),('Nor','IL17','IL17')]:
        lines=sorted(v[:-len(l)]for v in header if v.endswith(l))
        assert len(lines)==8
        pick=[header.index(v+s)for s in (l,r)for v in lines]
        mat=np.stack(list(data.values()))[:,pick]
        t={g:sum([data[k]for k in lookup[g]if k in data],np.zeros(32))[pick]for g in GENES}
        yield from collate('GSE152438',kind,t,np.arange(16)<8,mat,True)
def tissues():
    for name,method,t,ctrl,mat in readtissue(GENES+['CCN2']):
        t['CTGF']+=t['CCN2']
        yield from collate(name,method,t,ctrl,mat)
    names,data=counts()
    mat=np.stack(list(data.values()))
    for region in REGIONS:
        keep=np.array([k.startswith(region+'_')for k in names])
        ctrl=np.array(['P47T/P47T' not in s for s in np.array(names)[keep]])
        t={g:data['CCN2'if g=='CTGF'else g][keep]for g in GENES}
        yield from collate('GSE215425',region,t,ctrl,mat[:,keep])
def nuclei():
    genes=IMM+EXTRA
    want,z,d,ko,markers,unique,state=load(genes)
    z=z[:,[want.index(g)for g in genes]]
    for cell in ('inh','exc','astro'):
        for cut in (2,3):
            use=(d>=500)&unique&(markers[cell].sum(1)>=cut)
            for exact in (0,1):
                h=np.searchsorted(np.quantile(d[use],np.arange(1,6)/6),d,side='right')
                if exact:
                    h=h*16+markers[cell]@(2**np.arange(markers[cell].shape[1]))
                idx=[np.flatnonzero(use&t)for t in (~ko,ko)]
                freq=[np.bincount(h[i],minlength=h.max()+1)for i in idx]
                weights=np.minimum(*freq);total=weights.sum()
                if not total:continue
                means=[((z[i]*1e6/d[i,None]).T@(weights[h[i]]/f[h[i]]))/total for i,f in zip(idx,freq)]
                for j,g in enumerate(genes):
                    a,b=[m[j]for m in means]
                    yield [cell,cut,exact,g,*map(len,idx),total,*[int(z[i,j].sum())for i in idx],a,b,b/a if a>0 else np.nan]
def run(q,out):
    header='source subset reference gene n0 n1 detected0 detected1 paired_increases mean_fold geo_fold min_omit max_omit'
    dump(out/'stress282.tsv',header,list(public(q)))
    dump(out/'transfer282.tsv',header,list(tissues()))
    dump(out/'local282.tsv','class threshold identity_pattern gene n0 n1 support umi0 umi1 matched0 matched1 fold',list(nuclei()))
if __name__=='__main__':run(Path(sys.argv[1]),Path(sys.argv[2]))
